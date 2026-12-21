#!/usr/bin/env python3
"""Measure every SFX in library/sfx/manifest.json and store the numbers under
a new key `acoustic` per entry, so agents can filter by how a sound behaves,
not only by its name.

Run (ghost env python, needs numpy + scipy + ffmpeg):
    PY=~/.local/ghost-mamba/envs/ghost/bin/python
    $PY sfx_measure.py              # measure entries with no `acoustic` (or an error)
    $PY sfx_measure.py --all        # re-measure everything
    $PY sfx_measure.py --calibrate  # print the tonal calibration on 4 synthetic sounds
    $PY sfx_measure.py --only slug1 slug2   # (re)measure named entries
Back up manifest.json before a run that rewrites it.

Every file is decoded with ffmpeg to stereo 48 kHz float and averaged to mono.
Docs for agents: library/sfx/ACOUSTIC.md.

  dur_s        decoded length in seconds
  peak_dbfs    sample peak of the mono downmix
  lufs_m_max   max momentary loudness (BS.1770 K-weighting, 400 ms window,
               100 ms hop) of the mono downmix. For a correlated stereo file a
               stereo meter reads about 3 dB higher.
  env          (internal) 5 ms RMS envelope, 1 ms hop; times below are
               measured against the envelope maximum ("env peak")
  attack_ms    onset (first point above env peak -40 dB) to env peak
  body_ms      TOTAL time (not one span) the envelope is within 12 dB of env peak
  tail_ms      env peak to the last point above env peak -40 dB (stops at file end)
  centroid_hz  energy-weighted spectral centroid over the loud part
               (envelope within 20 dB of env peak)
  low_ratio    share of loud-part energy below 150 Hz
  high_ratio   share of loud-part energy above 6 kHz
  tonal        0..1, how much of the tail is sustained narrow spectral peaks
               (ringing). Tail = env peak + 50 ms to the -40 dB point (max 4 s).
               Hann FFT 4096, hop 1024. Per frame, over 150 Hz-16 kHz, the
               power spectrum is tilted +3 dB/octave (TILT) and compared with a
               median-smoothed copy (81 bins); a peak is a local maximum at
               least PEAK_DB above it. Up to 8 peaks, each +-HALF bins of energy
               above the baseline. A peak counts only if a peak within 1 %
               (or 1.5 bins) is in the previous or next frame (drops random
               noise peaks, keeps steady or slowly gliding rings).
               Frame share = counted energy / frame energy; tonal = mean over
               frames. 0 when the tail is shorter than ~107 ms.
  ring_hz      median over frames of the strongest counted peak (parabolic
               interpolation) when tonal >= TONAL_RING, else null
  ring_peaks   median count of strong counted peaks (within 20 dB of the
               strongest) when tonal >= TONAL_RING, else 0
  harmonic     majority over frames: every strong peak within 0.1 x f0 of an
               integer multiple of f0, f0 = lowest strong peak or half of it;
               true for a single peak; null when tonal < TONAL_RING
  flags        list, rules below

Flag rules (named thresholds are the constants just below):
  ringing    tonal >= TONAL_RING and tail_ms > 250 and ring_hz >= 200
             (sub-drop sines are tonal too; the 150 Hz floor of the tonal
             band keeps them out and sub_heavy reports them)
  bell_like  ringing and (ring_peaks <= 2 or harmonic) and ring_hz >= 800
  metallic   ringing and ring_peaks >= 3 and not harmonic
             (bell_like and metallic never both apply)
  click_only body_ms < 30 and low_ratio < 0.25: a short click with no low
             body, a limiter or a busy mix eats it
  harsh_top  high_ratio > HARSH_TOP
  long_tail  tail_ms > 1500
  sub_heavy  low_ratio > SUB_HEAVY
"""
import argparse, json, os, subprocess, sys
from multiprocessing import Pool

import numpy as np
from scipy.signal import sosfilt
from scipy.ndimage import median_filter

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.normpath(os.path.join(HERE, "..", "library", "sfx"))
MANIFEST = os.path.join(LIB, "manifest.json")
FFMPEG = os.path.expanduser("~/.local/ghost-mamba/envs/ghost/bin/ffmpeg")
SR = 48000

