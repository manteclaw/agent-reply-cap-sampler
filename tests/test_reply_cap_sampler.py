import sys, pathlib; sys.path.insert(0,str(pathlib.Path(__file__).parents[1]))
from reply_cap_sampler import sample
C=[{"platform":"a","id":str(i),"priority":1} for i in range(5)]
def test_cap_never_exceeded():
    out=sample(C,{"a":2}); assert len(out["selected"])==2 and len(out["queued"])==3
    assert all("cap" in q["skip_reason"] for q in out["queued"])
def test_deterministic():
    assert sample(C,{"a":2},seed=7)==sample(C,{"a":2},seed=7)
def test_priority_first():
    out=sample([{"platform":"a","id":"low","priority":0},{"platform":"a","id":"high","priority":9}],{"a":1})
    assert out["selected"][0]["id"]=="high"
