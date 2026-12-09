#!/usr/bin/env python3
"""Find clipped, dropped or doubled words: diff the render's transcript against the script.
Usage: script_diff.py script.txt render_transcript.txt"""
import sys, re, difflib
w = lambda p: re.findall(r"[a-z0-9']+", open(p).read().lower())
plan, said = w(sys.argv[1]), w(sys.argv[2])
bad = 0
for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, plan, said).get_opcodes():
    if op != "equal": bad += 1; print(f"{op}: {' '.join(plan[a1:a2])!r} -> {' '.join(said[b1:b2])!r}")
print("OK: render matches script" if not bad else f"{bad} differences")
