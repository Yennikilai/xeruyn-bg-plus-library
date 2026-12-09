"""BG-G01 / G04 / D05 candidates: animated layers over approved originals (originals are only read).
Output 12 s seamless loops, 1080x1920 30 fps (upscaled from 941x1672 source).
Usage: python render_g01_g04_d05.py [--preview]   (preview writes single frames to ./_preview)
"""
import subprocess, sys, math
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
N, FPS = 360, 30
load = lambda n: np.array(Image.open(ROOT/f"approved_originals/{n}_Original.png").convert("RGB")).astype(np.float32)
Y06, N01 = load("Y06"), load("N01")
H, W = Y06.shape[:2]
FONT = lambda s: ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", s)

def warp(layer, quad):
    h, w = layer.shape[:2]
    M = cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]), np.float32(quad))
    img = cv2.warpPerspective(layer, M, (W, H), flags=cv2.INTER_AREA if False else cv2.INTER_LINEAR)
    m = cv2.warpPerspective(np.ones((h, w), np.float32), M, (W, H))
    return img, cv2.GaussianBlur(m, (3,3), 0.6)[..., None]

def screen(base, light):
    return 255 - (255-base)*(255-np.clip(light, 0, 255))/255

# ---- G01: playhead and preview shimmer on Y06 left monitor ----
TL = np.float32([(83,759), (231,753), (231,806), (83,813)])   # timeline tracks
PV = [(83,640), (219,640), (219,734), (83,736)]              # preview window
def g01(f):
    out = Y06.copy()
    m = np.zeros((H,W), np.float32); cv2.fillConvexPoly(m, np.int32(PV), 1.0, cv2.LINE_AA)
    xx = np.arange(W, dtype=np.float32)[None,:]
    band = 0.35*np.sin((xx-83)/136*2*math.pi - 2*math.pi*f/N*8)
    out = np.clip(out*(1 + band*m)[...,None], 0, 255)
    u = f/N
    top = TL[0] + (TL[1]-TL[0])*u; bot = TL[3] + (TL[2]-TL[3])*u
    lay = np.zeros((H,W), np.uint8)
    cv2.line(lay, tuple(int(v*16) for v in top), tuple(int(v*16) for v in bot), 255, 1, cv2.LINE_AA, 4)
    cv2.fillConvexPoly(lay, np.int32([top+(-3,-3), top+(3,-3), top+(0,2)]), 255, cv2.LINE_AA)
    a = (lay/255)[...,None]
    return out*(1-a) + np.float32([255,236,236])*a

# ---- G04: illustrative code typing on Y06 right monitor ----
QUAD = [(248.5,621.5), (460,622.5), (459.5,798.5), (249,813.5)]
CODE = ["def plan(topic):", "    steps = outline(topic)", "    for s in steps:", "        draft(s)", "    return review(steps)",
        "", "result = plan('demo')", "print('done')"]
def g04(f, base=None, end=0.85, fade=0.0):
    base = Y06 if base is None else base
    im = Image.new("RGB", (636, 552), (18,16,32)); d = ImageDraw.Draw(im)
    font = ImageFont.truetype(r"C:\Windows\Fonts\consola.ttf", 30)
    left = int(sum(map(len, CODE)) * min(1, f/(N*end)))
    y = 40
    for i, line in enumerate(CODE):
        shown = line[:max(0,left)]
        d.text((22,y), str(i+1), font=font, fill=(90,84,120))
        d.text((70,y), shown, font=font, fill=(190,170,255) if line.startswith(("def","result")) else (222,220,240))
        if 0 <= left < len(line) and (f//8) % 2 == 0:
            x = 70 + d.textlength(shown, font=font); d.rectangle([x,y+2,x+14,y+30], fill=(200,180,255))
        left -= len(line); y += 48
    d.text((22,510), "Illustrative code - not a real run", font=ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 22), fill=(140,134,170))
    lay = cv2.resize(np.array(im).astype(np.float32), (424,368), interpolation=cv2.INTER_AREA)
    lay = lay*(1-fade) + np.float32([18,16,32])*fade
    img, m = warp(lay, QUAD)
    return base*(1-m) + img*m

