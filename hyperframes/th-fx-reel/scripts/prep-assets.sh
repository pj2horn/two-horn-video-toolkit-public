#!/usr/bin/env bash
# Builds the media the reel needs into assets/ (they're too big for git).
# Usage: scripts/prep-assets.sh footage.mp4 matte_luma.mp4 [music.mp3]
#   footage.mp4    1080x1920 talking-head shot(s) with the voice
#   matte_luma.mp4 matching subject matte (white = subject), same length and fps
#   music.mp3      optional bed (index.html plays it at 0.22)
# Needs ffmpeg (with libvpx-vp9) and python3.
set -euo pipefail
cd "$(dirname "$0")/.."
FOOT=${1:?footage.mp4}; MATTE=${2:?matte_luma.mp4}; MUSIC=${3:-}
mkdir -p assets
cp "$FOOT" assets/footage.mp4
[ -n "$MUSIC" ] && cp "$MUSIC" assets/music.mp3
echo "→ cutout.webm (VP9 with alpha from the matte)"
ffmpeg -y -loglevel error -i "$FOOT" -i "$MATTE" -filter_complex \
  "[1:v]format=gray,lutyuv=y='if(gt(val,128),255,if(lt(val,40),0,val))'[m];[0:v][m]alphamerge,format=yuva420p" \
  -an -c:v libvpx-vp9 -b:v 6M -auto-alt-ref 0 -row-mt 1 -deadline good -cpu-used 4 assets/cutout.webm
echo "→ bg_blur.mp4 (pre-blurred plate for rack focus / dolly zoom)"
ffmpeg -y -loglevel error -i "$FOOT" -vf gblur=sigma=28 -an -c:v libx264 -crf 20 -pix_fmt yuv420p assets/bg_blur.mp4
echo "→ track.json + track.js (head/subject track)"
python3 scripts/headtrack.py "$MATTE" assets/track.json
python3 - <<'PY'
import json, re
js = open("assets/track.js").read().split("\n")
data = json.dumps(json.load(open("assets/track.json")), separators=(",", ":"))
for i, line in enumerate(js):
    if line.startswith("window.TH_TRACK ="):
        js[i] = "window.TH_TRACK = " + data + ";"
open("assets/track.js", "w").write("\n".join(js))
PY
echo "done. Cut times and word times are hard-coded per scene (SCENE_START, data-start); retime them for new footage."
