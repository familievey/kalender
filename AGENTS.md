# AGENTS.md — notes for coding agents

## Standing rule: keep docs current

**Update `README.md` and this `AGENTS.md` in the same change as any code, data, or workflow modification — never leave them stale.** If a change alters features, file layout, data format, build steps, or deployment, both docs must reflect it before the task is considered done.

## What this project is

A one-page nameday calendar webapp (Germany + Hungary). `index.html` is the entire app: markup, CSS, vanilla JS, and the nameday data embedded as a JSON object. No frameworks, no package manager, no build pipeline.

## Hard constraints

1. **`index.html` must stay self-contained.** The GitHub Pages workflow (`.github/workflows/pages.yml`) stages `index.html` only — anything fetched at runtime from the repo (e.g. `data/namedays.json`) will 404 in production. Do not add external runtime dependencies beyond the Google Fonts stylesheet already linked.
2. **Data flow is one-way:** `data/namedays.json` → `scripts/build.py` → embedded block in `index.html` (between the `/* NAMEDAY-DATA:BEGIN */` and `/* NAMEDAY-DATA:END */` markers). Never hand-edit the embedded block, and never edit `data/namedays.json` without re-running `python3 scripts/build.py` and committing the regenerated `index.html`.
3. **Data format** (see `references/namedays.md` for curation rules): object keyed by `MM-DD`; each value an array of `{ "name", "country": "DE"|"HU", "url" }`. Every name needs a direct, working, language-matched Wikipedia link (DE names → de.wikipedia.org, HU names → hu.wikipedia.org); no redirect/search pages, no extra commentary fields. Covers all 366 dates including `02-29`.

## Conventions

- **UI language is German** (user decision, 2027-01-01; `<html lang="de">`): all interface strings are German (Tag/Woche/Monat, Heute, Zurück/Weiter, "Namenstag(e)"). Dates go through the `de-DE` `Intl.DateTimeFormat` formatters (`fMonthYear`, `fDayMonth`, `fDayMonthShort`, `fFullDate`) — day-first with ordinals ("1. Januar", "28. Dez. 2026 – 3. Jan. 2027"). Don't add English UI strings or hand-rolled date formats. Weeks start on Monday.
- **No brand/wordmark heading in the UI** (user decision, 2027-01-01): the header carries only the view switcher, nav controls and the period label. The `<title>` tag stays (browser tab/bookmarks).
- **Print styles** (`@media print`): hide `.nav` and `.top-controls`, keep `.period` and the calendar; today indicators use border outlines there, because background fills don't print. Make any new view/today indicator print-safe the same way.
- **No country UI (user decision, 2027-01-01):** no flags, country labels, country codes or country filter anywhere in the interface. The `country` field stays in the data (format requirement) but must not be rendered. All names of a day are shown as one comma-separated list — no truncation, no "+N more". Do not re-add country markings without the user asking.
- App state (view, anchor date) is bookmarkable: it is synced to the URL query string on every render (`?view=…&date=YYYY-MM-DD`, encoded with `URLSearchParams`, only non-default values included) and read back on load, where it takes precedence over `localStorage` (`nd.view`). Keep both paths working when touching state handling.
- Keyboard shortcuts: `←`/`→` prev/next period, `H` heute (today), `T`/`D`, `W`, `M` or `1`/`2`/`3` switch view (Tag/Woche/Monat).
- Styling: design tokens are CSS custom properties in `:root` (`--paper`, `--ink`, `--accent`, `--font-display`, `--font-ui`, …).
- Keep it dependency-free vanilla JS/CSS in the single file; match the existing code style (IIFE, small render functions per view).

## Verifying changes

- Quick check: `python3 -c "import json; d=json.load(open('data/namedays.json')); print(len(d))"` → 366.
- After any app or data change, open `index.html` in a browser and exercise all three views, zurück/weiter/Heute, a deep link (e.g. `?view=day&date=2027-03-15`), and a month boundary (e.g. Jan 31 → Feb) before calling it done.