# Post-process the Blender cloud layers into page assets (upscale, depth-of-field blur on premultiplied alpha),
# make the dot-pattern mask and the small tile crops.  usage: python -I prep.py <block dir>
import sys, os
import numpy as np
from PIL import Image, ImageFilter

D = sys.argv[1]; A = os.path.join(D, "assets"); B = os.path.join(D, "blender")

def soft(src, scale, blur, out_names, gain=1.0, belly=None):
    im = Image.open(os.path.join(B, src)).convert("RGBA")
    w, h = im.size
    im = im.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255.0
    rgb, al = a[..., :3], a[..., 3:4]
    if belly:  # grey-blue underside that follows the wavy top: shade by depth below each column's top edge
        d0, d1, tint = belly
        top = np.argmax(al[..., 0] > 0.5, axis=0).astype(np.float32)
        top = np.asarray(Image.fromarray(top[None, :]).resize((top.size, 1), Image.BILINEAR)).ravel()
        k = np.convolve(top, np.ones(61) / 61, mode="same")
        yy = np.arange(al.shape[0], dtype=np.float32)[:, None] - k[None, :]
        f = np.clip((yy - d0) / (d1 - d0), 0, 1)[..., None]
        f = f * f * (3 - 2 * f)
        rgb = rgb * (1 - 0.6 * f) + np.array(tint, np.float32) * 0.6 * f
    pre = rgb * al
    def bl(x):
        img = Image.fromarray((np.clip(x, 0, 1) * 255).astype(np.uint8))
        return np.asarray(img.filter(ImageFilter.GaussianBlur(blur))).astype(np.float32) / 255.0
    pre_b = np.dstack([bl(pre[..., i]) for i in range(3)])
    al_b = bl(al[..., 0])[..., None]
    rgb_b = np.where(al_b > 1e-3, pre_b / np.maximum(al_b, 1e-3), 1.0)
    rgb_b = np.clip(rgb_b * gain, 0, 1)
    out = np.dstack([rgb_b, al_b])
    img = Image.fromarray((out * 255).astype(np.uint8), "RGBA")
    for n in out_names:
        img.save(os.path.join(A, n))
    print(src, "->", img.size)

soft("far.png", 1.4, 15, ["cl_far_p1.png", "cl_far_p2.png", "cl_far_p3.png"], belly=(100, 260, (0.68, 0.71, 0.79)))
soft("near.png", 1344 / 720, 13, ["cl_near_p1.png", "cl_near_p2.png", "cl_near_p3.png"])

# dot-pattern mask (page 1): blotchy low-frequency patches
rng = np.random.default_rng(7)
small = rng.random((24, 14)).astype(np.float32)
m = Image.fromarray((small * 255).astype(np.uint8)).resize((1080, 1920), Image.BICUBIC).filter(ImageFilter.GaussianBlur(18))
m = np.asarray(m).astype(np.float32) / 255.0
m = np.clip((m - 0.47) * 5, 0, 1)
mask = np.zeros((1920, 1080, 4), np.uint8); mask[..., :3] = 255; mask[..., 3] = (m * 255).astype(np.uint8)
Image.fromarray(mask, "RGBA").save(os.path.join(A, "dotmask.png"))

# tiles from the user's B-roll stills
def crop_sq(src, dst, cx=0.5):
    im = Image.open(os.path.join(A, src)); w, h = im.size; s = min(w, h)
    x0 = int((w - s) * cx); im.crop((x0, 0, x0 + s, s)).resize((256, 256), Image.LANCZOS).save(os.path.join(A, dst), quality=90)
crop_sq("tile_0.8.jpg", "tile_a.jpg", 0.75)
crop_sq("tile_4.5.jpg", "tile_b.jpg", 0.5)
crop_sq("tile_2.6.jpg", "tile_c.jpg", 0.15)
