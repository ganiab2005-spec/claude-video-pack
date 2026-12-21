"""Generate the misty smoke background plates (our own, procedural). usage: make_bg.py OUT_DIR W H [seed]"""
import sys, numpy as np
from PIL import Image, ImageFilter
out, W, H = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 7
rng = np.random.default_rng(seed)
def noise(w, h, cw, ch):
    n = rng.random((ch, cw)).astype(np.float32)
    return np.asarray(Image.fromarray((n*255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32)/255
def plate(kind):
    w, h = W//2, H//2   # work at half res, upscale at the end
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    landscape = W > H
    f = np.zeros((h, w), np.float32)
    nb = 26
    for i in range(nb):
        if landscape:
            cx = rng.uniform(-0.1, 0.75)*w; cy = rng.uniform(0.2, 0.75)*h
            sx = rng.uniform(0.35, 0.7)*w; sy = rng.uniform(0.015, 0.05)*h
        else:
            cx = rng.uniform(-0.2, 0.9)*w; cy = rng.uniform(0.12, 0.85)*h
            sx = rng.uniform(0.5, 1.0)*w; sy = rng.uniform(0.012, 0.035)*h
        ang = np.deg2rad(rng.uniform(-17, -6))
        dx, dy = xs-cx, ys-cy
        u = dx*np.cos(ang)+dy*np.sin(ang); v = -dx*np.sin(ang)+dy*np.cos(ang)
        f += rng.uniform(0.25, 1.0)*np.exp(-(u/sx)**2-(v/sy)**2)
    # wispy texture: horizontally stretched noise
    tex = 0.55*noise(w, h, 7, 40)+0.3*noise(w, h, 14, 90)+0.15*noise(w, h, 30, 180)
    f = f*(0.35+0.9*tex)
    # broad glow region (left-centre in landscape, upper-middle in portrait)
    gx, gy = (0.25, 0.45) if landscape else (0.3, 0.42)
    glow = np.exp(-((xs/w-gx)/0.5)**2-((ys/h-gy)/0.45)**2)
    f = f*(0.45+0.8*glow) + 0.22*glow
    f = f/np.percentile(f, 99.7)
    img = Image.fromarray(np.clip(f*255, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(13 if kind == 'a' else 20))
    f = np.asarray(img.resize((W, H), Image.BICUBIC)).astype(np.float32)/255
    # vignette
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    gx, gy = (0.3, 0.42) if W > H else (0.35, 0.4)
    vig = np.clip(np.exp(-((xs/W-gx)/0.62)**2-((ys/H-gy)/0.55)**2), 0, 1)
    base = 7 + 16*vig
    lum = base + 40*f*(0.2+0.8*vig) if kind == "a" else 22*f*vig
    col = np.stack([lum*1.0, lum*0.94, lum*0.91], -1)
    if kind == 'b':
        a = np.clip(f*vig*255*0.22, 0, 255)
        rgba = np.dstack([np.clip(col*0+np.array([255, 240, 232]), 0, 255), a])
        Image.fromarray(rgba.astype(np.uint8), 'RGBA').save(f'{out}/mist_b.png')
    else:
        g = rng.normal(0, 1.4, (H, W, 1))   # light grain
        Image.fromarray(np.clip(col+g, 0, 255).astype(np.uint8)).save(f'{out}/mist_a.png')
plate('a'); plate('b')
