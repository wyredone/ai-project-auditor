import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
VALUES={'PASS':100,'PARTIAL':50,'FAIL':0}
def score(data,rubric):
    if data.get('mode') not in ('LIVE_AUDIT','PLAN_PREDICTION'): raise ValueError('invalid mode')
    if data.get('rubric_version')!=rubric['version']: raise ValueError('rubric mismatch')
    checks=data['checks']; expected={c['id'] for cat in rubric['categories'] for c in cat['checks']}
    if set(checks)-expected: raise ValueError('unknown check ID')
    rows=[]; weighted=denom=covsum=appweight=0
    for cat in rubric['categories']:
        assessed=[]; applicable=0
        for check in cat['checks']:
            entry=checks.get(check['id'],{'status':'UNKNOWN'})
            status=entry['status']
            if status not in (*VALUES,'UNKNOWN','N/A'): raise ValueError('invalid check status')
            if status=='N/A':
                if not str(entry.get('reason','')).strip(): raise ValueError('N/A requires reason')
                continue
            applicable+=1
            if status in VALUES:
                if not isinstance(entry.get('evidence'),str) or not entry['evidence'].strip(): raise ValueError('scored checks require evidence')
                allowed=('VERIFIED','OBSERVED','FAILED') if data['mode']=='LIVE_AUDIT' else ('OBSERVED','PREDICTED','VERIFIED')
                if entry.get('evidence_status') not in allowed: raise ValueError('unsupported evidence classification')
                assessed.append(VALUES[status])
        value=sum(assessed)/len(assessed) if assessed else None
        coverage=100*len(assessed)/applicable if applicable else None
        w=cat['weight']
        if coverage is not None: appweight+=w; covsum+=w*coverage
        if value is not None: denom+=w; weighted+=w*value
        rows.append({'id':cat['id'],'weight':w,'score':value,'coverage':coverage})
    gates=data.get('gates',{}); required={'authorization','data_loss','core_workflow'}
    if any(v not in ('PASS','FAIL','UNKNOWN','N/A') for v in gates.values()): raise ValueError('invalid gate')
    coverage=covsum/appweight if appweight else None
    readiness='PLAN_ONLY' if data['mode']=='PLAN_PREDICTION' else 'BLOCKED' if 'FAIL' in gates.values() else 'UNDETERMINED' if not required<=set(gates) or 'UNKNOWN' in gates.values() or coverage is None or coverage<90 else 'REVIEW_REQUIRED'
    return {'target':data.get('target'),'snapshot':data.get('snapshot'),'scope':data.get('scope'),'mode':data['mode'],'rubric_version':rubric['version'],'quality':weighted/denom if denom else None,'provisional':coverage is None or coverage<100,'coverage':coverage,'readiness':readiness,'categories':rows,'gates':gates}
if __name__=='__main__': print(json.dumps(score(json.loads(Path(sys.argv[1]).read_text()),json.loads((ROOT/'rubrics/baseline.json').read_text())),indent=2))
