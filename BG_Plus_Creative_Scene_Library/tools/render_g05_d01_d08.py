"""BG-G05 / D01 / D08 candidates: animated layers over approved originals (originals are only read).
Output 12 s seamless loops, 1080x1920 30 fps (upscaled from 941x1672 source).
Usage: python render_g05_d01_d08.py [--preview]   (preview writes single frames to ./_preview)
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

# ---- G05: illustrative agent workflow on Y06 right monitor ----
G05_QUAD = [(248.5,621.5), (460,622.5), (459.5,798.5), (249,813.5)]
def g05(f):
    S = 3
    im = Image.new("RGB", (212*S*1, 184*S), (22,18,40)); d = ImageDraw.Draw(im)
    w, h = im.size
    d.text((24, 18), "Agent workflow", font=FONT(36), fill=(235,232,250))
    d.text((24, h-40), "Illustrative UI - not real data", font=FONT(22), fill=(140,134,170))
    nodes = ["Collect", "Plan", "Draft", "Review"]
    pos = [(60,110), (330,190), (60,300), (330,390)]
    t = f/N*4
    for i in range(3):
        a = (pos[i][0]+120, pos[i][1]+35); b = (pos[i+1][0]+120, pos[i+1][1]+35)
        d.line([a,b], fill=(75,66,120), width=5)
        if int(t) == i:
            u = t % 1; p = (a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u)
            d.ellipse([p[0]-11,p[1]-11,p[0]+11,p[1]+11], fill=(200,180,255))
    for i,(x,y) in enumerate(pos):
        on = int(t) == i
        d.rounded_rectangle([x,y,x+240,y+70], 18, fill=(70,52,130) if on else (40,33,70), outline=(185,166,255) if on else (80,72,120), width=3)
        d.text((x+28,y+14), nodes[i], font=FONT(32), fill=(240,238,255))
    lay = cv2.resize(np.array(im).astype(np.float32), (424, 368), interpolation=cv2.INTER_AREA)
    img, m = warp(lay, G05_QUAD)
    return Y06*(1-m) + img*m

# ---- D01: N01 preview window colour cycles, room reflection follows ----
D01_QUAD = [(114,655), (278,664), (278,757), (114,754)]
PAL = np.float32([[150,90,255], [60,150,255], [60,220,200], [255,120,190]])
def d01(f):
    t = f/N*len(PAL); i = int(t) % len(PAL); u = (t%1); u = u*u*(3-2*u)
    col = PAL[i]*(1-u) + PAL[(i+1)%len(PAL)]*u
    # recolour the original preview pixels and let a brightness band sweep across them
    m = np.zeros((H,W), np.float32); cv2.fillConvexPoly(m, np.int32(D01_QUAD), 1.0, cv2.LINE_AA); m = m[...,None]
    lum = N01.mean(axis=2, keepdims=True)
    xx = np.arange(W, dtype=np.float32)[None,:,None]
    band = 1 + 0.45*np.sin((xx-114)/164*2*math.pi - 2*math.pi*f/N*6)
    img = np.clip(lum*band*col/150, 0, 255)
    out = N01*(1-m) + img*m
    g = np.zeros((H,W), np.float32)
    cv2.ellipse(g, (196,720), (170,120), 0, 0, 360, 0.45, -1)   # wall around screen
    cv2.ellipse(g, (230,1000), (230,70), -8, 0, 360, 0.75, -1)  # desk reflection
    g = cv2.GaussianBlur(g, (0,0), 45)[...,None] * (1-m)
    return screen(out, g*col*1.0)

# ---- D08: light pulses along cove, shelves and desk edge on N01 ----
PATHS = [[(372,160),(480,222),(618,288)], [(766,520),(850,511),(938,500)], [(766,694),(850,693),(938,692)],
         [(766,829),(850,833),(938,838)], [(0,1122),(180,1078),(440,1012)]]
def along(p, u):
    p = np.float32(p); seg = np.linalg.norm(np.diff(p,axis=0),axis=1); s = u*seg.sum()
    for i,l in enumerate(seg):
        if s <= l: return p[i] + (p[i+1]-p[i])*s/l
        s -= l
    return p[-1]
def d08(f):
    g = np.zeros((H,W,3), np.float32)
    for k,p in enumerate(PATHS):
        head = (f/N*3 + k*0.21) % 1.0
        for j in range(28):
            u = head - j*0.008
            if u < 0: continue
            a = (1 - j/28)**1.5 * min(1, head/0.1, (1-head)/0.1)
            q = along(p, u)
            cv2.circle(g, (int(q[0]),int(q[1])), 4, (170*a,140*a,255*a), -1, cv2.LINE_AA)
    glow = cv2.GaussianBlur(g, (0,0), 9)*7 + cv2.GaussianBlur(g, (0,0), 1.2)
    return screen(N01, glow)

SCENES = {"BG-G05_Y06_AgentFlow": (g05, "G05"), "BG-D01_N01_ScreenReflect": (d01, "D01"), "BG-D08_N01_LightPulse": (d08, "D08")}

def main():
    preview = "--preview" in sys.argv
    for name,(fn,code) in SCENES.items():
        if preview:
            d = Path("_preview"); d.mkdir(exist_ok=True)
            Image.fromarray(np.clip(fn(75),0,255).astype(np.uint8)).save(d/f"{code}.png"); continue
        out = ROOT/"produced"/code; out.mkdir(parents=True, exist_ok=True)
        dst = out/f"{name}_1080x1920_Candidate_v001.mp4"
        if dst.exists(): raise SystemExit(f"exists, not overwriting: {dst}")
        p = subprocess.Popen(["ffmpeg","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
            "-vf","scale=1080:1920:flags=lanczos","-c:v","libx264","-crf","18","-pix_fmt","yuv420p",str(dst)], stdin=subprocess.PIPE)
        for f in range(N): p.stdin.write(np.clip(fn(f),0,255).astype(np.uint8).tobytes())
        p.stdin.close()
        if p.wait(): raise SystemExit("ffmpeg failed")
        print(dst.name, dst.stat().st_size)

main()
