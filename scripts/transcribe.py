#!/usr/bin/env python3
"""Word-timed transcript for selects, paper edits, captions and script checks.
Usage: transcribe.py in.mp4 [--model small] [--srt out.srt] [--txt out.txt]
Feeds faster-whisper a numpy array (its own decoder can break on PyAV mismatches)."""
import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
a = sys.argv; src = a[1]
model = a[a.index("--model")+1] if "--model" in a else "small"
srt = a[a.index("--srt")+1] if "--srt" in a else None
txt = a[a.index("--txt")+1] if "--txt" in a else None
raw = subprocess.run(["ffmpeg","-v","error","-i",src,"-ac","1","-ar","16000","-f","s16le","-"], capture_output=True, check=True).stdout
audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
segs = list(WhisperModel(model, device="cpu", compute_type="int8").transcribe(audio, word_timestamps=True)[0])
def ts(s): h,m=divmod(int(s),3600); m,s2=divmod(m,60); return f"{h:02}:{m:02}:{s2:02},{int((s%1)*1000):03}"
for s in segs: print(f"[{s.start:.2f}-{s.end:.2f}] {s.text.strip()}")
if srt:
    with open(srt,"w") as f:
        for i,s in enumerate(segs,1): f.write(f"{i}\n{ts(s.start)} --> {ts(s.end)}\n{s.text.strip()}\n\n")
if txt:
    open(txt,"w").write(" ".join(s.text.strip() for s in segs))
