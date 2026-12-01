import copy, hashlib,json,unittest
from pathlib import Path
from tools.score import score
from tools.load import load
from tools.consensus import compare
from tools.rescore import delta
R=Path(__file__).resolve().parents[1]
B=json.loads((R/'rubrics/baseline.json').read_text())
D=json.loads((R/'examples/plan-assessments.json').read_text())
class Core(unittest.TestCase):
    def test_weights(self): self.assertEqual(sum(c['weight'] for c in B['categories']),100)
    def test_partial(self):
        s=score(D,B); self.assertEqual(s['quality'],100); self.assertEqual(s['coverage'],7.5); self.assertEqual(s['readiness'],'PLAN_ONLY')
    def test_unknown(self):
        d=copy.deepcopy(D); d['checks']={}; self.assertIsNone(score(d,B)['quality']); self.assertEqual(score(d,B)['coverage'],0)
    def test_evidence(self):
        d=copy.deepcopy(D); del d['checks']['functionality.1']['evidence']; self.assertRaises(ValueError,score,d,B)
    def test_na(self):
        d=copy.deepcopy(D); d['checks']['functionality.1']={'status':'N/A'}; self.assertRaises(ValueError,score,d,B)
    def test_live_reject_prediction(self):
        d=copy.deepcopy(D); d['mode']='LIVE_AUDIT'; self.assertRaises(ValueError,score,d,B)
    def test_gate(self):
        d=copy.deepcopy(D); d.update(mode='LIVE_AUDIT',checks={},gates={'data_loss':'FAIL'}); self.assertEqual(score(d,B)['readiness'],'BLOCKED')
    def test_consensus(self):
        s=score(D,B); self.assertEqual(compare([s,s])['quality']['median'],100)
        t=copy.deepcopy(s); t['snapshot']='different'; self.assertRaises(ValueError,compare,[s,t])
    def test_delta(self):
        s=score(D,B); t=copy.deepcopy(s); t['snapshot']='v2'; self.assertEqual(delta(s,t)['quality_delta'],0)
        t['rubric_version']='different'; self.assertRaises(ValueError,delta,s,t)
    def test_bundle(self):
        m=json.loads((R/'manifest.json').read_text()); self.assertEqual(m['sha256'],hashlib.sha256((R/'AUDITOR.md').read_bytes()).hexdigest())
    def test_loader(self):
        data=b'fixture'; sha='a'*40; m={'channel':'stable','version':'1.0.0','entrypoint':'AUDITOR.md','sha256':hashlib.sha256(data).hexdigest()}
        def fake(url):
            if url.endswith('/latest'): return b'{"tag_name":"v1.0.0"}'
            if '/commits/' in url: return json.dumps({'sha':sha}).encode()
            if url.endswith('manifest.json'): return json.dumps(m).encode()
            return data
        self.assertEqual(load('owner/repo',fake)[0],data)
        m['sha256']='bad'; self.assertRaises(ValueError,load,'owner/repo',fake)
if __name__=='__main__': unittest.main()
