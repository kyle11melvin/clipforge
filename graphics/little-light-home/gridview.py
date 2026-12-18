"""Debug view: a character on grey with a labelled grid (and optional crop), for placing rig points."""
import sys
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]
box = tuple(map(int, sys.argv[3].split(','))) if len(sys.argv) > 3 else None
step = int(sys.argv[4]) if len(sys.argv) > 4 else 50
im = Image.open(src).convert('RGBA'); bg = Image.new('RGBA', im.size, (150, 150, 160, 255)); bg.alpha_composite(im)
a = im.getchannel('A'); print('bbox', a.point(lambda v: 255 if v > 20 else 0).getbbox())
d = ImageDraw.Draw(bg)
for x in range(0, im.width, step): d.line([(x, 0), (x, im.height)], fill=(255, 255, 255, 90) if x % 100 else (255, 0, 0, 160), width=1); 
for y in range(0, im.height, step): d.line([(0, y), (im.width, y)], fill=(255, 255, 255, 90) if y % 100 else (255, 0, 0, 160), width=1)
for x in range(0, im.width, 100):
    for y in range(0, im.height, 100): d.text((x + 2, y + 1), f'{x},{y}', fill=(255, 255, 0, 255))
if box: bg = bg.crop(box); bg = bg.resize((bg.width * 2, bg.height * 2), Image.LANCZOS) if bg.width < 800 else bg
bg.convert('RGB').save(out)
