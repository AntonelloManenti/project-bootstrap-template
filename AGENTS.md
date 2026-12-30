# Project Rules (`AGENTS.md`)

> Universal, project-agnostic operating rules for AI coding agents (Antigravity, Codex, Claude Code, Cursor, Windsurf, Copilot).

## 0. Primary Guard (Non-Negotiable)
Before modifying any file, running mutating commands, or proposing architectural changes, strictly follow **`docs/CONSISTENCY_GUARD.md`** (targeted two-level cross-check, prompt critique gate, and skepticism on exceptions vs. general rule changes).

## 1. Mandatory Rule-Change & Exception Notice
Whenever you modify any governance file (`AGENTS.md`, `docs/CONSISTENCY_GUARD.md`, `docs/EXCEPTIONS.md`, `docs/DESIGN.md`, `docs/PRODUCT_SPEC.md`, `.agents/skills/git-release-workflow/SKILL.md`), announce it explicitly at the **top** of your reply:
- **`[RULE UPDATED]`** `<file path>` — one-line summary of the general rule changed.
- **`[EXCEPTION RECORDED]`** `<ID docs/EXCEPTIONS.md in>` — scope, bypassed rule, and confirmation that it must never be reverted automatically.

## 2. Token Efficiency & Focus
- **Targeted reading:** Never scan the entire repository. Start from `PROJECT_MAP.md` (≤ 120 lines) and read only the files strictly relevant to the current task.
- **Surgical edits:** Use targeted patches/diffs instead of rewriting whole files when only a few lines change.
- **Concise output:** Report only the essential summary (modified files, what changed, any errors). Do not dump whole files or verbose logs unless explicitly asked.

## 3. Architecture, Design System & Living Asset Propagation
- Keep presentation/UI (`theme/`, `assets/`, `ui/`) cleanly separated from business logic and backend modules.
- Zero hardcoded colors, fonts, or spacings in UI components: always use CSS tokens from `theme/tokens.css`.
- Follow **`docs/DESIGN.md`** (`Asset Registry & Propagation Map`):
  - Generate graphic assets inside `assets/brand/source/` based on the user's descriptions/models.
  - Whenever an icon, logo, font, or color token changes, propagate the change to all linked targets (UI, favicon, executable spec, installer/setup icon, macOS/Linux packaging) via `scripts/sync_assets.py`.
  - Keep `assets/board/design-board.html` updated whenever tokens, fonts, icons, or logos change.
  - Never overwrite assets explicitly marked as **protected/approved** in `docs/DESIGN.md` without confirmation.

## 4. Language & Naming Discipline
- Write all code, comments, docstrings, technical logs, commit messages, tags, and changelog notes in **English**.
- Respond to the user in the language they used.
- Keep `version.json` as the single source of truth for version and channel.

## 5. Mandatory State & Snapshot Sync
- After every completed task or architectural decision, immediately update `docs/ROADMAP.md` (checkboxes and `Session Log`) and update `PROJECT_MAP.md` (keeping it ≤ 120 lines) if files/folders changed.
- Before every `git commit`, run `scripts/generate_snapshot.py` and stage `docs/PROJECT_SNAPSHOT.md` in the same commit.
- **Mandatory NotebookLM Reminder:** **every time** you regenerate or update `docs/PROJECT_SNAPSHOT.md` (after a significant uncommitted change or during a local, beta, or stable `git commit`), append a single, clearly visible final line to your chat reply (avoiding duplicates if multiple consecutive steps happened in the same turn):
  - **NotebookLM Reminder:** `docs/PROJECT_SNAPSHOT.md è stato aggiornato — ricordati di ricaricarlo manualmente nel NotebookLM del progetto.`

## 6. Status / Resume Trigger (Read-Only)
Whenever the user asks about project status, progress, open issues, or resuming work:
- Do **not** modify any file.
- Inspect `docs/PROJECT_SNAPSHOT.md`, `docs/ROADMAP.md`, `PROJECT_MAP.md`, `version.json`, and `git status`.
- Summarize current phase, branch/commit status, open issues, next steps, and re-propose the first open `[ ]` Wizard choice.

## 7. Git & Release Workflow
Use **`.agents/skills/git-release-workflow/SKILL.md`** as the single source of truth for all Git status checks, commits, pushes, beta pre-releases, stable releases, hotfixes, and post-edit commit prompts.
