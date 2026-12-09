"""Per-frame subject box + head point from a luma matte. Writes assets/track.json.
Usage: python3 scripts/headtrack.py matte.mp4 assets/track.json  (needs ffmpeg)"""
import subprocess, json, sys
W, H, CW, CH = 108, 192, 1080, 1920
src, out = sys.argv[1], sys.argv[2]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale={W}:{H},format=gray",
                      "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
fr = []
for i in range(len(raw) // (W * H)):
    f = raw[i*W*H:(i+1)*W*H]
    rows = [y for y in range(H) if max(f[y*W:(y+1)*W]) > 128]
    if not rows:
        fr.append(fr[-1] if fr else [540, 300, 0, 0, 1080, 1920, 540, 400]); continue
    top, bot = rows[0], rows[-1]
    cols = [x for x in range(W) if any(f[y*W+x] > 128 for y in range(top, bot+1, 2))]
    l, r = cols[0], cols[-1]
    # head: centroid of the top 10% of the subject's height
    hb = top + max(3, (bot - top) // 10)
    xs = [x for y in range(top, hb) for x in range(W) if f[y*W+x] > 128]
    hx = sum(xs) / len(xs)
    # head size: width at 1/2 of a head-height guess (~ widest row in top 18%)
    hw = max(sum(1 for x in range(W) if f[y*W+x] > 128) for y in range(top, top + max(4, (bot-top)//6)))
    s = CW / W
    fr.append([round(hx*s), round(top*s), round(l*s), round(top*s), round((r-l)*s), round((bot-top)*s), round(hw*s), 0])
# smooth (5-frame moving average) to kill matte jitter
sm = []
for i in range(len(fr)):
    win = fr[max(0, i-2):i+3]
    sm.append([round(sum(v[k] for v in win)/len(win)) for k in range(8)])
json.dump({"fps": 24, "keys": ["headX", "headTop", "boxX", "boxY", "boxW", "boxH", "headW", "_"], "frames": sm}, open(out, "w"))
print(len(sm), "frames")
