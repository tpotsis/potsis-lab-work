# Cycle 58: minimal offline viewer to check the baked GLB (three.js r147 inline, Draco JS decoder inline).
# usage: python3 glb_viewer_test.py lab.glb out.html
import sys, base64
V = '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/cfi/vendor/three147/'
glb, out = sys.argv[1:3]
rd = lambda f: open(V+f, encoding='utf-8').read()
b64 = base64.b64encode(open(glb, 'rb').read()).decode()
dec = rd('draco_decoder.js')
html = '''<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;height:100%;background:#fff}canvas{display:block;width:100%;height:100%}</style></head><body>
<script>''' + rd('three.min.js') + '''</script><script>''' + rd('GLTFLoader.js') + rd('DRACOLoader.js') + rd('OrbitControls.js') + '''</script>
<script id="dracoSrc" type="text/plain">''' + dec.replace('</script', '<\\/script') + '''</script>
<script>
const GLB="''' + b64 + '''";
const r=new THREE.WebGLRenderer({antialias:true});r.outputEncoding=THREE.sRGBEncoding;r.setPixelRatio(1);document.body.appendChild(r.domElement);
const W=innerWidth,H=innerHeight;r.setSize(W,H);
const scene=new THREE.Scene();scene.background=new THREE.Color(0xffffff);
const cam=new THREE.PerspectiveCamera(2*Math.atan(Math.tan(21.75*Math.PI/180)/(W/H))*180/Math.PI,W/H,.05,200);
cam.up.set(0,0,1);cam.position.set(-5.97,-12.84,5.34);
const tgt=new THREE.Vector3(-5.97+.5596*14,-12.84+.7767*14,5.34-.2892*14);cam.lookAt(tgt);
const dl=new THREE.DRACOLoader();dl.setDecoderConfig({type:'js'});
dl._loadLibrary=(u,t)=>Promise.resolve(document.getElementById('dracoSrc').textContent);
const gl=new THREE.GLTFLoader();gl.setDRACOLoader(dl);
const buf=Uint8Array.from(atob(GLB),c=>c.charCodeAt(0)).buffer;
gl.parse(buf,'',g=>{
 const root=new THREE.Group();root.rotation.x=Math.PI/2;root.add(g.scene);scene.add(root);
 let n=0;g.scene.traverse(o=>{if(o.isMesh){n++;const m=o.material;
  if(m.emissiveMap){o.material=new THREE.MeshBasicMaterial({map:m.emissiveMap})}
  else{o.material=new THREE.MeshBasicMaterial({color:0xbfd9e6,transparent:true,opacity:.12,depthWrite:false})}}});
 (function L(){r.render(scene,cam);requestAnimationFrame(L)})();document.title='OK '+n;
},e=>{document.title='ERR '+e;console.log('ERR',e)});console.log('started');window.onerror=(m)=>console.log('WERR',m);
</script></body></html>'''
open(out, 'w', encoding='utf-8').write(html)
print(out, len(html)//1024, 'kB')
