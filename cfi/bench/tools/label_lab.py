# Adds callout tiles (CFI item titles as in 03 section 3.1, short description, arrow) to the lab render.
import sys, math
from PIL import Image, ImageDraw, ImageFont
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB'); W, H = im.size
BAND = 250
C = Image.new('RGB', (W, H + 2*BAND), 'white'); C.paste(im, (0, BAND)); d = ImageDraw.Draw(C)
F = '/usr/share/fonts/truetype/liberation/'
ft = ImageFont.truetype(F+'LiberationSans-Bold.ttf', 34)
fd = ImageFont.truetype(F+'LiberationSans-Regular.ttf', 27)
col = {1: (31, 94, 160), 2: (196, 110, 20), 3: (40, 130, 80), 4: (120, 60, 140)}
top = [  # (title, description, module, anchor px in render)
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
def wrap(t, f, w):
    out, line = [], ''
    for wd in t.split():
        s = (line+' '+wd).strip()
        if d.textlength(s, font=f) <= w: line = s
        else: out.append(line); line = wd
    return out+[line]
def arrow(p0, p1, c):
    for wdt, cc in ((9, 'white'), (4, c)):
        d.line([p0, p1], fill=cc, width=wdt)
    a = math.atan2(p1[1]-p0[1], p1[0]-p0[0]); L = 26; s = 0.42
    tri = [p1, (p1[0]-L*math.cos(a-s), p1[1]-L*math.sin(a-s)), (p1[0]-L*math.cos(a+s), p1[1]-L*math.sin(a+s))]
    d.polygon(tri, fill=c, outline='white')
def row(items, y0, up):
    n = len(items); gap = 18; tw = (W - gap*(n+1))/n
    for i, (t, ds, m, (ax, ay)) in enumerate(items):
        x0 = gap + i*(tw+gap); x1 = x0+tw; c = col[m]
        th = 40 + 32*len(wrap(ds, fd, tw-40)) + 22
        ty0 = y0 if not up else y0 - th
        tlines = wrap(t, ft, tw-40)
        th += 40*(len(tlines)-1)
        if up: ty0 = y0 - th
        d.rounded_rectangle([x0, ty0, x1, ty0+th], 10, fill=(247, 247, 247), outline=c, width=3)
        d.rectangle([x0+3, ty0+3, x0+12, ty0+th-3], fill=c)
        y = ty0+12
        for l in tlines: d.text((x0+24, y), l, font=ft, fill=c); y += 40
        for l in wrap(ds, fd, tw-40): d.text((x0+24, y), l, font=fd, fill=(40, 40, 40)); y += 32
        sx = (x0+x1)/2; sy = ty0+th if not up else ty0
        arrow((sx, sy), (ax, ay+BAND), c)
row(top, 14, False)
row(bot, H+2*BAND-14, True)
C.save(dst, dpi=(300, 300))
