# Design System & Asset Registry (`DESIGN.md`)

> Single source of truth for visual tokens, brand assets, propagation targets, and protected/approved files.

## Design Tokens
- All colors, fonts, border radii, shadows, and spacing scales **must** be defined in `theme/tokens.css`.
- UI components must never contain hardcoded colors, fonts, or spacing values.
- Living preview board: `assets/board/design-board.html`.

## Asset Registry & Propagation Map

| Source Asset | Purpose | Generated Targets | Sync Script / Tool | Status |
| :--- | :--- | :--- | :--- | :--- |
| `theme/tokens.css` | Global CSS design tokens (colors, fonts, radii, spacing) | UI stylesheets, `assets/board/design-board.html` | Direct import | Draft |
| `assets/brand/source/app-icon-master.png` | Master application icon (stable channel) | `assets/brand/generated/` (`.ico`, `.icns`, favicons, executable spec, Setup/Installer Wizard icon & sidebar image) | `scripts/sync_assets.py` | Missing |
| `assets/brand/source/app-icon-beta-master.png` | Master application icon (beta channel) | `assets/brand/generated/` (beta `.ico`, `.icns`, favicons, beta Setup/Installer Wizard icon & sidebar image) | `scripts/sync_assets.py` | Missing |
| `assets/brand/source/site-logo.png` | Primary brand / site logo | UI header, docs, `assets/board/design-board.html` | Manual / `scripts/sync_assets.py` | Missing |
| `assets/brand/source/readme-hero.png` | Single-slide README presentation banner (full width) | `README.md`, `README_ITA.md` | Manual (see `docs/README_TEMPLATE.md`) | Missing |

## Protected / Approved Assets
> Assets listed here **must not** be overwritten or regenerated without explicit user confirmation.

- _No assets marked as protected/approved yet._
