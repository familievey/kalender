Quotes:

 * Scope: Quotes for the daily quote banner, organised as collections — one markdown file per collection in data/quotes/.
 * File format: UTF-8 markdown. YAML frontmatter with a single `category:` key at the top, enclosed in `---` lines; the quotes follow the closing `---`.
 * One quote per snippet: quotes are plain-text snippets separated by `---` thematic-break lines, each surrounded by blank lines. No bullets, numbering, ids, or extra fields. No separator after the last quote; the file ends with a newline.
 * Filename: should loosely resemble the category name (e.g. `Humor.md` for `category: Humor`) — a convention, not a requirement; the frontmatter `category:` value is authoritative. A collection only reaches the app once its filename is added to `QUOTE_FILES` in index.html.
 * German language: quotes are in German and wrapped in German quotation marks („…").
 * Attribution: append the source inline after the closing quotation mark, separated by an en dash ("– Tao Te Ching", "– Shunryu Suzuki"). Use a generic marker ("– Sprichwort", "– Zen-Sprichwort") only for genuinely anonymous folk sayings; use a hedged form ("– nach Albert Einstein / oft zitiert") when the attribution is uncertain.
 * Verifiable sources only: attribute a quote to a real, checkable source — never invent attributions. Paraphrases of ancient texts are attributed to the text itself (e.g. Tao Te Ching).
 * Uniqueness: no duplicate or near-duplicate quotes within or across collections; phrases with normalised similarity ≥ 0.90 (case-, punctuation- and umlaut-insensitive) count as duplicates.
 * Length: short, aphoristic one-liners suited to the banner — the current pool ranges from 13 to 165 characters (median 65).