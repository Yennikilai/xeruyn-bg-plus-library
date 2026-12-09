"""Windows 可运行；历史写到临时目录，不碰真实历史。"""
import json, os, random, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8")
import select_scene as S
import select_scene_v21 as V

S.HIST = os.path.join(tempfile.mkdtemp(), "usage.jsonl")
rng = random.Random(1)


def log(r):
    with open(S.HIST, "a", encoding="utf-8") as f:
        f.write(json.dumps(r) + "\n")


assert len(V.q14_ids() & {f"T{i:02d}" for i in range(1, 30)}) > 0
seen = []
for _ in range(12):
    r = V.pick("real", rng=rng)
    assert r["ready"] and (V.HERE / r["footage"][0]).exists()
    seen.append(r["key"])
    log(r)
assert len(set(seen[:6])) == 6 and len(set(seen[6:])) == 6, seen
assert V.pick("real", when="day", rng=rng)["key"].startswith("Y")
for topic in ["agent", "future", "opinion"]:
    V.pick("creative", topic, rng=rng)
assert all(a["decode_ok"] and a["frames"] == 360 for a in V.assets())
print("V21 TESTS PASSED")
