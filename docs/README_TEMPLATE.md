# Bilingual README Template (`README_TEMPLATE.md`)

> Single source of truth for the default `README.md` (English — default) and `README_ITA.md` (Italian — synchronized companion) schema across projects derived from `project-bootstrap-template`.
> Unless a project explicitly overrides this layout, follow this exact section order.

## First-Time Creation Gate
Before generating `README.md` and `README_ITA.md` for a new project, **ask the user to define every missing (`TBD`) item**:
1. Project title
2. Badges (in exact priority order): Languages → AI & tools → Operating systems → Status
3. Subtitle / punchy one-line tagline
4. Hero presentation banner brief (single-slide visual summary of the project — to be generated in `assets/brand/source/` and tracked in `docs/DESIGN.md`)
5. 1–2 screenshots to include (or confirm they are `TBD` until UI exists)
6. Distribution mode: executable/installer downloads (Stable + Beta) **or** quick-start / run commands
7. Key documentation links (`CHANGELOG.md`, license, guides, etc.)

## Strict Visual & Sync Rules
- **Default language:** `README.md` is English; `README_ITA.md` is the synchronized Italian counterpart.
- **Images always full-width and stacked vertically:** use `width="100%"` and place each image on its own block/line — **never** place screenshots or banners side-by-side.
- **Always in sync on releases:** update `CHANGELOG.md`, `README.md`, and `README_ITA.md` on every **beta pre-release (`dev`)** and every **stable release (`main`)**.

## Standard Section Order (`README.md` — English Default)

```markdown
# <Project Title>

<!-- Badges in strict priority order: 1) Languages, 2) AI & tools, 3) Operating systems, 4) Status -->
![Languages](<badge-url>) ![AI & Tools](<badge-url>) ![OS](<badge-url>) ![Status](<badge-url>)

**<Subtitle / punchy one-line tagline>**

**English** | [Italiano](README_ITA.md)

<!-- Single-slide promotional banner summarizing the project (to be created in assets/brand/source/) -->
<p align="center">
  <img src="assets/brand/source/readme-hero.png" alt="<Project Title> — overview banner" width="100%" />
</p>

## Screenshots

<!-- 1–2 screenshots stacked vertically at full width. NEVER side-by-side. -->
<p align="center">
  <img src="docs/reference/screenshot-1.png" alt="<Project Title> — main view" width="100%" />
</p>
<p align="center">
  <img src="docs/reference/screenshot-2.png" alt="<Project Title> — secondary view" width="100%" />
</p>

## Download / Quick Start

<!-- Option A: Distributable executables / installers -->
### Stable Release (`Latest` — `vX.Y.Z`)
| OS | Package | Download |
| :--- | :--- | :--- |
| Windows (x64) | Setup / Portable | [Download](<stable-win-url>) |
| macOS (arm64) | DMG / ZIP | [Download](<stable-mac-url>) |
| Linux (x64) | AppImage / DEB | [Download](<stable-linux-url>) |

### Beta Release (`Pre-release` — `vX.Y.Z-beta.N`)
| OS | Package | Download |
| :--- | :--- | :--- |
| Windows (x64) | Setup / Portable | [Download](<beta-win-url>) |
| macOS (arm64) | DMG / ZIP | [Download](<beta-mac-url>) |
| Linux (x64) | AppImage / DEB | [Download](<beta-linux-url>) |

<!-- Option B (if no binary release): replace tables with 2–3 copy-paste quick-start commands. -->

## Documentation
- [Changelog](CHANGELOG.md)
- [License](LICENSE)
- <Add project-specific guides/links>
```

## Mirror Note (`README_ITA.md`)
Use the exact same structure, badges, image order (`width="100%"`, stacked vertically), and release version tables translated into Italian, with the language switcher reversed:
```markdown
[English](README.md) | **Italiano**
```
