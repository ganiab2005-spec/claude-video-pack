"""Alpha of the speaker cutout (hf/assets/matte.webm) at half size, top 1300 px, for every 2nd frame around each word
that goes behind the speaker -> matte_alpha.npz. build_hf.py fits those words to it.

  python3 matte_alpha.py [matte.webm]
"""
import json, subprocess, sys
import numpy as np

SRC = "../hf/assets/matte.webm"

def alpha(k0, n, size="540:960"):
    """Alpha of n frames from frame k0 (libvpx: FFmpeg's own VP9 decoder drops the alpha plane)."""
    w, h = map(int, size.split(":"))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-c:v", "libvpx-vp9", "-ss", f"{(k0 - 0.5) / 30:.4f}", "-i", SRC, "-frames:v", str(n),
                          "-vf", f"alphaextract,scale={size}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w)
    assert len(fr) == n, (k0, n, len(fr))
    return fr

if __name__ == "__main__":
    ts, al = [], []
    for o in json.load(open("texts.json")):
        if not o.get("behind"): continue
        k0, n = round((o["start"] - 0.1) * 30), round((o["dur"] + 0.6) * 30)
        fr = alpha(k0, n)
        for j in range(k0 % 2, n, 2):  # the even frames: the ones faces.py has a face box for
            assert fr[j].max() > 200, ("the matte is empty at", (k0 + j) / 30)
            ts.append((k0 + j) / 30); al.append(fr[j][:650])
        print(o["text"], n, "frames", flush=True)
    np.savez_compressed("matte_alpha.npz", t=np.array(ts), a=np.array(al))
