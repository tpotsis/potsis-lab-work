# Builds Concordia_CFI_v9.html from the supervisor's v7 HTML:
# landing page = labelled v9 lab render (same tiles as tools/label_lab.py), tiles open the lab at their module;
# in the lab, the 3D scene panel shows the same render with the active module's tiles highlighted.
# usage: python build_html_v9.py v7.html render.png out.html
import sys, io, base64, re, json, html
from PIL import Image, ImageFont
v7, render, out = sys.argv[1:4]
sys.path.insert(0, __file__.rsplit('/', 1)[0])

im = Image.open(render).convert('RGB'); W, H = im.size
buf = io.BytesIO(); im.save(buf, 'JPEG', quality=88, optimize=True, progressive=True)
jpg = base64.b64encode(buf.getvalue()).decode()

# tiles: identical to tools/label_lab.py (cycle 52)
BAND = 250
col = {1: '#1f5ea0', 2: '#c46e14', 3: '#288250', 4: '#783c8c'}
top = [
 ('3c. Cameras', 'Five cameras on the test-section walls: robot positions and multi-view smoke images', 3, (539, 614)),
 ('3b. High-precision probes', '14-hole probes: three velocity components and static pressure, more than 1 kHz', 3, (605, 736)),
 ('2a. ProCAP', 'Probe tip tracked by cameras while measuring; dense 3D mean velocity maps', 2, (686, 664)),
 ('1c. Flow monitoring system', 'Five multi-hole probes at the turntable entrance; inflow compared with the target', 1, (848, 712)),
 ('1b. Roughness elements', '72 motorized prisms along the floor fetch, from open water to dense urban terrain', 1, (1717, 572)),
 ('1a. Active grid', '100 independently actuated flaps at the inlet: turbulence, shear and gusts', 1, (2190, 300)),
]
bot = [
 ('3a. Robotic arms', 'Two six-axis arms that position the probes autonomously', 3, (225, 800)),
 ('2b. Smoke generator', 'Heavy-smoke tracer fog for wakes, recirculation and dispersion', 2, (829, 925)),
 ('2c. Helium supply system', 'Density-scaled analog of heated air for buoyant sources', 2, (964, 800)),
 ('4b. Software, integration and installation', 'Real-time control and acquisition software connecting Modules 1 to 4', 4, (1316, 705)),
 ('4a. GPU server', '4U server with four NVIDIA H200 NVL GPUs: real-time control, learning and DAWT', 4, (1725, 765)),
]
F = '/usr/share/fonts/truetype/liberation/'
ft = ImageFont.truetype(F+'LiberationSans-Bold.ttf', 34)
fd = ImageFont.truetype(F+'LiberationSans-Regular.ttf', 27)
def wrap(t, f, w):
    o, line = [], ''
    for wd in t.split():
        s = (line+' '+wd).strip()
        if f.getlength(s) <= w: line = s
        else: o.append(line); line = wd
    return o+[line]
HT = H + 2*BAND
tiles = []
def row(items, y0, up):
    n = len(items); gap = 18; tw = (W - gap*(n+1))/n
    for i, (t, ds, m, (ax, ay)) in enumerate(items):
        x0 = gap + i*(tw+gap)
        tl, dl = wrap(t, ft, tw-40), wrap(ds, fd, tw-40)
        th = 40 + 32*len(dl) + 22 + 40*(len(tl)-1)
        ty0 = y0 - th if up else y0
        tiles.append(dict(m=m, x=round(x0, 1), y=ty0, w=round(tw, 1), h=th, t=tl, d=dl,
                          sx=round(x0+tw/2, 1), sy=ty0 if up else ty0+th, ax=ax, ay=ay+BAND))
row(top, 14, False); row(bot, HT-14, True)

s = open(v7, encoding='utf-8').read()

css = '''
#photoFig{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:#fff;z-index:4}
#photoFig svg{width:100%;height:100%;display:block}
#figureSurface{display:none!important}
.figureOps,#exportFig{display:none!important}
#photoScene{position:absolute;inset:0;z-index:6;background:#fff;display:flex;align-items:center;justify-content:center}
#photoScene svg{width:100%;height:100%;display:block}
.pTile{cursor:pointer}.pTile:hover rect.box{fill:#ffffff}.pTile:focus{outline:none}.pTile:focus rect.box{stroke-width:6}
.pDim{opacity:.16}
'''
s = s.replace('</style>\n</head>', css + '</style>\n</head>', 1)

