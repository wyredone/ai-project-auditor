# Report format
- Metadata: target, snapshot, scope, date, provider/model (unknown if unavailable), framework version/commit, rubric version, mode, capabilities.
- Executive summary and readiness.
- Table: category, weight, supported score, coverage, evidence references.
- Findings: ID, severity, evidence status, reference, impact, recommendation.
- Tests: command, execution environment, status, exit code, redacted output; skipped checks and reasons.
- Critical gates: authentication/authorization bypass, destructive data loss, nonfunctional core workflow, and project-specific release blockers. Each PASS/FAIL/UNKNOWN/N/A with evidence.
- Unverified items and prioritized recommendations.
- Rescore Delta when comparable; otherwise explain why not.
- JSON conforming to schema; ask before fixing anything.
Profile checks are supplementary and unweighted unless a new approved rubric version explicitly integrates them.
