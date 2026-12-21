"""music-fit helpers: numpy + ffmpeg only (no scipy, librosa or rubberband in the ghost env).

    ~/.local/ghost-mamba/envs/ghost/bin/python3 musicfit.py a.mp3 b.mp3 ...
    -> bpm, first beat, first downbeat, section starts, per-bar energy for each track

In a fit script: sys.path.insert(0, "<folder of this file>"); from musicfit import *
"""
import os, subprocess, sys, numpy as np
FF = os.path.expanduser("~/.local/ghost-mamba/envs/ghost/bin/ffmpeg")
SR = 22050

def load_mono(path, sr=SR):
    raw = subprocess.run([FF, "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)

def onset_env(x, sr=SR, hop_s=0.01, low=None):
    if low:  # crude low-pass by moving average (kick band) for downbeat finding
        k = int(sr / low); x = np.convolve(x, np.ones(k) / k, mode="same")
    hop = int(sr * hop_s); n = len(x) // hop
    rms = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1) + 1e-12)
    db = 20 * np.log10(rms)
    d = np.maximum(np.diff(db, prepend=db[0]), 0)
    return d - d.mean()

def bpm_of(env, hop_s=0.01, lo=60, hi=180):
    n = len(env); f = np.fft.rfft(env, 2 * n)
    ac = np.fft.irfft(f * np.conj(f))[:n]
    lags = np.arange(int(60 / hi / hop_s), int(60 / lo / hop_s) + 1)
    # score each lag by itself + its double (beat and half-bar agree)
    sc = ac[lags] + 0.5 * ac[np.minimum(2 * lags, n - 1)]
    lag = lags[np.argmax(sc)]
    # parabolic refinement
    a, b, c = ac[lag - 1], ac[lag], ac[lag + 1]
    lag = lag + 0.5 * (a - c) / (a - 2 * b + c + 1e-12)
    bpm = 60 / (lag * hop_s)
    # octave check: prefer 70-160 if the half/double also scores well
    if bpm > 160: bpm /= 2
    if bpm < 70: bpm *= 2
    return bpm

def grid(env, bpm, hop_s=0.01):
    beat = 60 / bpm / hop_s  # in hops
    best = (-1, 0)
    for ph in np.arange(0, beat, 0.5):
        idx = np.round(np.arange(ph, len(env), beat)).astype(int)
        s = env[idx[idx < len(env)]].sum()
        if s > best[0]: best = (s, ph)
    return best[1] * hop_s  # first beat time (s)

def first_downbeat(env_low, bpm, beat0, hop_s=0.01):
    beat = 60 / bpm
    scores = []
    for k in range(4):
        t = np.arange(beat0 + k * beat, len(env_low) * hop_s, 4 * beat)
        scores.append(env_low[np.round(t / hop_s).astype(int).clip(0, len(env_low) - 1)].sum())
    return beat0 + int(np.argmax(scores)) * beat

def sections(x, bpm, db0, sr=SR, bars_per_phrase=4):
    bar = 4 * 60 / bpm; out = []
    edges = np.arange(db0, len(x) / sr - bar, bar)
    feats = []
    for t in edges:
        seg = x[int(t * sr):int((t + bar) * sr)]
        sp = np.abs(np.fft.rfft(seg * np.hanning(len(seg))))
        fr = np.fft.rfftfreq(len(seg), 1 / sr)
        feats.append([20 * np.log10(np.sqrt((seg ** 2).mean()) + 1e-9),
                      (sp * fr).sum() / (sp.sum() + 1e-9) / 1000])
    raw = np.array(feats)
    med = np.median(raw, 0); mad = np.median(np.abs(raw - med), 0) * 1.4826 + 1e-9
    f = np.clip((raw - med) / mad, -4, 4)  # robust z: one fade-out bar does not squash the rest
    nov = np.r_[0, np.linalg.norm(np.diff(f, axis=0), axis=1)]
    thr = nov.mean() + nov.std()
    for i in np.where(nov > thr)[0]:
        out.append(round(float(edges[i]), 2))
    return out, [round(float(v), 1) for v in raw[:, 0] - med[0]]  # boundaries, bar loudness in dB vs median bar

def zc_near(x, i, sr, win_ms=5):
    """nearest rising zero crossing to sample i (mono sum) within ±win_ms"""
    w = int(sr * win_ms / 1000); m = x[max(i - w, 0):i + w].mean(1) if x.ndim == 2 else x[max(i-w,0):i+w]
    z = np.where((m[:-1] <= 0) & (m[1:] > 0))[0]
    return i if len(z) == 0 else max(i - w, 0) + int(z[np.argmin(np.abs(z - w))])

def splice(a, b, sr, xf_ms=30):
    """a then b (float arrays, mono or (n, 2)) with an equal-power crossfade of xf_ms"""
    n = int(sr * xf_ms / 1000); t = np.linspace(0, np.pi / 2, n)
    if a.ndim == 2: t = t[:, None]
    mid = a[-n:] * np.cos(t) + b[:n] * np.sin(t)
    return np.concatenate([a[:-n], mid, b[n:]])

def clicks(y, joins, sr, ms=3):
    """Flag a join if the 2nd-order prediction error near it is > 2x the 99th percentile of the 200 ms around it.
    For a splice made by splice(), pass the join as len(a) - n_xf // 2."""
    m = y.mean(1) if y.ndim == 2 else y
    e = np.abs(m[2:] - 2 * m[1:-1] + m[:-2]); bad = []
    for j in joins:
        w = int(sr * ms / 1000); W = int(sr * 0.1)
        ref = np.r_[e[max(j - W, 0):max(j - w, 0)], e[j + w:j + W]]
        if e[max(j - w, 0):j + w].max() > 2 * np.percentile(ref, 99): bad.append(j)
    return bad

if __name__ == "__main__":
    for p in sys.argv[1:]:
        x = load_mono(p)
        env = onset_env(x); bpm = bpm_of(env); b0 = grid(env, bpm)
        dbt = first_downbeat(onset_env(x, low=150), bpm, b0)
        sec, en = sections(x, bpm, dbt)
        print(p.split("/")[-1], f"bpm={bpm:.1f} beat0={b0:.2f} downbeat={dbt:.2f} sections={sec}")
        print("  bar loudness dB vs median:", en)
