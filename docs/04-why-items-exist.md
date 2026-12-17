# Mechanism 2: why Items exist when chat already gets work done

> Translated from "4. Mechanism 2: chat already gets work done, so why do you need Items?" in [Phil's article](https://x.com/lhfflb/status/2133174616017498620). Checked against Orca v1.4.312.

This is the most counterintuitive layer of Orca, and also the most valuable.

Almost everyone's first reaction is: "Can't I just have the AI finish the job right there in the chat box? Why add a whole set of Item cards?"

To be fair: **if you're sitting at your desk with a small job you can ask about and finish on the spot in 10 minutes (look something up, change two lines of code, write a short note), you don't need an Item at all. Just finish it in chat. That's the best way.**

But as soon as you have 8 to 10 bots pushing dozens of multi-day jobs forward in the background at once, chat alone runs straight into four fatal flaws:

1. **No 10-second sign-off tray for the boss.** With twenty windows running, chat alone can't show you which bot just reported "I'm done" and which one is stuck at a crossroads waiting for you to decide. With Items, only the things that truly need your decision move to Needs you, go to the top and land in front of you, with two or three options ready to pick. Ten seconds of clicking, and they're on their way.
2. **No alarm clock to keep things from sinking.** Waiting on an outside review, a partner's reply, or data to recheck in three days: in chat, new messages push it down and you forget it completely. An Item moves to Waiting instead, and even when nothing outside is set to wake it, Orca checks back on it once, 3 days after it went to Waiting.
3. **No clean medical chart that carries across chats.** 80% of a long conversation is error logs and trial-and-error noise. An Item pins down only the title, the done criteria (Orca's **Done means** field), the linked workers and the final evidence of delivery, so when you come back weeks later you pick up the thread in ten seconds.
4. **No hard lock against an AI's false close.** AIs are especially prone to saying "all done" while, in the background, a worker hasn't been pulled, a pull request hasn't been merged, or a scheduled check is still running. Items have a hard lock built in at the bottom layer: **as long as the loose ends tied to an Item aren't cleared, Orca refuses when the bot tries to close it.** The bot can override the lock only with `--force` and a stated reason. You can still close the Item yourself, and if work is still linked, Orca then tells the bot.

![What Items are really for: a cheat sheet. Four cards compare chat only with Items: the 10-second sign-off tray (Needs you), the alarm clock against sinking (Waiting), the clean medical chart (the status ledger) and the hard lock against false closes. Two panels below say when no Item is needed and when an Item is a must.](img/figure-05.jpg)

*Figure 5, translated from the original.*

<details>
<summary>Redrawn version of figure 5</summary>

![What Items are really for: a cheat sheet. Four cards compare chat only with Items: the 10-second sign-off tray (Needs you), the alarm clock against sinking (Waiting), the clean medical chart (the status ledger) and the hard lock against false closes. Two panels below say when no Item is needed and when an Item is a must.](img/figure-05.svg)

*Figure 5, redrawn from the original.*

</details>

<details>
<summary>Text version of figure 5</summary>

**What Items are really for: a cheat sheet.** If chat already gets the work done, why do you still need Items once you run many bots?

| # | What an Item gives you | Chat only | With Items |
| --- | --- | --- | --- |
| 1 | The boss's 10-second sign-off tray (Needs you) | Dig through 20 windows to find who is asking you | Decisions get their own place at the top, with buttons |
| 2 | An alarm clock that keeps things from sinking (Waiting) | Waiting on a review or a reply, you forget it mid-conversation | Put on Waiting with nothing set to wake it, the Item gets one check-back after 3 days |
| 3 | A clean medical chart across chats (the status ledger) | 80% is a running log of errors and trial and error | Pins only the done criteria, the workers and the evidence |
| 4 | A hard lock against false closes (no loose ends left) | The AI says it's done, but the pull request isn't merged | With a live worker or an open pull request, the bot's close is refused |

| | When |
| --- | --- |
| ✗ No Item needed (just finish it in chat) | You're at your desk and can ask and finish within 10 minutes: looking something up, writing a note, changing two lines |
| ✓ An Item is a must (the dashboard for managing 8 employees) | The work runs across days, waits on outside replies or reviews, or is handed to a bot to run in the background |

</details>

And Orca does something extremely clever: **it deliberately has no button for filling in a form to create an Item by hand.**

People used to hate ticket systems because they were forced to fill in forms every day. Orca turns the drudgery around: **day to day, the bot quietly opens Items in the background, writes the done criteria and updates progress; you only press a button or leave a line of feedback at the key checkpoints.** If an Item's comments start to feel like passing notes through a pane of glass and you can't get to the bottom of something, click the **Chat** link near the top of the Item, and the author says you're back in the dedicated meeting room it came from a second later, talking face to face.

### Under the hood: when I grumble in an Item's comments, who's answering me?

When I got to my 37th note, I took Orca's local data folder apart, and the two most confusing questions cleared up at once.

On disk, **chat history and Items don't live in the same database at all.** Three local SQLite databases each do their own job:

- **`agent-session-domain.db` (the chat database):** like a recording of a whole meeting, it stores every back-and-forth between you and the AI, chatter included.
- **`bot-items.sqlite` (the Items database):** physically, an Item is **three tables** in here: `items`, the cover table (the title, the done criteria, and the address of the chat it came from, `chat_id`); `item_events`, a running log that is only ever added to (each event's details are a small piece of JSON, and a `mail` column works as a "to send" stamp; the stamp is the one thing that changes later, from owed to sent); and `item_links`, the tether table (which background workers, pull requests, files, web pages or automation triggers the Item is tied to).
- **`orchestration.db` (the internal post office):** the nervous system that passes messages and knocks on doors.

Once you understand those three tables, two key things become clear right away.

**First, schedules and webhooks are not features built into Items.** An Item itself is a quiet case file. The alarm clock that rings on time and the doorbell that answers outside calls are separate automations in Orca. Create one with `--item <number>`, and it ties a tether in the `item_links` table to the Item. Only when the time comes or a call arrives does a result go back into the running log, and while the tether is still active, the bot can't close the Item.

**Second, when you reply in an Item's comments, "This version is too wordy, rewrite it," 99% of the time the one answering isn't some little customer-service bot. It's the same fully equipped AI that created the Item in the first place!**

Behind it runs a smooth six-step post-office chain: your comment lands in the running log with a "to send" stamp → the internal post office sends it at once (the author reports under a second), addressed by `chat_id` to the chat the Item came from → that chat takes the mail and wakes; but if you closed its tab yourself, say with ⌘W three days ago, Orca does not revive it and delivers the mail to the bot's Home Chat instead → either way, the one that wakes is the same bot → **with its role's SOUL.md and MEMORY.md, the full context of your dozen rounds when the original chat is the one answering, and, the author reports, all its skills and rule checks** → it revises the plan, writes it back to the Item, and if it needs you again, moves the Item back to Needs you and its dot lights up again.

As long as that chat is still open, you never reopen its window, yet the same fully equipped brain picks up where it left off.

![Under the hood of an Orca Item: a cheat sheet. Four cards: an Item is three tables in a local SQLite database, schedules and webhooks are tethered add-ons, a comment wakes the original chat through the internal post office, and the one who answers is the original AI. A closing line gives the hard rule.](img/figure-06.jpg)

*Figure 6, translated from the original.*

<details>
<summary>Redrawn version of figure 6</summary>

![Under the hood of an Orca Item: a cheat sheet. Four cards: an Item is three tables in a local SQLite database, schedules and webhooks are tethered add-ons, a comment wakes the original chat through the internal post office, and the one who answers is the original AI. A closing line gives the hard rule.](img/figure-06.svg)

*Figure 6, redrawn from the original.*

</details>

<details>
<summary>Text version of figure 6</summary>

**Under the hood of an Orca Item: a cheat sheet.** What it is on disk, how a comment wakes it, and the same fully equipped AI picking up.

| # | Card | What it says |
| --- | --- | --- |
| 1 | What an Item really is: 3 tables in a local database | Not a document or a chat, but a local SQLite database: the cover table, the running log (with JSON) and the tether |
| 2 | Schedules and webhooks: tethered add-ons | Apart from Orca's one-time check-back on a Waiting Item, an Item is a static file that doesn't wake itself; alarm clocks and webhooks wake it through the tether |
| 3 | How a comment wakes it: the post office's express mail | The comment enters the running log with a stamp, then the internal post office delivers it to the original chat by its address; once you've closed that chat, it goes to the Home Chat instead |
| 4 | Who answers you: 99% of the time, the original AI | Picks up the original chat directly, which remembers the whole context; fully equipped with role, memory, skills and all hooks |

Hard rule: chat is the meeting-room recording, the Item is the whiteboard case file, and the post office carries the message that wakes the same AI, which passes the security checks and writes back.

</details>

## Try it

The Items database is an ordinary SQLite file. On macOS, Orca keeps it in the default profile's data folder, `~/Library/Application Support/orca/bot-items.sqlite`, and writes to it in WAL mode while it runs. To look inside without any chance of touching Orca's own file, copy it, with its write-ahead log if there is one, to a temporary folder, and query the copy. Every command below only reads.

```sh
db="$HOME/Library/Application Support/orca/bot-items.sqlite"
tmp=$(mktemp -d)
cp "$db" "$tmp/"
for s in -wal -shm; do if [ -f "$db$s" ]; then cp "$db$s" "$tmp/"; fi; done

# Every table in the file: items, item_events and item_links, plus a few helper tables.
sqlite3 "$tmp/bot-items.sqlite" '.tables'

# The cover table's columns, then your five newest Items.
sqlite3 "$tmp/bot-items.sqlite" '.schema items'
sqlite3 "$tmp/bot-items.sqlite" 'SELECT number, status, title FROM items ORDER BY number DESC LIMIT 5;'

# The running log: the newest events and their "to send" stamps (owed or sent).
sqlite3 "$tmp/bot-items.sqlite" 'SELECT id, kind, mail FROM item_events ORDER BY id DESC LIMIT 5;'

# The tethers: what each Item is tied to.
sqlite3 "$tmp/bot-items.sqlite" 'SELECT item_uid, kind, ref FROM item_links LIMIT 5;'

rm -r "$tmp"
```

The `status` column holds Orca's internal names: `planned`, `working` (In progress), `waiting`, `needs_you`, `done` and `canceled`.

## Verified against Orca

| # | Claim | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | An Item has one of six statuses: Planned, In progress, Waiting, Needs you, Done, Canceled. | confirmed | `src/shared/bots/bot-items.ts:7-15` `src/renderer/src/i18n/locales/en.json:33803-33809` |
| 2 | Needs you means the Item waits on its owner; the Needs you group comes first, and the bot offers options to pick from. | confirmed | `src/shared/bots/bot-items.ts:7` `src/shared/bots/bot-item-groups.ts:1-3` `src/shared/bots/bot-item-groups.ts:40-41` `src/cli/bots/bot-item-ask-flags.ts:1` `docs/site/content/docs/bots/index.mdx:60` |
| 3 | A move to Needs you is pushed in front of you: a banner and a phone push. | confirmed | `src/main/bots/bot-item-question-notice.ts:1-2` `src/main/bots/bot-item-question-notice.ts:12-13` |
| 4 | Waiting means the Item waits on something outside the bot and its owner, and says what. | confirmed | `src/shared/bots/bot-items.ts:7` `src/shared/bots/bot-items.ts:68-69` `docs/site/content/docs/bots/index.mdx:60` |
| 5 | A Waiting Item with nothing set to wake it is woken after 3 days "by default." Code: Orca adds one check-back comment per Waiting episode, 3 days after the move to Waiting, which wakes the bot; the 3 days is fixed. | corrected | `src/main/bots/bot-item-waiting-check-back.ts:1-3` `src/main/bots/bot-item-waiting-check-back.ts:9-13` `src/main/bots/bot-item-waiting-check-back-sql.ts:19-42` `src/main/runtime/rpc/methods/bots-items-mail.ts:246-247` |
| 6 | Figure 5: a Waiting Item bound to an event is woken after 3 days. Code: the check-back is only for Items with no linked wait or watched pull request. | corrected | `src/main/bots/bot-item-waiting-check-back-sql.ts:19-42` `src/main/bots/bot-item-waiting-check-back.ts:1-3` |
| 7 | An Item records a title, done criteria (Done means), linked workers and evidence (pull requests, URLs, files). | confirmed | `src/main/bots/bot-items-schema.ts:108-132` `src/main/bots/bot-items-schema.ts:145-151` `src/shared/bots/bot-items.ts:78` `src/renderer/src/components/bots/items/BotItemView.tsx:340-352` `src/renderer/src/i18n/locales/en.json:33723` |
| 8 | Orca refuses to close an Item with loose ends. Code: a bot's close is refused while a live worker, an open or draft pull request, or an active automation wait is linked, unless it passes `--force` with a reason; the owner's close is not refused, and wakes the bot when work is still linked. | corrected | `src/main/bots/bot-item-close-guard.ts:191-217` `src/shared/bots/bot-item-open-work.ts:47-62` `src/main/runtime/rpc/methods/bots-items-write-methods.ts:73-75` `src/main/runtime/rpc/methods/bots-items-close-guard.ts:21-27` `src/main/runtime/rpc/methods/bots-items-owner-methods.ts:169-192` `src/main/bots/bot-item-passive-wake.ts:39-54` |
| 9 | The interface has no form for creating an Item by hand; bots open Items from their chats. | confirmed | `src/shared/bots/bot-items.ts:48-57` `src/main/runtime/rpc/methods/bots-items-add.ts:1-4` `src/main/runtime/rpc/methods/bots-items-owner-methods.ts:52-53` `src/main/runtime/rpc/methods/bots-items-owner-comment.ts:22-23` |
| 10 | The Chat link near the top of an Item opens the chat it came from (the Home Chat if that chat was deleted). | confirmed | `src/renderer/src/components/bots/items/BotItemView.tsx:340-347` `src/renderer/src/components/bots/items/BotItemChatLink.tsx:20-37` `src/renderer/src/components/bots/items/bot-item-chat-target.ts:10-22` `src/renderer/src/i18n/locales/en.json:33721` |
| 11 | Back in the original chat "in 1 second." | not in code | |
| 12 | `agent-session-domain.db` is Orca's chat journal, in the profile's data folder. | confirmed | `src/main/native-chat/agent-session-journal/database/journal-host-database.ts:23-25` `src/main/ai-vault/session-scanner-types.ts:72` `src/main/ai-vault/discovery/ai-vault-scan-roots.ts:99` |
| 13 | `bot-items.sqlite` holds the Items. | confirmed | `src/main/bots/bot-items-input.ts:258-261` `src/main/bots/bot-items-store.ts:1-2` |
| 14 | `orchestration.db` carries messages between agents; an Item's mail is inserted there. | confirmed | `src/main/runtime/orchestration/db/orchestration-db-file.ts:4-7` `src/main/runtime/orchestration/db/schema/create-core-tables-sql.ts:23-30` `src/main/runtime/rpc/methods/bots-items-mail.ts:231-244` |
| 15 | The `items` table holds the title, the done criteria and `chat_id`. | confirmed | `src/main/bots/bot-items-schema.ts:108-132` |
| 16 | `item_events` is append-only, keeps details as JSON, and has a `mail` column. | confirmed | `src/main/bots/bot-items-store.ts:1-2` `src/main/bots/bot-items-schema.ts:62-75` `src/main/bots/bot-items-store.ts:25-28` `src/main/bots/bot-items-owner.ts:335-342` |
| 17 | `item_links` ties an Item to workers, pull requests, URLs, files and automations. | confirmed | `src/main/bots/bot-items-schema.ts:145-151` `src/shared/bots/bot-items.ts:78` |
| 18 | Schedules and webhooks are separate automations, tied to an Item with `--item <number>`, which adds an `automation` link. | confirmed | `src/cli/automations/automation-item-link.ts:1-2` `src/cli/automations/automation-item-link.ts:24-31` `src/cli/automations/automation-item-link.ts:63-70` `src/cli/automations/automations.ts:131-139` `src/cli/webhooks/webhook-trigger-spec.ts:1` `src/cli/webhooks/webhook-trigger-spec.ts:104-106` |
| 19 | A linked automation's outcome is recorded on the Item, and an active one blocks the bot's close. | confirmed | `src/main/bots/bot-waits.ts:1-3` `src/shared/bots/bot-item-open-work.ts:56-58` |
| 20 | Step 1: a comment is stored in `item_events` with its mail owed. | confirmed | `src/main/bots/bot-items-schema.ts:68-70` `src/main/runtime/rpc/methods/bots-items-owner-comment.ts:55-58` |
| 21 | Step 2: the mail goes out at once, addressed to the chat in the Item's `chat_id`. | confirmed | `src/main/bots/bot-items-runtime.ts:269-286` `src/main/bots/bot-items-owner.ts:300-333` `src/main/runtime/rpc/methods/bots-items-mail.ts:170` `src/main/runtime/rpc/methods/bots-items-mail.ts:231-244` |
| 22 | Step 2: "within 1 second." | not in code | |
| 23 | Step 3: a chat whose tab you closed with ⌘W is revived in the background. Code: a chat a person closed is not revived; its Item mail goes to the bot's Home Chat. | corrected | `src/main/runtime/orchestration/mailbox/routing/structured-session-mail-address.ts:170-174` `src/main/runtime/rpc/methods/bots-chat-reach.ts:46-51` `src/main/bots/bot-mail-chat.ts:1-3` `src/main/bots/bot-mail-chat.ts:15-27` `src/main/runtime/agent-session/records/agent-session-tab-table.ts:17-19` `src/cli/skills/guides/orca-cli/references/bots.md:59` |
| 24 | ⌘W closes the active tab. | confirmed | `src/shared/keybindings/definitions-core-2.ts:148-155` |
| 25 | Step 4: the reply comes from the bot's own chat that made the Item, not from a separate responder. | confirmed | `src/main/bots/bot-items-owner.ts:322-328` `src/main/bots/bot-mail-chat.ts:15-27` |
| 26 | "99% of the time" it is that same AI. | not in code | |
| 27 | Step 5: the chat that answers has the bot's SOUL.md and MEMORY.md, as every chat of the bot does. | confirmed | `src/main/bots/bot-home.ts:139-153` `src/main/bots/bot-home.ts:183-192` |
| 28 | Step 5: all the bot's skills and hooks are in place. | not in code | |
| 29 | Step 6: the bot writes back and lights up Needs you again. Code: Needs you is a move the bot chooses when it needs you; nothing makes it automatic. | corrected | `src/shared/bots/bot-items.ts:48-57` `src/cli/bots/bot-item-ask-flags.ts:1` `src/main/bots/bot-item-question-notice.ts:12-13` |
| 30 | Needs you shows a red dot. Code: an orange dot. | corrected | `src/renderer/src/components/bots/items/BotItemStatusIcon.tsx:1-4` |
| 31 | Figure 6: an Item never wakes itself. Code: Orca's 3-day check-back wakes the bot for a Waiting Item with nothing else set to wake it. | corrected | `src/main/bots/bot-item-waiting-check-back.ts:1-3` `src/main/runtime/rpc/methods/bots-items-mail.ts:246-247` |
| 32 | Try it: on macOS, the default profile's data folder is `~/Library/Application Support/orca`, and the Items file is `bot-items.sqlite` in it. | confirmed | `src/cli/runtime/profile/metadata.ts:82-88` `src/main/bots/bot-items-input.ts:258-261` `src/main/bots/bot-items-runtime.ts:109-111` |
| 33 | Try it: Orca opens the file in WAL mode. | confirmed | `src/main/bots/bot-items-store.ts:37-45` |
| 34 | Try it: the columns `number`, `status`, `title`, `id`, `kind`, `mail`, `item_uid` and `ref`, and the status values. | confirmed | `src/main/bots/bot-items-schema.ts:53-74` `src/main/bots/bot-items-schema.ts:108-132` `src/main/bots/bot-items-schema.ts:145-151` `src/shared/bots/bot-items.ts:8-15` |

## Changes from the source

- The hard lock: the source says Orca flatly refuses to close an Item while loose ends remain. In Orca the lock is on the bot: its close is refused while a live worker, an open or draft pull request, or an active automation wait is linked, and it can override only with `--force` and a reason. You, the owner, can close an Item anyway, and Orca then wakes the bot about the work still linked. The English says so, and figure 5's fourth card names only the bot's close.
- The 3-day wake-up: the source says a Waiting Item is woken after 3 days "by default." The English says Orca checks back once, 3 days after the Item went to Waiting, since the check-back happens once per Waiting episode and the 3 days is not a setting. Figure 5's second card said an Item "bound to an event" is woken after 3 days; the check-back applies to the opposite case, an Item with nothing set to wake it, and the card says that in both English images.
- The comment chain: the source says that even if you closed the chat with ⌘W three days ago, Orca quietly revives it in the background. Orca does not revive a chat a person closed; the Item's mail goes to the bot's Home Chat instead. The English says so, limits "full context" to the case where the original chat answers, and limits "you never reopen the window, yet the same brain picks up" to a chat that is still open. Figure 6's third card is corrected the same way.
- The last step: the source says the bot writes back and "lights the Needs you red dot again," as if every time. The English says it does so if it needs you again, since moving an Item to Needs you is the bot's choice. Orca draws the Needs you dot in orange, not red.
- Figure 6's second card said an Item is a dead file that never wakes on its own. The English adds the exception, Orca's one-time check-back on a Waiting Item.
- The source says Orca "deliberately removed" the button for creating an Item by hand. Nothing in Orca's code shows that such a button ever existed, so the English says Orca deliberately has no such button.
- The source calls the way back to the chat "the Chat button at the top of the card." In Orca it is the **Chat** link in the Item's details, just under its header; the English calls it the Chat link near the top of the Item.
- Added: the done criteria are Orca's **Done means** field; the `item_events` stamp is the one thing in a row that changes later, from owed to sent; and `item_links` also ties an Item to pull requests, which the source's list leaves out.
- "Within 1 second" (for the mail and for the Chat link) and "99% of the time" are kept as the author's figures and attributed to the author; the code sends the mail as soon as the comment is saved but sets no time, and the author's 99% is an estimate. Likewise the skills and rule checks of the answering chat are kept as the author's report.
- Figures 5 and 6 are each shown three ways. The original image has its Chinese text replaced in place by English (`docs/img/figure-05.jpg`, `docs/img/figure-06.jpg`); the artwork is the author's, and the words are shortened to fit and follow this chapter, including its corrections. A redrawn SVG (`docs/img/figure-05.svg`, `docs/img/figure-06.svg`) follows the originals' layout: four cards, then figure 5's two "no Item needed / an Item is a must" panels or figure 6's closing line; in it each card's title runs over two lines, and figure 6's cards split their text into two points. The collapsed text version has the full wording, as a table with the figure's title and subtitle on the line above it; figure 5's two panels are a second table there.
- Idioms are rendered by meaning: "passing notes through glass" for a conversation in comments that doesn't get through, "the same brain" for the same agent, and "going through the security gate" in figure 6's closing line becomes "passes the security checks."