# ---- D05: rotating light on the three visible PC fans in N01 ----
FANS = [(587,733), (636,733), (708,733)]
def d05(f):
    out = N01.copy()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    for k,(cx,cy) in enumerate(FANS):
        y0,y1,x0,x1 = cy-34, cy+34, cx-34, cx+34
        dx = xx[y0:y1,x0:x1]-cx; dy = yy[y0:y1,x0:x1]-cy
        r = np.hypot(dx,dy); th = np.arctan2(dy,dx)
        ring = np.exp(-((r-19)/6)**2)
        spin = np.cos(th - 2*math.pi*(f/N*12) - k*1.3)
        patch = out[y0:y1,x0:x1] * (1 + 0.4*spin*ring)[...,None]
        out[y0:y1,x0:x1] = screen(np.clip(patch,0,255), (np.clip(spin,0,1)**4*ring)[...,None]*np.float32([120,90,200]))
    return out

def dual(f):
    fade = min(1, max(0, (f/N - 0.82)/0.14))
    return g04(f, base=g01(f), end=0.6, fade=fade)

def spin(out, cx, cy, f, k=0, ring=19, half=34):
    yy, xx = np.mgrid[cy-half:cy+half, cx-half:cx+half].astype(np.float32)
    dx, dy = xx-cx, yy-cy
    r = np.hypot(dx,dy); th = np.arctan2(dy,dx)
    rg = np.exp(-((r-ring)/6)**2)
    sp = np.cos(th - 2*math.pi*(f/N*12) - k*1.3)
    patch = out[cy-half:cy+half, cx-half:cx+half] * (1 + 0.4*sp*rg)[...,None]
    out[cy-half:cy+half, cx-half:cx+half] = screen(np.clip(patch,0,255), (np.clip(sp,0,1)**4*rg)[...,None]*np.float32([120,90,200]))
    return out

def triple(f):
    fade = max(min(1, max(0, (f/N - 0.82)/0.14)), max(0, 1 - f/(N*0.04)))
    return spin(g04(f, base=g01(f), end=0.6, fade=fade), 515, 700, f)

TAB = [(676,536), (774,536.5), (768,605), (662,605)]
def tablet(out, f):
    w, h = 408, 288
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    ph = 2*math.pi*f/N
    base = np.float32([42,28,96]) + (np.float32([105,78,190]) - np.float32([42,28,96])) * (0.35 + 0.65*(1-yy/h))[...,None]
    lay = base.copy()
    for k,(amp,y0,sp,wd,col) in enumerate(((34,170,1,16,(215,190,255)), (22,195,2,12,(160,130,240)), (16,150,3,9,(190,160,255)))):
        c = y0 + amp*np.sin(xx/w*2*math.pi*(1+k*0.5) + ph*sp + k)
        a = np.exp(-((yy-c)/wd)**2)[...,None]
        lay = lay*(1-0.7*a) + np.float32(col)*0.7*a
    lay[:14] = np.float32([20,14,40])
    img, m = warp(np.clip(lay,0,255), TAB)
    return out*(1-m) + img*m

def quad(f):
    return tablet(triple(f), f)

SCENES = {"BG-G01_Y06_DualScreenFanTablet": (quad, "G01"), "BG-G01_Y06_DualScreenFan": (triple, "G01"), "BG-G01_Y06_DualScreen": (dual, "G01"), "BG-G01_Y06_Timeline": (g01, "G01"), "BG-G04_Y06_CodeTyping": (g04, "G04"), "BG-D05_N01_FanSpin": (d05, "D05")}

def main():
    preview = "--preview" in sys.argv
    for name,(fn,code) in SCENES.items():
        if preview:
            d = Path("_preview"); d.mkdir(exist_ok=True)
            Image.fromarray(np.clip(fn(75),0,255).astype(np.uint8)).save(d/f"{code}.png"); continue
        out = ROOT/"produced"/code; out.mkdir(parents=True, exist_ok=True)
        dst = out/f"{name}_1080x1920_Candidate_v001.mp4"
        if dst.exists(): print("skip existing", dst.name); continue
        p = subprocess.Popen(["ffmpeg","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
            "-vf","scale=1080:1920:flags=lanczos","-c:v","libx264","-crf","18","-pix_fmt","yuv420p",str(dst)], stdin=subprocess.PIPE)
        for f in range(N): p.stdin.write(np.clip(fn(f),0,255).astype(np.uint8).tobytes())
        p.stdin.close()
        if p.wait(): raise SystemExit("ffmpeg failed")
        print(dst.name, dst.stat().st_size)

main()
