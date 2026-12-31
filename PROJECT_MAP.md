# Project Map (`PROJECT_MAP.md`)

> Compact entry-point map (≤ 120 lines). Start here instead of scanning the entire repository.

```text
project-bootstrap-template/
├── AGENTS.md                                  # Universal always-on AI operating rules
├── PROJECT_MAP.md                             # This file (compact repository map)
├── CHANGELOG.md                               # English changelog for releases
├── version.json                               # Single source of truth for version & channel
├── .gitignore                                 # Standard ignore rules
├── .agents/
│   └── skills/
│       └── git-release-workflow/
│           └── SKILL.md                       # Single source of truth for Git & release flow
├── docs/
│   ├── CONSISTENCY_GUARD.md                   # Two-level cross-check & prompt critique gate
│   ├── DESIGN.md                              # Asset Registry, propagation map & protected assets
│   ├── EXCEPTIONS.md                          # Explicit one-off exceptions (never auto-revert)
│   ├── PROJECT_SNAPSHOT.md                    # Operational state snapshot (auto-synced pre-commit)
│   ├── README_TEMPLATE.md                     # Bilingual README.md / README_ITA.md starter schema
│   └── ROADMAP.md                             # Project card, S01/S02 wizard & session log
├── scripts/
│   ├── generate_snapshot.py                   # Stdlib script to refresh docs/PROJECT_SNAPSHOT.md
│   └── sync_assets.py                         # Cross-platform asset propagation skeleton
├── notebooklm-sources/                        # External Gemini/NotebookLM sources (NOT part of app code)
│   ├── 00_regola_operativa_ferrea.md          # Gemini collaboration & 4-phase prompting rule
│   └── 01_profili_progetto.md                 # Project profiles (S01) & startup wizard for new repos
├── theme/
│   └── tokens.css                             # Single source of truth for CSS design tokens
└── assets/
    ├── board/
    │   └── design-board.html                  # Living HTML preview board for tokens & assets
    ├── brand/
    │   ├── source/
    │   │   └── .gitkeep                       # Master graphic assets (source of truth)
    │   └── generated/
    │       └── .gitkeep                       # Generated icons, favicons & packaging outputs
    └── icons/
        └── .gitkeep                           # UI icons
```

## Quick Links
- **Primary Guard:** `docs/CONSISTENCY_GUARD.md`
- **Git / Release Skill:** `.agents/skills/git-release-workflow/SKILL.md`
- **State Snapshot:** `docs/PROJECT_SNAPSHOT.md`
- **Roadmap & Log:** `docs/ROADMAP.md`
- **Design Registry:** `docs/DESIGN.md`
- **Exceptions Log:** `docs/EXCEPTIONS.md`
