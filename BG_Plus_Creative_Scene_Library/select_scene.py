#!/usr/bin/env python3
"""v2.1: 兼容性检查(data/compatibility_rules.json)与§31评分(data/scoring_rules.json),历史state=Planned。
XERUYN BG Plus 场景选择与轮换。
用法: select_scene.py --track real|creative [--topic agent|future|...] [--cooldown N] [--dry]
真实路线: 从 A01-A08 + 一个 B/C/E/F/D01-D05 组合;创意路线: 从 H01-H12(完整者)中轮换。
历史写入 history/usage.jsonl;最近 cooldown 次用过的组合被排除。"""
import json,os,sys,random,argparse,time
here=os.path.dirname(os.path.abspath(__file__))
L=lambda n:json.load(open(os.path.join(here,"data",n+".json"),encoding="utf-8"))
HIST=os.path.join(here,"history","usage.jsonl")
TOPIC={"agent":["BG-H03","BG-H10"],"future":["BG-H02","BG-H04"],"model_test":["BG-H05"],"hardware":["BG-H06","BG-H01"],"tutorial":["BG-H07"],"counterintuitive":["BG-H08"],"opinion":["BG-H11","BG-H09"],"cognition":["BG-H10","BG-H12"],"new_tool":["BG-H01"]}
def recent(n):
    if not os.path.exists(HIST):return []
    return [json.loads(l) for l in open(HIST,encoding="utf-8") if l.strip()][-n:] if n else []
def compat_issues(modules,track):
    R=L("compatibility_rules");bad=[];mods=set(modules)
    if track=="real":
        ex=R["real_track_excluded"]
        bad+=[f"{m} 不用于真实路线" for k in ex for m in ex[k] if m in mods]
    for r in R["requires"]:
        if r["if"] in mods:
            ok=any(x in mods for x in r.get("needs_any_of",[])) or any(m.startswith(p) for p in r.get("needs_any_prefix",[]) for m in mods)
            if not ok:bad.append(f'{r["if"]}: {r["reason"]}')
    return bad
def flags(modules):
    F=L("compatibility_rules")["flags"];return {m:F[m] for m in modules if m in F}
def score(parts):
    W=L("scoring_rules")["weights"];return round(sum(W[k]*parts.get(k,0) for k in W),4)
def freshness(key,n=5):
    h=recent(n)
    return 1.0 if not h else max(0.0,1-sum(1 for u in h if u["key"]==key)/max(1,len(h))*1.5)
def pick(track,topic=None,cooldown=3,rng=random):
    cat=L("catalog_modules");used=recent(cooldown);usedkeys={u["key"] for u in used}
    if track=="creative":
        pool=[c for c in L("creative_combos_H") if c.get("status")=="direction_approved"]
        pref=[c for c in pool if c["id"] in TOPIC.get(topic,[])] or pool
        cand=[c for c in pref if c["id"] not in usedkeys] or [c for c in pool if c["id"] not in usedkeys] or pool
        c=rng.choice(cand);return {"track":"creative","key":c["id"],"modules":c["modules"],"q14_links":c["q14_links"],"name":c["zh"]}
    A=[m["id"] for m in cat["A"] if m["track"]=="real"]
    parts=[("A",A),("B",["BG-B01","BG-B02","BG-B03","BG-B06"]),("C",[m["id"] for m in cat["C"] if m["id"] not in("BG-C08","BG-C11","BG-C12")]),("E",["BG-E01","BG-E02","BG-E03","BG-E04"]),("F",["BG-F01","BG-F02","BG-F03","BG-F04","BG-F05"]),("D",["BG-D01","BG-D02","BG-D03","BG-D04","BG-D05"])]
    for _ in range(50):
        sel=[rng.choice(p) for _,p in parts];key="+".join(sel)
        if key not in usedkeys and not any(set(u.get("modules",[]))&{sel[0]} and len(usedkeys)<0 for u in used):break
    return {"track":"real","key":key,"modules":sel,"q14_links":None,"name":"real-combo"}
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--track",default="real");ap.add_argument("--topic");ap.add_argument("--cooldown",type=int,default=3);ap.add_argument("--dry",action="store_true");a=ap.parse_args()
    r=pick(a.track,a.topic,a.cooldown)
    if not a.dry:
        r["state"]="Planned";r["ts"]=time.strftime("%Y-%m-%dT%H:%M:%S");open(HIST,"a",encoding="utf-8").write(json.dumps(r,ensure_ascii=False)+"\n")
    print(json.dumps(r,ensure_ascii=False,indent=1))