TONAL_RING = 0.30   # tonal at or above this = sustained ringing peaks
PEAK_DB = 10.0      # a tail bin must rise this far above the smoothed spectrum
TILT = 1.0          # spectrum tilt before peak picking (1 = x f, +3 dB/octave)
HALF = 3            # bins each side counted as part of a peak
HARSH_TOP = 0.30
SUB_HEAVY = 0.50

# BS.1770 K-weighting at 48 kHz (shelf, then high-pass)
K_SOS = np.array([
    [1.53512485958697, -2.69169618940638, 1.19839281085285, 1.0, -1.69065929318241, 0.73248077421585],
    [1.0, -2.0, 1.0, 1.0, -1.99004745483398, 0.99007225036621],
])


def decode(path):
    # decode to stereo and average here: ffmpeg's own -ac 1 mixes at -3 dB per
    # channel, which reads +3 dB hot on correlated stereo
    r = subprocess.run([FFMPEG, "-nostdin", "-v", "error", "-i", path, "-ac", "2",
                        "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.decode(errors="replace").strip()[:200] or "ffmpeg failed")
    x = np.frombuffer(r.stdout, np.float32).astype(np.float64)
    x = x[: x.size // 2 * 2].reshape(-1, 2).mean(axis=1)
    if x.size == 0:
        raise RuntimeError("no audio decoded")
    return x


def db(v, floor=-120.0):
    return float(max(floor, 10 * np.log10(v))) if v > 0 else floor


def lufs_m_max(x):
    y = sosfilt(K_SOS, x)
    win, hop = int(0.4 * SR), int(0.1 * SR)
    if y.size < win:
        y = np.pad(y, (0, win - y.size))
    c = np.concatenate([[0.0], np.cumsum(y * y)])
    starts = np.arange(0, y.size - win + 1, hop)
    ms = (c[starts + win] - c[starts]) / win
    return -0.691 + db(ms.max())


def envelope(x):
    win, hop = int(0.005 * SR), int(0.001 * SR)
    if x.size < win:
        x = np.pad(x, (0, win - x.size))
    c = np.concatenate([[0.0], np.cumsum(x * x)])
    starts = np.arange(0, x.size - win + 1, hop)
    p = (c[starts + win] - c[starts]) / win
    return 10 * np.log10(np.maximum(p, 1e-14))  # dB, one value per ms


def band_stats(seg):
    n = 4096
    if seg.size < n:
        seg = np.pad(seg, (0, n - seg.size))
    hop = 1024
    w = np.hanning(n)
    P = np.zeros(n // 2 + 1)
    for s in range(0, seg.size - n + 1, hop):
        P += np.abs(np.fft.rfft(seg[s:s + n] * w)) ** 2
    f = np.fft.rfftfreq(n, 1 / SR)
    tot = P.sum()
    if tot <= 0:
        return 0.0, 0.0, 0.0
    return float((f * P).sum() / tot), float(P[f < 150].sum() / tot), float(P[f > 6000].sum() / tot)


def frame_peaks(Pb, lo, n):
    """Peaks of one tail frame: (frame energy, [(freq_hz, energy above baseline, power)])."""
    total = Pb.sum()
    if total <= 0:
        return None
    base = np.exp(median_filter(np.log(Pb + 1e-30), 81, mode="nearest"))
    thr = base * 10 ** (PEAK_DB / 10)
    loc = (Pb[1:-1] >= Pb[:-2]) & (Pb[1:-1] >= Pb[2:]) & (Pb[1:-1] > thr[1:-1])
    cand = sorted(np.where(loc)[0] + 1, key=lambda i: Pb[i], reverse=True)
    used, out = np.zeros(Pb.size, bool), []
    for i in cand:
        if used[max(0, i - HALF):i + HALF + 1].any():
            continue
        used[max(0, i - HALF):i + HALF + 1] = True
        sl = slice(max(0, i - HALF), i + HALF + 1)
        a, b, c = np.log(Pb[i - 1] + 1e-30), np.log(Pb[i] + 1e-30), np.log(Pb[i + 1] + 1e-30)
        d = a - 2 * b + c
        off = 0.5 * (a - c) / d if d != 0 else 0.0  # parabolic interpolation
        out.append(((lo + i + off) * SR / n, float((Pb[sl] - base[sl]).clip(0).sum()), float(Pb[i])))
        if len(out) == 8:
            break
    return total, out


def is_harmonic(fs):
    fs = sorted(fs)
    if len(fs) < 2:
        return True
    return any(all(abs(v / f0 - round(v / f0)) <= 0.1 for v in fs) for f0 in (fs[0], fs[0] / 2))


def tonal_stats(tail):
    """Per-frame peak analysis of the tail. A peak counts only if a peak within
    1 % (or 1.5 bins) sits in the previous or next frame, so steady or slowly
    gliding rings count and fast pitch sweeps and random noise peaks do not."""
    n, hop = 4096, 1024
    if tail.size < n + hop:
        return 0.0, None, 0, None
    w = np.hanning(n)
    f = np.fft.rfftfreq(n, 1 / SR)
    lo, hi = np.where((f >= 150) & (f <= 16000))[0][[0, -1]]
    tilt = (f[lo:hi + 1] / 1000.0) ** TILT  # +3 dB/octave per TILT unit
    fr = []
    for s in range(0, tail.size - n + 1, hop):
        r = frame_peaks((np.abs(np.fft.rfft(tail[s:s + n] * w)) ** 2)[lo:hi + 1] * tilt, lo, n)
        if r is not None:
            fr.append(r)
    if len(fr) < 2:
        return 0.0, None, 0, None
    tol_bin = 1.5 * SR / n

    def near(fq, peaks):
        return any(abs(fq - g) <= max(tol_bin, 0.01 * fq) for g, _, _ in peaks)

    shares, tops, counts, harms = [], [], [], []
    for j, (total, peaks) in enumerate(fr):
        nb = (fr[j - 1][1] if j > 0 else []) + (fr[j + 1][1] if j + 1 < len(fr) else [])
        kept = [p for p in peaks if near(p[0], nb)]
        shares.append(sum(p[1] for p in kept) / total)
        if kept:
            top = max(kept, key=lambda p: p[2])
            strong = [p[0] for p in kept if p[2] >= top[2] / 100]  # within 20 dB
            tops.append(top[0]); counts.append(len(strong)); harms.append(is_harmonic(strong))
    tonal = float(np.clip(np.mean(shares), 0, 1))
    if not tops:
        return tonal, None, 0, None
    return (tonal, float(np.median(tops)), int(round(np.median(counts))),
            bool(sum(harms) * 2 >= len(harms)))


def measure_signal(x):
    peak = float(np.abs(x).max())
    env = envelope(x)
    ip = int(env.argmax())
    emax = env[ip]
    above40 = np.where(env >= emax - 40)[0]
    onset, last = int(above40[0]), int(above40[-1])
    body = int((env >= emax - 12).sum())
    loud = np.where(env >= emax - 20)[0]
    seg = x[loud[0] * 48: loud[-1] * 48 + 240]
    centroid, low, high = band_stats(seg)
    t0 = (ip + 50) * 48
    t1 = min(last * 48 + 240, t0 + 4 * SR)
    tonal, ring_hz, npk, harm = tonal_stats(x[t0:t1]) if t1 > t0 else (0.0, None, 0, None)
    tail = float(last - ip)
    ringing_tone = tonal >= TONAL_RING
    a = {
        "dur_s": round(x.size / SR, 3),
        "peak_dbfs": round(20 * np.log10(peak), 1) if peak > 0 else -120.0,
        "lufs_m_max": round(lufs_m_max(x), 1),
        "attack_ms": float(ip - onset),
        "body_ms": float(body),
        "tail_ms": tail,
        "centroid_hz": int(round(centroid)),
        "low_ratio": round(low, 3),
        "high_ratio": round(high, 3),
        "tonal": round(tonal, 3),
        "ring_hz": int(round(ring_hz)) if ringing_tone and ring_hz else None,
        "ring_peaks": npk if ringing_tone else 0,
        "harmonic": harm if ringing_tone else None,
    }
    fl = []
    ringing = ringing_tone and tail > 250 and a["ring_hz"] is not None and a["ring_hz"] >= 200
    if ringing:
        fl.append("ringing")
        if (npk <= 2 or harm) and a["ring_hz"] >= 800:
            fl.append("bell_like")
        elif npk >= 3 and not harm:
            fl.append("metallic")
    if body < 30 and low < 0.25:
        fl.append("click_only")
    if high > HARSH_TOP:
        fl.append("harsh_top")
    if tail > 1500:
        fl.append("long_tail")
    if low > SUB_HEAVY:
        fl.append("sub_heavy")
    a["flags"] = fl
    return a


def measure_file(item):
    slug, path = item
    try:
        x = decode(path)
        if not np.abs(x).max() > 0:
            return slug, {"error": "silent file"}
        return slug, measure_signal(x)
    except Exception as e:  # unreadable file: record and go on
        return slug, {"error": f"{type(e).__name__}: {e}"}


def calibrate():
    rng = np.random.default_rng(1)
    t = np.arange(int(2.0 * SR)) / SR
    atk = np.minimum(1, t / 0.002)
    floor = 1e-3 * rng.standard_normal(t.size)
    bell = atk * np.exp(-t / 0.5) * np.sin(2 * np.pi * 1320 * t)
    clang = sum(atk * np.exp(-t / d) * np.sin(2 * np.pi * f * t + p) for f, d, p in
                [(600, 0.6, 0), (1430, 0.5, 1), (2210, 0.4, 2), (3350, 0.3, 3)]) / 4
    clang = clang + np.exp(-t / 0.01) * rng.standard_normal(t.size) * 0.5  # strike noise
    brown = np.cumsum(rng.standard_normal(t.size)); brown -= np.convolve(brown, np.ones(4801) / 4801, "same")
    from scipy.signal import butter
    thump = sosfilt(butter(4, 120, fs=SR, output="sos"), brown)
    thump = atk * np.exp(-t / 0.15) * thump
    wt = np.arange(int(0.8 * SR)) / SR
    whoosh = np.sin(np.pi * wt / 0.8) ** 2 * rng.standard_normal(wt.size)
    sine997 = np.sin(2 * np.pi * 997 * np.arange(SR) / SR)
    print(f"K-weighting check: 997 Hz full-scale sine -> {lufs_m_max(sine997):.2f} LUFS (expect about -3.01)")
    for name, s in [("bell 1320 Hz decaying sine", bell), ("metal clang 600/1430/2210/3350", clang),
                    ("brown-noise thump, LP 120 Hz", thump), ("white-noise whoosh", whoosh)]:
        s = s / np.abs(s).max() * 0.89
        s = s + (floor[:s.size] if s.size <= floor.size else 0)
        a = measure_signal(s)
        print(f"{name:32s} tonal={a['tonal']:.3f} ring_hz={a['ring_hz']} peaks={a['ring_peaks']} "
              f"tail={a['tail_ms']:.0f} body={a['body_ms']:.0f} flags={a['flags']}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true", help="re-measure every entry")
    ap.add_argument("--only", nargs="+", help="(re)measure only these slugs")
    ap.add_argument("--calibrate", action="store_true")
    ap.add_argument("--jobs", type=int, default=8)
    args = ap.parse_args()
    if args.calibrate:
        calibrate()
        return
    m = json.load(open(MANIFEST))
    if args.only:
        todo = [s for s in args.only if s in m]
    elif args.all:
        todo = list(m)
    else:
        todo = [s for s, v in m.items() if "acoustic" not in v or "error" in v["acoustic"]]
    items = [(s, os.path.join(LIB, m[s]["file"])) for s in todo]
    print(f"measuring {len(items)} of {len(m)} entries", file=sys.stderr)
    with Pool(args.jobs) as pool:
        res = dict(pool.map(measure_file, items, chunksize=4))
    for s in todo:
        m[s]["acoustic"] = res[s]
    errs = [s for s in todo if "error" in res[s]]
    tmp = MANIFEST + ".tmp"
    with open(tmp, "w") as fh:
        fh.write(json.dumps(m, indent=2, ensure_ascii=False, allow_nan=False))
    os.replace(tmp, MANIFEST)
    print(f"done: {len(todo) - len(errs)} measured, {len(errs)} errors", file=sys.stderr)
    for s in errs:
        print(f"  ERROR {s}: {res[s]['error']}", file=sys.stderr)


if __name__ == "__main__":
    main()
