# AI Project Auditor (AIPA)
One auditing standard. Any AI. Every project.

**0.1.0 preview:** original ranking-template.md unavailable; baseline rubric is provisional. No claim of compatibility testing on external chat platforms.

## Start
Attach `AUDITOR.md` to any AI chat and type `Rank [target]`. Supply target source or plan separately. For ongoing updates, install `loaders/universal.md` from this repository. ChatGPT, Claude, Gemini, Grok, Perplexity and Codex adapters are guidance, not native integrations.

## Local tools (Python 3.10+)
- `python tools/build.py` regenerates bundled prompt and manifest.
- `python -m unittest discover -s tests -v` runs local tests.
- `python tools/score.py examples/plan-assessments.json` computes score from evidence-tagged checks.
- `python tools/load.py wyredone/ai-project-auditor --out AUDITOR-downloaded.md` retrieves latest stable bundle (requires published stable release).
- `python tools/import_template.py PATH` copies original template into the framework for review, without changing source or activating it.
- `python tools/consensus.py scorecard1.json scorecard2.json` summarizes comparable independent reports.

The framework is a portable prompt protocol plus deterministic helpers; it does not automatically inspect arbitrary targets or orchestrate provider APIs. Tests are run by authorized agents in safe isolation. Keep private scorecards outside the public repository. See docs/PUBLISH.md.

License: pending owner approval; do not assume third-party reuse permission.

## Online use
Read [AUDITOR.md](AUDITOR.md) for the current preview and [the universal loader](loaders/universal.md) for persistent instructions. There is no approved stable release yet; preview use requires acknowledgement. See [constitution](CONSTITUTION.md), [update protocol](core/update-protocol.md), [contributing](CONTRIBUTING.md), [security](SECURITY.md), [changelog](CHANGELOG.md), and [benchmarks](benchmarks/README.md).
