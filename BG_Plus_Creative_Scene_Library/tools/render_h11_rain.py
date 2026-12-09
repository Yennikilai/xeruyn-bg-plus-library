"""BG-D02 窗外雨滴，叠加到既有 N04 循环上（原创程序动画，本地 Pillow + ffmpeg）。
用法: render_h11_rain.py <N04_loop_1080x1920.mp4> <out.mp4>  (输出已存在则拒绝覆盖)
12 秒 / 360 帧，雨滴运动周期整除 360，首尾无缝。"""
import os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

src, out = sys.argv[1], sys.argv[2]
if os.path.exists(out):
    sys.exit("输出已存在，请换 _v### 版本号")
W, H, N = 1080, 1920, 360
RW, RH = 448, 760  # 只处理左上角窗户区域
PANES = [[(0, 228), (273, 322), (277, 735), (0, 694)],
         [(317, 348), (430, 386), (428, 745), (319, 737)]]

pane = Image.new("L", (RW, RH), 0)
for p in PANES:
    ImageDraw.Draw(pane).polygon(p, fill=255)
pane = pane.filter(ImageFilter.GaussianBlur(1.2))

rng = random.Random(11)
beads = [(rng.uniform(0, RW), rng.uniform(220, RH), rng.uniform(.8, 2.4)) for _ in range(520)]
sliders = [(rng.uniform(0, RW), rng.uniform(1.6, 3.2), rng.choice([1, 1, 2, 3]),
            rng.random(), rng.uniform(30, 90)) for _ in range(34)]
streaks = [(rng.uniform(-40, RW), rng.random(), rng.choice([8, 9, 10, 12]),
            rng.uniform(14, 30)) for _ in range(170)]


def drop(d, x, y, r):
    d.ellipse([x - r, y - r, x + r, y + r * 1.25], fill=(20, 18, 45, 90))
    d.ellipse([x - r * .55, y + r * .1, x + r * .55, y + r * 1.05], fill=(205, 195, 255, 120))
    d.ellipse([x - r * .35, y - r * .6, x, y - r * .2], fill=(255, 255, 255, 170))


def layer(i):
    S = 2
    im = Image.new("RGBA", (RW * S, RH * S))
    d = ImageDraw.Draw(im)
    t = i / N
    for x, phase, cycles, ln in streaks:  # 远处细雨丝
        y = 200 + ((phase + t * cycles) % 1) * (RH - 150)
        d.line([x * S, y * S, (x - ln * .12) * S, (y + ln) * S], fill=(190, 190, 235, 38), width=S)
    for x, y, r in beads:  # 玻璃上静止水珠
        drop(d, x * S, y * S, r * S)
    for x, r, cycles, phase, trail in sliders:  # 下滑水滴与水痕
        p = (phase + t * cycles) % 1
        y = 190 + p * (RH - 120)
        for k in range(14):
            ty = y - trail * k / 14
            tx = x + 2.2 * np.sin(ty / 23 + x)
            d.ellipse([(tx - r * .35) * S, ty * S, (tx + r * .35) * S, (ty + 5) * S],
                      fill=(200, 195, 250, int(70 * (1 - k / 14))))
        drop(d, (x + 2.2 * np.sin(y / 23 + x)) * S, y * S, r * S)
    return im.resize((RW, RH), Image.LANCZOS)


size = W * H * 3
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-n", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                        "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p",
                        "-movflags", "+faststart", out], stdin=subprocess.PIPE)
mask = None
count = 0
while True:
    raw = dec.stdout.read(size)
    if len(raw) < size:
        break
    frame = Image.frombytes("RGB", (W, H), raw)
    roi = frame.crop((0, 0, RW, RH))
    if mask is None:  # 扣除窗前的绿植叶片
        a = np.asarray(roi).astype(int)
        leaf = (a[..., 1] > a[..., 2] + 6) & (a[..., 1] >= a[..., 0] - 4) & (a[..., 1] > 28)
        leaf[480:] = False
        keep = Image.fromarray(np.where(leaf, 0, 255).astype("uint8")).filter(ImageFilter.MinFilter(5))
        mask = ImageChops.multiply(pane, keep)
    wet = Image.blend(roi, roi.filter(ImageFilter.GaussianBlur(1.4)), .45)
    rain = layer(count)
    wet.paste(rain, (0, 0), rain)
    frame.paste(Image.composite(wet, roi, mask), (0, 0))
    enc.stdin.write(frame.tobytes())
    count += 1
enc.stdin.close()
if enc.wait() or dec.wait():
    sys.exit("ffmpeg 失败")
print("frames", count)
