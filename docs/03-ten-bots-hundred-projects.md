# Mechanism 1: 10 bots or fewer for 100+ projects, without feeling unmoored

> Translated from "3. Core mechanism 1: run a hundred-plus projects with 10 bots or fewer, without feeling 'unmoored'" in [Phil's article](https://x.com/lhfflb/status/2133174616017498620). Checked against Orca v1.4.312.

Nine out of ten people new to Orca make the same mistake: **they have 30 projects, so they dutifully create 30 bots.**

Within three days the sidebar has blown back up to the way it used to be, no different from laying out dozens of chats in a flat list.

To fit a hundred-plus projects into no more than 10 bots without chaos, first get these five core roles completely straight:

- **Bot = division manager**. Not a single project, but a permanent role set up for a long-term line of business (product development, content production, sales leads, e-commerce operations, finance, for example). Keep the permanent roles across your whole setup **locked at 6 to 8, with a hard cap of 10**. Each bot has its own desk, with two thick books at hand: SOUL.md (the role's rules and red lines) and MEMORY.md (a long-term notebook that carries over from chat to chat).
- **Project folder (Repo) = filing cabinet on disk**. The folder already on your disk. Registering it moves nothing and copies nothing, and a hundred-plus projects stay fully separate on disk.
- **Side chat (Chat) = a project's dedicated meeting room**. To move a project forward, go into its side chat. Contexts never cross.
- **Item = a written commitment pinned to the whiteboard**. The bot opens Items on its own and tracks progress on them. Only when it needs you to decide does an orange Needs you card light up, with option buttons.
- **Worker = a hired hand, hired per job**. The manager doesn't sit in the file pile doing the heavy lifting itself. It sends a worker into the project to dig through material, write code and edit documents; when the job is done, the worker hands in its work and leaves. In a Git project the worker gets its own worktree: a separate checkout that Orca creates in its workspace directory (`~/orca/workspaces` by default), outside your project folder. A plain folder project has no worktrees, so there the worker works in the folder itself.

![Seeing through Orca's 5 most confusing core concepts. Five cards: Bot, the division manager; Repo, the project filing cabinet; Chat, the dedicated meeting room; Item, the written commitment; Worker, the hired hand. Below them, three answers: where the Items list is, whether registering a project moves files, and whether a side chat is a new person.](img/figure-03.jpg)

*Figure 3, translated from the original.*

<details>
<summary>Redrawn version of figure 3</summary>

![Seeing through Orca's 5 most confusing core concepts. Five cards: Bot, the division manager; Repo, the project filing cabinet; Chat, the dedicated meeting room; Item, the written commitment; Worker, the hired hand. Below them, three answers: where the Items list is, whether registering a project moves files, and whether a side chat is a new person.](img/figure-03.svg)

*Figure 3, redrawn from the original.*

</details>

<details>
<summary>Text version of figure 3</summary>

**Seeing through Orca's 5 most confusing core concepts.** Don't let the English names scare you: see at a glance what each one really is on your computer and in the interface.

| # | Concept | What it really is | Remember |
| --- | --- | --- | --- |
| 1 | Bot · division manager | Its own desk on disk (with red lines and memory) | One permanent bot per line of business; a hard cap of 10 or fewer |
| 2 | Repo · project filing cabinet | The project folder already on your disk | Register its path; nothing moves, nothing is copied |
| 3 | Chat · dedicated meeting room | A separate side chat under the same bot | One room per project; discussions never cross |
| 4 | Item · written commitment | The bot's own Items, listed on its Home tab | The bot opens them; an orange Needs you dot waits for you to decide |
| 5 | Worker · hired hand | A new, separate working session in the background | The manager sends it to do the heavy work; it reports back and leaves |

| Question | Answer |
| --- | --- |
| Where is the whiteboard? | The bot's Home tab in the right sidebar lists its Items; `⌘[` takes you from an open Item back to that list |
| Does registering a project move files? | No. Files stay where they are, and nothing is copied |
| Is a side chat a new person? | No. It's the same manager in a different room |

</details>

How do you file a new project when it arrives? Hold to one hard rule: **merge first, split later**.

I set four hard yardsticks: **Is it a long-term project I'll run for more than six months? Does it have entirely separate professional red lines of its own? Will it run several high-frequency scheduled automations a day that flood the screen? Does it deserve one of the 10-or-fewer permanent seats in the sidebar?** Only a project that meets two of these gets a new bot of its own. Everything else goes under an existing division bot first and runs as "its own folder + a dedicated side chat + one Item". If it grows big one day, in my experience splitting it out into its own bot takes a minute, with no rework.

### You get the idea, so why does it feel "a bit unmoored" at first?

The day I first set up "one bot running several projects", I actually felt shaky inside, as if I were hanging in midair with nothing to hold on to. When I dug into why, the reasons were very down to earth.

First, the sidebar's Bots section on top is arranged by "person" and the Projects section below it by "folder", and the two are many-to-many. The interface has no hard folder-style tree where "clicking a bot expands its ten child projects", so visually there is no sense of boundaries. Second, the bot, the manager, sits in its own desk folder and by default doesn't inherit the AGENTS.md and local skills in any particular project folder (what fully inherits a project's rules is the worker sent on site to do the work), so listening to a manager direct from a distance feels shaky. Third, I had only drawn the architecture diagram and hadn't actually run it.

Curing "unmoored" doesn't take ten more tutorials. Put down **three pieces of ballast** and it steadies at once:

1. **Sort heavy from light first; never force a merge**: a heavy project, where code changes many times a day and that carries lots of its own rules and scheduled automations, gets **a dedicated bot of its own, one to one**. Only light, scattered projects, mostly ledgers, communication, research and trial collaborations, go into a general division bot as a backstop.
2. **Put a hard project roster at the top**: at the very top of each general bot's MEMORY.md, keep a three-column table: project name | path on disk | current stage. Whenever you feel shaky, go into the Home Chat and drop in one line, "Show me the roster of projects you're holding", and in a second you've taken stock of every project.
3. **Run two real projects for three days straight**: as you watch it report from the roster, send workers who deliver real files, and raise Needs you for you to click a button, the floating feeling goes away on its own.

![Orca's field rule against feeling unmoored: heavy and light in layers × 3 pieces of ballast. Two cards compare heavy projects, which get one dedicated bot each, with light, scattered projects, which go to a division bot as backstop. Below them, three steps: sort heavy from light, put up a hard roster, and stop and run it for 3 days.](img/figure-04.jpg)

*Figure 4, translated from the original.*

<details>
<summary>Redrawn version of figure 4</summary>

![Orca's field rule against feeling unmoored: heavy and light in layers × 3 pieces of ballast. Two cards compare heavy projects, which get one dedicated bot each, with light, scattered projects, which go to a division bot as backstop. Below them, three steps: sort heavy from light, put up a hard roster, and stop and run it for 3 days.](img/figure-04.svg)

*Figure 4, redrawn from the original.*

</details>

<details>
<summary>Text version of figure 4</summary>

**Orca's field rule against feeling unmoored: heavy and light in layers × 3 pieces of ballast.** Not every project belongs in the same bot: tell heavy from light, set up a hard ledger, and run it for real for 3 days.

| | Heavy projects → one dedicated bot each | Light, scattered projects → a division bot as backstop |
| --- | --- | --- |
| Traits | Code changes many times a day; its own AGENTS.md and many skills of its own | Mostly ledgers, communication, research and one-off trial collaborations |
| Examples | Core product development, an automated content factory, the main e-commerce business | Key-account sales leads, industry research, day-to-day scheduling follow-up |
| Rule | Never force a merge; keep your feet on the ground; grant the bot the project's secrets as needed | MEMORY.md always carries the project roster at the top, for a one-second check at any time |

**3 steps that steady you right away**

| Step | What to do |
| --- | --- |
| 1. Sort heavy from light | Heavy projects get a dedicated bot; light work goes into a division bot |
| 2. Put up a hard roster | A 3-column table at the top of MEMORY.md: Project, Path, Stage |
| 3. Stop and run it for 3 days | Accept it on 2 real projects; if it feels off, in my experience you can split it out in 1 minute, any time |

A sense of control doesn't come from reading 10 more tutorials. It comes from running real work for 3 days straight and delivering.

</details>

## Try it

Set up the project roster from the second piece of ballast, then ask the bot for it.

1. Open the bot's `MEMORY.md`. It lives in the bot's own folder: `~/.orca/bots/<the bot's folder>/MEMORY.md` on a standard install.
2. Put the roster at the top, under the `# Memory` heading Orca starts the file with. The two rows here are made up; use your own projects:

   ```markdown
   # Memory

   ## Project roster

   | Project | Path | Stage |
   | --- | --- | --- |
   | Acme storefront | ~/code/acme-storefront | Building checkout |
   | Northwind leads | ~/work/northwind-leads | Waiting on contract |

   One line per fact, newest first. Longer notes go in memory/<topic>.md.
   ```

   Orca treats table rows and headings as layout, not facts: it keeps them as they are, and the nightly memory tidy-up works only on fact lines. New facts go above the first list line, or at the end of the file when it has none, so the roster stays on top.
3. In the bot's Home Chat, send:

   ```text
   Show me your project roster.
   ```

   Each chat starts with the first 200 lines of MEMORY.md loaded, so the bot answers from the table without searching for it.

Keep Stage to a few words. Orca's built-in rules tell a bot to keep lasting facts in MEMORY.md and work state (pull requests, what it is waiting on) in Items, so the details of each project's progress belong on its Items.

## Verified against Orca

| # | Claim | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Each bot has its own folder holding SOUL.md and MEMORY.md. | confirmed | `src/main/bots/bot-home.ts:1` `src/main/bots/bot-home.ts:185-192` `docs/site/content/docs/bots/security.mdx:15` |
| 2 | SOUL.md says who the bot is and how it works; MEMORY.md is its memory, which every chat with it starts from. | confirmed | `src/main/bots/bot-home.ts:149-150` `docs/site/content/docs/bots/index.mdx:46` |
| 3 | A project is a folder already on disk; adding it records its path and moves or copies nothing. | confirmed | `src/shared/repository/repo-types.ts:44-46` `src/cli/skills/guides/orca-cli.md:143-144` `docs/site/content/docs/first-session.mdx:17` |
| 4 | A side chat is a separate topic with the same bot. | confirmed | `src/renderer/src/i18n/locales/en.json:33543` `docs/site/content/docs/bots/index.mdx:46` |
| 5 | Bots open Items themselves, and each Item belongs to one bot. | confirmed | `src/main/bots/bot-preamble.ts:74` `src/shared/bots/bot-items.ts:1-2` |
| 6 | An Item that needs a decision is set to Needs you, with the bot's options as buttons. | confirmed | `src/main/bots/bot-preamble.ts:75` `docs/site/content/docs/bots/index.mdx:60` `src/renderer/src/components/bots/items/BotItemQuickReplyRows.tsx:1-3` |
| 7 | Needs you shows as an orange-red card (body) or a red dot (figure 3). | corrected | `src/renderer/src/components/bots/items/BotItemStatusIcon.tsx:3` `src/renderer/src/components/bots/items/BotItemStatusIcon.tsx:31` `src/renderer/src/assets/main.css:397` |
| 8 | A bot hands code work to a worker instead of doing it itself. | confirmed | `src/main/bots/bot-preamble.ts:119` `docs/site/content/docs/bots/index.mdx:48` |
| 9 | A worker with its own worktree works inside the project folder. | corrected | `docs/site/content/docs/bots/index.mdx:48` `docs/site/content/docs/bots/security.mdx:93` `src/shared/orca-profiles/constants.ts:44-48` `src/shared/settings/default-global-settings.ts:40-43` `src/renderer/src/i18n/locales/en.json:11069-11070` `src/cli/skills/guides/orchestration.md:61-62` `src/cli/skills/guides/orchestration/references/placement-and-remote.md:3-4` |
| 10 | A worker is a new, separate agent session in the background (figure 3). | confirmed | `docs/site/content/docs/bots/index.mdx:48` |
| 11 | A worker reports back when it is done and then closes. | confirmed | `src/cli/skills/guides/orchestration.md:128` `src/cli/skills/guides/orchestration.md:134` `docs/site/content/docs/bots/index.mdx:48` |
| 12 | Each bot has its own list of Items, the whiteboard (figure 3): the bot's Home tab in the right sidebar. | confirmed | `src/renderer/src/components/right-sidebar/activity-bar/right-sidebar-default-activity-items.ts:52-54` `src/renderer/src/i18n/locales/en.json:33811` `docs/site/content/docs/bots/index.mdx:60` |
| 13 | `⌘[` opens the Items board instantly (figure 3, twice). | corrected | `src/renderer/src/components/right-sidebar/activity-bar/right-sidebar-default-activity-items.ts:55` `src/shared/keybindings/definitions-core-4.ts:188-199` `src/renderer/src/components/bots/items/use-bot-item-chords.ts:41-45` `src/shared/keybindings/definitions-core-4.ts:8-13` `src/shared/keybindings/definitions-core-2.ts:279-289` |
| 14 | The sidebar has the Bots section on top, listing bots, and the Projects section under it, listing projects. | confirmed | `src/renderer/src/components/sidebar/SidebarBotsSplit.tsx:58` `docs/site/content/docs/bots/index.mdx:23` `docs/site/content/docs/model/worktrees.mdx:102` |
| 15 | Bots and projects are many-to-many: a bot can work in any project, and binding it to one is optional. | confirmed | `src/main/bots/bot-preamble.ts:55` `src/main/bots/bot-preamble.ts:119` `src/renderer/src/i18n/locales/en.json:33604-33605` |
| 16 | The sidebar has no tree that expands a bot into its projects: projects are a separate list under the Bots section, and under a bot Orca lists its workers' workspaces. | confirmed | `src/renderer/src/components/sidebar/SidebarBotsSplit.tsx:58` `src/main/bots/bot-home.ts:109` `docs/site/content/docs/bots/index.mdx:48` `src/shared/bots/bot-sidebar-workspaces.ts:4-5` |
| 17 | A bot's chats run in its own folder, whose AGENTS.md Orca writes, and the bot keeps no project checkout there; so by default it does not load a project's AGENTS.md. | confirmed | `src/main/bots/bot-home.ts:138-157` `src/main/bots/bot-session-instructions.ts:33` `src/main/bots/bot-preamble.ts:109` |
| 18 | A bot does not load a project's local skills by default, only once that project is linked under its Skills or bound to it. | confirmed | `src/main/bots/bot-skill-projects.ts:1-2` `src/renderer/src/i18n/locales/en.json:2291` `src/main/bots/bot-session-instructions.ts:55-56` `src/main/bots/bot-project-runtime-env.ts:21-28` |
| 19 | A worker runs in a checkout of the project, so its agent finds the project's own AGENTS.md, skills and `.claude/` or `.codex/` configuration there. | confirmed | `docs/site/content/docs/bots/index.mdx:48` `docs/site/content/docs/model/worktrees.mdx:8` `docs/site/content/docs/agents/hooks-memory.mdx:12` |
| 20 | A project can later get a bot of its own: create the bot, reassign the open Items (they keep their links, comments and status) and hand it the workspaces. | confirmed | `docs/site/content/docs/bots/index.mdx:23` `docs/site/content/docs/bots/index.mdx:72` `src/main/bots/bot-preamble.ts:60` `src/renderer/src/i18n/locales/en.json:33370` |
| 21 | Splitting a project out to its own bot takes a minute, with no rework. | not in code | |
| 22 | A bot can be granted a project's secrets (figure 4). | confirmed | `src/renderer/src/i18n/locales/en.json:33604` `src/renderer/src/i18n/locales/en.json:33607` `src/main/bots/bot-project-runtime-env.ts:92` |
| 23 | A bot's folder is `~/.orca/bots/<folder>` on a standard install (Try it). | confirmed | `src/main/bots/bot-home.ts:93-98` `src/main/bots/bot-home.ts:122-128` |
| 24 | A new bot's MEMORY.md starts with `# Memory` and the line "One line per fact, newest first. Longer notes go in memory/<topic>.md." (Try it). | confirmed | `src/main/bots/bot-home.ts:195` `src/shared/bot-memory-lines.ts:24-25` |
| 25 | Table rows and headings in MEMORY.md are not facts; Orca keeps them as they are, and the memory tidy-up works only on facts (Try it). | confirmed | `src/shared/bot-memory-lines.ts:1` `src/shared/bot-memory-lines.ts:26-27` `src/main/bots/bot-memory-ops.ts:1-2` `src/main/bots/bot-memory-ops.ts:41-44` |
| 26 | A new fact goes above the first list line, or at the end when there is none (Try it). | confirmed | `src/shared/bot-memory-lines.ts:331-332` `src/shared/bot-memory-lines.ts:345-349` |
| 27 | Each chat starts with the first 200 lines of MEMORY.md loaded (Try it). | confirmed | `src/shared/bot-memory-lines.ts:7-8` `src/main/bots/bot-preamble.ts:178-181` |
| 28 | A bot's main chat is labeled Home Chat (Try it). | confirmed | `src/renderer/src/i18n/locales/en.json:33485` |
| 29 | Orca's rules tell a bot to keep lasting facts in MEMORY.md and work state in Items (Try it). | confirmed | `src/main/bots/bot-preamble.ts:73` |

The limits of 6 to 8 bots and never more than 10, the four yardsticks, the three pieces of ballast and the three-day trial are the author's own rules, not claims about Orca.

## Changes from the source

- The chapter title is the one in README.md's chapter table; the note under it gives the source heading.
- Needs you: the source calls the card orange-red in the text and a red dot in figure 3. Orca draws a Needs you Item as an orange dot (grey once stale), so the English says orange in both places.
- Workers: the source says the worker, with its own worktree, goes into the project folder. A worker's worktree is a separate checkout that Orca creates in its workspace directory (`~/orca/workspaces` by default), outside the project folder, and a plain folder project has no worktrees, so the worker works in the folder itself. The English says so.
- `⌘[`: figure 3 says `⌘[` brings up the Items board instantly. Orca has no shortcut for a bot's Items list (its Home tab in the right sidebar). On macOS, `⌘[` is "Back to Items" from an open Item to that list; elsewhere it moves to the previous terminal pane or goes back in the browser. Figure 3 now says the Home tab lists the Items and `⌘[` goes back to that list.
- Splitting a project out "in one minute, with zero rework" is stated as the author's experience, both in the text and in figure 4, because nothing in Orca's code settles how long it takes.
- Figure 3 is shown three ways. The original image has its Chinese text replaced in place by English (`docs/img/figure-03.jpg`). The artwork is the author's and is left as drawn, including the red dot on card 4's clipboard; the card's text says Needs you is orange. The words are shortened to fit, so the "what it really is" and "remember" tags read "It is" and "Note". They follow this chapter, including its corrections: the Items list is on the bot's Home tab, `⌘[` is "Back to Items", and Needs you is orange. A redrawn SVG (`docs/img/figure-03.svg`) says the same without the original's mascot illustrations; each card has a simple line icon instead. The collapsed text version has the full wording, as two tables with the title and subtitle on the line above them. In all three, the figure's question "does binding move files?" reads "does registering a project move files?", because Orca's "Bound project" is a different thing from adding a folder.
- Figure 4 is shown three ways. The original image has its Chinese text replaced in place by English (`docs/img/figure-04.jpg`). The artwork is the author's. The words are shortened to fit: the title drops "Orca's field rule" and the step labels are shorter. They follow this chapter, including the one-minute split stated as the author's experience. A redrawn SVG (`docs/img/figure-04.svg`) says the same without the original's mascot illustrations; simple line icons stand in, and the roster drawn in step 2 is a plain grid, without the name and column headings the original writes on it, because the step text gives them. The collapsed text version has the full wording, as two tables with the title, subtitle, step heading and closing line around them. In all three, the figure's "bind the repo's secrets as needed" reads "grant the bot the project's secrets as needed", Orca's own wording.
- "Try it" is new; the source has no example.
