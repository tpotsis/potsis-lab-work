# Run a list of steps in headless Chrome: each step = (js to run, wait_s, screenshot name or '', mouse ops). Reports console errors.
import sys, json, time, subprocess, urllib.request, base64, websocket, tempfile, os
url, outdir = sys.argv[1], sys.argv[2]; W, H = 1500, 900; os.makedirs(outdir, exist_ok=True)
steps = json.load(open(sys.argv[3]))
port = 9334
p = subprocess.Popen(['google-chrome', '--headless=new', '--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
                      f'--remote-debugging-port={port}', f'--window-size={W},{H}', f'--user-data-dir={tempfile.mkdtemp()}', 'about:blank'],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
errs = []
try:
    for _ in range(50):
        try: tabs = json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json')); break
        except Exception: time.sleep(.3)
    ws = websocket.create_connection([t for t in tabs if t['type'] == 'page'][0]['webSocketDebuggerUrl'], timeout=300, suppress_origin=True)
    i = [0]
    def cmd(m, **pr):
        i[0] += 1; ws.send(json.dumps({'id': i[0], 'method': m, 'params': pr}))
        while True:
            r = json.loads(ws.recv())
            if r.get('id') == i[0]: return r.get('result', r)
            if r.get('method') == 'Runtime.consoleAPICalled':
                t = ' '.join(str(a.get('value', a.get('description', '')))[:200] for a in r['params']['args']); print('console:', t)
                if r['params']['type'] in ('error', 'warning') or 'fail' in t.lower(): errs.append(t)
            if r.get('method') == 'Runtime.exceptionThrown':
                t = r['params']['exceptionDetails'].get('exception', {}).get('description', '')[:300]; print('EXC:', t); errs.append(t)
    cmd('Runtime.enable'); cmd('Emulation.setDeviceMetricsOverride', width=W, height=H, deviceScaleFactor=1, mobile=False)
    cmd('Page.navigate', url=url); time.sleep(4)
    for st in steps:
        if st.get('js'):
            v = cmd('Runtime.evaluate', expression=st['js'], returnByValue=True, awaitPromise=True)
            print('js ->', json.dumps(v.get('result', {}).get('value'))[:300], v.get('exceptionDetails', {}).get('text', ''))
        for m in st.get('mouse', []):
            kind = m[0]
            if kind == 'drag':
                x0, y0, x1, y1 = m[1:5]; btn = 'left'
                cmd('Input.dispatchMouseEvent', type='mousePressed', x=x0, y=y0, button=btn, clickCount=1, buttons=1)
                for k in range(1, 11): cmd('Input.dispatchMouseEvent', type='mouseMoved', x=x0 + (x1 - x0) * k / 10, y=y0 + (y1 - y0) * k / 10, button=btn, buttons=1); time.sleep(.05)
                cmd('Input.dispatchMouseEvent', type='mouseReleased', x=x1, y=y1, button=btn, clickCount=1, buttons=0)
            elif kind == 'wheel':
                cmd('Input.dispatchMouseEvent', type='mouseWheel', x=m[1], y=m[2], deltaX=0, deltaY=m[3])
            elif kind == 'click':
                cmd('Input.dispatchMouseEvent', type='mousePressed', x=m[1], y=m[2], button='left', clickCount=1, buttons=1)
                cmd('Input.dispatchMouseEvent', type='mouseReleased', x=m[1], y=m[2], button='left', clickCount=1, buttons=0)
        time.sleep(st.get('wait', 2))
        if st.get('shot'):
            d = cmd('Page.captureScreenshot', format='png'); open(os.path.join(outdir, st['shot'] + '.png'), 'wb').write(base64.b64decode(d['data'])); print('shot', st['shot'])
finally:
    p.kill()
print('ERRORS:', len(errs)); [print(' ', e) for e in errs]
