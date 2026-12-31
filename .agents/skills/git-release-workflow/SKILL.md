---
name: git-release-workflow
description: Single source of truth for Git status checks, commits, pushes, beta pre-releases, stable releases, hotfixes, and post-edit commit prompts.
---

# Git & Release Workflow (`git-release-workflow`)

## 1. Branch & Release Guardrails
- **`dev` branch:** Daily work, local commits, pushes, and beta pre-releases (`vX.Y.Z-beta.N`, `prerelease: true`, `make_latest: false`).
- **`main` branch:** Stable code and official releases only (`vX.Y.Z`, `Latest`).
- **Never commit directly to `main`** unless performing an explicit `hotfix`.
- **Never use `--force`** (push or delete).
- **Never stage temporary files, caches, build artifacts, or `.env` files.**

## 2. Mandatory Pre-Commit Snapshot Sync
Before every `git commit` (local, beta, or stable):
1. Run `python3 scripts/generate_snapshot.py`.
2. Stage `docs/PROJECT_SNAPSHOT.md` in the **same commit** as the other changes.

## 2.1 Mandatory Bilingual README & CHANGELOG Sync (Releases)
On every **beta pre-release (`dev`)** and every **stable release (`main`)**:
1. Update **`CHANGELOG.md`**, **`README.md`** (English default), and **`README_ITA.md`** (Italian counterpart) so version numbers, status badges, and Stable/Beta download tables stay synchronized across both branches.
2. Follow the exact section order and full-width vertical image rule in **`docs/README_TEMPLATE.md`** (ask the user to define any `TBD` items on first creation).
3. Stage `CHANGELOG.md`, `README.md`, and `README_ITA.md` in the release commit alongside `version.json` and `docs/PROJECT_SNAPSHOT.md`.

## 3. Language & Versioning Discipline
- Write all commit messages, Git tags, and changelog entries in **English**.
- Reply to the user in the **same language the user used**.
- Keep `version.json` as the single source of truth for version and channel.

## 4. Interactive Decisions (Mandatory Format)
Whenever asking the user to confirm a Git action (commit, push, beta release, stable release, hotfix, or branch switch), always present exactly 3 options:
1. `Sì`
2. `No`
3. `Altro`

## 5. Post-Edit Prompt & Proactive Reminders
- After **every file modification**, prompt the user to confirm whether to create a local commit on `dev` (`Sì` / `No` / `Altro`).
- Proactively remind the user when it is appropriate to:
  - Push local commits on `dev` to `origin/dev`.
  - Cut a beta pre-release (`vX.Y.Z-beta.N`).
  - Merge `dev` into `main` and publish a stable release (`vX.Y.Z`, `Latest`).

## 6. Mandatory 3-Line Final Summary
End every Git or release operation with this exact 3-line summary:
- **Branch & Commit:** `<branch>` @ `<short-hash>` (`<commit message or uncommitted>`)
- **Sync Status:** `<clean / dirty / ahead N / behind N>`
- **Next Step:** `<concise suggested next action>`
- If `docs/PROJECT_SNAPSHOT.md` was regenerated or updated in this workflow, append the **NotebookLM Reminder** line defined in `AGENTS.md` (section *Mandatory State & Snapshot Sync*).
