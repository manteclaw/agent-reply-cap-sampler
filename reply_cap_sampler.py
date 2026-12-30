#!/usr/bin/env python3
"""Per-platform daily reply-cap sampler for agent-run social accounts.
Input JSONL candidates: {"platform":"forum-a","id":"r1","priority":1}
Caps JSON: {"forum-a": 3}. Deterministic sampling (seeded) up to each cap;
the rest are queued with a skip reason. Caps/samples only -- never posts."""
import argparse, collections, json, random, sys
def sample(candidates,caps,seed=0):
    by=collections.defaultdict(list)
    for c in candidates: by[c["platform"]].append(c)
    selected=[]; queued=[]
    for platform in sorted(by):
        items=sorted(by[platform],key=lambda c:(-c.get("priority",0),str(c.get("id",""))))
        rng=random.Random(f"{seed}:{platform}")
        # deterministic shuffle within equal priority, stable across runs
        groups=collections.defaultdict(list)
        for c in items: groups[c.get("priority",0)].append(c)
        ordered=[]
        for p in sorted(groups,reverse=True):
            g=groups[p][:]; rng.shuffle(g); ordered+=g
        cap=caps.get(platform,0)
        for i,c in enumerate(ordered):
            if i<cap: selected.append(c)
            else: queued.append({**c,"skip_reason":f"daily cap {cap} reached for {platform}"})
    return {"selected":selected,"queued":queued,
            "counts":{p:{"selected":sum(1 for c in selected if c["platform"]==p),
                          "queued":sum(1 for c in queued if c["platform"]==p)} for p in sorted(by)}}
def main(argv=None):
    a=argparse.ArgumentParser(); a.add_argument("candidates"); a.add_argument("caps")
    a.add_argument("--seed",type=int,default=0); a.add_argument("--json",action="store_true")
    x=a.parse_args(argv)
    cand=[json.loads(l) for l in open(x.candidates) if l.strip()]
    caps=json.load(open(x.caps)); out=sample(cand,caps,x.seed)
    if x.json: print(json.dumps(out,indent=2)); return 0
    for p,c in out["counts"].items(): print(f"{p}: selected {c['selected']}, queued {c['queued']}")
    for c in out["queued"]: print(f"  queued {c.get('id')} ({c['skip_reason']})")
    return 0
if __name__=="__main__": sys.exit(main())
