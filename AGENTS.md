# orca-handbook

English edition of one Chinese article about Orca (the multi-agent workbench, https://github.com/stablyai/orca). One chapter per section of the article. Every chapter is translated, checked against Orca's source, and corrected where the code disagrees.

## Layout

- `source/zh/NN-slug.md`: the Chinese original, one file per section. Never edit these.
- `docs/NN-slug.md`: the English chapter for the source file of the same name.
- `docs/img/figure-NN.jpg`: the original figure with its Chinese text replaced in place by English (NN = the figure number, two digits).
- `docs/img/figure-NN.svg`: the same figure redrawn in English as an SVG.
- `figures/figure-NN.json`: what builds `figure-NN.jpg`: the original's URL and hash, and each line of Chinese text with its box and its English.
- `GLOSSARY.md`: the English for every Orca term and recurring coinage. Use it; never pick a second rendering.
- `ORCA_VERSION`: the Orca tag every chapter is verified against.
- `scripts/orca-src.sh`: prints the path of a read-only checkout of Orca at that tag (clones it on first use into `~/.cache/orca-handbook`).
- `scripts/check.py`: the check CI runs.
- `scripts/render-figure.sh`: renders a figure SVG to a PNG with headless Chrome so you can look at it.
- `scripts/ocr-figure.sh`, `scripts/translate-figure.sh`: start and build a translated figure image (see "Translating a figure").

## Writing a chapter

1. Read the source file, `GLOSSARY.md`, and README.md's chapter table. The chapter's H1 is its title in that table.
2. Translate the whole section into plain, direct American English. Keep the author's first person, the order of ideas, the headings, the lists and the bold lead-ins. Translate meaning, not word order; when an idiom has no English equivalent, say the plain thing it means. Add nothing the source does not say, outside the three sections named in "Chapter format".
3. Figures: the source file gives each figure's URL and a transcription of its text. Show every figure three ways: the original image with its text translated in place (see "Translating a figure"), a redraw as an SVG (see "Drawing a figure"), and its text as a collapsed text version:

   ````markdown
   ![<alt text: what the figure shows, in a sentence or two>](img/figure-NN.jpg)

   *Figure N, translated from the original.*

   <details>
   <summary>Redrawn version of figure N</summary>

   ![<the same alt text>](img/figure-NN.svg)

   *Figure N, redrawn from the original.*

   </details>

   <details>
   <summary>Text version of figure N</summary>

   <the figure's title and its text, as a Markdown table or list>

   </details>
   ````

   Commit no other raster images: not the original, not a screenshot. Skip a figure whose text only repeats the body, and say so under "Changes from the source".
4. Verify as described below, then correct the English wherever Orca's code disagrees with the source.
5. End the chapter with `## Verified against Orca` and `## Changes from the source`, in that order.

## Translating a figure

The original images are the author's. The translated copy keeps the artwork and replaces only the text, by erasing each line of Chinese and drawing English over it. `figures/figure-NN.json` says how; `docs/img/figure-NN.jpg` is built from it. Start from `figures/figure-01.json`.

1. `scripts/ocr-figure.sh N > figures/figure-NN.json` (macOS) lists every line of Chinese in figure N with its box `[x, y, w, h]` in pixels. Vision can merge two texts into one line or split one in two: compare with the image (`read` the original from `~/.cache/orca-handbook/originals/figure-NN.jpg`, which the script downloads) and fix the boxes by hand. Add a line for any text it missed.
2. Fill in each `"text"` with the English. It follows the chapter as it now reads, corrections included, and uses `GLOSSARY.md`'s terms. English runs longer than Chinese, so shorten: the text version carries the full wording. Never change what a line claims.
3. A line takes these keys besides `zh`, `box` and `text`: `align` (`left`, `center` or `right`; default `left`), `weight` (default 600), `size` (the largest font size to try, in pixels; it shrinks to fit), `maxw` and `maxh` (the area the text may fill; default is about the box), `group` (lines in one group share the smallest size, so a list looks even), `color` (default: the original ink), `dx` and `dy` (nudges), `pad` (margin erased around the box; negative erases less than the box, for text that nearly fills a banner or pill whose edge the box overshoots), `fill` (a `#rrggbb` colour to erase with when the automatic fill is wrong), `blend: true` (always blend the rows above and below across the box, for a background with a gradient too faint to be detected, where a flat fill leaves a visible rectangle), `erase` (a `[x, y, w, h]` area to erase instead of the box; give two tightly stacked lines one shared area and set `noerase: true` on the second), and `keep: true` (leave a line that is already English, or a label that belongs to the artwork).
4. A bullet's box includes its dot: move the box's `x` right by the dot's width so the dot stays, and shrink `w` to match.
5. `scripts/translate-figure.sh NN` downloads the original into `~/.cache/orca-handbook/originals` (checked against `sha256`), builds `docs/img/figure-NN.jpg`, and prints each line's font size. It exits 2 and marks a line `OVERFLOW` when the text does not fit, and `UNTRANSLATED` when a line has no `text`.
6. Read the JPG. No Chinese left, no text clipped or running over the artwork, no smudge where a line was erased, sizes even within a list, and nothing in the image that the chapter contradicts. Fix the spec and build again until it is clean.
7. `python3 scripts/check.py NN` rejects a spec with Chinese in an English `text`, a line with no English that is not `keep`, a `keep` on a Chinese line, or a JPG with no spec. It cannot see the image; the read in step 6 is how you check that.

## Drawing a figure

Start from `docs/img/figure-01.svg`: copy its palette, type, card structure and footer banner.

- Content: the figure as this chapter now says it, not as the original printed it. Where Orca's code disagrees with something in the figure, the SVG says what the code says, and the text version and "Changes from the source" agree with it.
- Canvas: `viewBox="0 0 1200 H"` on the root element, with H chosen to match the original's proportions, and `width`/`height` equal to the viewBox. Paint a full-size background rectangle (`#faf7f0`) first, so the figure reads on GitHub's dark theme too.
- Type: the font stack of `figure-01.svg` on the root element, no font files. 16 px is the smallest text. Break lines by hand with `<tspan x=… dy=…>` and leave about 10% of each line's width free, since fonts differ between machines.
- Illustrations (mascots, scenes) are not reproduced. Use simple line icons, number badges or plain shapes drawn in SVG. Never embed a raster, and use no `<image>`, `<foreignObject>`, `<script>` or external `href`.
- Accessibility: `role="img"` on the root, with a `<title>` and a `<desc>` that say what the figure says.
- Look at it: run `scripts/render-figure.sh docs/img/figure-NN.svg` and read the PNG it prints. Nothing may be clipped, overlap or leave the canvas, and every line must read at 1200 px wide. Fix and render again until it is clean.
- `python3 scripts/check.py NN` rejects an SVG that is not well-formed, has no `viewBox`, has `width`/`height` that differ from it, contains Chinese or uses a forbidden element. It also rejects a `*Figure N, redrawn from the original.*` caption that is not directly under `![…](img/figure-NN.svg)` with the same N. It cannot see layout; the render is how you check that.

## Verifying against Orca

Run `scripts/orca-src.sh`; it prints a directory, called ORCA below. Read it only; never edit or commit anything there.

List every statement in the section, figures included, about what Orca is or does: interface labels, keyboard shortcuts, file and database names, table and column names, CLI commands and flags, defaults, limits, counts, and described behavior. The author's own numbers and habits (how many bots they run, their rules of thumb) are not claims about Orca.

For each claim, find the code or official doc that settles it:

- Interface labels: `ORCA/src/renderer/src/i18n/locales/zh.json` holds the Chinese UI string; the same key in `en.json` holds the English one. `ORCA/src/renderer/src/i18n/en-runtime-required.json` has more English strings.
- Official docs: `ORCA/docs/site/content/docs/` (`bots/`, `cli/automations.mdx`, `model/`, `agents/hibernation.mdx`, `activity.mdx`, `notifications.mdx`).
- Bots, items, automations: `ORCA/src/main/bots/`.
- CLI commands and flags: `ORCA/src/cli/` (`automations/`, `webhooks/`, `bots/`, `orchestration/`).
- Bundled skills: `ORCA/skills/`.
- Anything else: `rg` under `ORCA/src`.

Give each claim one verdict:

- `confirmed`: the code agrees. Translate as written.
- `corrected`: the code disagrees. Write what the code does, and list the change under "Changes from the source".
- `not in code`: nothing in ORCA settles it. Keep the statement and attribute it to the author ("the author reports …").

## Chapter format

````markdown
# <title from README.md>

> Translated from "<the section's heading, in English>" in [Phil's article](https://x.com/lhfflb/status/2133174616017498620). Checked against Orca <tag from ORCA_VERSION>.

<the translated section>

## Try it

<only when the item asks for an example>

## Verified against Orca

| # | Claim | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | <the claim, in English> | confirmed | `src/main/bots/bot-item-close-guard.ts:42` |

## Changes from the source

- <what the English says differently from the Chinese, and why>
````

- Evidence is one or more backticked `path:line` or `path:start-end` references, relative to ORCA, under `src/`, `docs/site/content/` or `skills/`. `confirmed` and `corrected` rows need at least one.
- A section with no claims about Orca: replace the table with the line `No claims about Orca's behavior in this section.`
- No changes: the single line `None.` Every `corrected` row needs a bullet.
- No Chinese characters anywhere in `docs/`. The Chinese lives in `source/zh/` and `GLOSSARY.md`.
- Link to another chapter by relative path (`01-what-orca-is-and-day-one.md`); a chapter that has not landed yet may be linked.
- "Try it": every command, flag, path and label in it has a row in "Verified against Orca" with evidence. If the code has no way to do what the example needs, leave the example out and say so under "Changes from the source".

## Glossary

`GLOSSARY.md` is one table: `| Chinese | English | Kind | Evidence | Notes |`. Kind is `orca` (a term Orca itself uses; English is Orca's own English string, with evidence in the same reference format) or `author` (the author's coinage; one English rendering, no evidence needed). A chapter that needs a term the glossary lacks adds the row in the same PR.

## Checks

Checks are worktree-isolated: yes

`python3 scripts/check.py NN` checks one chapter, `python3 scripts/check.py glossary` the glossary, `python3 scripts/check.py` everything present. Run the one for your file before committing; CI runs the last.
