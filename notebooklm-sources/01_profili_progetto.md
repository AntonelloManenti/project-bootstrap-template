# Profili di Progetto e Wizard di Avvio (`01_profili_progetto.md`)

> Riferimento usato da Gemini quando nasce un nuovo progetto dal template GitHub `project-bootstrap-template`.
> Serve solo a guidare la discussione iniziale e a compilare il primo prompt su misura per Antigravity (senza ricreare `AGENTS.md`, `CONSISTENCY_GUARD.md`, `EXCEPTIONS.md`, `git-release-workflow` o gli script).

## 1. Profili disponibili (`S01`)

| Profilo | Tipo di progetto | Vincoli principali da attivare |
| :--- | :--- | :--- |
| **A — Prototipo / PoC locale** | Script, CLI, API, utility, esperimenti rapidi | Minima struttura, zero burocrazia, priorità alla velocità di validazione e test locale (salta `S02` se non c'è UI/brand). |
| **B — App Locale / Desktop cross-platform** | Tool personali, desktop `win32`/`darwin`/`linux` | Target leggero (`pathlib.Path`), basso consumo RAM/CPU, packaging installer/DMG, icone distinte Stabile/Beta, updater per canale. |
| **C — Software / SaaS per la PA** | Applicazioni per la Pubblica Amministrazione | Requisiti CAD/AgID/GDPR, DPIA, `audit_log` append-only, sessioni lato server < 5 min, RBAC/SSO istituzionale, accessibilità WCAG AA (L. 4/2004 / UNI EN 301549), `publiccode.yml`. |
| **D — Altro / Ibrido** | Web app, API, tool misti | Combinazione personalizzata definita col Wizard. |

## 2. Scelte da definire nel primo prompt di avvio
Quando il progetto viene impostato, il primo prompt per Antigravity compila:
1. **`docs/ROADMAP.md` + `PROJECT_MAP.md`**: i due soli file viventi mantenuti a mano — `ROADMAP.md` (scheda progetto, profilo `S01`, checkbox e `Session Log`) e `PROJECT_MAP.md` (struttura reale, ≤ 120 righe).
2. **`docs/PRODUCT_SPEC.md`** *(opzionale, da creare se previsto dal profilo — non è presente nel template vuoto)*: obiettivo, perimetro MVP, utenti target, architettura modulare, vincoli tecnici.
3. **`docs/DESIGN.md` + `theme/tokens.css` + `assets/board/design-board.html`** *(solo se il progetto include una UI o asset brand/installer)*: identità visiva, palette, font, eventuali asset protetti e mappa di propagazione `scripts/sync_assets.py`.
4. **`version.json`**: versione iniziale (`0.1.0-alpha.1` o `0.1.0-beta.1`) e canale (`dev` / `beta`), come sorgente unica di versione e canale (eventuali deroghe vanno registrate in `docs/EXCEPTIONS.md`).
5. **Stack iniziale minimo**: solo i file base dello stack concordato (es. `README.md`, `.env.example`, `docker-compose.yml` per PA o shell base per app locale).

## 3. Regola operativa per i nuovi progetti
- Prima di lanciare qualsiasi sviluppo su un nuovo progetto: verifica che **`S01` (Profilo)** sia confermato (e **`S02` — Identità visiva & Design System** solo se c'è UI o packaging brand).
- Sui progetti derivati lavora su **`dev`** e usa **`main`** solo per release stabili o hotfix (eventuali eccezioni per repo senza branch beta vanno registrate in `docs/EXCEPTIONS.md`).
- Ad ogni avanzamento significativo, commit, milestone o release, **sostituisci** `docs/PROJECT_SNAPSHOT.md` nel notebook clonato del singolo progetto con il file reale rigenerato da `scripts/generate_snapshot.py`.
