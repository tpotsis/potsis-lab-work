# Cycle 58: Concordia_CFI_v11.html from v10 (= supervisor's v8 with all functions).
#  - landing page: the labelled v9 render with the item titles and arrows, exactly as in v9 (tiles open the lab at their module);
#  - lab: the hand-rolled 2D-canvas 3D scene is replaced by the real Blender v9 model (GLB, lighting baked in Cycles),
#    drawn with three.js r147 (inline, offline). The old overlays (flow lines, probe tips, scan, plumes, labels) are kept and
#    drawn on top with the same camera, so every control still acts on the scene. No walk mode.
# usage: python build_html_v11.py v10.html render_v9.png lab.glb out.html
import sys, io, base64, re, json, os
from PIL import Image, ImageFont
v10, render, glb, out = sys.argv[1:5]
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vendor', 'three147') + '/'
rd = lambda f: open(V + f, encoding='utf-8').read()
s = open(v10, encoding='utf-8').read()

def sub1(a, b):
    global s
    assert s.count(a) == 1, ('not unique', a[:80], s.count(a))
    s = s.replace(a, b)

# ---------- landing: labelled render as in v9 (same tiles as tools/label_lab.py / build_html_v9.py) ----------
im = Image.open(render).convert('RGB'); W, H = im.size
buf = io.BytesIO(); im.save(buf, 'JPEG', quality=88, optimize=True, progressive=True)
jpg = base64.b64encode(buf.getvalue()).decode()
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
ft = ImageFont.truetype(F + 'LiberationSans-Bold.ttf', 34)
fd = ImageFont.truetype(F + 'LiberationSans-Regular.ttf', 27)
def wrap(t, f, w):
    o, line = [], ''
    for wd in t.split():
        x = (line + ' ' + wd).strip()
        if f.getlength(x) <= w: line = x
        else: o.append(line); line = wd
    return o + [line]
HT = H + 2 * BAND
tiles = []
def row(items, y0, up):
    n = len(items); gap = 18; tw = (W - gap * (n + 1)) / n
    for i, (t, ds, m, (ax, ay)) in enumerate(items):
        x0 = gap + i * (tw + gap)
        tl, dl = wrap(t, ft, tw - 40), wrap(ds, fd, tw - 40)
        th = 40 + 32 * len(dl) + 22 + 40 * (len(tl) - 1)
        ty0 = y0 - th if up else y0
        tiles.append(dict(m=m, x=round(x0, 1), y=ty0, w=round(tw, 1), h=th, t=tl, d=dl,
                          sx=round(x0 + tw / 2, 1), sy=ty0 if up else ty0 + th, ax=ax, ay=ay + BAND))
row(top, 14, False); row(bot, HT - 14, True)

css = '''
#photoFig{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:#fff;z-index:30}
#photoFig svg{width:100%;height:100%;display:block}
#figureMode .figureOps,#figureMode #figureBar,#exportFig{display:none!important}
.pTile{cursor:pointer}.pTile:hover rect.box{fill:#ffffff}.pTile:focus{outline:none}.pTile:focus rect.box{stroke-width:6}
#scene3gl{position:absolute;inset:0;width:100%;height:100%;display:block;pointer-events:none;z-index:0}
#scene3{background:transparent}
'''
sub1('</style>\n</head>', css + '</style>\n</head>')

