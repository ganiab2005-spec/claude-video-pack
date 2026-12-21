#!/usr/bin/env python3
"""traits.py PAIRS.jsonl -> CSV on stdout. Each input line: {id, source, model, mode, duration, resolution,
draft, n_refs, prompt}. Computes the text traits of taxonomy.md."""
import json, re, sys, csv
CAM = r'\b(camera|dolly|push[- ]in|pull[- ]?back|pan(s|ning)?|tilt|orbit|crane|tracking|handheld|locked|static|zoom|close[- ]up|wide shot|low angle|high angle|pov|over[- ]the[- ]shoulder|whip)\b'
FX = r'(impact frame|smear|speed lines?|camera shake|shake|slow[- ]motion|slow-mo|white flash|flash|shockwave|motion blur)'
NEG = r"\b(no|never|without|don't|do not|avoid|not)\b"
cols = ['id','source','model','mode','duration','resolution','draft','n_refs','words','camera_words','fx_words','neg_words','timecodes','style_tail','sound_line','ref_tokens']
w = csv.writer(sys.stdout); w.writerow(cols)
for ln in open(sys.argv[1]):
    if not ln.strip(): continue
    j = json.loads(ln); p = j.get('prompt') or ''
    w.writerow([j.get('id'), j.get('source'), j.get('model'), j.get('mode'), j.get('duration'), j.get('resolution'), int(bool(j.get('draft'))), j.get('n_refs', 0),
        len(p.split()), len(re.findall(CAM, p, re.I)), len(re.findall(FX, p, re.I)), len(re.findall(NEG, p, re.I)),
        int(bool(re.search(r'\b\d+(\.\d+)?\s*[-–]\s*\d+(\.\d+)?\s*s\b|\[\d+:\d+', p))), int(bool(re.search(r'keep (the )?(exact|same) (art )?style|same style as', p, re.I))),
        int(bool(re.search(r'\b(sound|audio|sfx)\s*:', p, re.I))), len(re.findall(r'image[_ ]?\d|@image|<<<', p, re.I))])
