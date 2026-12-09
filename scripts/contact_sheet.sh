#!/usr/bin/env bash
# Contact sheet of the whole video, 5 columns, about 30 frames spread evenly.
# Usage: contact_sheet.sh in.mp4 [out.png]
IN="$1"; OUT="${2:-sheet.png}"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
FPS=$(echo "30/$D" | bc -l)
ffmpeg -v error -y -i "$IN" -vf "fps=$FPS,scale=320:-2,tile=5x6" -frames:v 1 "$OUT" && echo "$OUT"
