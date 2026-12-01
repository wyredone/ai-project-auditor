from pathlib import Path
import sys
root=Path(__file__).resolve().parents[1]
source=Path(sys.argv[1]); dest=root/'core/original-ranking-template.md'
with dest.open('xb') as f: f.write(source.read_bytes())
print('Imported unchanged for review; not activated. Review conflicts and approve a rubric revision before release.')
