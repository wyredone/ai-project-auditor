from pathlib import Path
import hashlib, json
ROOT=Path(__file__).resolve().parents[1]
def build():
    version=(ROOT/'VERSION').read_text().strip()
    files=['CONSTITUTION.md','core/protocol.md','core/report-format.md','core/update-protocol.md','rubrics/baseline.json']
    files += [p.relative_to(ROOT).as_posix() for p in sorted((ROOT/'rubrics/profiles').glob('*.json'))]
    files += ['schemas/scorecard.schema.json']
    channel=(ROOT/'CHANNEL').read_text().strip()
    rubric=json.loads((ROOT/'rubrics/baseline.json').read_text())
    if channel not in ('preview','stable'): raise ValueError('invalid channel')
    if channel=='stable' and ('provisional' in rubric['version'] or 'provisional' in rubric.get('status','').lower()): raise ValueError('approve rubric before stable release')
    chunks=[f'# AI Project Auditor {version}\nChannel: {channel}. Rubric: {rubric["version"]}.']
    for path in files:
        content=(ROOT/path).read_text(encoding='utf-8').strip()
        chunks.append(f'## Source: {path}\n'+('```json\n'+content+'\n```' if path.endswith('.json') else content))
    data=('\n\n'.join(chunks)+'\n').encode()
    (ROOT/'AUDITOR.md').write_bytes(data)
    manifest={'name':'AI Project Auditor','version':version,'channel':channel,'rubric_version':rubric['version'],'entrypoint':'AUDITOR.md','sha256':hashlib.sha256(data).hexdigest(),'source_files':files}
    (ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__': build()
