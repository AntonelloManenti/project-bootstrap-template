# Approved Exceptions (`EXCEPTIONS.md`)

> Log of explicit, one-off exceptions to established project rules. Exceptions recorded here must **never** be reverted automatically by AI agents.

| ID | Date | Scope | Rule Bypassed | Reason | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| EXC-001 | 2026-12-31 | `project-bootstrap-template` repository only | `.agents/skills/git-release-workflow/SKILL.md` §1 ("Never commit directly to `main`") | Template repository has no `dev`/beta branch; direct commits and pushes to `main` are allowed here while keeping the guardrail intact for downstream projects. | Active |
