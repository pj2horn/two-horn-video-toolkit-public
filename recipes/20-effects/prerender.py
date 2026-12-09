"""Pre-render the per-pixel effects as media for the HyperFrames page:
banknote engraving (note.png), manga impact frame (impact.png), halftone video (halftone.mp4),
code-body video (codebody.mp4). Edit the source times below for a new reel.
Needs: assets/plate.mp4 (full shot) and assets/cutout.webm (subject with alpha), numpy, Pillow, ffmpeg."""
import numpy as np, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920
NOTE_T, IMPACT_T, HALFTONE_T, HALFTONE_D, CODE_T, CODE_D = 16.5, 18.5, 19.2, 1.6, 20.9, 1.1
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'

def frames(src, t0, dur, fps=30, alpha=False):
    cmd = ['ffmpeg', '-v', 'error'] + (['-c:v', 'libvpx-vp9'] if alpha else []) + ['-ss', str(t0), '-t', str(dur), '-i', src,
           '-vf', f'fps={fps}', '-f', 'rawvideo', '-pix_fmt', 'rgba' if alpha else 'rgb24', '-']
    d = subprocess.run(cmd, capture_output=True).stdout; c = 4 if alpha else 3
    a = np.frombuffer(d, np.uint8); n = len(a) // (W * H * c); return a[:n * W * H * c].reshape(n, H, W, c)

def enc(arr, out, fps=30):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
                          '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', out], stdin=subprocess.PIPE)
    for f in arr: p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close(); p.wait()

def lum(f): return (0.299 * f[..., 0] + 0.587 * f[..., 1] + 0.114 * f[..., 2]) / 255.
yy, xx = np.mgrid[0:H, 0:W]

# banknote engraving: diagonal line screen, green ink on paper
g = lum(frames('assets/plate.mp4', NOTE_T, 0.04)[0].astype(float)); g = np.clip((g - 0.08) / 0.75, 0, 1) ** 0.9
ink = g < (0.5 + 0.5 * np.sin(2 * np.pi * (yy + 0.35 * xx) / 7.0)) * 0.95
Image.fromarray(np.where(ink[..., None], [38, 74, 56], [236, 238, 226]).astype(np.uint8)).save('assets/note.png')

# impact frame: two-tone ink subject with alpha
c = frames('assets/cutout.webm', IMPACT_T, 0.04, alpha=True)[0].astype(float)
g2 = np.array(Image.fromarray((lum(c[..., :3]) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))) / 255.
out = np.zeros((H, W, 4), np.uint8); out[..., :3] = np.where((g2 < 0.30)[..., None], [12, 12, 12], [244, 238, 222]); out[..., 3] = (c[..., 3] > 128) * 255
Image.fromarray(out).save('assets/impact.png')

# halftone video
cell = 14; cy = (yy // cell) * cell + cell / 2; cx = (xx // cell) * cell + cell / 2
dd = np.sqrt((yy - cy) ** 2 + (xx - cx) ** 2) / (cell * 0.72); outs = []
for f in frames('assets/plate.mp4', HALFTONE_T, HALFTONE_D):
    small = lum(f.astype(float))[cell // 2::cell, cell // 2::cell]
    gg = np.pad(np.repeat(np.repeat(small, cell, 0), cell, 1), ((0, cell), (0, cell)), mode='edge')[:H, :W]
    outs.append(np.where((dd < (1 - np.clip(gg * 1.15, 0, 1)) ** 0.8)[..., None], [30, 28, 26], [240, 234, 220]).astype(np.uint8))
enc(outs, 'assets/halftone.mp4')

# code body: subject drawn as green-white monospace code over a darkened room
font = ImageFont.truetype(MONO, 18); cw, ch = 11, 20
src = "const reel=edit(cut,{fx:'orbit-ring',fps:30});tl.to('#me',{z:120,ease:'expo.out'});mask.track(head);render(1080,1920);"
fr = frames('assets/cutout.webm', CODE_T, CODE_D, alpha=True); bg = frames('assets/plate.mp4', CODE_T, CODE_D); outs = []
for k, f in enumerate(fr):
    im = Image.fromarray((bg[k].astype(float) * 0.18).astype(np.uint8)); dr = ImageDraw.Draw(im); i = k * 3
    for y in range(0, H, ch):
        for x in range(0, W, cw):
            py, px = min(y + ch // 2, H - 1), min(x + cw // 2, W - 1)
            if f[py, px, 3] > 128:
                l = (f[py, px, 0] * .3 + f[py, px, 1] * .59 + f[py, px, 2] * .11) / 255.
                dr.text((x, y), src[i % len(src)], font=font, fill=(int(120 + 135 * l), int(200 + 55 * l), int(150 + 90 * l)))
            i += 1
    outs.append(np.array(im))
enc(outs, 'assets/codebody.mp4')
