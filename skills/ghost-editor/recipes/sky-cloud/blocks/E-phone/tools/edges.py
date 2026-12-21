# Measure our phone's silhouette (alpha) at the same scanlines as the reference scan.
import sys, glob
from PIL import Image
d = sys.argv[1]
for f in sorted(glob.glob(d + '/ph_*.png'))[::int(sys.argv[2]) if len(sys.argv) > 2 else 1]:
    fr = int(f[-8:-4]); t = (fr - 1) / 30 + 65.5
    a = Image.open(f).getchannel('A')
    w, h = a.size; s = 1080 / w
    out = []
    for y in (840, 1000):
        row = [a.getpixel((x, int(y / s))) for x in range(w)]
        xs = [x for x in range(w) if row[x] > 128]
        out.append((round(xs[0] * s), round(xs[-1] * s)) if xs else None)
    def top(x):
        col = [a.getpixel((int(x / s), y)) for y in range(h)]
        return next((round(y * s) for y in range(h) if col[y] > 128), None)
    print('%.2f' % t, out, 'top@270', top(270), 'top@760', top(760))
