# Mechanism 4: staying at the helm of your own system

> Translated from "6. Core mechanism 4: in the multi-bot era, how do you keep from becoming a bystander to your own system?" in [Phil's article](https://x.com/lhfflb/status/2133174616017498620). Checked against Orca v1.4.312.

Once the architecture, the Items and the back-of-house automations are all running smoothly, the most hidden trap of all finally shows up:

**The biggest risk in using AI was never that it does the job badly. It's that it works so fast it leaves you behind, a bystander to your own system.**

In the single-AI days, when the AI changed twenty files in three minutes and I couldn't keep up, I could still log it afterward as **"cognitive debt"** and catch up later by writing myself a ten-minute note in plain language.

But once Orca has 10 bots running in parallel and dozens of threads rolling forward in the background at once, catching up after the fact falls apart within two weeks: the debt piles up ten times faster than a person can pay it off, the IOUs stack higher and higher, and in the end you abandon them and never pay at all.

The way to really keep your hands on the helm is to **move the line of defense forward: do a "30-second sync" while the work is happening**:

1. **Before: set the yardstick.** Before the work starts, spell out what counts as done and which red lines must never be crossed.
2. **During: the 30-second sync (the main line of defense, which holds back 90%).** For looking things up and fixing small mistakes, let the AI run at full speed. But the moment you hit one of three red lights, **(1) before a bulk cleanup or a change to the underlying structure; (2) before a big change to how bots work together, or to the schedules; (3) when you notice you've answered "OK / sure / keep going" for more than two rounds in a row and can no longer say what it's actually about to change**, stop it right there and have it spend 30 seconds explaining three things: where the root cause is, what goes into the protected zone and stays untouched, and what the end state looks like when it's done. Follow its reasoning, understand it on the spot, then let it go. No homework afterward, and not a cent of debt.
3. **After: pay off the cognitive debt (the backstop for the 10% in deep water).** When you really do run into an unfamiliar underlying mechanism that 30 seconds can't explain, then write a diagram note to catch up.

![Sync × cognitive debt: how to avoid becoming a bystander in the multi-bot era. Two cards compare the 30-second sync, done during the work, with cognitive debt, paid off afterward; three arrows give the lines of defense before, during and after; three boxes name the moments you must stop and sync; and a closing line says to hand the execution to the AI but keep the map in sync inside your own head.](img/figure-09.jpg)

*Figure 9, translated from the original.*

<details>
<summary>Redrawn version of figure 9</summary>

![Sync × cognitive debt: how to avoid becoming a bystander in the multi-bot era. Two cards compare the 30-second sync, done during the work, with cognitive debt, paid off afterward; three arrows give the lines of defense before, during and after; three boxes name the moments you must stop and sync; and a closing line says to hand the execution to the AI but keep the map in sync inside your own head.](img/figure-09.svg)

*Figure 9, redrawn from the original.*

</details>

<details>
<summary>Text version of figure 9</summary>

**Sync × cognitive debt: how to avoid becoming a bystander in the multi-bot era**

| | Sync (during the work: prevent the debt) | Cognitive debt (after the work: pay off the old debt) |
| --- | --- | --- |
| What it is | Spend 30 seconds lining up your thinking before a big job | Logging and repair after the AI ran so fast it left you behind |
| How | Spell out what changes, what doesn't, and where the bottom line is | Produce a ten-minute plain-language note with diagrams |
| Rule | Understand it on the spot, then let it go; no homework afterward | It only counts as paid off once you retell it or do it yourself |
| When | Bots running in parallel, bulk cleanups, architecture changes | The backstop for unfamiliar blind spots in deep water |

| Stage | Line of defense |
| --- | --- |
| 1. Before | Acceptance criteria set the yardstick |
| 2. During | The 30-second sync (the core line of defense) |
| 3. After | Breaking down the cognitive debt as a backstop |

| The 3 moments you must stop and sync |
| --- |
| A bulk cleanup or an architecture change |
| A big change to a flow across bots |
| Answering only "OK" for more than 2 rounds in a row |

Hand 100% of the execution to the AI, but keep the map in sync inside your own head, always.

</details>

One more thing in passing, a treasure that comes built into Orca: **AI Vault**, which pulls your past conversations together.

A lot of longtime users hesitate to switch workbenches because they're afraid of losing the thousands of valuable conversations they've had in Claude Code, Codex and Antigravity. Orca's right sidebar (the **Agents** tab, whose panel is headed "Agent Session History") reads the native history folders of 26 mainstream AI tools where they already are, with no import, and leaves the originals where they are. Turn on full-text search ("Search inside sessions" in Orca's settings) and Orca keeps a local full-text index of the conversations; the author reports finding text in them in about 15 milliseconds. Until you turn it on, search matches each session's details and message previews. When you find the conversation, drag its title onto a pane of your workspace and it comes back to life in a new tab, right where it left off, ready to continue. Not one old asset is lost, and the new system gets lighter the longer it runs.

## Try it