landing_js = r'''
<script>
'use strict';
(function(){
const IMG='data:image/jpeg;base64,__JPG__',W=__W__,H=__HT__,BAND=__BAND__,IH=__IH__,COL=__COL__,TILES=__TILES__;
const esc=t=>t.replace(/&/g,'&amp;').replace(/</g,'&lt;');
function svg(){
 let a='',t='';
 for(const p of TILES){
  const c=COL[p.m];
  const L=26,an=Math.atan2(p.ay-p.sy,p.ax-p.sx),q=.42;
  const tri=[[p.ax,p.ay],[p.ax-L*Math.cos(an-q),p.ay-L*Math.sin(an-q)],[p.ax-L*Math.cos(an+q),p.ay-L*Math.sin(an+q)]].map(v=>v.map(x=>x.toFixed(1)).join(',')).join(' ');
  a+='<g><line x1="'+p.sx+'" y1="'+p.sy+'" x2="'+p.ax+'" y2="'+p.ay+'" stroke="#fff" stroke-width="9"/><line x1="'+p.sx+'" y1="'+p.sy+'" x2="'+p.ax+'" y2="'+p.ay+'" stroke="'+c+'" stroke-width="4"/><polygon points="'+tri+'" fill="'+c+'" stroke="#fff" stroke-width="1.5"/></g>';
  let y=p.y+12,txt='';
  for(const l of p.t){txt+='<text x="'+(p.x+24)+'" y="'+(y+31)+'" font-size="34" font-weight="700" fill="'+c+'">'+esc(l)+'</text>';y+=40}
  for(const l of p.d){txt+='<text x="'+(p.x+24)+'" y="'+(y+24)+'" font-size="27" fill="#282828">'+esc(l)+'</text>';y+=32}
  t+='<g class="pTile" data-m="'+p.m+'" tabindex="0" role="button" aria-label="'+esc(p.t.join(' '))+': open Module '+p.m+'"><title>'+esc(p.t.join(' ')+' · open Module '+p.m)+'</title><rect class="box" x="'+p.x+'" y="'+p.y+'" width="'+p.w+'" height="'+p.h+'" rx="10" fill="#f7f7f7" stroke="'+c+'" stroke-width="3"/><rect x="'+(p.x+3)+'" y="'+(p.y+3)+'" width="9" height="'+(p.h-6)+'" fill="'+c+'"/>'+txt+'</g>';
 }
 return '<svg viewBox="0 0 '+W+' '+H+'" preserveAspectRatio="xMidYMid meet" font-family="Liberation Sans,Arial,Helvetica,sans-serif" role="img" aria-label="Concordia ABL wind tunnel laboratory with the eleven CFI items labelled"><rect width="'+W+'" height="'+H+'" fill="#fff"/><image href="'+IMG+'" x="0" y="'+BAND+'" width="'+W+'" height="'+IH+'"/>'+a+t+'</svg>';
}
const fig=document.createElement('div');fig.id='photoFig';fig.innerHTML=svg();
document.getElementById('figureView').appendChild(fig);
const open=el=>{const m=+el.dataset.m;const b=document.querySelectorAll('#moduleIndex button')[m-1];if(b)b.click()};
for(const g of fig.querySelectorAll('.pTile')){g.addEventListener('click',()=>open(g));g.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open(g)}})}
})();
</script>
'''
landing_js = (landing_js.replace('__JPG__', jpg).replace('__W__', str(W)).replace('__HT__', str(HT)).replace('__BAND__', str(BAND))
              .replace('__IH__', str(H)).replace('__COL__', json.dumps(col)).replace('__TILES__', json.dumps(tiles)))

# ---------- lab: three.js scene with the baked GLB ----------
glb64 = base64.b64encode(open(glb, 'rb').read()).decode()
three_js = ('<script>' + rd('three.min.js') + '</script>\n<script>' + rd('GLTFLoader.js') + '\n' + rd('DRACOLoader.js') + '</script>\n'
            '<script id="dracoSrc" type="text/plain">' + rd('draco_decoder.js').replace('</script', '<\\/script') + '</script>\n')
