# Kalender — App Specification

Complete specification of the calendar webapp. An agent should be able to rebuild the app from this document plus `references/app-ui.md` (visual design) and `references/namedays.md` / `references/quotes.md` (data formats) — without reading the existing code.

## What it is

A one-page calendar webapp with a German interface that shows, for any day: the **namedays** of that date (linked to Wikipedia), one **quote** from a curated pool, and one **picture** (from the bird and landscape collections) with its attribution. Three views (day/week/month), bookmarkable URLs, print-friendly.

## Hard constraints (standing decisions — do not revert without the user asking)

- **German UI** (`<html lang="de">`): every user-visible string and every date is German (`de-DE`), day-first with ordinals („1. Januar", „28. Dez. 2026 – 3. Jan. 2027"). Dates go through `Intl.DateTimeFormat('de-DE', …)`, never hand-built word order.
- **No country UI**: no flags, country labels/codes, or country filter anywhere. The nameday data's `country` field exists but must never be rendered.
- **No wordmark/brand heading, no footer**: the header carries only the view switcher, nav controls and the period label.
- **All names of a day shown** as one comma-separated list — no truncation, no „+N more".
- **State bookmarkable**: view + anchor date live in the URL query string; `localStorage` is only a fallback for bare visits.
- **Quote is deterministic per date** — not random per page load.
- **Picture is deterministic per date** (same day-number cycling as the quote) and its **attribution (author + license) is always shown** — the images are under free licenses that require credit.
- **Print omits navigation, controls and the picture banner** (see app-ui.md).

## Architecture

- **One file, no build step, no dependencies**: `index.html` contains markup, all CSS, and all JS (a single IIFE, vanilla, no frameworks, no package manager). Only external resource: the Google Fonts stylesheet.
- **Data is fetched at runtime** from the published `data/` directory (nothing embedded). Consequence: the app must be served over HTTP — `file://` will not work (fetch is blocked). Local dev: `python3 -m http.server`.
- **Deployment**: GitHub Pages via `.github/workflows/pages.yml` — on push to `main`: checkout → generate the data manifest (`python3 scripts/generate_manifest.py`) → stage (`cp index.html _site/ && cp -r data _site/data`) → configure-pages → upload-pages-artifact → deploy-pages. **Only `index.html` and `data/` (including its subdirectories) are published.** Staging is an explicit-copy allowlist: repo files outside that list (docs, specs, `scripts/`) must never end up in the artifact — keep it that way when adding files. The generated `data/manifest.json` lives inside `data/`, so it is published (the app needs it).

### File layout

```
index.html                          the whole app
data/namedays.json                  nameday data (format: references/namedays.md)
data/quotes/*.md                    quote collections (format: references/quotes.md)
data/pictures/*.json                picture collections (format: references/pictures.md)
data/manifest.json                  build-time list of quote + picture files (generated — don't hand-edit)
scripts/generate_manifest.py        regenerates data/manifest.json (run by the workflow + locally)
references/                         specs (this file, app-ui.md, namedays.md, quotes.md, pictures.md)
.github/workflows/pages.yml         Pages deploy (generates manifest; stages index.html + data/)
```

## Data loading (on boot)

1. `fetch('data/namedays.json')` → `DATA` (object keyed `MM-DD`). On failure: the view area shows „Kalenderdaten konnten nicht geladen werden.“ and no calendar renders; the quote and picture banners still show.
2. `fetch('data/manifest.json')` → `{ quotes: [...filenames], pictures: [...filenames] }`. The manifest is generated at build time by `scripts/generate_manifest.py` (the Pages workflow runs it before staging; run it locally after adding/removing a collection). It lists every `.md` in `data/quotes/` and every `.json` in `data/pictures/`, so adding a collection needs no code change. If the manifest fails to load, the quote/picture pools stay empty (the calendar still works).
3. Quotes: each filename in `manifest.quotes` is fetched (`data/quotes/<file>`, URL-encoded), then parsed:
   - frontmatter: the block between the opening and closing `---` lines is read as `key: value` pairs (key order irrelevant; unknown keys ignored) → `category` and `language`. The filename is never parsed for metadata.
   - body: split on the `---` thematic-break lines, trim, drop empties → one quote per snippet → `{category, language, text}`.
   - Files are loaded with `Promise.allSettled`; a missing/broken file is skipped with a `console.warn` — the rest of the pool still works.
4. Pictures: each filename in `manifest.pictures` is fetched (`data/pictures/<file>`, URL-encoded) and parsed as JSON `{category, pictures: [...]}`; the `pictures` arrays merge into one pool. Loaded with `Promise.allSettled`; a missing/broken file is skipped with a `console.warn`. The combined pool is then shuffled with a fixed-seed integer LCG (Fisher-Yates) so the categories interleave instead of appearing one after the other — the shuffle is deterministic, so the same date still shows the same picture.
5. After loading: render the current view (which also updates the quote and picture banners).

## Views and navigation

