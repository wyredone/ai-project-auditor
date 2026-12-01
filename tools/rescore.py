import json,sys
from pathlib import Path
def delta(old,new):
    for k in ('target','scope','mode','rubric_version'):
        if not old.get(k) or old[k]!=new.get(k): raise ValueError('incompatible '+k)
    if not old.get('snapshot') or not new.get('snapshot'): raise ValueError('missing snapshots')
    if [(x['id'],x['weight']) for x in old['categories']]!=[(x['id'],x['weight']) for x in new['categories']]: raise ValueError('category mismatch')
    def diff(a,b): return None if a is None or b is None else b-a
    return {'old_snapshot':old['snapshot'],'new_snapshot':new['snapshot'],'quality_delta':diff(old['quality'],new['quality']),'coverage_delta':diff(old['coverage'],new['coverage']),'categories':[{'id':a['id'],'score_delta':diff(a['score'],b['score']),'coverage_delta':diff(a['coverage'],b['coverage'])} for a,b in zip(old['categories'],new['categories'])],'warning':'Delta is not causal attribution; reconcile scope and evidence.'}
if __name__=='__main__': print(json.dumps(delta(*[json.loads(Path(p).read_text()) for p in sys.argv[1:]]),indent=2))