js = r'''
<script>
'use strict';
(function(){
const IMG='data:image/jpeg;base64,__JPG__',W=__W__,H=__HT__,BAND=__BAND__,IH=__IH__,COL=__COL__,TILES=__TILES__;
const esc=t=>t.replace(/&/g,'&amp;').replace(/</g,'&lt;');
function svg(active,clickable){
 let a='',t='';
 for(const [i,p] of TILES.entries()){
  const c=COL[p.m],dim=active&&p.m!==active?' class="pDim"':'';
  const L=26,an=Math.atan2(p.ay-p.sy,p.ax-p.sx),q=.42;
  const tri=[[p.ax,p.ay],[p.ax-L*Math.cos(an-q),p.ay-L*Math.sin(an-q)],[p.ax-L*Math.cos(an+q),p.ay-L*Math.sin(an+q)]].map(v=>v.map(x=>x.toFixed(1)).join(',')).join(' ');
  a+='<g'+dim+'><line x1="'+p.sx+'" y1="'+p.sy+'" x2="'+p.ax+'" y2="'+p.ay+'" stroke="#fff" stroke-width="9"/><line x1="'+p.sx+'" y1="'+p.sy+'" x2="'+p.ax+'" y2="'+p.ay+'" stroke="'+c+'" stroke-width="4"/><polygon points="'+tri+'" fill="'+c+'" stroke="#fff" stroke-width="1.5"/></g>';
  let y=p.y+12,txt='';
  for(const l of p.t){txt+='<text x="'+(p.x+24)+'" y="'+(y+31)+'" font-size="34" font-weight="700" fill="'+c+'">'+esc(l)+'</text>';y+=40}
  for(const l of p.d){txt+='<text x="'+(p.x+24)+'" y="'+(y+24)+'" font-size="27" fill="#282828">'+esc(l)+'</text>';y+=32}
  const attrs=clickable?' class="pTile'+(dim?' pDim':'')+'" data-m="'+p.m+'" tabindex="0" role="button" aria-label="'+esc(p.t.join(' '))+': open Module '+p.m+'"':(dim?' class="pDim"':'');
  t+='<g'+attrs+'><title>'+esc(p.t.join(' ')+(clickable?' · open Module '+p.m:''))+'</title><rect class="box" x="'+p.x+'" y="'+p.y+'" width="'+p.w+'" height="'+p.h+'" rx="10" fill="#f7f7f7" stroke="'+c+'" stroke-width="3"/><rect x="'+(p.x+3)+'" y="'+(p.y+3)+'" width="9" height="'+(p.h-6)+'" fill="'+c+'"/>'+txt+'</g>';
 }
 return '<svg viewBox="0 0 '+W+' '+H+'" preserveAspectRatio="xMidYMid meet" font-family="Liberation Sans,Arial,Helvetica,sans-serif" role="img" aria-label="Concordia ABL wind tunnel laboratory with the eleven CFI items labelled"><rect width="'+W+'" height="'+H+'" fill="#fff"/><image href="'+IMG+'" x="0" y="'+BAND+'" width="'+W+'" height="'+IH+'"/>'+a+t+'</svg>';
}
const fig=document.createElement('div');fig.id='photoFig';fig.innerHTML=svg(0,true);
document.getElementById('figureView').appendChild(fig);
const open=el=>{const m=+el.dataset.m;const b=document.querySelectorAll('#moduleIndex button')[m-1];if(b)b.click()};
for(const g of fig.querySelectorAll('.pTile')){g.addEventListener('click',()=>open(g));g.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open(g)}})}
const sc=document.createElement('div');sc.id='photoScene';document.getElementById('scene').appendChild(sc);
let shown=-1;
window.photoScene=m=>{if(m===shown)return;shown=m;sc.innerHTML=svg(m,false)};
})();
</script>
'''
js = (js.replace('__JPG__', jpg).replace('__W__', str(W)).replace('__HT__', str(HT)).replace('__BAND__', str(BAND))
        .replace('__IH__', str(H)).replace('__COL__', json.dumps(col)).replace('__TILES__', json.dumps(tiles)))

# photo script must run before the main script so photoScene exists when headerUI first runs
anchor = '<template id="proposalImage">'
assert s.count(anchor) == 1
s = s.replace(anchor, js + anchor, 1)

# lab: update the photo whenever the module header is redrawn
hdr = "function headerUI(){\n"
assert s.count(hdr) == 1
s = s.replace(hdr, hdr + " if(window.photoScene)photoScene(ui.mod);\n", 1)

# keyboard shortcuts for the old canvas plate (hide controls, save PNG) no longer apply
old = " }else if(key==='h'){ev.preventDefault();hideTools(!clean)}\n else if(key==='s'){ev.preventDefault();exportPNG()}\n"
assert s.count(old) == 1
s = s.replace(old, " }\n", 1)

# v7 declares a top-level colour constant named `chrome`; in Chrome this clashes with window.chrome
# (SyntaxError, the whole main script does not run). Rename it.
n0 = len(re.findall(r'(?<![\w.$-])chrome(?![\w-])', s))
s = re.sub(r'(?<![\w.$-])chrome(?![\w-])', 'chromeTone', s)
print('renamed chrome ->', n0)

# text updates
rep = [
 ('Open Concordia_CFI_v7.html', 'Open Concordia_CFI_v9.html'),
 ('<span class="mode">Simulation · V7</span>', '<span class="mode">Simulation · V9</span>'),
 ('<span>Select a module to explore its instruments.</span><span>Montréal · 1∶500 &nbsp; / &nbsp; Illustrative flow</span>',
  '<span>Select an item or a module to explore its instruments.</span><span>Montréal model 1∶500 · Building geometry © OpenStreetMap contributors</span>'),
]
for a, b in rep:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open(out, 'w', encoding='utf-8').write(s)
print(out, len(s)//1024, 'kB', len(tiles), 'tiles')