- **Three views**: `day` / `week` / `month` (Tag / Woche / Monat), switched by a segmented control (top right) or keyboard.
- **Weeks start Monday** (ISO convention).
- **Month view**: 7-column grid; the shown month plus leading/trailing days of adjacent months (rendered dimmed); row count = weeks needed (4–6).
- **Week view**: 7 day columns for the Monday–Sunday week containing the anchor.
- **Day view**: one day, shown as a large date hero.
- **Navigation**: Zurück (‹) / Heute / Weiter (›). Period steps: day ±1 day; week ±7 days; month ±1 month **with the day clamped to the target month's length** (Jan 31 → Feb 28 in non-leap years, never Mar 3; leap-day key `02-29` resolves only in leap years).
- **Opening a day**: clicking/Enter/Space on a month cell or a week day-number jumps to the day view for that date.
- **Keyboard** (ignored with modifier keys or in form fields): `←`/`→` prev/next period; `H` today; `T`/`D`/`1` day view; `W`/`2` week view; `M`/`3` month view.

## Nameday rendering

- Lookup: `DATA['MM-DD']` (zero-padded) for the date; missing key → empty list.
- Day view hero: weekday name (Montag…Sonntag), large date via `Intl` `{day:'numeric', month:'long'}` („1. Januar"), meta line „<year> · <n> Namenstag/en" (singular „Namenstag" for n=1), and a „Heute" badge when the date is today.
- Month cells: day number + the day's names (comma-separated links, 11.5px). Week columns: names at 13px. Day view: names at 17px under a hairline.
- Every name is a link to its `url` (language-matched Wikipedia; see references/namedays.md). Names are plain text otherwise — no country information.
- Empty day: „Für diesen Tag sind keine Namenstage eingetragen."

## Quote banner (daily quote)

- Position: centered above the calendar (below the header), on every view; visible in print.
- **Deterministic per date**: `dayNumber = Math.floor(Date.UTC(y, m, d) / 86400000)` (from the local y/m/d — timezone-stable); quote = `QUOTES[((dayNumber % len) + len) % len]`. The same date always yields the same quote across reloads, timezones and devices; consecutive days never repeat until the pool cycles.
- **Which date the banner quotes** depends on the view: day → the anchor day; week → the week's first day (Monday); month → day 1 of the shown month. It updates on every navigation/render.
- Hidden entirely if the quote pool is empty.

## Picture banner (daily picture)

- Position: above the quote banner (below the header), centered, on every view; **hidden in print**.
- **Deterministic per date**: the same day-number cycling as the quote — `dayNumber = Math.floor(Date.UTC(y, m, d) / 86400000)`; picture = `PICTURES[((dayNumber % len) + len) % len]`. The same date always yields the same picture across reloads, timezones and devices.
- **Which date the banner shows** depends on the view, exactly like the quote: day → the anchor day; week → the week's first day (Monday); month → day 1 of the shown month.
- The picture links to its Wikipedia article (`references.de`, falling back to `references.hu`); the German description (`descriptions.de` — the bird's or place's name) is the image's `alt` text and is shown as a caption below the picture.
- **Under the picture**, a caption line: the bird/place name on the left, and the **attribution** on the right in small type — author (linked to the image's Commons `source` page) + license (linked to `license_url` when set — i.e. for lesser-known licenses; plain text for well-known CC/public-domain licenses). Required: the images are under free licenses that demand credit.
- Pictures are height-capped (`max-height: 560px; object-fit: cover; object-position: center`) so a portrait image can't dominate the page.
- Hidden entirely if the picture pool is empty.

## URL state (bookmarkable)

- Params: `view` (`day`|`week`|`month`; omitted when `month`) and `date` (`YYYY-MM-DD`; omitted when today). Encoded with `URLSearchParams`; only non-default values appear.
- **On load**: URL wins over `localStorage`; both validated before use (view ∈ set; date matches `/^\d{4}-\d{2}-\d{2}$/` and round-trips through `Date` — invalid values are ignored). `localStorage` key: `nd.view` (wrapped in try/catch for private modes).
- **On every render**: `history.replaceState` rewrites the query string to match state (no history entries). Unknown params are dropped.
- Example: `?view=day&date=2027-03-15`.

## Accessibility

- `lang="de"`; German `aria-label`s: controls („Kalenderansicht" group, „Zurück", „Weiter"), the calendar region („Kalender"), month cells („Freitag, 1. Januar 2027, 3 Namenstage" — full German date + name count), week day numbers („2. Januar öffnen").
- Day cells/numbers are `role="button" tabindex="0"` with Enter/Space activation.
- `:focus-visible` gets a 2px accent outline; `prefers-reduced-motion` disables transitions.

## Fonts

- Google Fonts: **Fraunces** (`opsz,wght@9..144,500;9..144,600`) for display text, **Instrument Sans** (`wght@400;500;600`) for UI text; `display=swap`, named fallback stacks (see app-ui.md). No other external resources.

## Verification checklist (for rebuilds)

- All three views render; month grid shows adjacent-month days dimmed; today highlighted.
- Month-end clamping (Jan 31 → Feb 28/29), leap day (2028-02-29) resolves.
- Deep links restore view + date; URL is rewritten on navigation; invalid params ignored.
- Quote: same date → same quote after reload; month view shows day-1 quote; week view shows Monday's quote; 8 consecutive days → 8 distinct quotes.
- Picture: same date → same picture after reload; month view shows day-1 picture; week view shows Monday's; picture links to Wikipedia; attribution (author + license) shows under the picture, right-aligned to its edge; categories interleave (no long same-category runs).
- Nameday fetch failure shows the error message; a missing quote/picture file is skipped silently.
- Print output: period label + quote + calendar present; nav/controls and the picture banner absent; today marked with an outline.
- Narrow viewport (390px): header wraps, week stacks, no horizontal overflow (long words wrap — `overflow-wrap: anywhere` on text containers).