# Builds Concordia_CFI_v10.html from the supervisor's v8 HTML.
# All functions of v8 are kept as they are. Only changes:
#  - the Lab view image (#labImage, old render) is replaced by the v9 Blender render (same camera, 2520x1189);
#  - marker 04 moved onto the new desk monitor;
#  - JS colour constant `chrome` renamed (declared twice at top level: SyntaxError in Chrome, main script did not run);
#  - version labels V8 -> V10.
# usage: python build_html_v10.py v8.html render_v9.png out.html
import sys, io, base64, re
from PIL import Image
v8, render, out = sys.argv[1:4]
s = open(v8, encoding='utf-8').read()

im = Image.open(render).convert('RGB')
assert im.size == (2520, 1189), im.size
buf = io.BytesIO(); im.save(buf, 'WEBP', quality=86, method=6)
b64 = base64.b64encode(buf.getvalue()).decode()
m = re.search(r'(id="labImage" src="data:image/webp;base64,)[A-Za-z0-9+/=]+(")', s)
assert m
s = s[:m.start()] + m.group(1) + b64 + m.group(2) + s[m.end():]

rep = [
 ('alt="Proposed Concordia wind tunnel with the fan and grid at right, Montréal model and two robotic arms at left, and the wind twin workstation in front."',
  'alt="Proposed Concordia wind tunnel with the fan and grid at right, Montréal model and two robotic arms at left, smoke generator and helium supply at the test section, and the wind twin workstation with the GPU server in front."'),
 ('<button id="renderFour" style="--x:48.97%;--y:44.9%;--stem:5.1cqw">04</button>',
  '<button id="renderFour" style="--x:52.2%;--y:44.9%;--stem:5.1cqw">04</button>'),
 ('Open Concordia_CFI_v8.html', 'Open Concordia_CFI_v10.html'),
 ('<span class="mode">Simulation · V8</span>', '<span class="mode">Simulation · V10</span>'),
 ("const STORE='concordia.cfi.v8.runs'", "const STORE='concordia.cfi.v10.runs'"),
 ("a.download='Concordia_CFI_v8_'+name+'.png'", "a.download='Concordia_CFI_v10_'+name+'.png'"),
 ("a.download='Concordia_CFI_v8_'+(options.side", "a.download='Concordia_CFI_v10_'+(options.side"),
]
for a, b in rep:
    assert s.count(a) == 1, a
    s = s.replace(a, b)

# rename only outside embedded base64 data (long runs of base64 characters)
parts = re.split(r'([A-Za-z0-9+/=]{200,})', s)
n0 = 0
for i in range(0, len(parts), 2):
    n0 += len(re.findall(r'(?<![\w.$-])chrome(?![\w-])', parts[i]))
    parts[i] = re.sub(r'(?<![\w.$-])chrome(?![\w-])', 'chromeTone', parts[i])
s = ''.join(parts)
print('renamed chrome ->', n0)
open(out, 'w', encoding='utf-8').write(s)
print(out, len(s)//1024, 'kB')
