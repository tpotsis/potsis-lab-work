# Screenshot a page in headless Chrome after a JS condition is true (real time, workers run).
# usage: python cdp_shot.py url out.png W H "js_condition" [timeout_s] ["js_after"]
import sys, json, time, subprocess, urllib.request, base64, websocket, tempfile
url, out, W, H, cond = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
to = float(sys.argv[6]) if len(sys.argv) > 6 else 120; after = sys.argv[7] if len(sys.argv) > 7 else ''
port = 9333
p = subprocess.Popen(['google-chrome', '--headless=new', '--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
                      f'--remote-debugging-port={port}', f'--window-size={W},{H}', f'--user-data-dir={tempfile.mkdtemp()}', 'about:blank'],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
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
                print('console:', ' '.join(str(a.get('value', a.get('description', '')))[:200] for a in r['params']['args']))
            if r.get('method') == 'Runtime.exceptionThrown':
                print('EXC:', r['params']['exceptionDetails'].get('exception', {}).get('description', '')[:300])
    cmd('Runtime.enable'); cmd('Emulation.setDeviceMetricsOverride', width=W, height=H, deviceScaleFactor=1, mobile=False)
    cmd('Page.navigate', url=url); t0 = time.time(); ok = False
    while time.time() - t0 < to:
        v = cmd('Runtime.evaluate', expression=cond, returnByValue=True)
        if v.get('result', {}).get('value'): ok = True; break
        time.sleep(1)
    print('condition', ok, round(time.time() - t0, 1), 's')
    if after: print('after:', cmd('Runtime.evaluate', expression=after, returnByValue=True, awaitPromise=True).get('result', {}).get('value')); time.sleep(2)
    d = cmd('Page.captureScreenshot', format='png'); open(out, 'wb').write(base64.b64decode(d['data'])); print('wrote', out)
finally:
    p.kill()
