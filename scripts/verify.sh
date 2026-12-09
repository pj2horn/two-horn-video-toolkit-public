#!/usr/bin/env bash
# Two Horn verification loop (see skills/th-video-editor, section 2). Run on every render before calling it done.
# Usage: scripts/verify.sh out.mp4 [target_lufs=-14]
# Writes a report and review images to ./verify_<name>/
set -euo pipefail
IN="$1"; TARGET="${2:--14}"
[ -f "$IN" ] || { echo "No such file: $IN"; exit 1; }
OUT="verify_$(basename "${IN%.*}")"; mkdir -p "$OUT"; R="$OUT/report.txt"; : > "$R"
log(){ echo "$*" | tee -a "$R"; }

log "== Spec"
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate:format=duration -of default=nw=1 "$IN" | tee -a "$R"

log "== Loudness (target ${TARGET} LUFS)"
LUFS=$(ffmpeg -nostats -i "$IN" -af ebur128=peak=true -f null - 2>&1 | awk '/Integrated loudness/{f=1} f&&/I:/{print $2; exit}')
PEAK=$(ffmpeg -nostats -i "$IN" -af ebur128=peak=true -f null - 2>&1 | awk '/True peak/{f=1} f&&/Peak:/{print $2; exit}')
log "Integrated: ${LUFS:-n/a} LUFS   True peak: ${PEAK:-n/a} dBFS"
if [ -n "${LUFS:-}" ] && [ "$LUFS" != "-inf" ]; then
  awk -v l="$LUFS" -v t="$TARGET" 'BEGIN{d=l-t; if(d<0)d=-d; if(d>1.5) print "FLAG: loudness is " l ", more than 1.5 LU from " t}' | tee -a "$R"
fi

log "== Black frames, frozen frames, dead air"
ffmpeg -nostats -i "$IN" -vf "blackdetect=d=0.1:pix_th=0.1,freezedetect=n=0.003:d=1" \
  -af "silencedetect=n=-35dB:d=0.35" -f null - 2>&1 | grep -oE "(black_start|freeze_start|silence_start|silence_duration|black_duration|freeze_duration):[ ]?[0-9.]+" | tee -a "$R" || log "none found"

log "== Cuts"
"$(dirname "$0")/cuts.sh" "$IN" > "$OUT/cuts.txt" || true
log "$(wc -l < "$OUT/cuts.txt" | tr -d ' ') cuts (times in $OUT/cuts.txt)"
FPS=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 "$IN" | awk -F/ '{print ($2?$1/$2:$1)}')
awk -v fps="$FPS" 'NR>1{ if(($1-p)*fps < 3) printf "FLAG: cut at %.3f is only %.1f frames after the last one\n", $1, ($1-p)*fps } {p=$1}' "$OUT/cuts.txt" | tee -a "$R"

log "== Frames either side of each cut -> $OUT/cuts/"
mkdir -p "$OUT/cuts"
while read -r t; do
  a=$(echo "$t-0.083" | bc -l); b=$(echo "$t+0.083" | bc -l)
  [ "$(echo "$a < 0" | bc)" = 1 ] && a=0
  ffmpeg -v error -y -ss "$a" -i "$IN" -frames:v 1 -vf scale=480:-2 "$OUT/cuts/cut_${t}_a.jpg"
  ffmpeg -v error -y -ss "$b" -i "$IN" -frames:v 1 -vf scale=480:-2 "$OUT/cuts/cut_${t}_b.jpg"
done < "$OUT/cuts.txt"

log "== Contact sheet -> $OUT/sheet.png"
"$(dirname "$0")/contact_sheet.sh" "$IN" "$OUT/sheet.png" >/dev/null 2>&1 || log "contact sheet failed"

log ""
log "Now LOOK at $OUT/sheet.png and $OUT/cuts/*.jpg. For talking edits also run"
log "captions_vs_face.py and script_diff.py. Fix, re-render, re-run (max 3 rounds)."
