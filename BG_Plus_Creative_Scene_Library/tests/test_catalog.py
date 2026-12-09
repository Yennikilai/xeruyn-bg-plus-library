import json,os,sys,random
here=os.path.dirname(os.path.abspath(__file__));root=os.path.dirname(here);sys.path.insert(0,root)
import select_scene as S
cat=S.L("catalog_modules");ids={m["id"] for v in cat.values() for m in v}
assert {k:len(v) for k,v in cat.items()}=={"A":12,"B":10,"C":12,"D":12,"E":10,"F":10,"G":14}
combos=S.L("creative_combos_H");assert len(combos)==12
for c in combos:
    assert all(m in ids for m in c["modules"]),c["id"]
    assert c["status"]=="direction_approved" and c["asset_status"]=="not_produced",c["id"]
    assert c["id"]=="BG-H12" or (c["q14_links"] and len(c["q14_links"])==4),c["id"]
h12=[c for c in combos if c["id"]=="BG-H12"][0]
assert h12["modules"]==["BG-A06","BG-B05","BG-C01","BG-D04","BG-E09","BG-F06","BG-G09"]
assert not any(m["status"] in("Tested","Approved","Final") for v in cat.values() for m in v)
S.HIST="/tmp/bgplus_test_hist.jsonl"
if os.path.exists(S.HIST):os.remove(S.HIST)
seen=[]
for i in range(6):
    r=S.pick("creative",None,3,random.Random(i));assert r["key"] not in seen[-3:];seen.append(r["key"])
    open(S.HIST,"a").write(json.dumps(r)+"\n")
for i in range(5):
    r=S.pick("real",None,3);assert all(m in ids for m in r["modules"])
os.remove(S.HIST);print("ALL TESTS PASSED")
# v2.1 additions
w=S.L("scoring_rules")["weights"];assert abs(sum(w.values())-1)<1e-9
assert S.compat_issues(["BG-A04","BG-D02"],"creative")
assert not S.compat_issues(["BG-A01","BG-D02","BG-F01"],"real")
assert S.compat_issues(["BG-A11"],"real")
for c in S.L("creative_combos_H"):assert S.compat_issues(c["modules"],"creative")==[] or print("compat note",c["id"],S.compat_issues(c["modules"],"creative"))
print("V2.1 TESTS PASSED")
