#!/usr/bin/env python3
"""v2.1 联合选择: 场景 + Q14。真实路线只从已有动态文件的经典工作室中轮换；创意路线沿用 select_scene.py。
用法: select_scene_v21.py --track real|creative [--topic agent] [--time day|night] [--dry]
历史写入 history/usage.jsonl (state=Planned)。"""
import argparse, json, os, random, time
from pathlib import Path

import select_scene as S

HERE = Path(__file__).resolve().parent
# Q14 仓库默认与本仓库并排放置; 也可用环境变量 Q14_CATALOG 指定 Q14_Visual_Catalog.json
Q14 = Path(os.environ.get("Q14_CATALOG") or HERE.parents[1] / "xeruyn-q14-library"
           / "Q14_Plus_Creative_Visual_Library" / "Q14_Visual_Catalog.json")
CALM = {"T": ["T01", "T06"], "D": ["D04", "D05"], "L": ["L01", "L02"], "M": ["M01", "M06"]}


def q14_ids():
    found = set()

    def walk(o):
        if isinstance(o, dict):
            if isinstance(o.get("id"), str):
                found.add(o["id"])
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(json.loads(Q14.read_text(encoding="utf-8")))
    return found


def assets():
    return json.loads((Path(__file__).parent / "data" / "produced_assets.json").read_text(encoding="utf-8"))


def least_recent(options, used, rng):
    """从未用过的优先；否则选最久没用的。"""
    last = {v: i for i, v in enumerate(used)}
    low = min(last.get(o, -1) for o in options)
    return rng.choice([o for o in options if last.get(o, -1) == low])


def pick(track, topic=None, when=None, rng=random):
    history = S.recent(50)
    if track == "creative":
        r = S.pick("creative", topic, 3, rng)
        r["footage"] = [a["path"] for a in assets() if a["scene"] == r["key"]]
        r["ready"] = False  # 创意组合目前最多只有部分样片，模块齐全前不算可用
    else:
        files = {a["scene"]: a["path"] for a in assets()
                 if a["width"] == 1080 and not a["scene"].startswith("BG-")}
        scenes = sorted(s for s in files if when is None or s[0] == {"day": "Y", "night": "N"}[when])
        key = least_recent(scenes, [h["key"] for h in history], rng)
        links = [least_recent(v, [x for h in history for x in (h.get("q14_links") or [])], rng) for v in CALM.values()]
        r = {"track": "real", "key": key, "q14_links": links, "footage": [files[key]], "ready": True}
    missing = set(r["q14_links"] or []) - q14_ids()
    if missing:
        raise SystemExit(f"Q14 编号不存在: {sorted(missing)}")
    return r


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--track", choices=["real", "creative"], default="real")
    ap.add_argument("--topic")
    ap.add_argument("--time", choices=["day", "night"])
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    r = pick(a.track, a.topic, a.time)
    if not a.dry:
        r.update(state="Planned", ts=time.strftime("%Y-%m-%dT%H:%M:%S"))
        Path(S.HIST).parent.mkdir(exist_ok=True)
        with open(S.HIST, "a", encoding="utf-8") as f:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(json.dumps(r, ensure_ascii=False, indent=1))