lab_js = r'''
<script>
'use strict';
(function(){
const host=document.getElementById('scene'),c3=document.getElementById('scene3');
const cv=document.createElement('canvas');cv.id='scene3gl';cv.setAttribute('aria-hidden','true');host.insertBefore(cv,c3);
let R=null;try{R=new THREE.WebGLRenderer({canvas:cv,antialias:true});R.outputEncoding=THREE.sRGBEncoding}catch(e){console.log('WebGL unavailable',e)}
const S=new THREE.Scene();S.background=new THREE.Color(0xf6f6f1);
const C=new THREE.PerspectiveCamera();C.matrixAutoUpdate=false;
const room=[],named={};let ready=false,last=null;
const lab3d=window.lab3d={get ready(){return ready},named,
 render(cam,W,H,dpr){
  last=[cam,W,H,dpr];if(!R||!ready)return;
  R.setPixelRatio(dpr);R.setSize(W,H,false);
  const ex=new THREE.Vector3(...cam.ex),ey=new THREE.Vector3(...cam.ey),ez=new THREE.Vector3(...cam.ez),mid=new THREE.Vector3(...cam.mid);
  const P=mid.clone().addScaledVector(ez,cam.dist),f=cam.sc*cam.dist;
  C.matrix.makeBasis(ex,ey.clone().negate(),ez).setPosition(P);C.matrixWorld.copy(C.matrix);C.matrixWorldInverse.copy(C.matrixWorld).invert();
  const n=Math.max(.04,cam.dist-70),fa=cam.dist+70;
  C.projectionMatrix.makePerspective(-cam.ox/f*n,(W-cam.ox)/f*n,cam.oy/f*n,-(H-cam.oy)/f*n,n,fa);C.projectionMatrixInverse.copy(C.projectionMatrix).invert();
  // dollhouse: hide room parts between the camera and the area in view
  const tg=[mid];for(const sx of [-1,1])for(const sy of [-1,1]){const q=new THREE.Vector3((sx*W/2+W/2-cam.ox)/f,(sy*H/2+H/2-cam.oy)/f,0);tg.push(mid.clone().addScaledVector(ex,q.x*cam.dist).addScaledVector(ey,q.y*cam.dist))}
  const ray=new THREE.Ray(),hit=new THREE.Vector3();
  for(const o of room){let h=false;for(const t of tg){const d=t.clone().sub(P),L=d.length();ray.set(P,d.normalize());if(ray.intersectBox(o.userData.box,hit)&&hit.distanceTo(P)<L-.05){h=true;break}}o.visible=!h}
  R.render(S,C)
 }};
// ---- moving parts: prisms (1b), flaps (1a), turntable yaw, smoke/helium sources, robotic arms (3a) ----
const prisms=[],caps=[],flaps=[],srcT={},armBaked=[[],[]],armGroups=[null,null],armKey=['',''],matC={};let pivot=null,srcClones={smoke:[],helium:[]},stateKey='';
const REST=[[-.32,-.46,.29],[.27,.28,.22]];
S.add(new THREE.HemisphereLight(0xffffff,0x9a9a92,.85));const sun=new THREE.DirectionalLight(0xffffff,.55);sun.position.set(-3,-5,7);S.add(sun);
const lam=c=>{const h=typeof c==='number'?c:((c[0]&255)<<16|(c[1]&255)<<8|(c[2]&255));return matC[h]||(matC[h]=new THREE.MeshLambertMaterial({color:new THREE.Color().setHex(h).convertSRGBToLinear()}))};
function prim(q){
 let m;
 if(q[0]==='t'){const [,a,b,r,c,r2,n]=q,A=new THREE.Vector3(...a),B=new THREE.Vector3(...b),d=B.clone().sub(A),L=d.length();if(L<1e-5)return null;
  m=new THREE.Mesh(new THREE.CylinderGeometry(r2,r,L,Math.max(8,n)),lam(c));m.position.copy(A).addScaledVector(d,.5);m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize())}
 else{const [,x,y,z,dx,dy,dz,c,ang]=q;m=new THREE.Mesh(new THREE.BoxGeometry(dx,dy,dz),lam(c));m.position.set(x,y,z);m.rotation.y=-ang}
 return m
}
lab3d.update=function(st){
 if(!ready)return;
 const k=JSON.stringify([st.r,st.flaps,st.yaw,st.emitters.map(e=>[e.x,e.y,e.ht,e.he]),st.arms.map(a=>a.tip)]);if(k===stateKey)return;stateKey=k;
 for(const p of prisms){const h=(st.r[p.i]||0)/1000,o=p.o,c=caps[p.i];o.visible=h>0;if(c)c.o.visible=h>0;if(h<=0)continue;
  o.scale.y=p.sy0*h/p.hb;o.position.y=p.bottom-p.gmin*o.scale.y;if(c)c.o.position.y=c.y0+(h-p.hb)}
 for(const f of flaps){const a=st.flaps[f.i];if(a==null)continue;f.o.rotation.z=(90-a)*Math.PI/180-f.ang0}
 if(pivot)pivot.rotation.z=(st.yaw||0)*Math.PI/180;
 for(const kind of ['smoke','helium']){const T=srcT[kind];if(!T)continue;const list=st.emitters.filter(e=>e.he===(kind==='helium'));const cl=srcClones[kind];
  while(cl.length<list.length){const g=T.g.clone();S.add(g);cl.push(g)}
  T.g.visible=false;cl.forEach((g,i)=>{const e=list[i];g.visible=!!e;if(e)g.position.set(e.x-T.x0,e.y-T.y0,e.ht)})}
 st.arms.forEach((a,i)=>{
  const rest=a.tip.every((v,j)=>Math.abs(v-REST[i][j])<.003);armBaked[i].forEach(o=>o.visible=rest);
  if(armGroups[i])armGroups[i].visible=!rest;if(rest)return;
  const key=JSON.stringify(a.tip);if(key===armKey[i])return;armKey[i]=key;
  if(armGroups[i]){armGroups[i].traverse(o=>{if(o.geometry)o.geometry.dispose()});S.remove(armGroups[i])}
  const g=new THREE.Group();for(const q of a.p){const m=prim(q);if(m)g.add(m)}S.add(g);armGroups[i]=g
 })
};
function setupMoving(){
 for(const [n,o] of Object.entries(named)){
  let m;
  if((m=/^Prism (\d+)\.(\d+)$/.exec(n))&&o.isMesh){o.geometry.computeBoundingBox();const b=o.geometry.boundingBox;
   prisms.push({o,i:(m[1]-1)*6+(m[2]-1),sy0:o.scale.y,gmin:b.min.y,bottom:o.position.y+b.min.y*o.scale.y,hb:(b.max.y-b.min.y)*o.scale.y})}
  else if((m=/^Cap (\d+)\.(\d+)/.exec(n))&&o.isMesh){caps[(m[1]-1)*6+(m[2]-1)]={o,y0:o.position.y}}
  else if((m=/^Flap (\d+)\.(\d+)$/.exec(n))&&o.isMesh){o.geometry.computeBoundingBox();const b=o.geometry.boundingBox,hx=(b.max.x-b.min.x)/2,hz=(b.max.y-b.min.y)/2,L=.08,t=.009;
   const P=o.geometry.attributes.position;let bx=-1e9,by=0;for(let j=0;j<P.count;j++)if(P.getX(j)>bx){bx=P.getX(j);by=P.getY(j)}
   const a0=Math.abs(Math.atan2(L*hz-t*hx,L*hx-t*hz))*(by<0?-1:1);flaps.push({o,i:(m[1]-1)*10+(m[2]-1),ang0:a0})}
 }
 // turntable: Montreal model rotates about the turntable centre
 const city=named['02-MONTREAL / model'];if(city){pivot=new THREE.Group();S.add(pivot);pivot.attach(city)}
 for(const [kind,pre,x0,y0] of [['smoke','02B-SMOKE-S1',.79,.075],['helium','02C-HELIUM-H1',.48,-.14]]){
  const g=new THREE.Group();S.add(g);Object.entries(named).filter(([n,o])=>n.startsWith(pre)&&o.isMesh).forEach(([n,o])=>g.attach(o));srcT[kind]={g,x0,y0}}
 for(const [n,o] of Object.entries(named))if(o.isMesh){if(/^03[AB]-(ARM|PROBE)-A/.test(n))armBaked[0].push(o);if(/^03[AB]-(ARM|PROBE)-B/.test(n))armBaked[1].push(o)}
}
THREE.PropertyBinding.sanitizeNodeName=n=>n; // keep the Blender object names (Prism 01.01, Flap 01.01, ...)
const dl=new THREE.DRACOLoader();dl.setDecoderConfig({type:'js'});
dl._loadLibrary=()=>Promise.resolve(document.getElementById('dracoSrc').textContent);
const gl=new THREE.GLTFLoader();gl.setDRACOLoader(dl);
const GLB='__GLB__';
gl.parse(Uint8Array.from(atob(GLB),c=>c.charCodeAt(0)).buffer,'',g=>{
 const root=new THREE.Group();root.rotation.x=Math.PI/2;root.add(g.scene);S.add(root);root.updateMatrixWorld(true);
 g.scene.traverse(o=>{
  if(o.name)named[o.name]=o;
  if(!o.isMesh)return;const m=o.material;
  o.material=m.emissiveMap?new THREE.MeshBasicMaterial({map:m.emissiveMap}):new THREE.MeshBasicMaterial({color:0xc4dbe6,transparent:true,opacity:.13,depthWrite:false});
  if(/^LAB-/.test(o.name)&&!/epoxy|floor/i.test(o.name)){o.userData.box=new THREE.Box3().setFromObject(o);room.push(o)}
 });
 setupMoving();ready=true;try{sceneDirty=true}catch(e){}if(last)lab3d.render(...last);
},e=>console.log('GLB load failed',e));
})();
</script>
'''.replace('__GLB__', glb64)

