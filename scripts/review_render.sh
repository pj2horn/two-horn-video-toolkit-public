#!/usr/bin/env bash
# Small, fast review render. Usage: review_render.sh in.mp4 [start=0] [length=full] [out=review.mp4]
IN="$1"; SS="${2:-0}"; T="${3:-}"; OUT="${4:-review.mp4}"
ffmpeg -v error -y -ss "$SS" ${T:+-t "$T"} -i "$IN" -vf scale=-2:960 -c:v libx264 -crf 23 -preset veryfast -c:a aac -b:a 128k "$OUT" && echo "$OUT"
