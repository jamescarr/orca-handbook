# orca-handbook

English edition of one Chinese article about Orca (the multi-agent workbench, https://github.com/stablyai/orca). One chapter per section of the article. Every chapter is translated, checked against Orca's source, and corrected where the code disagrees.

## Layout

- `source/zh/NN-slug.md`: the Chinese original, one file per section. Never edit these.
- `docs/NN-slug.md`: the English chapter for the source file of the same name.
- `GLOSSARY.md`: the English for every Orca term and recurring coinage. Use it; never pick a second rendering.
- `ORCA_VERSION`: the Orca tag every chapter is verified against.
- `scripts/orca-src.sh`: prints the path of a read-only checkout of Orca at that tag (clones it on first use into `~/.cache/orca-handbook`).
- `scripts/check.py`: the check CI runs.

## Writing a chapter

1. Read the source file, `GLOSSARY.md`, and README.md's chapter table. The chapter's H1 is its title in that table.
2. Translate the whole section into plain, direct American English. Keep the author's first person, the order of ideas, the headings, the lists and the bold lead-ins. Translate meaning, not word order; when an idiom has no English equivalent, say the plain thing it means. Add nothing the source does not say, outside the three sections named in "Chapter format".
3. Figures: the source file gives each figure's URL and a transcription of its text. Render each figure in English as a Markdown table (cards, grids, comparisons) or a mermaid diagram (flows, sequences), with the caption `*Figure N, redrawn from the original.*` on the line below. Commit no image files. Skip a figure whose text only repeats the body, and say so under "Changes from the source".
4. Verify as described below, then correct the English wherever Orca's code disagrees with the source.
5. End the chapter with `## Verified against Orca` and `## Changes from the source`, in that order.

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
