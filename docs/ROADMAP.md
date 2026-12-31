# Roadmap & Session Log (`ROADMAP.md`)

## Scheda Progetto
- **Nome progetto:** _TBD_
- **Repository:** `project-bootstrap-template`
- **Versione corrente:** Vedi `version.json`
- **Canale attivo:** `dev`
- **Obiettivo principale:** _TBD_

## S01 — Profilo progetto
Selezionare il profilo iniziale del progetto:
- [ ] **A — Prototipo:** sperimentazione rapida, UI essenziale, iterazioni brevi.
- [ ] **B — App Locale:** applicazione desktop/locale con packaging, icone e installer.
- [ ] **C — PA:** applicazione o workflow conformi a requisiti della Pubblica Amministrazione (accessibilità, audit, documentazione).
- [ ] **D — Altro / Ibrido:** configurazione personalizzata _(specificare)_.

## S02 — Identità visiva & Design System
- [ ] Definire palette, tipografia, raggi e spaziature in `theme/tokens.css`.
- [ ] Creare/importare gli asset master in `assets/brand/source/`.
- [ ] Aggiornare il registro asset in `docs/DESIGN.md` (`Asset Registry & Propagation Map`).
- [ ] Eseguire `scripts/sync_assets.py` per propagare icone e favicon.
- [ ] Aggiornare `assets/board/design-board.html` con i nuovi token e asset.

## Registro stato sessioni
| Data | Branch | Sommario | Prossimo Step |
| :--- | :--- | :--- | :--- |
| 2026-12-30 | `main` | Bootstrap struttura fissa della repository template. | Completare `S01 — Profilo progetto`. |
| 2026-12-31 | `main` | Governance refinements: fast path in `CONSISTENCY_GUARD.md`, conditional UI rules, multi-agent mirror note, living-file separation (`PROJECT_MAP.md` + `ROADMAP.md` manual; `PROJECT_SNAPSHOT.md` generated), typo fix in `AGENTS.md`. | Completare `S01 — Profilo progetto`. |
| 2026-12-31 | `main` | Extended NotebookLM Reminder in `AGENTS.md` to cover `docs/EXCEPTIONS.md` updates and include clickable local `file:///` paths. | Propagare questa micro-modifica agli altri 3 progetti quando comodo. |
| 2026-12-31 | `main` | Added `notebooklm-sources/` (external Gemini/NotebookLM template files) clearly separated from project files. | Completare `S01 — Profilo progetto` quando si avvia un nuovo progetto. |
| 2026-12-31 | `main` | Added `docs/README_TEMPLATE.md` and release sync rule for `CHANGELOG.md`, `README.md` (EN default), and `README_ITA.md` (IT) in `SKILL.md` §2.1, `AGENTS.md` §4, and `docs/DESIGN.md`. | Completare `S01 — Profilo progetto` quando si avvia un nuovo progetto. |
| 2026-12-31 | `main` | Unified all brand masters under `assets/brand/source/` (moved `site-logo.png`, tracked `readme-hero.png` in `scripts/sync_assets.py`), and explicitly added Setup/Installer Wizard icon targets in `docs/DESIGN.md`. | Template ready for cloning into new projects. |
