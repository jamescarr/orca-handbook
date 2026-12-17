# How two days got me past the 60-chat dead end

> Translated from "2. Why did two days let me break the 60-chat deadlock for good?" in [Phil's article](https://x.com/lhfflb/status/2133174616017498620). Checked against Orca v1.4.312.

Before Orca, I had fallen into a truly absurd loop.

I was running the best models money could buy, so my productivity should have taken off. Yet every evening at six, when I shut my computer, my head was more tired than it used to be when I wrote plans line by line myself.

Tired from what? Not from making decisions. **Tired from being a security guard.**

Back then I used a single-threaded tool that opened one chat after another. On my own I was pushing a dozen or more projects in parallel, and the sidebar held sixty or seventy AI chats at all times. The first thing I did each morning at my desk wasn't work. It was twenty minutes of scrolling down the list, one chat at a time: Has this window finished its changes? Is that AI still running, or stuck waiting for me to confirm something? The thing I was tracking last week, which conversation has it sunk into?

The AI worked fast, and I had turned myself into a **security guard on patrol across sixty chat rooms**.

When I switched to Orca, I took that real pain point and worked with it for **two days** straight, using it while digging through its interface and its local database. In one go I piled up **37 field notes, more than 100,000 characters of text and 91 diagrams**.

Today my main machine runs **10 dedicated bots** full time. Together they have produced **85 live Items and more than 900 task handoffs**, and dozens of background schedules and event-triggered automations run quietly. When I open my computer each morning, I no longer dig through dozens of chat windows. I glance at the two or three Items waiting on me under Needs you. Activity, the bell at the top left, lists the Needs you Items of all my bots in one inbox, where I can open one to read and answer it; each bot's row in the Bots section at the top of the left sidebar flags its own, and hovering it lists them; the bot's Home tab in the right sidebar lists them first. I decide on them in ten minutes, and the rest of the day is mine for long stretches of thinking.

![The real value of wrestling with tools: the paradigm shift from T3 Code to Orca. Two cards compare the T3 Code stage with the Orca stage, three numbered lessons follow, and a closing line says paradigms keep compounding.](img/figure-02.jpg)

*Figure 2, translated from the original.*

<details>
<summary>Redrawn version of figure 2</summary>

![The real value of wrestling with tools: the paradigm shift from T3 Code to Orca. Two cards compare the T3 Code stage with the Orca stage, three numbered lessons follow, and a closing line says paradigms keep compounding.](img/figure-02.svg)

*Figure 2, redrawn from the original.*

</details>

<details>
<summary>Text version of figure 2</summary>

**The real value of wrestling with tools: the paradigm shift from T3 Code to Orca.** Tools will keep changing, but the architecture paradigms, implementation ideas and interaction mindset you absorb keep compounding.

| | T3 Code stage | Orca stage |
| --- | --- | --- |
| What it is | Solo collaboration at its limit | A geek's multi-bot control tower |
| Work | In sync: about 10+ core streams of work in parallel | Collaboration upgrade: several bots, each in its own role, working together, with chats kept separate from Items |
| Concurrency | Ceiling: 60 to 70 chats open at once, for months on end | Breakthrough: 100+ concurrent chats and 100+ automations |
| Bottleneck / secret | Exposed bottleneck: chats laid flat in the sidebar, more than a human brain can scroll through | Core secret: quiet and self-governing most of the time; when a bot needs a decision, it knocks through Needs you |

| # | Lesson | What it means |
| --- | --- | --- |
| 1 | Master the framework's paradigm | See how roles and tasks are split into layers |
| 2 | Absorb the implementation ideas | Isolation, sleep, CLI orchestration |
| 3 | Internalize the interaction mindset | Quiet out the noise; knock when needed |

Tools change from one generation to the next, but paradigms keep compounding: break through the old ceiling yourself, then fit hundreds of concurrent jobs into the control tower.

</details>

Looking back, many people think that switching tools means everything they learned before was wasted. It's the reverse: **if you never pushed an ordinary multi-chat tool for real, until sixty or seventy chats hit the ceiling, Orca will just feel convoluted. Only once you have hit the old tool's ceiling yourself, and then see Orca cleanly separate roles, Items, notifications and background execution, does it click all at once: every restrained design choice in it solves the exact problem that had you stuck last month.**

Now to the substance. Getting Orca to really work for you comes down to these **4 hard parts**.

## Verified against Orca

| # | Claim | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Orca keeps its data, Items included, in a local database on your machine. | confirmed | `src/main/bots/bot-items-input.ts:258-261` `src/main/bots/bot-items-store.ts:1-2` |
| 2 | Bots run scheduled and event-triggered automations in the background. | confirmed | `docs/site/content/docs/bots/index.mdx:82-84` |
| 3 | Needs you is an Item status: the Item waits on its owner. | confirmed | `src/shared/bots/bot-items.ts:7-15` `src/renderer/src/i18n/locales/en.json:33806` |
| 4 | Needs you cards pop up in the upper-left corner of the window. In the code, nothing pops up there on its own. The top left holds the Activity button, a bell on the app rail (the icon bar on the left edge of the window), right under Workspaces; it shows a dot when the inbox has something, and the inbox lists the Needs you Items of all bots in one list, where selecting one opens it in a popover to read and answer. Activity needs the App rail and Activity Center settings, which are on for new profiles and stay off for saved profiles that never chose. A bot's row in the Bots section and its Home tab show that bot's Needs you Items too. | corrected | `src/renderer/src/components/app-rail/ActivityRailButton.tsx:22` `src/renderer/src/components/app-rail/AppRail.tsx:59` `src/renderer/src/components/activity/inbox/ActivityInbox.tsx:75-79` `docs/site/content/docs/activity.mdx:16` `docs/site/content/docs/activity.mdx:20` `src/renderer/src/i18n/locales/en.json:10954-10955` `src/renderer/src/i18n/locales/en.json:10966-10968` `src/shared/settings/default-experimental-settings.ts:13-15` `src/renderer/src/components/sidebar/index.tsx:305` `src/renderer/src/store/slices/ui/ui-slice-bot-preference-actions.ts:85` `src/shared/bots/bot-row-line.ts:141-164` `src/shared/bots/bot-row-line.ts:255-259` `src/renderer/src/components/bots/BotHoverNeedsYou.tsx:1-2` `src/renderer/src/components/bots/BotHoverNeedsYou.tsx:152-157` `src/renderer/src/components/right-sidebar/activity-bar/right-sidebar-default-activity-items.ts:52-65` `src/shared/bots/bot-item-groups.ts:40-41` `docs/site/content/docs/bots/index.mdx:60` |
| 5 | Orca keeps roles, Items, notifications and background execution apart. | confirmed | `docs/site/content/docs/bots/index.mdx:13` `src/shared/bots/bot-items.ts:1-2` `src/renderer/src/components/settings/bots/use-bot-notification-toggles.ts:11-12` `docs/site/content/docs/bots/index.mdx:48` |
| 6 | Several bots, each with its own role, can work together in a bot group. | confirmed | `docs/site/content/docs/bots/index.mdx:76` |
| 7 | Chats and Items are separate: an Item is its own record, tied to one bot and one of its chats. | confirmed | `src/shared/bots/bot-items.ts:1-2` `src/main/bots/bot-items-store.ts:1-2` |
| 8 | Bots stay quiet and knock only through Needs you (figure 2). | corrected | `src/main/bots/bot-item-question-notice.ts:1-2` `src/main/bots/bot-item-question-notice.ts:14-35` `src/main/bots/bot-new-record.ts:33` `src/renderer/src/i18n/locales/en.json:2118-2123` `src/shared/bot-notifications.ts:7-16` `src/main/bots/bot-could-not-finish.ts:1-2` |
| 9 | Isolation: each worker runs in its own git worktree (figure 2). | confirmed | `docs/site/content/docs/bots/index.mdx:48` `docs/site/content/docs/model/worktrees.mdx:8` |
| 10 | Sleep: Orca can put idle agents and workspaces to sleep (figure 2). | confirmed | `docs/site/content/docs/agents/hibernation.mdx:8` `src/renderer/src/i18n/locales/en.json:10229` |
| 11 | Orca has CLI orchestration of several agents (figure 2). | confirmed | `docs/site/content/docs/cli/orchestration.mdx:8` |

## Changes from the source

- The source says the author glances at "the two or three Needs you cards that pop up in the upper-left corner." The top left is where Activity is: its button, a bell, sits on the app rail (the icon bar on the left edge of the window), right under Workspaces, and its inbox lists the Needs you Items of all bots in one list; selecting one opens it in a popover to read and answer. Nothing pops up there on its own, though: the bell shows a dot, and you open the inbox yourself. Activity needs the App rail and Activity Center settings (Settings → Experimental), which are on for new profiles and stay off for saved profiles that never chose. A bot's Items in Needs you show in two more places: the bot's row in the Bots section (the top of the left sidebar, unless you move Projects first) shows how many things need you, unless one of the bot's chats is itself asking, in which case the row shows that chat's status; hovering the row opens a card that lists them, the closest thing to the source's "pop up." The bot's Home tab in the right sidebar lists the Needs you group first. When a bot moves an Item to Needs you, Orca also sends a banner and a phone push, under the bot's Needs permission switch. The English names those three places instead of "pop up in the upper-left corner."
- Figure 2's "normally silent and self-governing, knocking only through Needs you" is softened to "when a bot needs a decision, it knocks through Needs you." Needs you is how a bot asks you to decide, but it is not the only way a bot reaches you: every bot has three notification switches, Needs permission, Task complete and Couldn't finish, all on for a new bot, and a run that couldn't finish sends its own banner and phone push.
- Figure 2 is shown three ways. The original image has its Chinese text replaced in place by English (`docs/img/figure-02.jpg`); the artwork is the author's, and the words are shortened to fit and follow this chapter, including its corrections. A redrawn SVG (`docs/img/figure-02.svg`) says the same without the original's illustrations. The collapsed text version has the full wording: its title and subtitle, then two tables (the two stages side by side, then the three lessons), then its closing line.
- Idioms are rendered by meaning: slapping your thigh in recognition becomes "it clicks," "serving up the dry goods" becomes "now to the substance," and the article's "hard bones" are the "hard parts."