anchor = '<template id="proposalImage">'
sub1(anchor, landing_js + three_js + lab_js + anchor)

# ---------- main script patches ----------
# camera: same view parameters as before, but a proper (unmirrored) perspective of the real model.
# The old renderer drew a mirror image in y; the azimuth is mirrored so every preset still shows the same side of the lab as the render.
old = " const [az,el]=[ui.az*D,ui.el*D],ex=[cos(az),-sin(az),0],"
sub1(old, " const [az,el]=[(180-ui.az)*D,ui.el*D],ex=[-cos(az),sin(az),0],")
sub1("{ui.az=orbit.az-a*.31;", "{ui.az=orbit.az+a*.31;")
sub1("ui.az=Math.atan2(x+.28,y)/D;", "ui.az=Math.atan2(x+.28,-y)/D;")

# redraw: no software rasterizing; the 3D model is drawn by three.js and the 2D canvas keeps only the overlays
m = re.search(r"\nfunction redraw\(\)\{\n.*?\n\}\n", s, re.S)
assert m and 'deck();' in m.group(0)
new_redraw = r'''
function sceneState(){
 const fl=[];for(let i=0;i<10;i++)for(let j=0;j<10;j++)fl.push(clamp((s.g[10*i+j]||0)+(s.program==='Steady'||!prof||!prof.m?0:s.amp*programEffect((9.5-i)*30,clock)),0,90));
 const arms=[0,1].map(i=>{const p=[],T=tube,Bx=box;tube=(a,b,r,c,r2=r,n=12)=>{p.push(['t',a,b,r,c,r2,n])};box=(x,y,z,dx,dy,dz,c,ang=0)=>{p.push(['b',x,y,z,dx,dy,dz,c,ang])};try{robot(i)}finally{tube=T;box=Bx}return {p,tip:tipPoint(i).map(v=>+v.toFixed(4))}});
 return {r:s.r,flaps:fl.map(v=>+v.toFixed(2)),yaw:s.yaw,emitters,arms}
}
function redraw(){
 let box=gl.getBoundingClientRect();Wd=box.width;Hd=box.height;if(!Wd||!Hd)return;
 res=min(2,max(1,devicePixelRatio));pw=round(Wd*res);ph=round(Hd*res);
 if(gl.width!==pw||gl.height!==ph){gl.width=pw;gl.height=ph;frame=document.createElement('canvas');frame.width=pw;frame.height=ph;zbuf=new Float32Array(1)}
 fitCam();ctx.setTransform(res,0,0,res,0,0);ctx.clearRect(0,0,Wd,Hd);
 if(window.lab3d){try{lab3d.update(sceneState())}catch(e){console.log('lab3d.update',e)}lab3d.render(cam,Wd,Hd,res)}
 sceneDirty=false;setLabels()
}
'''
s = s[:m.start()] + new_redraw + s[m.end():]
sub1(" ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.drawImage(frame,0,0);ctx.restore();\n windTrace();",
     " ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,gl.width,gl.height);ctx.restore();\n windTrace();")
