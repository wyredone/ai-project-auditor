import json, statistics, sys
from pathlib import Path
KEYS=('target','snapshot','scope','mode','rubric_version')
def compare(cards):
    if len(cards)<2: raise ValueError('two or more scorecards required')
    if any(not c.get(k) or c[k]!=cards[0].get(k) for c in cards for k in KEYS): raise ValueError('incompatible or missing metadata')
    ids=[r['id'] for r in cards[0]['categories']]
    if any([r['id'] for r in c['categories']]!=ids for c in cards): raise ValueError('category mismatch')
    def stats(values):
        values=[v for v in values if v is not None]; return {'n':len(values),'median':statistics.median(values) if values else None,'range':[min(values),max(values)] if values else None}
    return {'quality':stats([c['quality'] for c in cards]),'coverage':stats([c['coverage'] for c in cards]),'categories':{i:stats([c['categories'][n]['score'] for c in cards]) for n,i in enumerate(ids)},'warning':'Scores do not establish factual correctness; reconcile evidence independently.'}
if __name__=='__main__': print(json.dumps(compare([json.loads(Path(p).read_text()) for p in sys.argv[1:]]),indent=2))
