import json, subprocess, re, sys
# run in JOB/build: needs ../user/a.wav (voice) and ../user/words_fixed.json; argv[1] = last second of the source to keep
out = subprocess.run(["ffmpeg","-hide_banner","-nostats","-i","../user/a.wav","-af","silencedetect=noise=-35dB:d=0.3","-f","null","-"],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",out)]; en=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",out)]
sil=list(zip(st,en)); END=float(sys.argv[1]); M=0.09
keep=[]; cur=None
for a,b in sil:
    if cur is None: cur = b - M if a < 3.0 else 0.0
    if a >= 3.0:
        keep.append([cur, a + M]); cur = b - M
keep.append([cur, END])
keep=[[round(a,3),round(min(b,END),3)] for a,b in keep if min(b,END)-a>0.05]
# merge tiny gaps
segs=[]
for a,b in keep:
    if segs and a-segs[-1][1] < 0.05: segs[-1][1]=b
    else: segs.append([a,b])
def tmap(t):
    acc=0
    for a,b in segs:
        if t < a: return acc
        if t <= b: return acc + t - a
        acc += b-a
    return acc
words=json.load(open("../user/words_fixed.json"))
for w in words:
    s=w["s"]
    for a,b in sil:   # a start inside a silence moves to its end
        if a <= s < b: s=b
    w["T"]=round(tmap(s),3); w["TE"]=round(tmap(w["e"]),3)
segT=[]; acc=0
for a,b in segs: segT.append({"in":a,"out":b,"T":round(acc,3),"dur":round(b-a,3)}); acc+=b-a
json.dump({"segs":segT,"words":words,"total":round(acc,3)},open("timeline.json","w"),ensure_ascii=False,indent=0)
print(len(segs),"segments, total",round(acc,2))
f=[]; 
for i,(a,b) in enumerate(segs):
    f.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b-a-0.012:.3f}:d=0.012[a{i}]")
f.append("".join(f"[v{i}][a{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=1:a=1[v][a]")
open("fg.txt","w").write(";".join(f))
