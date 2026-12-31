# Project Rules (`AGENTS.md`)

> Universal, project-agnostic operating rules for AI coding agents (Antigravity, Codex, Claude Code, Cursor, Windsurf, Copilot).
> Multi-agent tip: keep `AGENTS.md` and `.agents/` as the single source of truth; mirror or symlink them to tool-specific paths (e.g. `CLAUDE.md`, `.cursor/rules/`, `.github/copilot-instructions.md`) instead of duplicating rules.

## 0. Primary Guard (Non-Negotiable)
Before architectural, multi-file, ambiguous, or rule-touching changes (and before running mutating commands outside trivial edits), strictly follow **`docs/CONSISTENCY_GUARD.md`** (targeted two-level cross-check, prompt critique gate, and skepticism on exceptions vs. general rule changes). A narrow **fast path** applies to obvious, localized fixes as defined there.

## 1. Mandatory Rule-Change & Exception Notice
Whenever you modify any governance file (`AGENTS.md`, `docs/CONSISTENCY_GUARD.md`, `docs/EXCEPTIONS.md`, `docs/DESIGN.md`, `docs/PRODUCT_SPEC.md` when present, `.agents/skills/git-release-workflow/SKILL.md`), announce it explicitly at the **top** of your reply:
- **`[RULE UPDATED]`** `<file path>` — one-line summary of the general rule changed.
- **`[EXCEPTION RECORDED]`** `<ID in docs/EXCEPTIONS.md>` — scope, bypassed rule, and confirmation that it must never be reverted automatically.
  - Also append the **NotebookLM Reminder** for `docs/EXCEPTIONS.md` defined in Section 5 (with the clickable local file path).

## 2. Token Efficiency & Focus
- **Targeted reading:** Never scan the entire repository. Start from `PROJECT_MAP.md` (≤ 120 lines) and read only the files strictly relevant to the current task.
- **Surgical edits:** Use targeted patches/diffs instead of rewriting whole files when only a few lines change.
- **Concise output:** Report only the essential summary (modified files, what changed, any errors). Do not dump whole files or verbose logs unless explicitly asked.

## 3. Architecture, Design System & Living Asset Propagation
When the project includes a UI or packaged brand assets:
- Keep presentation/UI (`theme/`, `assets/`, `ui/`) cleanly separated from business logic and backend modules.
- Zero hardcoded colors, fonts, or spacings in UI components: always use CSS tokens from `theme/tokens.css`.
- Follow **`docs/DESIGN.md`** (`Asset Registry & Propagation Map`):
  - Generate graphic assets inside `assets/brand/source/` based on the user's descriptions/models.
  - Whenever an icon, logo, font, or color token changes, propagate the change to all linked targets (UI, favicon, executable spec, installer/setup icon, macOS/Linux packaging) via `scripts/sync_assets.py`.
  - Keep `assets/board/design-board.html` updated whenever tokens, fonts, icons, or logos change.
  - Never overwrite assets explicitly marked as **protected/approved** in `docs/DESIGN.md` without confirmation.

## 4. Language & Naming Discipline
- Write all code, comments, docstrings, technical logs, commit messages, tags, and changelog notes in **English**.
- Keep public documentation bilingual when applicable: `README.md` (English default) and `README_ITA.md` (Italian companion), following **`docs/README_TEMPLATE.md`**.
- Respond to the user in the language they used.
- Keep `version.json` as the single source of truth for version and channel.

## 5. Mandatory State & Snapshot Sync
- Keep **two manually maintained living files** in sync: `PROJECT_MAP.md` (structure, ≤ 120 lines — update only when files/folders change) and `docs/ROADMAP.md` (checkboxes and `Session Log` — update after every completed task or architectural decision).
- `docs/PROJECT_SNAPSHOT.md` is a **generated** file: refresh it via `scripts/generate_snapshot.py` before every `git commit`, release, or milestone (or automatically via Git hook), and stage it in the same commit. Do not rewrite it by hand after trivial edits.
- **Mandatory NotebookLM Reminder:** **every time** you regenerate/update `docs/PROJECT_SNAPSHOT.md` (after a significant uncommitted change or during a local, beta, or stable `git commit`) **or** add/update an entry in `docs/EXCEPTIONS.md`, append a single, clearly visible final line per updated file (avoiding duplicates if multiple steps happened in the same turn), including the clickable local file path (`file:///...`):
  - **NotebookLM Reminder (`PROJECT_SNAPSHOT`):** `docs/PROJECT_SNAPSHOT.md è stato aggiornato — ricordati di sostituirlo manualmente nel NotebookLM del progetto.` (`file:///<abs-path>/docs/PROJECT_SNAPSHOT.md`)
  - **NotebookLM Reminder (`EXCEPTIONS`):** `docs/EXCEPTIONS.md è stato aggiornato — ricordati di sostituirlo manualmente nel NotebookLM del progetto.` (`file:///<abs-path>/docs/EXCEPTIONS.md`)

## 6. Status / Resume Trigger (Read-Only)
Whenever the user asks about project status, progress, open issues, or resuming work:
- Do **not** modify any file.
- Inspect `docs/PROJECT_SNAPSHOT.md`, `docs/ROADMAP.md`, `PROJECT_MAP.md`, `version.json`, and `git status`.
- Summarize current phase, branch/commit status, open issues, next steps, and re-propose the first open `[ ]` Wizard choice.

## 7. Git & Release Workflow
Use **`.agents/skills/git-release-workflow/SKILL.md`** as the single source of truth for all Git status checks, commits, pushes, beta pre-releases, stable releases, hotfixes, and post-edit commit prompts.
