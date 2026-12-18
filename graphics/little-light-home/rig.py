"""Turn one flat character drawing into a puppet: soft per-bone weight maps, an eyes-closed copy,
and everything packed as data URLs in chars/<name>.js (WebGL cannot read file:// images).
  python3 rig.py rigs/A_side.json
Spec: {"name","src","pad",
       "bones":[{"name","pivot":[x,y],"poly":[[x,y],...],"feather":px,"grad":[[x0,y0],[x1,y1]]?}],
       "eyes":[{"c":[x,y],"rx","ry","rot":deg,"skin":[x,y]}], "feet":[x,y]}   -- all in source-image pixels.
"""
import sys, json, base64, io, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

spec = json.load(open(sys.argv[1])); here = os.path.dirname(os.path.abspath(__file__))
im = Image.open(os.path.join(here, spec['src'])).convert('RGBA')
a = np.array(im); a[a[..., 3] < 10] = 0; im = Image.fromarray(a)
bb = im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox(); pad = spec.get('pad', 70)
x0, y0, x1, y1 = bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad
W, H = x1 - x0, y1 - y0
canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0)); canvas.paste(im, (-x0, -y0))
L = lambda p: [p[0] - x0, p[1] - y0]

def url(img, fmt='PNG', **kw):
    b = io.BytesIO(); img.save(b, fmt, **kw)
    return f"data:image/{fmt.lower()};base64," + base64.b64encode(b.getvalue()).decode()

# eyes closed: skin-coloured lid over each eye, then a soft lash curve
closed = canvas.copy(); d = ImageDraw.Draw(closed)
for e in spec.get('eyes', []):
    cx, cy = L(e['c']); rx, ry = e['rx'], e['ry']; skin = im.getpixel(tuple(e['skin']))
    lid = Image.new('RGBA', (int(rx * 2 + 40), int(ry * 2 + 40)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lid)
    cxl, cyl = lid.width / 2, lid.height / 2; S = 4
    big = Image.new('RGBA', (lid.width * S, lid.height * S), (0, 0, 0, 0)); bd = ImageDraw.Draw(big)
    bd.ellipse([(cxl - rx - 3) * S, (cyl - ry - 3) * S, (cxl + rx + 3) * S, (cyl + ry + 3) * S], fill=skin, outline=(20, 20, 20, 255), width=int(2.2 * S))
    lw = e.get('lash', 4)
    bd.arc([(cxl - rx * 0.95) * S, (cyl - ry * 0.55) * S, (cxl + rx * 0.95) * S, (cyl + ry * 0.62) * S], 15, 165, fill=(20, 20, 20, 255), width=int(lw * S))
    lid = big.resize(lid.size, Image.LANCZOS).rotate(-e.get('rot', 0), resample=Image.BICUBIC)
    closed.alpha_composite(lid, (int(cx - cxl), int(cy - cyl)))
ca = np.array(closed); ca[..., 3] = np.maximum(ca[..., 3], 0); closed = Image.fromarray(ca)

# weights
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
ws = []
for b in spec['bones']:
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon([tuple(L(p)) for p in b['poly']], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(b.get('feather', 14)))
    w = np.array(m, np.float32) / 255
    if 'grad' in b:
        (gx0, gy0), (gx1, gy1) = L(b['grad'][0]), L(b['grad'][1]); dx, dy = gx1 - gx0, gy1 - gy0
        u = np.clip(((xx - gx0) * dx + (yy - gy0) * dy) / (dx * dx + dy * dy), 0, 1)
        w *= u * u * (3 - 2 * u) if b.get('smooth', True) else u
    ws.append(w)
while len(ws) % 3: ws.append(np.zeros((H, W), np.float32))
wtex = []
for i in range(0, len(ws), 3):
    rgb = (np.stack(ws[i:i + 3], -1) * 255).astype(np.uint8)
    wtex.append(url(Image.fromarray(rgb).resize((W // 2, H // 2), Image.BILINEAR)))

out = dict(w=W, h=H, art=[bb[2] - bb[0], bb[3] - bb[1]], feet=L(spec['feet']),
           bones=[dict(name=b['name'], pivot=L(b['pivot'])) for b in spec['bones']],
           img=url(canvas), closed=url(closed), weights=wtex, marks={k: L(v) for k, v in spec.get('marks', {}).items()})
dst = os.path.join(here, 'chars', spec['name'] + '.js')
open(dst, 'w').write(f"(window.RIGS=window.RIGS||{{}})[{json.dumps(spec['name'])}]={json.dumps(out)};\n")
print(spec['name'], W, H, 'bones', len(spec['bones']), os.path.getsize(dst) // 1024, 'KB')
if len(sys.argv) > 2:                     # debug: weights tinted over the art
    dbg = Image.new('RGBA', (W, H), (150, 150, 160, 255)); dbg.alpha_composite(closed)
    cols = [(255, 0, 0), (0, 0, 255), (255, 160, 0), (0, 200, 255), (255, 0, 255), (255, 255, 0), (0, 255, 0), (255, 255, 255), (0, 0, 0)]
    arr = np.array(dbg, np.float32)
    for w, c in zip(ws, cols): arr[..., :3] = arr[..., :3] * (1 - 0.5 * w[..., None]) + np.array(c) * 0.5 * w[..., None]
    dbg = Image.fromarray(arr.astype(np.uint8)); dd = ImageDraw.Draw(dbg)
    for b in spec['bones']: px, py = L(b['pivot']); dd.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(255, 255, 255, 255), outline=(0, 0, 0, 255))
    dbg.convert('RGB').save(sys.argv[2])
