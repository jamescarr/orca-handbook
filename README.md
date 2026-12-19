# Using Orca well: how I get 10 AIs to run 100 things without chaos

![Cover card of the complete Orca field guide. Using Orca well: this one article is all you need. A red banner reads "10 AIs running 100 things without chaos". Below it: the overview distilled from 37 field notes, 100,000 characters.](docs/img/figure-00.jpg)

An English edition of [用好Orca看这一篇就够：我怎么让10个AI管100件事还不乱](https://x.com/lhfflb/status/2133174616017498620), an X Article by Phil ([@lhfflb](https://x.com/lhfflb)) published on December 16, 2026. Phil's full set of 37 field notes, in Chinese, is at <https://luolaoshi.club/guides/orca>.

This is an unofficial translation. The original text and figures belong to their author. If you are the author and want this changed or taken down, open an issue.

## What differs from the original

- Every statement about how Orca behaves was checked against [Orca's source](https://github.com/stablyai/orca) at the tag in [`ORCA_VERSION`](ORCA_VERSION). Where the code disagrees with the article, the English follows the code.
- Each chapter ends with "Verified against Orca" (each claim, the verdict, and the file and line that settles it) and "Changes from the source" (every place the English departs from the Chinese).
- Orca's interface terms are the ones its English UI uses. See [GLOSSARY.md](GLOSSARY.md).
- The original infographics are shown with their Chinese text replaced in place by English, over the author's artwork. They are [below](#figures), and each one's text is repeated as a table in its chapter.
- Some chapters add a short "Try it" example.

## Chapters

| # | Chapter |
| --- | --- |
| 00 | [Using Orca well: how I get 10 AIs to run 100 things without chaos](docs/00-introduction.md) |
| 01 | [What Orca is, and how to start on day one](docs/01-what-orca-is-and-day-one.md) |
| 02 | [How two days got me past the 60-chat dead end](docs/02-the-sixty-chat-dead-end.md) |
| 03 | [Mechanism 1: 10 bots or fewer for 100+ projects, without feeling unmoored](docs/03-ten-bots-hundred-projects.md) |
| 04 | [Mechanism 2: why Items exist when chat already gets work done](docs/04-why-items-exist.md) |
| 05 | [Mechanism 3: you work the front, bots run the back](docs/05-front-of-house-back-of-house.md) |
| 06 | [Mechanism 4: staying at the helm of your own system](docs/06-staying-at-the-helm.md) |
| 07 | [The map of all 37 field notes, and where to read them](docs/07-map-of-the-37-notes.md) |
| 08 | [Closing](docs/08-closing.md) |

The Chinese text each chapter was translated from is in [`source/zh/`](source/zh/).

## Figures

The author's infographics with their text translated in place, in article order. Each figure is also in its chapter, followed by its full text as a table.

**Figure 1** · [Chapter 01](docs/01-what-orca-is-and-day-one.md)

![Orca from zero: a 3-minute cheat sheet. Four cards: how to read the two parts of the left sidebar, Home Chat versus side chat, several chats and closing a tab, and idle chats and the crescent moon.](docs/img/figure-01.jpg)

**Figure 2** · [Chapter 02](docs/02-the-sixty-chat-dead-end.md)

![The real value of wrestling with tools: the paradigm shift from T3 Code to Orca. Two cards compare the T3 Code stage with the Orca stage, three numbered lessons follow, and a closing line says paradigms keep compounding.](docs/img/figure-02.jpg)

**Figure 3** · [Chapter 03](docs/03-ten-bots-hundred-projects.md)

![Seeing through Orca's 5 most confusing core concepts. Five cards: Bot, the division manager; Repo, the project filing cabinet; Chat, the dedicated meeting room; Item, the written commitment; Worker, the hired hand. Below them, three answers: where the Items list is, whether registering a project moves files, and whether a side chat is a new person.](docs/img/figure-03.jpg)

**Figure 4** · [Chapter 03](docs/03-ten-bots-hundred-projects.md)

![Orca's field rule against feeling unmoored: heavy and light in layers × 3 pieces of ballast. Two cards compare heavy projects, which get one dedicated bot each, with light, scattered projects, which go to a division bot as backstop. Below them, three steps: sort heavy from light, put up a hard roster, and stop and run it for 3 days.](docs/img/figure-04.jpg)

**Figure 5** · [Chapter 04](docs/04-why-items-exist.md)

![What Items are really for: a cheat sheet. Four cards compare chat only with Items: the 10-second sign-off tray (Needs you), the alarm clock against sinking (Waiting), the clean medical chart (the status ledger) and the hard lock against false closes. Two panels below say when no Item is needed and when an Item is a must.](docs/img/figure-05.jpg)

**Figure 6** · [Chapter 04](docs/04-why-items-exist.md)

![Under the hood of an Orca Item: a cheat sheet. Four cards: an Item is three tables in a local SQLite database, schedules and webhooks are tethered add-ons, a comment wakes the original chat through the internal post office, and the one who answers is the original AI. A closing line gives the hard rule.](docs/img/figure-06.jpg)

**Figure 7** · [Chapter 05](docs/05-front-of-house-back-of-house.md)

![When to chat in the Projects section, and when to hand it to the Bots section? Two cards compare stage 1, exploring in the Projects section where every reply notifies, with stage 2, stepping back to the Bots section where chats are silent and Needs you Items knock; three numbered steps and a closing line follow.](docs/img/figure-07.jpg)

**Figure 8** · [Chapter 05](docs/05-front-of-house-back-of-house.md)

![Cheat sheet: Orca's background automations and native webhooks. Two cards compare project automations with bot automations, a panel lists the four guardrails of Orca's native webhooks, and a closing line gives the golden rule of sharing one folder on disk.](docs/img/figure-08.jpg)

**Figure 9** · [Chapter 06](docs/06-staying-at-the-helm.md)

![Sync × cognitive debt: how to avoid becoming a bystander in the multi-bot era. Two cards compare the 30-second sync, done during the work, with cognitive debt, paid off afterward; three arrows give the lines of defense before, during and after; three boxes name the moments you must stop and sync; and a closing line says to hand the execution to the AI but keep the map in sync inside your own head.](docs/img/figure-09.jpg)

**Figure 10** · [Chapter 07](docs/07-map-of-the-37-notes.md)

![Using Orca well: map of all 37 field notes. Six cards, one per group, list the notes in each group by number: interface and keyboard flow, multi-bot organization, Items and what's under the hood, the two sections working together and automation, foundation, and long-term goals and mindset. A footer banner gives the address of the complete field reference.](docs/img/figure-10.jpg)
