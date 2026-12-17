# What Orca is, and how to start on day one

> Translated from "1. The basics first: what exactly is Orca, and how do you get going on day one?" in [Phil's article](https://x.com/lhfflb/status/2133174616017498620). Checked against Orca v1.4.312.

If you have only just heard of Orca, don't let the pile of geek jargon online scare you off.

**Orca is not a new large language model. It is a "multi-AI workbench" installed on your computer.**

You don't have to give up the AI tools you already use, such as Claude Code and Codex. Orca is like one big office desk that these agents plug into, and it solves one problem for you: **when you are moving different pieces of work forward with a dozen or even a hundred AIs at once, how to seat them, how to keep track of progress, and how to keep them out of each other's way.**

The first time you open it after installing, don't rush to study the advanced switches. Get the **4 basics** straight and you can be working within 3 minutes:

1. **The left sidebar has an upper and a lower part**: the upper part is the **Bots section** (a handful of AI employees, each settled into one line of business), and the lower part is the **Projects section** (real folders on your computer's disk). Registering a folder in Orca only records its address. **Nothing is moved and no file is copied**; the original directory is left exactly as it was.
2. **Under each bot there is a "Home Chat" and "side chats"**: the Home Chat is like a main inbox. A quick question or an odd job goes straight into it. When you mean to move one specific project forward, open a separate side chat as its dedicated meeting room. The same AI employee sits in it, but the record of the discussion is kept completely apart and never crosses over.
3. **For several chats on one project, spread them across the tab bar**: many people who come from other tools are used to stacking dozens of conversations down the left sidebar, and within a few days they can no longer dig through them. The Orca habit is to **open tabs across the tab bar (⌘⌥T)** or **split the pane (⌘D)**, so the left sidebar always stays clean.
4. **Close a tab and the record is not lost; a chat you leave idle stops using memory on its own, and a sleeping workspace wears a "little crescent moon"**: when there are too many tabs, just press ⌘W to close one. That only puts the case file away in a drawer: the chat history and the files on disk are all still there, and search finds the chat again at any time (the author reports that it takes a second). ⌘⇧T reopens a closed terminal, editor or browser tab, but not a chat. A chat you leave alone gives its memory back without being asked: after 30 idle minutes by default, Orca ends the chat's agent and keeps the chat. An agent running in a terminal does the same only if you turn on the experimental **Agent sleep** setting. The "crescent moon (Sleeping)" icon marks a whole workspace that is asleep, which is what you get when you choose **Sleep** from its right-click menu. To wake a chat, send it a message and its agent starts again; the author reports that it wakes at once.

![Orca from zero: a 3-minute cheat sheet. Four cards: how to read the two parts of the left sidebar, Home Chat versus side chat, several chats and closing a tab, and idle chats and the crescent moon.](img/figure-01.jpg)

*Figure 1, translated from the original.*

<details>
<summary>Redrawn version of figure 1</summary>

![Orca from zero: a 3-minute cheat sheet. Four cards: how to read the two parts of the left sidebar, Home Chat versus side chat, several chats and closing a tab, and idle chats and the crescent moon.](img/figure-01.svg)

*Figure 1, redrawn from the original.*

</details>

<details>
<summary>Text version of figure 1</summary>

**Orca from zero: a 3-minute cheat sheet.** It is not a new large language model; it is a "multi-AI workbench" installed on your computer.

| Card | What it says |
| --- | --- |
| 1. How to read the two parts of the left sidebar | Bots on top, Projects below. The upper Bots section holds AI employees in fixed roles. The lower Projects section holds the project folders on your disk. Registering a path moves nothing; the files stay where they are. |
| 2. Home Chat vs. side chat | Home Chat: the main inbox, for handing off odd jobs as they come up. Side chat: one dedicated meeting room per matter. They share the manager's memory, but their context never crosses over. |
| 3. Several chats on one project, and the truth about closing a tab | In the tab bar, ⌘⌥T adds a tab alongside and ⌘D splits. Don't stretch the left sidebar into a list dozens of rows long. Pressing ⌘W only puts the tab in the drawer; none of the record is lost. |
| 4. Crescent-moon sleep, and waking at any time | A chat left idle has its agent stopped automatically, and a workspace that is asleep shows the "crescent moon". Memory is freed so the computer doesn't bog down, and files and chats are all kept. When you need it, one message wakes it and it carries on. |
| Getting started in one sentence | Connect your agents and register a folder. Start by chatting in the Projects section below; once you know your way around, hand the work to a bot above. |

</details>

That is all there is to the basics.

What really puts Orca a generation ahead of ordinary AI chat tools is not a few extra buttons. It is **how you keep from wearing yourself out when the work in your hands grows from 5 things to 50, and then to 100**.

## Try it

A first session in five steps, on macOS:

1. In the sidebar's **Projects** section, choose **Add project**, then **Browse folder…**, and pick a folder you already work in. Orca records its path and leaves the folder as it is.
2. Open that project's workspace and press ⌘⌥T. A new tab opens with your default agent. Ask it for something small.
3. Press ⌘D. The pane splits to the right, so a second conversation can sit next to the first.
4. Press ⌘W to close a tab. Then open AI Vault, the **Agents** tab in the right sidebar (its panel is headed "Agent Session History"), search for a word from that conversation, and bring it back with **Resume** (**Resume in New Chat** for a Chat UI conversation). Closing the tab deleted nothing.
5. Right-click the workspace in the sidebar and choose **Sleep**. Its panels close, and its card can show the crescent moon ("Sleeping") while nothing else, such as a pull request's status, takes that spot. Open the workspace again when you want to carry on: a chat's agent starts with your next message, and a terminal agent that can resume picks its session back up.

## Verified against Orca

| # | Claim | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Orca is not a model; it runs agents you already use, such as Claude Code and Codex. | confirmed | `docs/site/content/docs/index.mdx:29` |
| 2 | Orca is an app installed on your computer. | confirmed | `docs/site/content/docs/index.mdx:8` `docs/site/content/docs/index.mdx:31` |
| 3 | The left sidebar shows the Bots section above the Projects section. This is the default order; the two can be swapped. | confirmed | `src/renderer/src/components/sidebar/index.tsx:305` `src/renderer/src/store/slices/ui/ui-slice-bot-preference-actions.ts:85` `src/renderer/src/i18n/locales/en.json:30847` `src/renderer/src/i18n/locales/en.json:26874` |
| 4 | A project is a folder on disk. Adding one stores a record of its path; nothing is moved or copied. | confirmed | `src/main/ipc/repos/local-repo-registration.ts:102-109` `src/main/workspaces/catalog/local-project-record.ts:11-18` |
| 5 | Each bot has a Home Chat and side chats. | confirmed | `src/renderer/src/i18n/locales/en.json:33485` `src/renderer/src/i18n/locales/en.json:33463` `src/renderer/src/i18n/locales/en.json:33484` `docs/site/content/docs/bots/index.mdx:31` |
| 6 | A side chat is the same bot in a separate conversation: each chat is its own session in the bot's home folder, so the history is apart while the bot's memory (figure 1) is shared. | confirmed | `src/main/bots/bot-chat-session.ts:1-2` `src/main/bots/bot-home.ts:147-150` `docs/site/content/docs/bots/index.mdx:46` |
| 7 | ⌘⌥T opens a new tab. It is "New agent tab (default agent)", bound by default on macOS only. | confirmed | `src/shared/keybindings/definitions-core-2.ts:86-96` |
| 8 | ⌘D splits the pane. It is "Split terminal right" on macOS, and a chat pane answers the same shortcut. | confirmed | `src/shared/keybindings/definitions-core-4.ts:123-132` `src/renderer/src/components/native-chat/pane/routing/native-chat-pane-shortcut.ts:39-40` |
| 9 | ⌘W closes the active tab. | confirmed | `src/shared/keybindings/definitions-core-2.ts:149-154` |
| 10 | Closing a tab does not delete the chat: the conversation stays and can be reopened from history. Deleting a chat is a separate action. | confirmed | `src/renderer/src/store/slices/tabs/tabs-close-actions.ts:123` `docs/site/content/docs/agents/native-chat.mdx:52` |
| 11 | ⌘⇧T brings a closed chat back. In the code, "Reopen closed tab" reopens terminal, editor and browser tabs only; a terminal comes back as a fresh shell, and chats do not reopen. | corrected | `src/shared/keybindings/definitions-core-2.ts:179-184` `src/main/runtime/session-tabs/reopen/closed-tab-reopen-stack.ts:24-27` `src/main/runtime/session-tabs/reopen/closed-tab-reopen-stack.ts:66` `src/renderer/src/store/slices/tabs/recently-closed-tabs.ts:4` `src/renderer/src/store/terminals/tabs/recently-closed-terminal-tabs.ts:10` |
| 12 | Search finds a closed chat: a bot's Chats tab has a search box and lists closed chats, and AI Vault searches past sessions. | confirmed | `src/renderer/src/i18n/locales/en.json:33482-33483` `src/renderer/src/i18n/locales/en.json:33465` `docs/site/content/docs/agents/session-history.mdx:14` |
| 13 | Idle sessions go to sleep by themselves and free memory. In the code, an idle chat's agent is stopped after 30 minutes by default ("Stop idle agents after"), to free memory; an idle agent in a terminal is stopped only when the experimental "Agent sleep" setting is on, and it is off by default. | corrected | `src/shared/native-chat/settings/native-chat-idle-stop.ts:2-7` `src/renderer/src/i18n/locales/en.json:25703-25704` `src/main/native-chat/agent-session-wire/termination/structured-agent-session-idle-sweep.ts:16-17` `src/shared/settings/default-experimental-settings.ts:8-10` `docs/site/content/docs/agents/hibernation.mdx:10-13` `src/renderer/src/i18n/locales/en.json:10918` |
| 14 | An idle session shows a crescent moon. In the code, the moon ("Sleeping") is drawn on a workspace's card, and on a bot's avatar, when the whole workspace is asleep; an idle chat whose agent was stopped does not count as asleep, and only an explicit Sleep rests a chat. | corrected | `src/renderer/src/components/sidebar/workspace-card/surface/WorktreeCardStatusSlot.tsx:143-148` `src/renderer/src/components/sidebar/workspace-card/surface/WorktreeCardStatusSlot.tsx:197` `src/renderer/src/i18n/locales/en.json:9906` `src/renderer/src/components/sidebar/worktree-list/listing/visible-worktree-activity-inputs.ts:54` `src/renderer/src/components/bots/bot-avatar-status-badge.tsx:48-60` |
| 15 | A sleeping session wakes when you click into it. In the code, a chat's agent starts again with your next message, and a hibernated terminal agent resumes when you return to its tab. | corrected | `src/renderer/src/i18n/locales/en.json:25704` `src/shared/agent-session/lifecycle/agent-session-record.ts:162-163` `docs/site/content/docs/agents/hibernation.mdx:48` |
| 16 | Search brings a closed chat back in a second, and a sleeping session wakes at once. | not in code | |
| 17 | Stopping an idle chat or sleeping a workspace keeps the chat and the files (figure 1). | confirmed | `src/renderer/src/i18n/locales/en.json:25704` `docs/site/content/docs/agents/hibernation.mdx:30` |
| 18 | To start you need an agent and a registered folder; you can chat in the Projects section first and hand a workspace to a bot later (figure 1). | confirmed | `docs/site/content/docs/first-session.mdx:17` `docs/site/content/docs/first-session.mdx:38` `src/renderer/src/i18n/locales/en.json:33370` `src/renderer/src/components/bots/hand-to-bot/WorktreeHandToBotMenuItem.tsx:29` |
| 19 | Try it: the Projects section has "Add project", whose menu offers "Browse folder…". | confirmed | `src/renderer/src/components/sidebar/chrome/sidebar-header-actions.tsx:29` `src/renderer/src/i18n/locales/en.json:9203` `src/renderer/src/components/sidebar/project-admission/menu/AddProjectMenuOpenContent.tsx:32` `src/renderer/src/i18n/locales/en.json:10296` |
| 20 | Try it: AI Vault, the "Agents" tab in the right sidebar with the panel header "Agent Session History", lists past sessions, has a search box, and offers "Resume" and "Resume in New Chat". | confirmed | `src/renderer/src/i18n/locales/en.json:17704` `src/renderer/src/components/right-sidebar/activity-bar/right-sidebar-default-activity-items.ts:105-110` `src/renderer/src/i18n/locales/en.json:18068` `src/renderer/src/i18n/locales/en.json:17712` `docs/site/content/docs/agents/session-history.mdx:8` `docs/site/content/docs/agents/session-history.mdx:14` `docs/site/content/docs/agents/session-history.mdx:44` `docs/site/content/docs/agents/session-history.mdx:48` `src/renderer/src/i18n/locales/en.json:18195` |
| 21 | Try it: a workspace's right-click menu has "Sleep", which closes the workspace's active panels to free memory and CPU; reopening the workspace can resume its sessions. | confirmed | `src/renderer/src/i18n/locales/en.json:10229` `src/renderer/src/components/sidebar/workspace-actions/sleep/WorkspaceSleepMenuItems.tsx:37-46` `docs/site/content/docs/model/worktrees.mdx:122` `docs/site/content/docs/agents/hibernation.mdx:30` |

## Changes from the source

- The source says a closed chat comes back "with ⌘⇧T or search". The English says search only, and adds that ⌘⇧T reopens a closed terminal, editor or browser tab but not a chat, because that is what "Reopen closed tab" does in the code (row 11).
- The source says a tab you are not using is put to sleep automatically. The English says what the code does: an idle chat's agent is ended after 30 minutes by default and the chat is kept, while an agent in a terminal sleeps on its own only with the experimental "Agent sleep" setting, which is off by default (row 13).
- The source says the idle tab itself gets the crescent moon. The English says the moon marks a whole workspace that is asleep, as after choosing Sleep from its right-click menu, because a chat whose agent was stopped for being idle does not show it (row 14).
- The source says you click into a sleeping tab and it wakes. The English says a chat wakes when you send it a message (row 15).
- The two speeds the source gives, finding a closed chat "in a second" and waking "at once", are attributed to the author, because nothing in the code settles them (row 16).
- The bold lead-in of point 4 and card 4 of figure 1 are reworded to match the three corrections above.
- The source says "close the window" for ⌘W. The English says "tab", because ⌘W is Orca's "Close active tab".
- Figure 1 is shown three ways. The original image has its Chinese text replaced in place by English (`docs/img/figure-01.jpg`); the artwork is the author's, and the words are shortened to fit and follow this chapter, including its corrections. A redrawn SVG (`docs/img/figure-01.svg`) says the same without the original's illustrations. The collapsed text version has the full wording, as a table with its title and subtitle on the line above it.
- The "Try it" section is an addition; it is not in the source.
