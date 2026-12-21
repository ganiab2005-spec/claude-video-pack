# Sound for the blueprint demo: wind -> water ambience (plan: «утренний ветер → вода», no music, no recitation),
# soft pencil under every draw-on, paper flip on every sheet change, a soft tick on each pink ring. Mixed to -14 LUFS.
import json, subprocess, sys, os
FF = os.path.expanduser("~/.local/ghost-mamba/envs/ghost/bin/ffmpeg")
SFX = os.path.expanduser("~/.claude/skills/ghost-editor/library/sfx/")
D = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(D, "..", "content.json")))   # the reel folder = parent of sound/
DUR = C["duration"]
ev = []   # (file, at, dur, gain_db)
for i, S in enumerate(C["sheets"]):
    if i: ev.append(("cc0-paper-flip.wav", S["start"] + .25, .45, -6))
    draws = [it for it in S.get("items", []) if it["type"] not in ("label", "glow", "ring", "group") and not it.get("instant")]
    if draws:   # one pencil bed per burst of draw-ons (gaps > .4 s split it)
        spans = sorted((it.get("at", 0), it.get("at", 0) + it.get("dur", .3)) for it in draws)
        a, b = spans[0]
        for x, y in spans[1:] + [(1e9, 1e9)]:
            if x > b + .4:
                ev.append(("pencil-write.wav", a, min(1.85, max(.3, b - a)), -13)); a, b = x, y
            else: b = max(b, y)
    for it in S.get("items", []):
        if it["type"] == "ring": ev.append(("tick-1.wav", it["at"], .2, -12))
if C.get("outro"): ev.append(("cc0-paper-riffle.wav", C["outro"]["at"], 1.0, -10))
ins, fl = [], []
ins += ["-f", "lavfi", "-t", str(DUR), "-i", "anoisesrc=color=brown:amplitude=0.6:seed=7"]
ins += ["-f", "lavfi", "-t", str(DUR), "-i", "anoisesrc=color=pink:amplitude=0.5:seed=11"]
# wind: 0 -> 9.6 s, gusting; water: 17.3 -> 22.3 s (the stream sheet)
fl.append(f"[0:a]lowpass=f=420,highpass=f=60,volume='0.55+0.45*sin(2*PI*t*0.17)*sin(2*PI*t*0.05+1)':eval=frame,"
          f"volume='if(lt(t,8.6),1,max(0,1-(t-8.6)/1.0))':eval=frame,afade=t=in:d=0.6,volume=-17dB[wind]")
fl.append(f"[1:a]bandpass=f=1700:width_type=h:w=1800,tremolo=f=6.5:d=0.35,"
          f"volume='if(between(t,17.3,22.3),min(1,min((t-17.3)/0.6,(22.3-t)/0.8)),0)':eval=frame,volume=-22dB[water]")
labels = ["[wind]", "[water]"]
for k, (f, at, d, g) in enumerate(ev):
    ins += ["-i", SFX + f]
    n = k + 2
    fl.append(f"[{n}:a]atrim=0:{d:.3f},afade=t=out:st={max(0, d - .15):.3f}:d=0.15,volume={g}dB,adelay={int(at * 1000)}|{int(at * 1000)},apad=whole_dur={DUR}[s{k}]")
    labels.append(f"[s{k}]")
fl.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{DUR}[mix]")
raw = os.path.join(D, "mix_raw.wav")
subprocess.run([FF, "-v", "error", "-y", *ins, "-filter_complex", ";".join(fl), "-map", "[mix]", "-ac", "2", "-ar", "48000", raw], check=True)
# two-pass loudnorm to -14 LUFS, TP -1.5
r = subprocess.run([FF, "-hide_banner", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
      f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run([FF, "-v", "error", "-y", "-i", raw, "-af", af, "-ar", "48000", os.path.join(D, "mix.wav")], check=True)
# sparse SFX: linear loudnorm stops short of -14 when the true-peak cap bites, so add the rest of the gain into a limiter
def lufs(f):
    r = subprocess.run([FF, "-hide_banner", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(r[r.rindex("I:"):].split()[1])
g = -14 - lufs(os.path.join(D, "mix.wav")) + 1.4   # + limiter loss
subprocess.run([FF, "-v", "error", "-y", "-i", os.path.join(D, "mix.wav"), "-af", f"volume={g:.2f}dB,alimiter=limit=0.76:attack=3:release=60:level=false",
                "-ar", "48000", os.path.join(D, "mix14.wav")], check=True)
print(len(ev), "sfx events; final I", lufs(os.path.join(D, "mix14.wav")), "LUFS")