Keep this prompt at hand. The moment you hit one of the three red lights (a bulk cleanup or a change to the underlying structure; a big change to how bots work together or to the schedules; your third "OK, keep going" in a row while you can no longer say what it's about to change), paste it into the chat:

```text
Stop before you change anything else. In 30 seconds or less, tell me:
1. The root cause: where is the problem, really?
2. The protected zone: what will you leave untouched?
3. The end state: what will things look like when you're done?
Then wait for my go-ahead.
```

Read the answer, make sure you could explain it to someone else, and only then tell it to carry on.

## Verified against Orca

| # | Claim | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Bots run in parallel and keep working in the background, on schedules and on events. | confirmed | `docs/site/content/docs/bots/index.mdx:13` `docs/site/content/docs/bots/index.mdx:48` `docs/site/content/docs/bots/index.mdx:82-84` |
| 2 | Several bots can work together, so a flow can run across bots (figure 9). | confirmed | `docs/site/content/docs/bots/index.mdx:74-78` |
| 3 | Orca has a built-in panel for past AI conversations, AI Vault, in the right sidebar; its tab reads "Agents" and its panel header "Agent Session History". | confirmed | `src/renderer/src/components/right-sidebar/activity-bar/right-sidebar-default-activity-items.ts:105-110` `src/renderer/src/components/right-sidebar/RightSidebarPanelLoadingState.tsx:19-20` `src/renderer/src/i18n/locales/en.json:17704` `src/renderer/src/i18n/locales/en.json:17712` `src/renderer/src/i18n/locales/en.json:18068` `docs/site/content/docs/agents/session-history.mdx:8` `docs/site/content/docs/agents/session-history.mdx:12` |
| 4 | It reads the history of 26 AI tools, Claude Code, Codex and Antigravity among them. Orca's list has 26 entries; two of them, OpenCode and OpenCode 2, read the same store. | confirmed | `src/shared/ai-vault/contracts/ai-vault-types.ts:6-33` `src/shared/ai-vault/contracts/ai-vault-types.ts:57-61` `src/renderer/src/components/right-sidebar/ai-vault/panel/AiVaultPanelControls.tsx:316` |
| 5 | It reads each tool's own history folders in place, with nothing to import or enable, and leaves the originals where they are. | confirmed | `docs/site/content/docs/agents/session-history.mdx:8` `docs/site/content/docs/agents/session-history.mdx:63-65` `src/main/ai-vault/scanners/opencode2/session-scanner-opencode2-sqlite-list.ts:24` |
| 6 | It keeps a local full-text index of the conversations, which search uses at once. | corrected | `src/main/ai-vault-search/storage/session-search-schema.ts:72-74` `src/main/ai-vault-search/session-search-database-path.ts:3-6` `src/shared/ai-vault/search/ai-vault-search-settings.ts:10-20` `src/renderer/src/i18n/locales/en.json:27600` `src/renderer/src/i18n/locales/en.json:27630` `src/renderer/src/i18n/locales/en.json:27633` `src/renderer/src/components/settings/navigation/settings-navigation-workflow-sections.ts:96-106` `docs/site/content/docs/agents/session-history.mdx:16` |
| 7 | A full-text search takes about 15 ms. | not in code | |
| 8 | Dragging a found conversation to the tab bar resumes it where it left off. | corrected | `src/renderer/src/components/right-sidebar/ai-vault/session-list/AiVaultSessionRow.tsx:195-211` `src/renderer/src/i18n/locales/en.json:18166` `src/renderer/src/components/tab-group/drag/AiVaultSessionDropLayer.tsx:58-83` `src/renderer/src/components/tab-group/drag/AiVaultSessionDropLayer.tsx:159-168` `src/renderer/src/components/tab-group/drag/AiVaultSessionDropLayer.tsx:273-284` `src/renderer/src/components/tab-group/TabGroupPanel.tsx:276-278` `docs/site/content/docs/agents/session-history.mdx:8` `docs/site/content/docs/agents/session-history.mdx:42` |

The 30-second sync, its three red lights and three questions, the 90% and 10% split, the ten-minute note and the "Try it" prompt are the author's practice, not claims about Orca; the prompt names no Orca command, flag, path or label. Running 10 bots is the author's own setup.

## Changes from the source

- The chapter title is the one in README.md's chapter table; the note under it gives the source heading.
- AI Vault: the source names the feature and says it sits in the right sidebar. The English adds where to find it, because the right-sidebar tab reads "Agents" and the panel's header "Agent Session History"; "AI Vault" shows only as the panel's loading label.
- Full-text index: the source says Orca keeps a local full-text index and searches the text of conversations at once. In Orca the full-text index is off until you turn on "Search inside sessions" (Settings, Agent Session Search); until then the panel's search matches each session's details and message previews. The English says so.
- 15 ms: nothing in Orca's code or docs gives a search time, so "about 15 milliseconds" is stated as what the author reports.
- Dragging: the source says to drag a result to the tab bar. In Orca you drag the session's title ("Drag to resume in a new tab") onto a pane of the workspace: dropped in the middle of a pane it opens in a new tab there, dropped near an edge it opens in a new split. The tab bar is not a drop target, and a drop that lands on no pane shows "Drop onto a terminal pane to resume this session." The English says "onto a pane of your workspace".
- Figure 9 is shown three ways. The original image has its Chinese text replaced in place by English (`docs/img/figure-09.jpg`); the artwork is the author's, and the words are shortened to fit and follow this chapter. A redrawn SVG (`docs/img/figure-09.svg`) says the same without the original's artwork. The collapsed text version has the full wording: its title, then three tables (the comparison of sync and cognitive debt, the three stages, and the three moments to stop), then its closing line.
- Idioms are rendered by meaning: "abandon the pit and never pay" becomes "abandon them and never pay at all," "not a single IOU owed" becomes "not a cent of debt," and "deep-water zone" is kept as "deep water."
- "Try it" is new; the source has no example. It turns the section's three questions into a prompt.
