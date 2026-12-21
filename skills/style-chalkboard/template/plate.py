# Procedural chalkboard plate, 1080x1920 (measured: centre #383435, top #272220, bottom #2e2927, left edge darker).
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
W, H = 1080, 1920
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 7)
y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
# vertical profile (luma) from the reference rows
ys = np.array([0, 160, 320, 480, 640, 1000, 1300, 1600, 1760, 1919]) / 1919
ls = np.array([37, 45, 50, 54, 57, 57, 54, 53, 46, 41])
prof = np.interp(y[:, 0], ys, ls)[:, None]
vign = 1 - 0.22 * np.clip(1 - x / 0.35, 0, 1) ** 1.5 - 0.12 * np.clip((x - 0.75) / 0.25, 0, 1) ** 1.5
L = prof * vign
def blurred_noise(scale, amp):
    n = Image.fromarray(((rng.random((H // scale + 1, W // scale + 1)) * 255)).astype(np.uint8)).resize((W, H), Image.BICUBIC)
    n = n.filter(ImageFilter.GaussianBlur(scale / 2))
    a = np.asarray(n, float); a = (a - a.mean()) / (a.std() + 1e-6)
    return a * amp
L = L + blurred_noise(120, 3.0) + blurred_noise(30, 1.6)
# chalk dust: faint wide swipes + thin scratches
dust = Image.new("L", (W, H), 0); d = ImageDraw.Draw(dust)
for _ in range(26):
    x0, y0 = rng.uniform(-100, W), rng.uniform(0, H); ang = rng.uniform(-0.5, 0.5) + (np.pi / 2 if rng.random() < 0.4 else 0)
    ln = rng.uniform(150, 600); pts = []
    for t in np.linspace(0, 1, 30):
        pts.append((x0 + np.cos(ang) * ln * t + 30 * np.sin(t * 3 + x0), y0 + np.sin(ang) * ln * t + 20 * np.sin(t * 2 + y0)))
    d.line(pts, fill=int(rng.uniform(25, 60)), width=int(rng.uniform(20, 70)))
dust = np.asarray(dust.filter(ImageFilter.GaussianBlur(18)), float) / 255
scr = Image.new("L", (W, H), 0); d = ImageDraw.Draw(scr)
for _ in range(40):
    x0, y0 = rng.uniform(0, W), rng.uniform(0, H); ang = rng.uniform(0, np.pi); ln = rng.uniform(40, 260)
    d.line([(x0, y0), (x0 + np.cos(ang) * ln, y0 + np.sin(ang) * ln)], fill=int(rng.uniform(40, 110)), width=1)
scr = np.asarray(scr.filter(ImageFilter.GaussianBlur(0.8)), float) / 255
L = L + dust * 16 + scr * 22 + rng.normal(0, 2.2, (H, W))
# warm-grey tint: board is slightly red-brown (#383435 -> r>b>g)
rgb = np.stack([L * 1.05, L * 0.97, L * 0.98], -1)
Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).save(sys.argv[1] if len(sys.argv) > 1 else "plate.png", optimize=True)
