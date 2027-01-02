# Kalender — UI / Visual Specification

Visual design of the calendar webapp (companion to `references/app.md`, which covers behavior). Design language: quiet paper-like surface, one deep-green accent reserved for „today"/selection, serif display type for dates and the quote, hairline grid lines, slight rounding. Content-first: no decorative icons, badges or extra chrome.

## Design tokens (`:root`)

```css
--paper: #F7F6F1;        /* page background */
--card: #FFFFFF;         /* cards, active segments, buttons */
--ink: #221F1A;          /* primary text */
--ink-soft: #4A463C;     /* secondary text (names) */
--muted: #6F6A5F;        /* labels, meta */
--faint: #A29B8C;        /* placeholders, adjacent-month content */
--line: #E6E2D6;         /* hairline borders */
--track: #EDEAE0;        /* segmented-control track */
--accent: #2E5B45;       /* deep green — today, focus, hover-underline */
--accent-deep: #234A38;  /* accent text on soft backgrounds */
--accent-soft: #E5EDE7;  /* today cell/card tint */
--font-display: "Fraunces", Georgia, "Times New Roman", serif;
--font-ui: "Instrument Sans", system-ui, -apple-system, "Segoe UI", sans-serif;
```

Base: `body` 15px/1.45, `--font-ui`, `--ink` on `--paper`. `* { box-sizing: border-box; }`. Buttons unstyled by default (inherit font, no border/background, `cursor: pointer`). Links inherit color.

## Typography roles

| Element | Font | Size / weight |
|---|---|---|
| Period label (header) | display | 19px / 500 (17px ≤720px; 22px print) |
| Day-view date hero (`h1`) | display | `clamp(40px, 7vw, 58px)` / 600, line-height 1.04 |
| Week day number | display | 17px / 600 |
| Quote | display | `clamp(17px, 2.6vw, 21px)` / 500, line-height 1.55 |
| UI text, buttons, names | ui | 11.5–17px depending on context (below) |

All date numerals: `font-variant-numeric: tabular-nums`.

## Layout

- `.app`: `max-width: 1060px; margin: 0 auto; padding: 0 20px` (12px horizontal ≤720px).
- **Sticky header** (`.top`): `position: sticky; top: 0`, `--paper` background, 1px `--line` bottom border; inner padding 14px 20px 12px, two stacked rows (`gap: 10px`, wrap):
  - Row 1: view segmented control, pushed right (`margin-left: auto`).
  - Row 2: nav cluster left (Zurück / Heute / Weiter), period label right (`margin-left: auto`).
- `main`: `padding: 0 0 40px`.

### Segmented control (`.seg`)

Pill track: `--track` background, 1px `--line` border, `border-radius: 999px`, `padding: 3px`, `gap: 2px`. Buttons: `border-radius: 999px`, `padding: 4px 12px`, 13px/500, `--muted`; hover → `--ink`. Active (`aria-pressed="true"`): `--card` background, `--ink`, weight 600, `box-shadow: 0 1px 2px rgba(34,31,26,0.08)`.

### Nav buttons

32px square (icon buttons) / auto-width with `padding: 0 13px` (Heute text button); `--card` background, 1px `--line` border, `border-radius: 9px`, `--ink-soft` color; hover: border `--faint`, color `--ink`. Chevron icons: inline SVG 16×16, `stroke: currentColor`, width 1.8, round caps.

## Picture banner

- `section.picture`: `padding: 22px 0 0`, centered; sits above the quote banner. **Hidden in print.**
- `.pic-inner`: `max-width: 640px; margin: 0 auto` — picture and caption share this column, so the caption's edges line up with the picture's.
- `img`: `width: 100%; height: auto; max-height: 560px; object-fit: cover; object-position: center` (the cap keeps a portrait image from dominating); rounded via the `.pic-link` wrapper (`display: block; border-radius: 12px; overflow: hidden`).
- `.pic-link` is an `<a target="_blank" rel="noopener">` wrapping the image, linking to the bird's Wikipedia article.
- `.pic-caption`: `display: flex; align-items: baseline; gap: 4px 16px; flex-wrap: wrap; margin-top: 5px` — the caption line under the picture: description on the left, attribution pushed to the right.
- `.pic-desc`: 13px, `--ink-soft` — the bird name (German), aligned to the picture's left edge.
- `.pic-attrib`: `margin-left: auto; text-align: right; font-size: 11.5px; line-height: 1.4; color: --muted` — small credit on the right, aligned to the picture's right edge. Its links (author → Commons source; license → license deed when set) inherit the colour, no underline until hover.

## Quote banner

- `section.quote`: `padding: 22px 0 20px; text-align: center`.
- `p`: `margin: 0 auto; max-width: 62ch; overflow-wrap: anywhere`; display font 500, `clamp(17px, 2.6vw, 21px)`, line-height 1.55, `--ink`. (15px in print.)
- Print padding: `12px 0 6px`.

## Month view

