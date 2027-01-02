# AGENTS.md — notes for coding agents

## Standing rule: keep docs current

**Update `README.md` and this `AGENTS.md` in the same change as any code, data, or workflow modification — never leave them stale.** If a change alters features, file layout, data formats, or deployment, both docs must reflect it before the task is considered done.

## What this project is

A one-page calendar webapp with a German interface that shows, for any date, the namedays (Namenstage) of that date, one quote from a curated pool, and one picture (e.g. a bird) with attribution. `index.html` is the entire app: markup, CSS, vanilla JS — no frameworks, no package manager, no build pipeline. The data lives in `data/` and is fetched at runtime.

**Authoritative app spec**: `references/app.md` (architecture, behavior, data flow, URL state, deployment) and `references/app-ui.md` (visual design, tokens, print rules, exact UI strings); data formats: `references/namedays.md`, `references/quotes.md` and `references/pictures.md`. An agent should be able to rebuild the app from these specs alone.

## Hard constraints

1. **The app fetches `data/` at runtime.** The GitHub Pages workflow (`.github/workflows/pages.yml`) stages `index.html` and `data/` — keep both in sync: a new data file must be reachable under `data/` and registered where the app reads it (quote collections: `QUOTE_FILES` in `index.html`; picture collections: `PICTURE_FILES`). Don't re-introduce data embedding; don't add external runtime dependencies beyond the Google Fonts stylesheet already linked. (What exactly gets published: see `references/app.md`, Deployment.)
2. **Namedays data format** (curation rules: `references/namedays.md`): object keyed by `MM-DD`; each value an array of `{ "name", "country": "DE"|"HU", "url" }`. Every name needs a direct, working, language-matched Wikipedia link (DE names → de.wikipedia.org, HU names → hu.wikipedia.org); no redirect/search pages, no extra commentary fields. Covers all 366 dates including `02-29`.
3. **Quotes data format** (rules: `references/quotes.md`): one markdown file per collection — YAML frontmatter with a single `category:` key, then one quote per `---`-separated snippet. German quotes in „…" marks, verifiable attributions only, no duplicates (normalised similarity ≥ 0.90 counts as duplicate).
4. **Pictures data format** (rules: `references/pictures.md`): one JSON file per category in `data/pictures/` — `{ "category", "pictures": [{ "url", "attribution": { "author", "license", "license_url"?, "source" }, "descriptions": { "de", "hu" }, "references": { "de", "hu"|null } }] }`. Every picture needs an `attribution` (the images are under free licenses that require credit) and it must be shown in the UI. Descriptions and references are indexed by language; descriptions are very short (for bird pictures, the bird's name), and the `de` description is the image's alt text and is shown as a caption below the picture.
5. **Local development needs an HTTP server** (`python3 -m http.server`): `file://` won't work, because fetch is blocked there.

## Conventions (standing decisions — don't revert without the user asking)

- **UI language is German** (`<html lang="de">`): every interface string and date is German; dates go through `Intl.DateTimeFormat('de-DE', …)` formatters (day-first with ordinals: "1. Januar", "28. Dez. 2026 – 3. Jan. 2027"). No English UI strings, no hand-rolled date formats. Weeks start on Monday.
- **No country UI**: no flags, country labels/codes, or country filter anywhere. The nameday `country` field stays in the data but is never rendered. All names of a day are shown as one comma-separated list — no truncation, no "+N more".
- **No brand/wordmark heading, no footer**: the header carries only the view switcher, nav controls and the period label (the `<title>` stays).
- **The quote is deterministic per date** (day-number cycling through the pool) — never random per load. The banner quotes the anchor day (day view), the week's first day = Monday (week view), or day 1 of the shown month (month view).
- **The picture is deterministic per date** (same day-number cycling) and its **attribution (author + license) must always be shown** under the picture — the images are under free licenses that require credit. The picture banner is hidden in print.
- **App state is bookmarkable**: view + anchor date sync to the URL query string on every render (`?view=…&date=YYYY-MM-DD`, `URLSearchParams`, only non-default values, `history.replaceState`) and take precedence over `localStorage` (`nd.view`) on load. Keep both paths working when touching state handling.
- **Print styles** (`@media print`): hide `.nav`, `.top-controls` and the `.picture` banner; keep the period label, the quote and the calendar; today indicators use border outlines there, because background fills don't print. Make any new indicator print-safe the same way.
- Keyboard shortcuts: `←`/`→` prev/next period; `H` heute; `T`/`D`/`1` Tag; `W`/`2` Woche; `M`/`3` Monat.
- Styling: design tokens are CSS custom properties in `:root` (full list in `references/app-ui.md`). Keep it dependency-free vanilla JS/CSS in the single file; match the existing code style (IIFE, small render functions per view).

## Verifying changes

- Data checks: `data/namedays.json` has 366 keys; every file listed in `QUOTE_FILES` parses (frontmatter + `---` snippets) — the pool is currently 223 quotes across 5 collections; every file listed in `PICTURE_FILES` parses (JSON with a `pictures[]` array) — currently 9 birds in `birds.json`.
- After any app or data change, serve the folder (`python3 -m http.server`) and exercise: all three views, zurück/weiter/Heute, a deep link (e.g. `?view=day&date=2027-03-15`), a month boundary (e.g. Jan 31 → Feb), the daily-quote behaviour (same date → same quote after reload; month view shows day 1's quote; week view shows Monday's), the daily-picture behaviour (same date → same picture after reload; attribution shown under the picture), and the no-data failure path — before calling it done.