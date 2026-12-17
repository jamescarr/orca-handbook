# Mechanism 3: you work the front, bots run the back

> Translated from "5. Core mechanism 3: you work the front of house by hand, bots do the work in the back on their own" in [Phil's article](https://x.com/lhfflb/status/2133174616017498620). Checked against Orca v1.4.312.

Once I had the organization set up and Items running end to end, I ran into a particularly interesting thing in practice.

At first I put every new idea into chats in the **Bots section** at the top. I ended up with dozens of windows open, and the **Activity** inbox at the top left stayed so quiet it seemed broken. Yet if I said nothing more than "hello" to an AI down in the **Projects section**, Activity lit up with a new entry the moment it finished replying.

Once I had dug through the filtering rules underneath, I could only applaud: **these are two rhythms the designers built in on purpose!**

- The **Projects section** below is your **front-line workbench**, designed for the **0 to 1 exploring stage**. Every reply that finishes lights up Activity at the top left, so you never miss one. When a new idea hasn't taken shape yet, when you are writing research notes, building an early prototype, or need to grind through your thinking one exchange at a time, create a folder, put it in the Projects section and chat there. Send a message, switch away to something else, and the moment the AI finishes, Activity lights up right on time and pulls you back.
- The **Bots section** above is your **self-governing manager's office**, designed for the **1 to N stage, when the work is mature and you step back**. Ordinary chats are silent by nature: a hundred exchanges and Activity at the top left stays empty. **The main doorbell is the Needs you Item card.** Activity also lists a bot's agent that has stopped on a question or a permission request, a bot turn that failed, and a request for access to a bot. Outside Activity, a bot can still send a desktop notification when a chat, automation or worker finishes, under its **Task complete** switch, which is on for a new bot; turn it off in the bot's settings for a bot that should stay quiet.

Once I had these routing rules figured out, the whole life cycle of a project fell into place: **in the early 0 to 1 stage, talk it through by hand in the Projects section and put an AGENTS.md in the root folder to set the conventions → once the process runs smoothly and you don't want to watch it every day, right-click the workspace and choose Hand to bot…** (only the owner changes and nothing moves: the workspace moves under the bot in the sidebar, and its running AI agents keep running for the bot, with no restart) → attach a long-lived Item and a scheduled automation, and step all the way back to the boss's chair.

![When to chat in the Projects section, and when to hand it to the Bots section? Two cards compare stage 1, exploring in the Projects section where every reply notifies, with stage 2, stepping back to the Bots section where chats are silent and Needs you Items knock; three numbered steps and a closing line follow.](img/figure-07.jpg)

*Figure 7, translated from the original.*

<details>
<summary>Redrawn version of figure 7</summary>

![When to chat in the Projects section, and when to hand it to the Bots section? Two cards compare stage 1, exploring in the Projects section where every reply notifies, with stage 2, stepping back to the Bots section where chats are silent and Needs you Items knock; three numbered steps and a closing line follow.](img/figure-07.svg)

*Figure 7, redrawn from the original.*

</details>

<details>
<summary>Text version of figure 7</summary>

**When to chat in the Projects section, and when to hand it to the Bots section?** Orca's two-stage best practice: let the notification mechanism decide where you chat.

| | Stage 1: 0 to 1, exploring and incubating → Projects section | Stage 2: 1 to N, mature, stepping back → Bots section |
| --- | --- | --- |
| Activity | Every reply notifies (even a "hello" lights it up) | Chats are silent; Needs you Items knock |
| Fits | The idea is fuzzy, and you need to talk it through one exchange at a time to get guidance | The path works and you want to step back; hand-offs across days, and automations that run on their own |
| How | Create a project folder, go into the workspace and talk in depth | Hand it to a dedicated bot; attach a long-lived Item and a loop |

| Step | What you do |
| --- | --- |
| 1 | Create a folder in the Projects section and talk it through slowly |
| 2 | Once the chat is mature, step back: right-click and choose "Hand to bot…" |
| 3 | The bot looks after it silently; Items knock and you decide |

Exploring: go to the Projects section for frequent notifications. Mature: hand it to the Bots section to run silently, where Needs you Items knock.

</details>

## A more satisfying native way to play it: one folder, deep chats in the front, mining in the back, plus native webhooks

A lot of people worry: "If I hand a topic to a bot up top to run automatically on a schedule every day, can I still discuss it freely down in the Projects section later?"

**No conflict at all, because both sections read and write the same project folder on disk!** (One exception: for code changes in a git project, a bot hands the work to a worker in its own worktree, so those changes stay out of your checkout until you merge them.)

First, a big pitfall to avoid. Orca supports both "project automations" and "bot automations," but **99% of business work should not be built under the Projects section**. A project automation can't attach to an Item, has no long-term memory, and rings the Activity bell at the top left after every run. It nags you every day until you can't think in peace. It is only good for the 1% of purely mechanical housekeeping on a code repo (running the unit tests in the middle of the night, say).

The way that really works is a three-step **"front of house, back of house"** routine:

1. **Run one real sample by hand first**: never blindly set up an empty schedule. First take one piece of real material and run "pull → organize → break it down the way you want" all the way through by hand, and lock in the standard.
2. **Hand the back of house to a dedicated bot that works silently on its own**: open a long-lived Item in Waiting, and attach a bot scheduled automation or an event-triggered one. Every day it works quietly in the background, writes the latest results into the shared folder and leaves a two-line summary on the Item. Activity at the top left stays empty the whole time; the bot pushes Needs you only when something really changes or needs you to decide.
3. **In the front of house, go into the Project Group and dig into the new results whenever you like**: down in the Projects section, put the several folders around one topic into the same **Project Group** (a pure folding drawer that never touches the files on disk). On the weekend, take a cup of coffee and open it: the bot in the back has quietly built up a week of fresh material, and you start chatting and working it through right there in the Projects section, with a notification on every reply.

If you also want Orca to take real-time pushes from outside systems (GitHub, a form, email, or another machine, say), just use **Orca's own built-in webhook automations**. They come with four very considerate engineering guardrails:

- **Condition filters**: write the conditions to match in the trigger rule, and irrelevant heartbeats that don't match are stopped at the door. **They don't wake the model; nothing is wasted.**
- **Pick only the fields you need**: only the few key fields go into the context, and the complete raw data is saved to disk automatically for reference.
- **Fold repeats for one object so they don't flood you**: name the field that identifies the object. While a run for that object is still unfinished, further callbacks for the same object fold into that run instead of starting another, so you never get a pile of duplicate windows.
- **Keep the key from leaking**: the command line deliberately never prints the full webhook URL with its key. You copy it only with "Copy URL" on the card in the interface, so the key never gets pasted into a chat box by mistake.

![Cheat sheet: Orca's background automations and native webhooks. Two cards compare project automations with bot automations, a panel lists the four guardrails of Orca's native webhooks, and a closing line gives the golden rule of sharing one folder on disk.](img/figure-08.jpg)

*Figure 8, translated from the original.*

<details>
<summary>Redrawn version of figure 8</summary>

![Cheat sheet: Orca's background automations and native webhooks. Two cards compare project automations with bot automations, a panel lists the four guardrails of Orca's native webhooks, and a closing line gives the golden rule of sharing one folder on disk.](img/figure-08.svg)

*Figure 8, redrawn from the original.*

</details>

<details>
<summary>Text version of figure 8</summary>

**Cheat sheet: Orca's background automations and native webhooks.** Deep chats by hand in the front, bots working on their own in the back, all running on Orca's native features.

| Project automation (only for the 1% of mechanical housekeeping) | Bot automation (first choice for the 99% of business work) |
| --- | --- |
| Can't attach to an Item: results are scattered across chats with no one looking after them | Attaches straight to an Item: silent most of the time, pushes Needs you only when something changes |
| Rings the bell on every run: it knocks on Activity every day and breaks your thinking | Carries the context on: it can keep running in one dedicated side chat and gets more accurate the more it runs |
| No long-term memory: fits running unit tests on a pure code repo | Supports fixed schedules, one-time reminders (Once) and event triggers |

**The 4 engineering guardrails of Orca's native webhooks** (take outside callbacks without a flood of windows):

| # | Guardrail | What it does |
| --- | --- | --- |
| 1 | Condition filters | A call that doesn't match doesn't wake the AI |
| 2 | Pick fields as needed | Saves context and keeps it from bloating |
| 3 | Fold one object | Repeat calls are merged, so windows don't pile up |
| 4 | Key isolation | The command line doesn't print the link |

The golden rule: share one folder on disk. The bot in the back mines silently and saves to disk; in the front you go into the Projects section whenever you like and work it through by hand.

</details>

## Try it

A bot creates its own automations from its chat, and only a bot's own chat can link one to an Item. So paste these into the chat of a bot (here called `scout`) and ask it to run them.

A scheduled automation that reports to a long-lived Item every morning. `12` is the Item's number, as `orca bot item list --bot scout` shows it; the Item must be the bot's own and still open:

```sh
orca automations create --bot scout --name "Daily digest" \
  --trigger daily --time 08:30 \
  --prompt "Pull yesterday's new material into the shared folder, then comment a two-line summary on item 12." \
  --item 12
```

A webhook automation that starts only for failed deploys, quotes two fields to the run, and folds repeat calls for one deploy into its unfinished run:

```sh
orca automations create --bot scout --name "Deploy failed" \
  --prompt "Say what failed and whether it needs me." \
  --on 'webhook.call where="body.status = failed" pick=body.service,body.url subject-from=body.deploy_id'
```

`--on` takes the place of `--trigger`, so the second command has no schedule. Webhooks reach the bot through Orca Cloud, so sign in to Orca first. The command prints no URL: copy it with **Copy URL** on the automation's card in the bot's chat.

## Verified against Orca

| # | Claim | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Activity is an inbox opened from its button on the app rail, the icon bar on the left edge of the window, right under Workspaces. It needs the App rail and Activity Center settings, which are on for new profiles and stay off for saved profiles that never chose. | confirmed | `docs/site/content/docs/activity.mdx:16` `src/renderer/src/components/app-rail/ActivityRailButton.tsx:22` `src/renderer/src/i18n/locales/en.json:10955` `src/renderer/src/i18n/locales/en.json:10968` `src/renderer/src/i18n/locales/en.json:35131` `src/shared/settings/default-experimental-settings.ts:13-15` |
| 2 | A finished turn in a chat in the Projects section is listed in Activity, whatever the reply was, even to a "hello". | confirmed | `src/renderer/src/components/activity/inbox/activity-inbox.ts:28-50` `docs/site/content/docs/activity.mdx:16` |
| 3 | Activity "shows 1" after a reply and "stays at 0" for bots. In the code, the Activity button shows a dot when there is something new; the number of rows appears in the header of the open inbox. | corrected | `src/renderer/src/components/app-rail/ActivityRailButton.tsx:92-98` `src/renderer/src/components/activity/inbox/ActivityInboxHeaderCount.tsx:8-23` `src/renderer/src/i18n/locales/en.json:26610` |
| 4 | A bot's chats do not raise Activity for finished turns, by design: a bot's finished turns are neither listed nor light the dot. | confirmed | `src/renderer/src/components/activity/inbox/activity-inbox-agent-entries.ts:23-31` `src/renderer/src/components/activity/inbox/activity-inbox-bot-workspace.ts:1-3` `src/renderer/src/components/activity/inbox/activity-inbox.ts:122-125` `src/renderer/src/components/activity/inbox/activity-inbox.ts:157-161` |
| 5 | The only way a bot reaches you in Activity is a Needs you Item. In the code, Activity also lists a bot's agent waiting on a question or permission, a bot turn that failed, and requests for access to a bot; a new bot also has its Needs permission, Task complete and Couldn't finish notification switches on. | corrected | `src/renderer/src/components/activity/inbox/ActivityInbox.tsx:75-79` `docs/site/content/docs/activity.mdx:16` `src/renderer/src/components/activity/inbox/activity-inbox.ts:86` `src/renderer/src/components/activity/inbox/activity-inbox.ts:242-246` `src/renderer/src/i18n/locales/en.json:2118-2123` `src/main/bots/bot-new-record.ts:33` |
| 6 | You can put an AGENTS.md in a project's root to set conventions for its agents; Orca leaves the file to the agent. | confirmed | `docs/site/content/docs/agents/hooks-memory.mdx:20` |
| 7 | Right-clicking a workspace offers "Hand to bot…". It is offered for git worktree workspaces, not for a Project Group's folder workspace, and only while bots are on. | confirmed | `src/renderer/src/i18n/locales/en.json:33370` `src/renderer/src/components/bots/hand-to-bot/WorktreeHandToBotMenuItem.tsx:1` `src/renderer/src/components/bots/hand-to-bot/WorktreeHandToBotMenuItem.tsx:11` `src/renderer/src/components/bots/hand-to-bot/WorktreeHandToBotMenuItem.tsx:21` `src/renderer/src/components/bots/hand-to-bot/WorktreeHandToBotMenuItem.tsx:29` |
| 8 | Handing over changes the owner without moving files: the workspace is placed under the bot's home in the sidebar, the same write as Set Parent. | confirmed | `src/renderer/src/components/bots/hand-to-bot/hand-to-bot-workspace.ts:1` `src/renderer/src/components/bots/hand-to-bot/HandToBotFlow.tsx:2-3` |
| 9 | The workspace's running agents keep running and work for the bot, with no restart. | confirmed | `src/renderer/src/i18n/locales/en.json:33358-33359` `src/renderer/src/i18n/locales/en.json:33367` |
| 10 | The Bots section and the Projects section always read and write the same project folder. In the code, a project is a registered path, a bot works with your files on its computer, and a plain folder's workspaces all point at the same folder; but for code changes in a git project, a bot's worker works in its own new worktree, so its changes stay out of your checkout. | corrected | `src/main/ipc/repos/local-repo-registration.ts:102-109` `docs/site/content/docs/bots/security.mdx:26` `src/cli/skills/guides/orca-cli/references/automations.md:30` `docs/site/content/docs/bots/index.mdx:48` |
| 11 | Orca has both project automations (run by a chosen agent in a project's worktree or workspace) and bot automations (run as a bot). | confirmed | `src/cli/skills/guides/orca-cli/references/automations.md:3` `src/cli/skills/guides/orca-cli/references/automations.md:36` `src/renderer/src/i18n/locales/en.json:30235` |
| 12 | A project automation can't attach to an Item: `--item` is refused without `--bot`. | confirmed | `src/cli/automations/automations.ts:137-139` `src/cli/specs/automations.ts:84` |
| 13 | A project automation has no long-term memory: each run starts a fresh terminal unless `--reuse-session` continues the last live one, while a bot automation keeps the bot's folder and memory. | confirmed | `src/cli/skills/guides/orca-cli/references/automations.md:3` `src/cli/skills/guides/orca-cli/references/automations.md:92` `docs/site/content/docs/cli/automations.mdx:95` |
| 14 | A project automation's run shows up in Activity every time: its agent's finished turn is in a workspace that is not a bot's. | confirmed | `src/cli/skills/guides/orca-cli/references/automations.md:3` `src/renderer/src/components/activity/inbox/activity-inbox.ts:28-50` `src/renderer/src/components/activity/inbox/activity-inbox-agent-entries.ts:23-31` `docs/site/content/docs/notifications.mdx:10` |
| 15 | A bot automation runs as the bot, in its folder, so its finished runs stay out of Activity; it attaches to the bot's Item with `--item`, and the bot asks you through Needs you. | confirmed | `src/cli/automations/automation-bot-create.ts:39` `src/cli/specs/automations.ts:80` `src/cli/automations/automation-item-link.ts:1-2` `src/cli/specs/bot-items.ts:76` |
| 16 | A bot automation can keep running in one chat, run after run (`--runs-in chat:<id>`). | confirmed | `src/cli/skills/guides/orca-cli/references/automations.md:90` `src/cli/automations/automation-bot-create.ts:117` |
| 17 | Bot automations support fixed schedules, a single run (Once) and events; Once and events are for bots only. | confirmed | `src/cli/skills/guides/orca-cli/references/automations.md:36` `src/cli/automations/automation-bot-create.ts:175-181` `src/renderer/src/i18n/locales/en.json:30213` |
| 18 | Waiting is an Item status; a bot in Waiting names what will wake it and links that automation to the Item; a bot can comment on an Item. | confirmed | `src/renderer/src/i18n/locales/en.json:33809` `src/cli/specs/bot-items.ts:78` `src/cli/specs/bot-items.ts:84-87` |
| 19 | A Project Group you make from a project's menu ("New Project Group") only groups projects in the sidebar, and deleting a group leaves the project folders on disk (it can also remove the projects from Orca). A group made by importing a parent folder of several repos can also hold folder workspaces at the parent folder. | confirmed | `src/renderer/src/i18n/locales/en.json:9494` `src/renderer/src/i18n/locales/en.json:9459-9460` `src/renderer/src/i18n/locales/en.json:9056` `docs/site/content/docs/model/multi-repo-projects.mdx:56` `docs/site/content/docs/model/worktrees.mdx:154` `docs/site/content/docs/model/worktrees.mdx:162` |
| 20 | Orca has built-in webhook automations: any tool or script can call a bot's URL, through Orca Cloud. | confirmed | `docs/site/content/docs/bots/connectors.mdx:147` `docs/site/content/docs/bots/connectors.mdx:38` |
| 21 | Match conditions (`where=`): a call that doesn't match is ignored when it comes in and starts no run. | confirmed | `src/cli/webhooks/webhook-trigger-spec.ts:107` `src/cli/webhooks/webhooks.ts:57-61` `src/shared/connector-webhook-contract.ts:52-54` |
| 22 | Picking fields (`pick=`) quotes only those fields to the run; the whole call is saved in a file in the bot's folder. | confirmed | `src/cli/webhooks/webhook-trigger-spec.ts:109` `src/main/webhooks/webhook-call-file.ts:1-2` `src/cli/skills/guides/orca-cli/references/automations.md:116` |
| 23 | Several callbacks for one object within a few seconds are merged into one round. In the code, with `subject-from=` naming the object's field, calls with the same value fold into that object's run while it is unfinished; there is no time window. | corrected | `src/cli/webhooks/webhook-trigger-spec.ts:110` `src/main/persistence/scheduling-automations/automation-run-occurrence-folding.ts:24-39` `src/main/webhooks/webhook-call-runs.ts:315-320` |
| 24 | No CLI command prints a webhook's URL or key; the owner copies the URL with "Copy URL" on the automation's card. | confirmed | `src/cli/webhooks/webhooks.ts:1` `src/cli/webhooks/webhooks.ts:24-28` `src/cli/specs/webhooks.ts:6` `src/renderer/src/i18n/locales/en.json:31778` `src/renderer/src/components/bots/webhooks/WebhookCopyUrlButton.tsx:53` |
| 25 | Try it: `orca automations create` takes `--bot`, `--name`, `--prompt`, and `--trigger daily` with `--time HH:MM`. | confirmed | `src/cli/specs/automations.ts:41-44` `src/cli/specs/automations.ts:68` `src/cli/specs/automations.ts:80` |
| 26 | Try it: `--item <n>` links the automation to the bot's own open Item, and works only from one of the bot's own chats. | confirmed | `src/cli/specs/automations.ts:84` `src/cli/automations/automation-item-link.ts:11-22` `src/main/runtime/rpc/methods/bots-items-write-support.ts:46-57` |
| 27 | Try it: `orca bot item list --bot <name>` lists a bot's Items, and an Item is named by its number. | confirmed | `src/cli/specs/bot-items.ts:152-156` `src/main/runtime/rpc/methods/bots-items-write-support.ts:61-66` |
| 28 | Try it: `--on 'webhook.call where="<path> <op> <value>" pick=<paths> subject-from=<path>'` is a webhook rule, and `--on` takes the place of `--trigger`. | confirmed | `src/cli/webhooks/webhook-trigger-spec.ts:1` `src/cli/webhooks/webhook-trigger-spec.ts:104-112` `src/cli/automations/automation-event-trigger-spec.ts:42-43` `src/cli/automations/automation-bot-create.ts:190-196` |
| 29 | Try it: webhooks need you signed in to Orca, and after a save the CLI says to copy the URL from the automation's card. | confirmed | `docs/site/content/docs/bots/connectors.mdx:43-44` `src/cli/webhooks/webhooks.ts:75-83` |
| 30 | Bot chats are silent. In the code, outside Activity a bot's finished chat, automation run or worker can still send a desktop notification under its Task complete switch, which is on for a new bot; only a switch turned off, or a reply that is just the quiet marker, keeps it silent. | corrected | `src/renderer/src/i18n/locales/en.json:2120-2121` `src/main/bots/bot-new-record.ts:33` `src/shared/bot-notifications.ts:7-25` `src/renderer/src/components/native-chat/session/attention/structured-attention-dispatch.ts:111` `src/renderer/src/components/native-chat/session/attention/structured-attention-dispatch.ts:133-141` `src/renderer/src/components/native-chat/session/attention/structured-attention-dispatch.ts:189` `src/shared/bot-quiet-result.ts:3-4` |

## Changes from the source

- The source says Activity "immediately shows 1" after a reply in the Projects section and "stays at 0" for a hundred bot exchanges. The English says it lights up with a new entry, or stays empty, because the Activity button shows a dot rather than a number; the count of rows is in the open inbox's header (row 3).
- The source calls the Needs you Item card "the only main doorbell" for bots. The English calls it the main doorbell and adds the other things a bot can put in Activity: an agent stopped on a question or a permission request, a failed turn, and an access request (row 5). Figure 7's Stage 2 row and its footer drop "only" for the same reason.
- The source says ordinary bot chats are silent by nature. The English keeps that for Activity and adds that a bot can still send a desktop notification when a chat, automation or worker finishes, under its Task complete switch, which is on for a new bot (row 30). Figure 8's "silent most of the time" for bot automations should be read the same way.
- The source says both sections read and write the same project folder, with no exception. The English adds that for code changes in a git project a bot's worker works in its own worktree, so those changes stay out of your checkout until merged (row 10).
- The source says rapid callbacks for one object "within a few seconds" are merged into the same round. The English says what the code does: once a field names the object (`subject-from=`), further calls for it fold into its run while that run is unfinished, with no time window (row 23). Figure 8's third guardrail says "repeat calls" for the same reason.
- The source's parenthesis after "Hand to bot…" says, in a metaphor, that only the household registration changes and nobody moves house. The English says the plain thing: the workspace moves under the bot in the sidebar, no files move, and its agents keep running.
- The source's sub-heading under this section is a level-2 heading here, because the chapter's title is the only level-1 heading.
- Figures 7 and 8 are shown three ways. The original images have their Chinese text replaced in place by English (`docs/img/figure-07.jpg`, `docs/img/figure-08.jpg`); the artwork is the author's, and the words are shortened to fit and follow this chapter, including its corrections. Redrawn SVGs (`docs/img/figure-07.svg`, `docs/img/figure-08.svg`) say the same without the originals' illustrations. Each collapsed text version has the full wording: its title and subtitle, then its tables, then its closing line.
- Idioms are rendered by meaning: slapping the table in admiration becomes "I could only applaud," and "the boss's seat" becomes "the boss's chair."
- The "Try it" section is an addition; it is not in the source.
