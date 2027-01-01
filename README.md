# Kalender — Nameday Calendar

A one-page calendar webapp for Germany and Hungary that shows name days (Namenstage / névnapok) alongside day, week and month views. No build step, no dependencies — a single self-contained `index.html`. **The interface is in German** (`de-DE`): labels and dates are German, and dates use the German day-first convention with ordinals (e.g. „1. Januar", „28. Dez. 2026 – 3. Jan. 2027").

## Features

- **Three views** — Tag (day), Woche (week, Monday start) and Monat (month), with zurück/weiter/Heute navigation.
- **Name days on every date** — full year of namedays, all names of a day shown as a comma-separated list, every name linked to its language-matched Wikipedia article.
- **No country UI** — no flags, country labels or country filter; names are shown plainly, mixed together.
- **Bookmarkable state** — view and anchor date live in the URL query string (`?view=day&date=2027-01-01`, URL-encoded via `URLSearchParams`); `localStorage` is only the fallback for bare visits.
- **Keyboard shortcuts** — `←`/`→` navigate periods, `H` jumps to today (Heute), `T`/`D`, `W`, `M` (or `1`/`2`/`3`) switch views (Tag/Woche/Monat).
- **Print-friendly** — printing (⌘/Ctrl+P) omits the nav buttons and view selectors, keeps the period label and the calendar, and marks today with an outline (backgrounds don't print).
- **Responsive** — the week view stacks on narrow screens; works down to phone width.

## Running locally

Open `index.html` directly in a browser, or serve the folder:

```sh
python3 -m http.server 8000
# then visit http://localhost:8000
```

## Data

- `data/namedays.json` is the source of truth: an object keyed by `MM-DD`, each value an array of `{ name, country ("DE"|"HU"), url }` entries covering all 366 dates (incl. 02-29). Curation rules live in `references/namedays.md`. The `country` field is kept in the data but deliberately **not rendered** in the UI (see AGENTS.md).
- The deployed page must stay self-contained (the GitHub Pages workflow stages `index.html` only), so the JSON is **embedded** into `index.html` between `/* NAMEDAY-DATA:BEGIN */` and `/* NAMEDAY-DATA:END */` markers.
- After changing `data/namedays.json`, regenerate the embed and commit the result:

```sh
python3 scripts/build.py
```

## Deployment

Pushes to `main` deploy via `.github/workflows/pages.yml` (GitHub Pages, `index.html` only).

## Project layout

```
index.html            the whole app (markup, styles, logic, embedded data)
data/namedays.json    source-of-truth nameday data (MM-DD keyed)
scripts/build.py      embeds data/namedays.json into index.html
references/namedays.md  data curation rules
.github/workflows/pages.yml  GitHub Pages deploy
```