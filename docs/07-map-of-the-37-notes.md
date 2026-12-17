# The map of all 37 field notes, and where to read them

> Translated from "7. The map of all 37 field notes, plus the way into the full reference site" in [Phil's article](https://x.com/lhfflb/status/2133174616017498620). Checked against Orca v1.4.312.

In two days I wrote 37 field notes, more than 100,000 characters of them. This article is, in effect, their core pressed into a single **overview field card**.

The rest is look-it-up detail: the four groups of essential keyboard shortcuts, why a fork isn't renamed automatically, what dragging on the Workspace board actually changes, how to use parent and child worktrees, how to file projects away in bulk with Project Groups, everything AI Vault can do, every column of the three local SQLite tables, and more. I've sorted all of it into 6 groups.

I suggest you save the **"Using Orca well: map of all 37 field notes"** image below. Day to day, run your system by this field card; when a button or icon in the interface stumps you, find its number and go straight to that note:

![Using Orca well: map of all 37 field notes. Six cards, one per group, list the notes in each group by number: interface and keyboard flow, multi-bot organization, Items and what's under the hood, the two sections working together and automation, foundation, and long-term goals and mindset. A footer banner gives the address of the complete field reference.](img/figure-10.jpg)

*Figure 10, translated from the original.*

<details>
<summary>Redrawn version of figure 10</summary>

![Using Orca well: map of all 37 field notes. Six cards, one per group, list the notes in each group by number: interface and keyboard flow, multi-bot organization, Items and what's under the hood, the two sections working together and automation, foundation, and long-term goals and mindset. A footer banner gives the address of the complete field reference.](img/figure-10.svg)

*Figure 10, redrawn from the original.*

</details>

<details>
<summary>Text version of figure 10</summary>

**Using Orca well: map of all 37 field notes.** Two days of hands-on work, 100,000+ characters and 91 diagrams, in 6 groups to look things up by. The complete field reference, with every diagram: luolaoshi.club/guides/orca.

| Group | Notes |
| --- | --- |
| 01 Interface and keyboard flow (13 notes) | 01–04 Home Chat and side chats · closing tabs and notifications<br>06 Four groups of essential shortcuts for keyboard-only work · 09 Crescent-moon sleep<br>13–16 Right-click menu · filters · workspace statuses<br>26 The Project Group drawer · 29 Several chats side by side |
| 02 Multi-bot organization (7 notes) | 07 Running 100+ projects with 10 bots or fewer<br>08 Bound project as an access card · 11 Three layers of roles<br>12 Rule inheritance · 18 The upper and lower sections<br>19 Three pieces of ballast · 21 Hand to bot |
| 03 Items and what's under the hood (5 notes) | 17 The philosophy that a chat is not a task<br>20 Six status engines and the five-layer funnel against overflow<br>31 Four fatal flaws of chat alone · 32 Switching back to a deep chat<br>37 Three SQLite tables × the post-office wake-up |
| 04 The two sections working together, and automation (4 notes) | 33 0 to 1 in the Projects section · 1 to N handed to a bot<br>35 Chatting by hand at the front × mining in the back<br>28 Roster × Item × loop<br>25 Native webhooks and their 4 guardrails |
| 05 Foundation: orchestration and history (5 notes) | 15 Worktrees · 22 Parent and child worktrees<br>23 Local CLI orchestration and its 4 guardrails<br>24 The truth about the Workspace board, and the big cleanup<br>27 AI Vault brings together the history of 26 tools |
| 06 Long-term goals and mindset (3 notes) | 30 The folder × window × Item iron triangle<br>34 Three layers of compounding from wrestling with tools<br>36 30-second sync × cognitive debt<br>Hand execution to the AI; keep the map in your own hands |

</details>

**The 6 groups at a glance:**

- **01 Interface and keyboard flow (13 notes · #01–06, 09–10, 13–14, 16, 26, 29)**: the Home Chat and side chats, where a closed tab goes, crescent-moon sleep and the sidebar's status icons, the filter menu, the Project Group as a folding drawer, and several chats side by side on one branch.
- **02 Multi-bot organization (7 notes · #07–08, 11–12, 18–19, 21)**: running 100+ projects with 10 bots or fewer, Bound project as an access card, how the three layers of agent, worker and bot differ, where rule inheritance stops, the three pieces of ballast, and Hand to bot….
- **03 Items and what's under the hood (5 notes · #17, 20, 31–32, 37)**: the philosophy that a chat is not a task, the six status engines and the five-layer funnel I sort Items into, the four fatal flaws of chat alone, getting from an Item back to its meeting room for a deep chat (one second, by my count), and a teardown of the three SQLite tables and the post-office wake-up.
- **04 The two sections working together, and automation (4 notes · #25, 28, 33, 35)**: exploring 0 to 1 in the Projects section versus handing 1 to N to a bot and stepping back, the roster × Item × loop combination, deep chats at the front × mining in the back, and Orca's native webhooks with their 4 guardrails.
- **05 Foundation: orchestration and history (5 notes · #15, 22–24, 27)**: worktrees and parent and child worktrees, orchestration through the local `orca` CLI and its 4 guardrails, the truth about the Workspace board and the big cleanup, and AI Vault, which brings together the history of 26 tools, searches it (in about 15 ms, by my measure) and resumes a conversation in place.
- **06 Long-term goals and mindset (3 notes · #30, 34, 36)**: the iron triangle for goals that span months or years, the three layers of compounding from wrestling with tools, and the 30-second sync × the three lines of defense against cognitive debt.

### Where can you read the whole field reference?

I've turned this set of Orca field notes into a public online reference site, with text and diagrams throughout, that you can browse by number:

**Online field reference**: [https://luolaoshi.club/guides/orca](https://luolaoshi.club/guides/orca) (in Chinese)

## Verified against Orca

| # | Claim | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | A bot has a Home Chat and side chats. | confirmed | `src/renderer/src/i18n/locales/en.json:33484-33485` `docs/site/content/docs/bots/index.mdx:31` |
| 2 | Closing a tab does not delete its chat; the conversation can be reopened from history. | confirmed | `src/renderer/src/store/slices/tabs/tabs-close-actions.ts:123` `docs/site/content/docs/agents/native-chat.mdx:52` |
| 3 | Crescent-moon sleep has six states. In the code, sleep is one state of a whole workspace, shown with the moon ("Sleeping"); Orca's docs list six status indicators for agents, none of them the moon, and the sidebar draws more glyphs than that for its nine workspace statuses. | corrected | `src/renderer/src/components/sidebar/workspace-card/surface/WorktreeCardStatusSlot.tsx:127-133` `src/renderer/src/components/sidebar/workspace-card/surface/WorktreeCardStatusSlot.tsx:143-148` `src/renderer/src/components/sidebar/workspace-card/surface/WorktreeCardStatusSlot.tsx:197` `src/renderer/src/i18n/locales/en.json:9906` `docs/site/content/docs/model/agents-sessions.mdx:17-24` `src/shared/worktree/row-display/worktree-status-rollup.ts:4-13` `src/renderer/src/components/sidebar/workspace-card/surface/StatusIndicator.tsx:53-132` `src/renderer/src/i18n/locales/en.json:28687-28695` |
| 4 | The sidebar has a filter menu that hides things without deleting them, such as sleeping workspaces. | confirmed | `docs/site/content/docs/agents/hibernation.mdx:44` `src/renderer/src/components/sidebar/worktree-list/controls/SidebarFilter.tsx:189` `src/renderer/src/i18n/locales/en.json:9259-9260` |
| 5 | A workspace's right-click menu has "Move to Status", and the statuses are Todo, In progress, In review and Done. | confirmed | `src/renderer/src/i18n/locales/en.json:9472` `src/renderer/src/i18n/locales/en.json:10284-10287` |
| 6 | A Project Group is a sidebar group that folds, and projects can be moved into it. | confirmed | `src/renderer/src/i18n/locales/en.json:9494` `src/renderer/src/i18n/locales/en.json:9460` `src/renderer/src/i18n/locales/en.json:9465` `src/shared/project/groups/project-group-types.ts:17` |
| 7 | Several chats can run side by side in one workspace, as tabs (⌘⌥T) and splits (⌘D). | confirmed | `src/shared/keybindings/definitions-core-2.ts:86-96` `src/shared/keybindings/definitions-core-4.ts:123-132` `docs/site/content/docs/model/tabs-panes-splits.mdx:8` |
| 8 | A fork is not renamed automatically: it keeps its source's name. | confirmed | `src/main/native-chat/agent-session-journal/journal-fork-stages.ts:150` `src/main/native-chat/agent-session-wire/acquisition/structured-agent-session-fork.ts:35` |
| 9 | Bound project is an optional bot setting. | confirmed | `src/renderer/src/i18n/locales/en.json:33604-33605` |
| 10 | An agent, a worker and a bot are different things: an agent session runs in a terminal, a bot hands code work to workers, and a bot has its own name, memory and folder. | confirmed | `docs/site/content/docs/model/agents-sessions.mdx:8` `docs/site/content/docs/bots/index.mdx:48` `docs/site/content/docs/bots/index.mdx:13` |
| 11 | Rule inheritance stops at the bot: a bot's chats run in its own folder, while a worker runs in a checkout of the project and picks up its configuration. | confirmed | `src/main/bots/bot-home.ts:138-157` `src/main/bots/bot-session-instructions.ts:33` `docs/site/content/docs/agents/hooks-memory.mdx:12` |
| 12 | The sidebar has the Bots section above the Projects section by default. | confirmed | `src/renderer/src/components/sidebar/index.tsx:305` `src/renderer/src/store/slices/ui/ui-slice-bot-preference-actions.ts:85` `src/renderer/src/i18n/locales/en.json:30847` `src/renderer/src/i18n/locales/en.json:26874` |
| 13 | A workspace's right-click menu has "Hand to bot…". | confirmed | `src/renderer/src/i18n/locales/en.json:33370` `src/renderer/src/components/bots/hand-to-bot/WorktreeHandToBotMenuItem.tsx:29` |
| 14 | A chat is not a task: an Item is its own record, tied to one bot and one of its chats. | confirmed | `src/shared/bots/bot-items.ts:1-2` |
| 15 | An Item has six statuses: Planned, In progress, Waiting, Needs you, Done, Canceled. | confirmed | `src/shared/bots/bot-items.ts:8-15` `src/renderer/src/i18n/locales/en.json:33803-33809` |
| 16 | Items pass through a five-layer funnel. Orca's Items tab sorts them into seven groups (Needs you, In progress, Waiting, Planned, Snoozed, Stale, Closed), with Stale after 5 days by default; nothing in the code names five layers. | not in code | `src/shared/bots/bot-item-groups.ts:40-48` `src/shared/bots/bot-items.ts:366` |
| 17 | An Item has a Chat link back to the chat it came from. | confirmed | `src/renderer/src/components/bots/items/BotItemChatLink.tsx:20-37` |
| 18 | Getting back to that chat takes one second. | not in code | |
| 19 | The Items database has three tables: `items`, `item_events` and `item_links`. | confirmed | `src/main/bots/bot-items-schema.ts:62-75` `src/main/bots/bot-items-schema.ts:108-132` `src/main/bots/bot-items-schema.ts:145-151` |
| 20 | The post-office wake-up: a comment is stored with its mail owed, and the mail goes to the chat through `orchestration.db`. | confirmed | `src/main/runtime/rpc/methods/bots-items-owner-comment.ts:55-58` `src/main/runtime/rpc/methods/bots-items-mail.ts:231-244` `src/main/runtime/orchestration/db/orchestration-db-file.ts:4-7` |
| 21 | Orca has native webhook automations. | confirmed | `docs/site/content/docs/bots/connectors.mdx:147` |
| 22 | Webhooks have four guardrails: match conditions (`where=`, `contains=`), picked fields (`pick=`), folding calls about one subject into one run (`subject-from=`), and Copy URL in the app while no CLI command prints a key. | confirmed | `src/cli/webhooks/webhook-trigger-spec.ts:107-110` `src/cli/webhooks/webhook-trigger-spec.ts:112` `src/cli/webhooks/webhooks.ts:1` `src/renderer/src/i18n/locales/en.json:31778` |
| 23 | Orca works in git worktrees, and a worktree can have a parent and children. | confirmed | `docs/site/content/docs/model/worktrees.mdx:8` `docs/site/content/docs/model/worktrees.mdx:126` `src/renderer/src/i18n/locales/en.json:9493` |
| 24 | Orchestration runs through the local `orca` CLI. | confirmed | `docs/site/content/docs/cli/orchestration.mdx:8` `docs/site/content/docs/cli/orchestration.mdx:44-52` |
| 25 | Orchestration has four guardrails, in Settings: the skill's Agent coverage, Nested worker depth (4 by default), Auto-close finished workers (2 minutes after a worker finishes) and Let coordinators approve worker permission prompts. | confirmed | `src/renderer/src/components/settings/orchestration/OrchestrationPane.tsx:145` `src/renderer/src/i18n/locales/en.json:11432` `src/renderer/src/components/settings/orchestration/OrchestrationHostWorkerSettings.tsx:71-103` `src/renderer/src/i18n/locales/en.json:11413-11420` `src/shared/orchestration/workers/nested-worker-depth.ts:9` `src/shared/orchestration/workers/worker-auto-close.ts:56` |
| 26 | The Workspace board organizes workspaces by status: dragging a card to another lane changes its status. Orca also has a Workspace Cleanup for deleting workspaces in bulk. | confirmed | `src/renderer/src/i18n/locales/en.json:9255` `src/renderer/src/i18n/locales/en.json:9339` `src/renderer/src/components/sidebar/workspace-board/drag/use-workspace-kanban-native-drag.ts:9-11` `src/renderer/src/components/sidebar/workspace-board/drag/WorkspaceKanbanPinDropTarget.tsx:36` `src/renderer/src/i18n/locales/en.json:25995` |
| 27 | AI Vault reads the history of 26 tools. Orca's list has 26 entries; two of them, OpenCode and OpenCode 2, read the same store. | confirmed | `src/shared/ai-vault/contracts/ai-vault-types.ts:6-33` `src/shared/ai-vault/contracts/ai-vault-types.ts:57-61` |
| 28 | AI Vault's search takes about 15 ms. Orca keeps a full-text index, but the code sets no time. | not in code | |
| 29 | AI Vault resumes a past conversation in place. | confirmed | `docs/site/content/docs/agents/session-history.mdx:8` `docs/site/content/docs/agents/session-history.mdx:42` |

The number of notes, characters and diagrams, the six groups, and the author's own counts (four groups of shortcuts, three pieces of ballast, four fatal flaws, the iron triangle, three layers of compounding, three lines of defense) are not claims about Orca. The four groups of essential shortcuts are the author's choice; each one is checked in the note it belongs to. "Guardrail" is the author's word, not Orca's: rows 22 and 25 name the four features each note counts, and the count of four is the author's grouping.

## Changes from the source

- Crescent-moon sleep: the source lists "crescent-moon sleep, 6 states." In Orca, sleep is one state of a whole workspace, marked with the moon ("Sleeping"). The author's note 09 sets the moon beside six sidebar status icons; Orca's docs list six status indicators, none of them the moon, and the sidebar draws more glyphs than that. The English says "crescent-moon sleep and the sidebar's status icons" and gives no count (row 3).
- "One second" to get back to the meeting room, "about 15 ms" for a search, and the "five-layer funnel" are kept as the author's own figures and attributed to the author (rows 16, 18 and 28).
- Figure 10 is shown three ways. The original image has its Chinese text replaced in place by English (`docs/img/figure-10.jpg`); the artwork is the author's, the note numbers stay as printed, and the words are shortened to fit and follow this chapter. A redrawn SVG (`docs/img/figure-10.svg`) keeps the original's layout, six group cards and a footer banner. The collapsed text version has the full wording, as a table with the figure's title, subtitle and site line in the paragraph above it. The figure's last line, "hand execution to the AI; keep the map in your own hands," is in group 06's card and cell, where it sits in the figure.
- Figure 10 puts notes 13–16 under group 01, while the list below it puts note 15 in group 05. Both are kept as printed.
- "(in Chinese)" is added after the link to the author's site.
- Idioms are rendered by meaning: "pressing the core bones" becomes "pressing the core," "dictionary-level details" becomes "look-it-up detail," "find the steed by its picture" becomes "to look things up by," and getting "stuck" on a button becomes a button that "stumps you."
