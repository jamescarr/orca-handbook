# Using Orca well: how I get 10 AIs to run 100 things without chaos

> Translated from "Using Orca well, this one article is all you need: how I get 10 AIs to run 100 things without chaos" in [Phil's article](https://x.com/lhfflb/status/2133174616017498620). Checked against Orca v1.4.312.

![Cover card of the complete Orca field guide. Using Orca well: this one article is all you need. A red banner reads "10 AIs running 100 things without chaos". Below it: the overview distilled from 37 field notes, 100,000 characters.](img/figure-00.jpg)

*Figure 0, translated from the original.*

<details>
<summary>Redrawn version of figure 0</summary>

![Cover card of the complete Orca field guide. Using Orca well: this one article is all you need. A red banner reads "10 AIs running 100 things without chaos". Below it: the overview distilled from 37 field notes, 100,000 characters.](img/figure-00.svg)

*Figure 0, redrawn from the original.*

</details>

<details>
<summary>Text version of figure 0</summary>

| The complete Orca field guide |
| --- |
| **Using Orca well: this one article is all you need** |
| 10 AIs running 100 things without chaos |
| The overview distilled from 37 field notes, 100,000 characters |

</details>

> **What this article is**: I spent two days getting to the bottom of Orca and came away with 37 field notes, 100,000 characters in all. This is those notes pressed into a single field card. It skips the scattered buttons and explains only Orca's core underlying mechanisms and how to work with it, so you can avoid the pitfalls and use it properly from the start.

**After reading this, you walk away with 4 things:**

1. **Getting started with no barrier to entry**: in 3 minutes, understand what kind of software Orca actually is, how to read its interface when you open it, and the most basic way to start using it on day one.
2. **A way to organize 10 AIs so they keep a steady hold on 100 things**: tell the 5 roles apart for good (bot, project folder, side chat, Item and worker), so that things stop getting messier the more you open and more unmoored the more you use it.
3. **A way of working with Items and background automation that "leaves you alone day to day and knocks only when it matters"**: no more paging through dozens of chat windows every day like a security guard on patrol. (In Orca v1.4.312 a new bot is not that quiet out of the box. It also notifies you when a chat, automation or worker finishes, under its **Task complete** switch, and when an automation run or worker fails, under its **Couldn't finish** switch. Both are on for a new bot; turn Task complete off in the bot's settings for a bot that should leave you alone day to day.)
4. **Habits for staying at the helm without losing your sense of control, plus the way into the complete field reference**: the end of the article has [the map of all 37 notes](07-map-of-the-37-notes.md) and my public tutorial site, so when a specific button stumps you, you can look it up by number.

## Verified against Orca

| # | Claim | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Orca has bots. | confirmed | `docs/site/content/docs/bots/index.mdx:13` |
| 2 | A project in Orca is a folder on disk that you add to it (the "project folder"). | confirmed | `docs/site/content/docs/model/multi-repo-projects.mdx:12` `src/renderer/src/i18n/locales/en.json:9203` |
| 3 | A bot has side chats besides its Home Chat. | confirmed | `src/renderer/src/i18n/locales/en.json:33484` `src/renderer/src/i18n/locales/en.json:33485` |
| 4 | A bot keeps Items. | confirmed | `src/renderer/src/i18n/locales/en.json:33580` `docs/site/content/docs/bots/index.mdx:60` |
| 5 | A bot hands work to workers. | confirmed | `docs/site/content/docs/bots/index.mdx:48` |
| 6 | Orca has automations, which run without you starting them by hand, and a bot can have its own. | confirmed | `docs/site/content/docs/cli/automations.mdx:6` `docs/site/content/docs/bots/index.mdx:13` |
| 7 | Bots leave you alone day to day and knock only when it matters. In the code, a bot that needs a decision does knock through Needs you (the request waits there until you answer, and Activity lists bot Items in Needs you), but that is not the only time it reaches you: a new bot has its Needs permission, Task complete and Couldn't finish notification switches all on, so it also notifies when a chat, automation or worker finishes and when an automation run or worker fails, until the switch is turned off in the bot's settings. | corrected | `docs/site/content/docs/bots/index.mdx:60` `docs/site/content/docs/activity.mdx:16` `src/main/bots/bot-new-record.ts:33` `src/renderer/src/i18n/locales/en.json:2118-2123` `src/shared/bot-notifications.ts:7-25` `src/main/bots/bot-could-not-finish.ts:1-2` `src/renderer/src/components/bots/settings-view/BotSettingsRoot.tsx:245` |

The cover figure's text states nothing about what Orca is or does: it holds the article's title and the author's own counts (37 field notes, 100,000 characters).

## Changes from the source

- The chapter title is the one in README.md's chapter table, which leaves out the middle of the source title ("this one article is all you need"). The full title is in the note under the heading and in Figure 0.
- The cover figure comes after the title here; in the source it comes first. It is shown three ways. The original image has its Chinese text replaced in place by English (`docs/img/figure-00.jpg`); the artwork is the author's, and the words follow this chapter. A redrawn SVG (`docs/img/figure-00.svg`) is a title card with the cover's text and its red banner, without the original's illustrations (a cluttered desk, a tower of filing cabinets, a service bell), which become simple line icons. The collapsed text version repeats the text as a one-column table.
- "The end of the article" links to [chapter 07](07-map-of-the-37-notes.md), which holds the map and the link to the author's site in this edition. The source has no link at this point.
- The third takeaway's "leaves you alone day to day and knocks only when it matters" gets a note in parentheses that the source does not have. A bot does knock through Needs you when it needs a decision, but a new bot also has its Task complete and Couldn't finish notification switches on, so it notifies when a chat, automation or worker finishes and when an automation run or worker fails, until you turn the switch off in the bot's settings (row 7). Chapters [02](02-the-sixty-chat-dead-end.md) and [05](05-front-of-house-back-of-house.md) make the same correction.
