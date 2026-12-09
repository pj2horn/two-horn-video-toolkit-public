"""Track the subject's head from an alpha cutout (VP9 WebM with alpha) -> head.json.
Each row: [t, center_x, top_y, left_x, right_x] in 1080x1920 pixels, sampled at 10 fps.
usage: python3 track_head.py assets/cutout.webm > /dev/null   (writes head.json)"""
import json, subprocess, sys
src = sys.argv[1] if len(sys.argv) > 1 else "assets/cutout.webm"
W, H = 108, 192
d = subprocess.run(["ffmpeg", "-v", "error", "-c:v", "libvpx-vp9", "-i", src, "-vf", f"alphaextract,fps=10,scale={W}:{H}",
                    "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
out = []
for i in range(len(d) // (W * H)):
    f = d[i * W * H:(i + 1) * W * H]
    rows = [y for y in range(H) if max(f[y * W:(y + 1) * W]) > 128]
    if not rows:
        out.append(None); continue
    top = rows[0]; y2 = min(H - 1, top + 12)
    b2 = [x for x in range(W) if f[y2 * W + x] > 128] or [W // 2]
    out.append([round(i / 10, 1), round((min(b2) + max(b2)) / 2 * 10), round(top * 10), round(min(b2) * 10), round(max(b2) * 10)])
json.dump(out, open("head.json", "w"))