- `.month-card`: `--card` background, 1px `--line` border, `border-radius: 14px`, `overflow: hidden`; inner 7-column CSS grid.
- Weekday header row: 12px/600 `--muted`, centered, `padding: 10px 8px 8px`, `--line` bottom border. Labels: Mo, Di, Mi, Do, Fr, Sa, So.
- Cells: `min-height: 92px` (74px ≤720px), `padding: 7px 9px 8px` (5px 6px ≤720px), flex column, `gap: 4px`, `cursor: pointer`; hairlines via `border-top` + `border-inline-start: 1px --line` (none on first column / first row). Hover: `#FBFAF5` background.
- Day number: 25×25px circle, 13px/600 tabular, `--ink-soft`. **Today**: circle filled `--accent`, white number; cell background `--accent-soft` (hover `#DCE7DF`).
- Adjacent-month cells: number `--faint`, names `opacity: 0.55`.
- Names: 11.5px/1.5 (10.5px ≤720px) `--ink-soft`, comma-separated `<a>` links, no underline until hover; `overflow-wrap: anywhere` (long words must not spill the cell — verify with scrollWidth/Range, not screenshots).

## Week view

- 7-column grid, `gap: 10px`; each day a `.wday` card: `--card` background, 1px `--line` border, `border-radius: 13px`, `padding: 12px 12px 14px`, flex column `gap: 10px`.
- **Today card**: flat `--accent-soft` background (no ring/border); its day number becomes the filled `--accent` circle.
- Card head: weekday abbreviation 12px/600 `--muted` + day number in a 30×30 circle (display font 17px/600, clickable — opens the day view).
- Names: 13px/1.55, links weight 500, hover underline `--accent`; `overflow-wrap: anywhere`. No names: faint „—".
- **≤860px**: single-column stack; head and names each `width: 100%`, card `padding: 10px 12px`, row layout with wrapping.

## Day view

- Container `max-width: 620px`, left-aligned.
- Weekday line: 15px/500 `--muted`; today adds a pill badge „Heute" (`--accent-soft` background, `--accent-deep` text, 12.5px/600, `padding: 2px 10px`, radius 999px).
- Date `h1`: display font, `clamp(40px, 7vw, 58px)`/600, line-height 1.04, letter-spacing -0.01em.
- Meta line: 13.5px `--muted` — „2027 · 3 Namenstage".
- Names block: `margin-top: 20px; padding-top: 18px; border-top: 1px --line`; 17px/1.7 `--ink-soft`, `overflow-wrap: anywhere`; links `--ink` weight 500, hover underline `--accent`.

## Empty / error states

`.empty`: `padding: 44px 4px`, `--muted`, 15px. Used for a day without namedays and for the data-load failure message.

## Print (`@media print`)

- `@page { margin: 1.4cm; }`; `body` white; header `position: static`; header inner `gap: 0`.
- **Hidden**: `.nav`, `.top-controls` (all navigation and selectors) and the `.picture` banner.
- **Kept**: period label (22px), quote (15px), the calendar.
- Today indicators switch to **border outlines** (background fills don't print): `.cell.today .num` / `.wday.today .w-num` → transparent background, `--ink` text, `1.5px solid --ink` border; `.badge-today` → transparent background, `1px solid --accent-deep` border.
- `break-inside: avoid` on `.month-card`, `.wday`, `.cell`, `.day`.

## Responsive breakpoints

- **≤860px**: week view stacks to one column.
- **≤720px**: horizontal padding 12px; period 17px; month cells 74px min-height; names 10.5px; weekday headers 11px.
- **≤420px**: segmented buttons `padding: 4px 9px`, 12.5px.

## Motion & focus

- Hover transitions 0.15s (background-color / color / border-color); `@media (prefers-reduced-motion: reduce)` disables all transitions.
- `:focus-visible`: `outline: 2px solid --accent; outline-offset: 2px; border-radius: 4px`.

## Exact UI strings (de)

- `<title>`: „Kalender" · meta description: „Kalender auf einer Seite – Tages-, Wochen- und Monatsansicht; zu jedem Datum werden Namenstage angezeigt, jeder Name verlinkt mit seinem Wikipedia-Artikel."
- View switcher: **Tag / Woche / Monat** (group aria-label „Kalenderansicht").
- Nav: buttons „Zurück" (‹) and „Weiter" (›) as aria-labels; text button **Heute**.
- Period label: month „Januar 2027"; same-month week „4. – 10. Jan. 2027"; cross-month same-year „29. Nov. – 5. Dez. 2026"; cross-year „28. Dez. 2026 – 3. Jan. 2027".
- Badge: **Heute** · meta count: „2027 · 3 Namenstage" (singular „1 Namenstag").
- Empty day: „Für diesen Tag sind keine Namenstage eingetragen."
- Data error: „Kalenderdaten konnten nicht geladen werden."
- Noscript: „Für diesen Kalender wird JavaScript benötigt, um die Namenstage anzuzeigen."
- Weekday names: Montag, Dienstag, Mittwoch, Donnerstag, Freitag, Samstag, Sonntag (full); Mo, Di, Mi, Do, Fr, Sa, So (abbreviated).
- aria: calendar region „Kalender"; month cell „Freitag, 1. Januar 2027, 3 Namenstage"; week number „2. Januar öffnen".