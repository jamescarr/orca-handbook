# Glossary

The English this guide uses for every Orca term and every recurring coinage in [`source/zh/`](source/zh/). A row of kind `orca` gives Orca's own English, and its evidence is a line in [Orca's source](https://github.com/stablyai/orca), at the tag in [`ORCA_VERSION`](ORCA_VERSION), where that English appears. A row of kind `author` is Phil's own figure of speech, with the one rendering every chapter uses.

Where the author's Chinese differs from the Chinese in Orca's own UI, the Notes column gives Orca's Chinese label.

| Chinese | English | Kind | Evidence | Notes |
| --- | --- | --- | --- | --- |
| Bot | bot | orca | `docs/site/content/docs/bots/index.mdx:13` | Lowercase in running text, as Orca's docs write it. A bot's name stays as the user gave it. |
| Bots 区 | Bots section | orca | `docs/site/content/docs/bots/index.mdx:23` `src/renderer/src/i18n/locales/en.json:30847` | The upper part of the left sidebar. Its heading reads "Bots". |
| 项目区 | Projects section | orca | `src/renderer/src/components/sidebar/chrome/SidebarHeader.tsx:97` `src/renderer/src/i18n/locales/en.json:26874` | The lower part of the left sidebar. Its heading reads "Projects". |
| 项目 | project | orca | `src/renderer/src/i18n/locales/en.json:33603` | A folder registered in Orca. The author also writes 项目文件夹 (project folder). |
| Repo | project folder | orca | `src/renderer/src/i18n/locales/en.json:33603` | The author's English label in figure 3 for a registered folder. Orca calls it a project. |
| 侧边栏 | sidebar | orca | `docs/site/content/docs/bots/index.mdx:23` | Means the left sidebar unless the source says otherwise. |
| 筛选面板 | filter menu | orca | `docs/site/content/docs/agents/hibernation.mdx:44` `src/renderer/src/i18n/locales/en.json:9260` | The sidebar's menu of view options, such as "Hide sleeping"; its filter section is headed "Filters" (Orca's Chinese UI says 筛选条件). |
| 右侧栏 | right sidebar | orca | `docs/site/content/docs/agents/session-history.mdx:12` | |
| 顶栏 | tab bar | orca | `src/renderer/src/i18n/locales/en.json:22959` | The strip of tabs along the top of a workspace. |
| 标签 | tab | orca | `docs/site/content/docs/model/tabs-panes-splits.mdx:2` | Also 标签页. |
| 分屏 | split | orca | `docs/site/content/docs/model/tabs-panes-splits.mdx:2-3` | Verb "split", noun "split pane". |
| 聊天 | chat | orca | `src/renderer/src/i18n/locales/en.json:33482` | Also the author's English label "Chat" in figure 3. |
| 主聊天 | Home Chat | orca | `src/renderer/src/i18n/locales/en.json:33485` `docs/site/content/docs/bots/index.mdx:31` | Capitalized: it is a UI label. |
| 副聊天 | side chat | orca | `src/renderer/src/i18n/locales/en.json:33463` `src/renderer/src/i18n/locales/en.json:33484` | Orca's Chinese UI says 支线聊天. Any chat under a bot other than its Home Chat. Not the same as a fork (分叉聊天), even though a `/side` fork also shows a "Side chat" pill. |
| 主副聊 | Home Chat and side chats | orca | `src/renderer/src/i18n/locales/en.json:33485` `src/renderer/src/i18n/locales/en.json:33484` | The author's short form in chapter 07. |
| 分叉聊天 | fork | orca | `src/renderer/src/i18n/locales/en.json:24280` `src/renderer/src/i18n/locales/en.json:24544` `docs/site/content/docs/agents/native-chat.mdx:56` | Verb "fork a chat", noun "a fork". |
| 工单 | Item | orca | `src/renderer/src/i18n/locales/en.json:33819` `src/renderer/src/i18n/locales/en.json:33580` | Orca's Chinese UI says 事项. Capitalized in this guide, as in the chapter titles; Orca's docs write "item". The author also writes the English "Item". |
| 工单状态 | status | orca | `src/shared/bots/bot-items.ts:8-15` | An Item has one of six statuses: Planned, In progress, Waiting, Needs you, Done, Canceled. |
| Needs you | Needs you | orca | `src/renderer/src/i18n/locales/en.json:33806` | The author writes it in English. Orca's Chinese UI says 需要你. The Item waits on its owner. |
| Waiting | Waiting | orca | `src/renderer/src/i18n/locales/en.json:33809` `src/shared/bots/bot-items.ts:7` | The author writes it in English. Orca's Chinese UI says 等待中. The Item waits on something outside the bot and its owner. |
| 挂起 | put on Waiting | author | `src/renderer/src/i18n/locales/en.json:33809` | The author's word for moving an Item to Waiting. |
| 已计划 | Planned | orca | `src/renderer/src/i18n/locales/en.json:33807` | Not named in the article. |
| 进行中 | In progress | orca | `src/renderer/src/i18n/locales/en.json:33808` | Not named in the article. |
| 已完成 | Done | orca | `src/renderer/src/i18n/locales/en.json:33805` | Not named in the article. |
| 已取消 | Canceled | orca | `src/renderer/src/i18n/locales/en.json:33804` | Not named in the article. |
| 选项按钮 | option | orca | `src/cli/bots/bot-item-ask-flags.ts:1` `docs/site/content/docs/bots/index.mdx:60` | The replies a bot offers on a Needs you Item; write "option" or "suggested reply". |
| 评论 | comment | orca | `src/renderer/src/i18n/locales/en.json:33620` | A comment on an Item. 评论区 = the Item's comments. |
| 关单 | close | orca | `src/main/bots/bot-item-close-guard.ts:1` | Closing an Item: marking it Done or Canceled. |
| 聊天 按钮 | Chat | orca | `src/renderer/src/components/bots/items/BotItemView.tsx:199-201` `src/renderer/src/i18n/locales/en.json:33695` `src/renderer/src/components/bots/items/BotItemChatLink.tsx:40` | The link on an Item to the chat it came from. It shows that chat's title, "Home Chat", or "Chat" when the chat has no title. |
| 工人 | worker | orca | `src/renderer/src/i18n/locales/en.json:31097` `docs/site/content/docs/bots/index.mdx:48` | Orca's Chinese UI says 工作者. Also the author's English label "Worker". |
| 工作树 | worktree | orca | `docs/site/content/docs/model/worktrees.mdx:2` `src/renderer/src/i18n/locales/en.json:18141` | Also the author's English "Worktree". |
| 父子工作树 | parent and child worktrees | orca | `src/renderer/src/i18n/locales/en.json:9481` `docs/site/content/docs/model/worktrees.mdx:126` | |
| 工作区 | workspace | orca | `src/renderer/src/i18n/locales/en.json:286` `docs/site/content/docs/bots/index.mdx:48` | |
| 工作区板 | Workspace board | orca | `src/renderer/src/i18n/locales/en.json:9255` | |
| 状态标签 | workspace status | orca | `src/renderer/src/i18n/locales/en.json:9472` `src/renderer/src/i18n/locales/en.json:10284-10287` | A workspace's status, set with "Move to Status" (移至状态 in Orca's Chinese UI) or by dragging its card on the Workspace board: Todo, In progress, In review, Done. Not the same as an Item's status. |
| 项目组 | Project Group | orca | `src/renderer/src/i18n/locales/en.json:9494` | |
| 活动 | Activity | orca | `src/renderer/src/i18n/locales/en.json:35131` | The author's 活动栏, 提醒栏 and 活动铃铛 all mean Activity. |
| 休眠 | sleep | orca | `src/renderer/src/i18n/locales/en.json:10229` `docs/site/content/docs/agents/hibernation.mdx:2` | Orca's docs also call idle-agent sleep "hibernation". |
| 休眠中 | Sleeping | orca | `src/renderer/src/i18n/locales/en.json:9906` | The label next to the moon icon on a sleeping workspace. |
| 唤醒 | wake | orca | `src/renderer/src/i18n/locales/en.json:35419` `src/renderer/src/i18n/locales/en.json:33638` | Also 催醒 (wake up, for a Waiting Item) and 秒醒 (wakes at once). |
| 交给 bot… | Hand to bot… | orca | `src/renderer/src/i18n/locales/en.json:33370` `src/renderer/src/components/bots/hand-to-bot/WorktreeHandToBotMenuItem.tsx:29` | A workspace's right-click menu item. Orca's Chinese UI says 交给 bot…, as the author does. |
| 自动化 | automation | orca | `src/renderer/src/i18n/locales/en.json:9212` | |
| Bot 自动化 | bot automation | orca | `src/cli/skills/guides/orca-cli/references/automations.md:34` | An automation that names a bot. |
| 项目区自动化 | project automation | author | `src/renderer/src/i18n/locales/en.json:30235` `src/cli/skills/guides/orca-cli/references/automations.md:3` | Orca has no label for it: an automation's target is a bot or a project ("Bot or project"). This guide calls the project kind a project automation. |
| 定时任务 | scheduled automation | orca | `docs/site/content/docs/cli/automations.mdx:2` `src/renderer/src/i18n/locales/en.json:33559` | 定时 alone = schedule. |
| 一次性闹钟 | Once | orca | `src/renderer/src/i18n/locales/en.json:30213` | Only for the schedule option that runs one time; write "a one-time reminder (Once)". |
| 事件触发 | event | orca | `src/renderer/src/i18n/locales/en.json:30257` `src/renderer/src/i18n/locales/en.json:30245` | "Runs on events"; as a modifier, "event-triggered". |
| Webhook | webhook | orca | `src/renderer/src/i18n/locales/en.json:31782` | Capitalized only as a card title. |
| Copy URL | Copy URL | orca | `src/renderer/src/i18n/locales/en.json:31778` | Orca's Chinese UI says 复制 URL. |
| 历史会话整合 | AI Vault | orca | `src/renderer/src/i18n/locales/en.json:17712` | The author's Chinese name for AI Vault. Neither is the tab's label: the right-sidebar tab reads "Agents" and the panel's header "Agent Session History". |
| AI Vault | AI Vault | orca | `src/renderer/src/i18n/locales/en.json:17712` `src/renderer/src/components/right-sidebar/RightSidebarPanelLoadingState.tsx:19-20` `src/renderer/src/i18n/locales/en.json:17704` `src/renderer/src/i18n/locales/en.json:18068` | Orca's name for the feature; on screen it shows only as the panel's loading label. The right-sidebar tab reads "Agents" and the panel's header "Agent Session History"; point readers to those labels. |
| 续聊 | resume | orca | `docs/site/content/docs/agents/session-history.mdx:8` | Also 续接, 续跑 and 复活: resume a past conversation. |
| Bound project | Bound project | orca | `src/renderer/src/i18n/locales/en.json:33604` | The author writes it in English. Orca's Chinese UI says 绑定项目. |
| Skill | skill | orca | `src/renderer/src/i18n/locales/en.json:2294` | Orca's Chinese UI says 技能. "Skills" as a UI label. |
| Hooks | hooks | orca | `docs/site/content/docs/agents/hooks-memory.mdx:2` | |
| Agent | agent | orca | `src/renderer/src/i18n/locales/en.json:2075` | The author's English label in chapter 07. |
| 引擎 | agent | orca | `docs/site/content/docs/bots/index.mdx:18` | The author's word for Claude Code, Codex and the other agents Orca runs. In chapter 07's "6 引擎" (six status engines) it means engine, not agent. |
| 编排 | orchestration | orca | `docs/site/content/docs/cli/orchestration.mdx:2` | |
| SOUL.md | SOUL.md | orca | `src/main/bots/bot-home.ts:188` | A file name; never translated. |
| MEMORY.md | MEMORY.md | orca | `src/main/bots/bot-home.ts:191` `docs/site/content/docs/bots/index.mdx:132` | A file name; never translated. |
| AGENTS.md | AGENTS.md | orca | `src/main/bots/bot-home.ts:143` `docs/site/content/docs/agents/hooks-memory.mdx:20` | A file name; never translated. |
| 月牙 | crescent moon | author | `src/renderer/src/components/sidebar/workspace-card/surface/WorktreeCardStatusSlot.tsx:197` | The moon icon Orca shows on a sleeping workspace. Orca has no name for the icon; its label is "Sleeping" (休眠中). |
| 小月牙 | little crescent moon | author | | Same icon as 月牙. |
| 多 AI 工作台 | multi-AI workbench | author | | |
| AI 员工 | AI employee | author | | A bot. 员工 alone = employee. |
| 接线员 | switchboard operator | author | | |
| 事业部 | division | author | | |
| 事业部经理 | division manager | author | | A bot. |
| 经理 | manager | author | | Short for division manager. |
| 工位 | desk | author | | A bot's own folder. |
| 岗位 | role | author | | |
| 红线 | red line | author | | A rule a bot must never break. |
| 档案柜 | filing cabinet | author | | A project folder. |
| 专属会议室 | dedicated meeting room | author | | A side chat. 会议室 alone = meeting room. |
| 进度军令状 | written commitment | author | | An Item. 军令状 alone = written commitment. |
| 白板 | whiteboard | author | | The Items board. |
| 临时施工员 | hired hand | author | | A worker. |
| 先合后拆 | merge first, split later | author | | |
| 飘 | unmoored | author | | |
| 压舱石 | ballast | author | | |
| 项目花名册 | project roster | author | | 花名册 alone = roster. |
| 台账 | ledger | author | | |
| 盘子 | project | author | | No metaphor in English. 重型大盘 = heavy project. |
| 重型大盘 | heavy project | author | | |
| 轻量多头 | light, scattered projects | author | | |
| 兜底 | backstop | author | | |
| 巡逻保安 | security guard on patrol | author | | |
| 死穴 | fatal flaw | author | | |
| 批示箱 | sign-off tray | author | | |
| 闹钟 | alarm clock | author | | The author's image for a scheduled automation (定时任务). |
| 电铃 | doorbell | author | | The author's image for an event-triggered automation or webhook, paired with 闹钟. Same English as 门铃. |
| 防沉底 | keep from sinking | author | | Keeping a waiting matter from sinking out of sight in a chat. |
| 病历本 | medical chart | author | | A clean record of an Item, kept across chats. |
| 假结案 | false close | author | | |
| 硬件锁 | hard lock | author | | Also 硬锁. |
| 尾巴 | loose ends | author | | Workers, pull requests and automations still tied to an Item. |
| 卷宗 | case file | author | | Also 案件卷宗袋 (case file). |
| 案件卷宗袋 | case file | author | | |
| 门牌号 | address | author | | The chat an Item came from (`chat_id`). |
| 封面表 | cover table | author | | The `items` table. |
| 流水账 | running log | author | | The `item_events` table. |
| 外挂绳 | tether | author | | The `item_links` table. Also 绳子 (tether). |
| 内部邮局 | internal post office | author | | `orchestration.db`. 邮局 alone = post office. |
| 待寄邮票 | "to send" stamp | author | | The `mail` column of `item_events`. |
| 满配 | fully equipped | author | | |
| 敲门 | knock | author | | A Needs you Item asking for you. |
| 门铃 | doorbell | author | | |
| 红点 | red dot | author | | |
| 静默 | silent | author | | |
| 前店后厂 | front of house, back of house | author | | |
| 前场 | front of house | author | | |
| 后场 | back of house | author | | |
| 后场采矿 | mining in the back | author | | |
| 一线施工台 | front-line workbench | author | | The Projects section. |
| 自治经理室 | self-governing manager's office | author | | The Bots section. |
| 收件箱 | inbox | author | | The Home Chat. |
| 抽屉 | drawer | author | | |
| 抽身 | step back | author | | |
| 0→1 | 0 to 1 | author | | The exploring stage of a project. |
| 1→N | 1 to N | author | | The mature stage of a project. |
| 长寿命工单 | long-lived Item | author | | |
| 活工单 | live Item | author | | |
| Loop | loop | author | | A recurring automation. Not an Orca label at this tag. |
| 护栏 | guardrail | author | | |
| 认知债 | cognitive debt | author | | |
| 30 秒认知同步 | 30-second sync | author | | 认知同步 alone = sync. |
| 红灯信号 | red light | author | | |
| 补课 | catch up | author | | |
| 掌舵 | at the helm | author | | |
| 旁观者 | bystander | author | | |
| 拍板 | decide | author | | |
| 铁律 | hard rule | author | | |
| 硬货 | things | author | | No metaphor in English. |
| 硬骨头 | hard parts | author | | No metaphor in English. |
| 实战卡 | field card | author | | |
| 总纲 | overview | author | | |
| 全景地图 | map | author | | |
| 实战笔记 | field notes | author | | |
| 实战百科 | field reference | author | | The author's website. |
| 速查卡 | cheat sheet | author | | A figure's title. |
| 图解 | diagram | author | | |
| 指挥塔 | control tower | author | | |
| 范式 | paradigm | author | | |
| 复利 | compounding | author | | |
| 心法 | mindset | author | | |
| 铁三角 | iron triangle | author | | |
| 漏斗 | funnel | author | | |
| 神键 | essential shortcuts | author | | |
| 门禁卡 | access card | author | | Bound project. |
| 大扫除 | big cleanup | author | | |
| 底座 | foundation | author | | |
