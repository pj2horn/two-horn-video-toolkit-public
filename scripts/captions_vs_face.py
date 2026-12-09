#!/usr/bin/env python3
"""Flag captions that sit on a face, or outside the vertical safe zone.
Usage: captions_vs_face.py out.mp4 captions.srt X Y W H
X Y W H = the box (pixels) the captions are rendered in. Samples each caption's start, middle and end.
Needs: pip install "opencv-python-headless<5"  (OpenCV 5 dropped the bundled Haar files)."""
import sys, re, cv2
vid, srt = sys.argv[1], sys.argv[2]; box = tuple(map(int, sys.argv[3:7]))
face = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
def sec(t): h,m,s = t.replace(",",".").split(":"); return int(h)*3600+int(m)*60+float(s)
def hit(a,b): return not (a[0]+a[2]<b[0] or b[0]+b[2]<a[0] or a[1]+a[3]<b[1] or b[1]+b[3]<a[1])
caps = [(sec(a),sec(b),txt.strip().replace("\n"," ")) for a,b,txt in
        re.findall(r"(\d+:\d+:\d+[,.]\d+) --> (\d+:\d+:\d+[,.]\d+)\n(.*?)(?:\n\n|\Z)", open(srt).read(), re.S)]
v = cv2.VideoCapture(vid); W = v.get(cv2.CAP_PROP_FRAME_WIDTH); H = v.get(cv2.CAP_PROP_FRAME_HEIGHT)
if H > W and (box[1] < H*0.12 or box[1]+box[3] > H*0.80):
    print(f"FLAG: caption box {box} is outside the 9:16 safe zone (keep between {int(H*.12)} and {int(H*.80)} px from top)")
n = 0
for a,b,txt in caps:
    for t in (a,(a+b)/2,b-0.05):
        v.set(cv2.CAP_PROP_POS_MSEC, t*1000); ok,f = v.read()
        if not ok: continue
        if any(hit(fb, box) for fb in face.detectMultiScale(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),1.1,5,minSize=(60,60))):
            print(f"CAPTION ON FACE at {t:.2f}s: {txt!r}"); n += 1; break
print("OK: no captions on faces" if not n else f"{n} captions on faces")
