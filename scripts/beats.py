#!/usr/bin/env python3
"""Tempo and beat times for cutting to music. Usage: beats.py song.mp3 [--downbeats N]
Prints BPM, then beat times (s). --downbeats 4 also prints every 4th beat (bar starts)."""
import sys, librosa, numpy as np
path = sys.argv[1]; every = int(sys.argv[sys.argv.index("--downbeats")+1]) if "--downbeats" in sys.argv else 0
y, sr = librosa.load(path)
tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
times = librosa.frames_to_time(beats, sr=sr)
print(f"BPM {float(np.atleast_1d(tempo)[0]):.1f}")
print("beats", " ".join(f"{t:.3f}" for t in times))
if every: print("bars", " ".join(f"{t:.3f}" for t in times[::every]))
