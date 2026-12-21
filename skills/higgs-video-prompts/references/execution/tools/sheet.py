#!/usr/bin/env python3
"""sheet.py VIDEO OUTDIR ID [fps=2] -> OUTDIR/ID.jpg contact sheet + one JSON line (w,h,secs,motion,audio_db).
Run with python3 -I on downloaded files. Needs ffmpeg/ffprobe."""
import subprocess as sp, sys, json, re, os
v, out, cid = sys.argv[1:4]; fps = float(sys.argv[4]) if len(sys.argv) > 4 else 2
os.makedirs(out, exist_ok=True)
pr = json.loads(sp.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',v],capture_output=True,text=True).stdout or '{}')
vs = next((s for s in pr.get('streams',[]) if s['codec_type']=='video'), {})
au = any(s['codec_type']=='audio' for s in pr.get('streams',[]))
secs = float(pr.get('format',{}).get('duration',0) or 0); w, h = vs.get('width',0), vs.get('height',0)
if secs > 20: fps = max(0.5, 40/secs)
n = max(1, int(secs*fps)); cols = 6 if h >= w else 4; rows = -(-n//cols)
tw = 200 if h >= w else 320
sp.run(['ffmpeg','-v','error','-y','-i',v,'-vf',f"fps={fps},scale={tw}:-2,drawtext=text='%{{pts\\:hms}}':x=4:y=4:fontsize=14:fontcolor=white:box=1:boxcolor=black@0.6,tile={cols}x{rows}",'-frames:v','1','-q:v','4',f'{out}/{cid}.jpg'])
if not os.path.exists(f'{out}/{cid}.jpg'):
    sp.run(['ffmpeg','-v','error','-y','-i',v,'-vf',f"fps={fps},scale={tw}:-2,tile={cols}x{rows}",'-frames:v','1','-q:v','4',f'{out}/{cid}.jpg'])
m = sp.run(['ffmpeg','-v','error','-i',v,'-vf','fps=4,scale=160:-2,signalstats,metadata=print:key=lavfi.signalstats.YDIF:file=-','-f','null','-'],capture_output=True,text=True).stdout
d = [float(x) for x in re.findall(r'YDIF=([\d.]+)', m)][1:]
adb = None
if au:
    e = sp.run(['ffmpeg','-i',v,'-af','volumedetect','-vn','-f','null','-'],capture_output=True,text=True).stderr
    g = re.search(r'mean_volume: (-?[\d.]+)', e); adb = float(g.group(1)) if g else None
print(json.dumps({'id':cid,'w':w,'h':h,'secs':round(secs,2),'motion':round(sum(d)/len(d),2) if d else None,'audio_db':adb}))
