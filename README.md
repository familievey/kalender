# Kalender

A one-page calendar webapp for Germany and Hungary that shows name days (Namenstage / névnapok) alongside day, week and month views. No build step, no dependencies — `index.html` plus the `data/` directory it fetches at runtime. **The interface is in German** (`de-DE`): labels and dates are German, and dates use the German day-first convention with ordinals (e.g. „1. Januar", „28. Dez. 2026 – 3. Jan. 2027").

## Features

- **Three views** — Tag (day), Woche (week, Monday start) and Monat (month), with zurück/weiter/Heute navigation.
- **Name days on every date** — full year of namedays, all names of a day shown as a comma-separated list, every name linked to its language-matched Wikipedia article.
- **No country UI** — no flags, country labels or country filter; names are shown plainly, mixed together.
- **Bookmarkable state** — view and anchor date live in the URL query string (`?view=day&date=2027-01-01`, URL-encoded via `URLSearchParams`); `localStorage` is only the fallback for bare visits.
- **Keyboard shortcuts** — `←`/`→` navigate periods, `H` jumps to today (Heute), `T`/`D`, `W`, `M` (or `1`/`2`/`3`) switch views (Tag/Woche/Monat).
- **Print-friendly** — printing (⌘/Ctrl+P) omits the nav buttons, view selectors and the picture banner, keeps the period label, the quote and the calendar, and marks today with an outline (backgrounds don't print).
- **Daily quote banner** — one quote above the calendar, deterministic per date (the same date always shows the same quote, stable across reloads): day view shows the anchor day's quote, week view the week's first day (Monday), month view day 1 of the shown month. Day numbers cycle through the `data/quotes/` pool (Achtsamkeit, Humor, Motivation, Wissenschaft, Zen and Tao), so the quote changes every day.
- **Daily picture banner** — one picture (from the bird and landscape collections) above the quote, deterministic per date (same date always shows the same picture; the categories are shuffled together so they don't appear one after the other). Each picture links to its Wikipedia article and carries a caption below it — the bird's/place's name on the left (also used as the image's alt text) and its **attribution** (author + license) on the right — the images are from Wikimedia Commons under free licenses that require credit.
- **Responsive** — the week view stacks on narrow screens; works down to phone width.

## Running locally

The app fetches its data at runtime, so it must be served over HTTP (opening `index.html` via `file://` will not work):

```sh
python3 -m http.server 8000
# then visit http://localhost:8000
```

## Data

The app fetches everything from `data/` at runtime — no embedding, no build step. Edit the data files, push, done.

- `data/namedays.json` — nameday data: an object keyed by `MM-DD`, each value an array of `{ name, country ("DE"|"HU"), url }` entries covering all 366 dates (incl. 02-29). Curation rules live in `references/namedays.md`. The `country` field is kept in the data but deliberately **not rendered** in the UI (see AGENTS.md).
- `data/quotes/*.md` — quote collections (Achtsamkeit, Humor, Motivation, Wissenschaft, Zen and Tao; 223 quotes), fetched and parsed by the app at runtime. Each file: YAML frontmatter with `category:` and `language:` keys, filename `<slug>.<language>.md` (e.g. `zen-and-tao.de.md`), then each quote as a standalone snippet separated by `---` thematic breaks. **To add a collection, drop a `.md` file into `data/quotes/`** — it's picked up automatically via the build-time manifest (`data/manifest.json`). Shown as the daily quote banner above the calendar.
- `data/pictures/*.json` — picture collections (currently `birds.json`: 9 birds, and `landschaften.json`: 10 alpine landscapes — all photographed on Wikimedia Commons), fetched and parsed by the app at runtime. Each file: `{category, pictures: [...]}`; each picture has a `url`, an `attribution` (`author`, `license`, optional `license_url`, `source`), `descriptions` (`de`/`hu`) and `references` (Wikipedia links, `de`/`hu`). **To add a collection, drop a `.json` file into `data/pictures/`** — picked up automatically via the build-time manifest. The daily pool is shuffled (deterministic) so the categories interleave. Format and curation rules: `references/pictures.md`. Shown as the daily picture banner above the quote.

## Deployment

Pushes to `main` deploy via `.github/workflows/pages.yml` (GitHub Pages — generates the data manifest, then stages `index.html` and `data/`).

## Project layout

```
index.html            the whole app (markup, styles, logic; fetches data/ at runtime)
data/namedays.json    nameday data (MM-DD keyed)
data/quotes/*.md      quote collections (frontmatter + --- snippets)
data/pictures/*.json  picture collections (url + attribution + descriptions + references)
data/manifest.json    build-time list of quote + picture files (generated)
scripts/generate_manifest.py  regenerates data/manifest.json (build + local)
references/app.md       app specification (rebuild the app from scratch)
references/app-ui.md    UI/visual specification
references/namedays.md  nameday data curation rules
references/quotes.md    quotes file format + curation rules
references/pictures.md  picture file format + attribution rules
.github/workflows/pages.yml  GitHub Pages deploy (generates manifest; stages index.html + data/)
```