"""Face boxes of the speaker in FINAL-render coordinates -> faces.json (used by build_hf.py and verify_faces.py).
Detects on hf/assets/base.mp4 (every 2nd frame), which is already graded and punched in, so the boxes need no transform."""
import cv2, json, os, sys

MODEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../assets/face_detection_yunet_2023mar.onnx")
VIDEO = sys.argv[1] if len(sys.argv) > 1 else "../hf/assets/base.mp4"
CARDS = [(o["start"], o["start"] + o["dur"]) for o in json.load(open("spec_notext.json"))["overlays"] if o["src"] == "navy.png"]  # navy plate covers the footage

cap = cv2.VideoCapture(VIDEO)
det = cv2.FaceDetectorYN.create(MODEL, "", (540, 960), 0.6, 0.3, 50)
out, i, seen = [], 0, []
while True:
    ok, fr = cap.read()
    if not ok: break
    t = round(i / 30, 3); i += 1
    if (i - 1) % 2: continue
    # inside a card section the face is hidden, except while the plate fades in (0.12 s) or out (0.1 s)
    if any(a + 0.15 <= t < b - 0.15 for a, b in CARDS): continue
    _, f = det.detect(cv2.resize(fr, (540, 960)))
    f = [] if f is None else [r for r in f if r[-1] >= 0.85]
    seen.append(len(f))
    for r in sorted(f, key=lambda r: -r[2] * r[3])[:1]:  # the speaker only: the biggest face (a woman sits in the background)
        x, y, w, h = [float(v) * 2 for v in r[:4]]
        out.append({"t": t, "box": [round(x), round(y), round(x + w), round(y + h)]})
json.dump(out, open("faces.json", "w"))
print(len(out), "face boxes in", len(seen), "frames; frames with 0 faces:", seen.count(0), "with 2+:", sum(n > 1 for n in seen))
print("lowest chin y", max(o["box"][3] for o in out), "highest top y", min(o["box"][1] for o in out),
      "width", min(o["box"][2] - o["box"][0] for o in out), "-", max(o["box"][2] - o["box"][0] for o in out))