# two copies: the first is the lab (main script), the second belongs to the old landing figure (left as is)
_a = "function visible(p,d=.012){let x=floor(p[0]*res),y=floor(p[1]*res);return x>=0&&x<pw&&y>=0&&y<ph&&zbuf[y*pw+x]<p[2]+d}"
assert s.count(_a) == 2 and s.find(_a) < s.find('const tunnelFigure=')
s = s.replace(_a, "function visible(p,d=.012){let x=floor(p[0]*res),y=floor(p[1]*res);return x>=0&&x<pw&&y>=0&&y<ph}", 1)

sub1(" if(cam?.inlet&&s.program!=='Steady'&&ui.motion&&now-lastGrid>175){sceneDirty=true;lastGrid=now}",
     " if(s.program!=='Steady'&&ui.motion&&now-lastGrid>175){sceneDirty=true;lastGrid=now}")
# chrome rename already done in v10; version labels
for a, b in [('Open Concordia_CFI_v10.html', 'Open Concordia_CFI_v11.html'),
             ('<span class="mode">Simulation · V10</span>', '<span class="mode">Simulation · V11</span>'),
             ("const STORE='concordia.cfi.v10.runs'", "const STORE='concordia.cfi.v11.runs'"),
             ("a.download='Concordia_CFI_v10_'+name+'.png'", "a.download='Concordia_CFI_v11_'+name+'.png'"),
             ("a.download='Concordia_CFI_v10_'+(options.side", "a.download='Concordia_CFI_v11_'+(options.side")]:
    sub1(a, b)
open(out, 'w', encoding='utf-8').write(s)
print(out, len(s) // 1024, 'kB')
