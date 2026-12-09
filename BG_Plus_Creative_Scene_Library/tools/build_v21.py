"""登记已有/新增动态背景(实测哈希与规格)、生成92项技术映射与审核页。可重复运行。"""
import csv, hashlib, html, json, os, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOOPS = ROOT / "studio_loops"


def load(n):
    return json.loads((ROOT / "data" / f"{n}.json").read_text(encoding="utf-8"))


def probe(p, scene, origin, modules):
    s = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
                   "stream=width,height,nb_frames", "-of", "json", str(p)]))["streams"][0]
    ok = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "null", "-"], capture_output=True)
    return {"scene": scene, "path": p.relative_to(ROOT).as_posix(), "bytes": p.stat().st_size,
            "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "width": s["width"], "height": s["height"],
            "frames": int(s["nb_frames"]), "decode_ok": ok.returncode == 0 and not ok.stderr,
            "origin": origin, "modules_visible": modules, "status": "Candidate",
            "note": "屏幕内容为示意UI，非真实录屏；源图941x1672，高于该尺寸的输出为放大"}


BASE = ["BG-A01", "BG-E01", "BG-F01", "BG-G01", "BG-G02", "BG-G03"]
assets = [probe(p, p.parent.name, "Codex 2026-12-06 制作", BASE) for p in sorted(LOOPS.glob("*/*.mp4"))]
assets += [probe(p, "BG-H11", "本库 tools/render_h11_rain.py", BASE + ["BG-D02"])
           for p in sorted((ROOT / "produced" / "H11").glob("*.mp4"))]
for code in ("G05", "D01", "D08", "G01", "G04", "D05"):
    mods = [m for m in BASE if not (code == "G05" and m == "BG-G03")]  # G05 屏幕替换了对话界面
    assets += [probe(p, f"BG-{code}", "本库 tools/render_g05_d01_d08.py" if code in ("G05", "D01", "D08") else "本库 tools/render_g01_g04_d05.py", mods)
               for p in sorted((ROOT / "produced" / code).glob("*.mp4"))]
(ROOT / "data" / "produced_assets.json").write_text(json.dumps(assets, ensure_ascii=False, indent=1), encoding="utf-8")

# 技术路线（本机实测可用: Python/Pillow, ffmpeg 9.1, Node 26, Blender 5.3 已安装(未试渲染)）
ROUTE = {
    "A": "新空间底图: Blender建模(本地) 或 AI生图(耗积分,需批准)",
    "B": "风格版本: 依附A类底图; Blender材质 或 AI生图(耗积分,需批准)",
    "C": "分区调色(Pillow/ffmpeg,本地); 改变光向需重新出底图",
    "D": "程序动画叠加+遮罩(Pillow/ffmpeg 或 Remotion,本地)",
    "E": "构图模板: 需对应底图; Blender相机(本地)",
    "F": "硬件: Blender建模(本地) 或 AI生图(耗积分,需批准)",
    "G": "屏幕模块独立制作后透视贴合; 优先真实录屏(需用户提供/授权录制)",
    "H": "组合场景: 依赖所列模块全部就绪",
}
cat = load("catalog_modules")
items = [m for k in "ABCDEFG" for m in cat[k]] + load("creative_combos_H")
assert len(items) == 92
rows = []
for m in items:
    i = m["id"]
    made = [a for a in assets if i in a["modules_visible"] or a["scene"] == i]
    if i == "BG-H11":
        state = "部分样片: 雨滴完成, 车流(D03)与人物未合成"
    elif made:
        state = "画面中已呈现(Candidate)"
    else:
        state = "仅方向批准, 未制作"
    stills = sorted((ROOT / "produced" / "A02").glob("*.png")) if i in ("BG-A02", "BG-B03") else []
    if stills:
        state = "静态样张(Candidate, Blender), 无动态、未合成人物"
        made = stills[-1:]
    rows.append({"id": i, "name": m.get("zh") or m.get("name") or "", "route": ROUTE[i[3]], "state": state,
                 "files": len(made)})
with open(ROOT / "data" / "technical_mapping_92.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)

e = html.escape
vids = "".join(
    f'<figure><video src="../{a["path"]}" controls loop muted preload="metadata"></video>'
    f'<figcaption>{e(a["scene"])} · {a["width"]}×{a["height"]} · Candidate</figcaption></figure>' for a in assets)
trs = "".join("<tr>" + "".join(f"<td>{e(str(r[k]))}</td>" for k in ("id", "name", "state", "route")) + "</tr>" for r in rows)
(ROOT / "review" / "index_v2_1.html").write_text(
    '<!doctype html><meta charset="utf-8"><title>BG Plus 审核 v2.1</title><style>body{font:14px sans-serif;margin:16px;background:#111;color:#eee}'
    'main{display:flex;flex-wrap:wrap;gap:12px}figure{margin:0;width:220px}video{width:100%}table{border-collapse:collapse}'
    'td{border:1px solid #444;padding:4px 8px}</style><h1>动态背景</h1><main>' + vids +
    '</main><h1>92项状态与技术路线</h1><table>' + trs + '</table>', encoding="utf-8")
print(len(assets), "assets;", all(a["decode_ok"] for a in assets), "decode ok;", len(rows), "items;",
      sum(r["files"] > 0 for r in rows), "items with footage")
