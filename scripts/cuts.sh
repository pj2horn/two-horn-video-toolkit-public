#!/usr/bin/env bash
# Print scene-change times (seconds), one per line. Usage: cuts.sh in.mp4 [threshold=0.3]
ffmpeg -nostats -i "$1" -vf "select='gt(scene,${2:-0.3})',showinfo" -f null - 2>&1 | grep -oE "pts_time:[0-9.]+" | cut -d: -f2
