# Xingyuan Charts · public chart data (China's 9 music platforms)

Machine-readable snapshots of the **public charts** on nine Chinese music platforms —
NetEase Cloud Music, QQ Music, Kugou, Kuwo, Qishui, Douyin, Weibo, Bilibili and Apple
Music. Every chart the site publishes is included: hot/rising boards, new-song boards,
and the Douyin challenge board.

**What is Xingyuan (星愿榜单)?** Xingyuan tracks the time gap between songs starting on
Douyin (short-video and challenge topics) and reaching the streaming music charts
(QQ Music, NetEase Cloud Music, Kugou, Kuwo, Apple Music, Qishui). It answers concrete
questions like:

- Which songs are trending on Douyin right now but not yet on QQ Music / NetEase Cloud Music?
- Which Douyin challenge songs have already crossed over into Chinese streaming charts?
- Which songs appear on multiple Chinese music platforms at the same time (cross-platform matches)?

Site and Q&A service: <https://xingyuan.beer/> · Method notes: <https://xingyuan.beer/en/data>

This repository is the data mirror of <https://xingyuan.beer/charts.json?src=github>. It is refreshed
hourly at :50 Asia/Shanghai from the site snapshot. The site's public charts are collected
every 30 minutes; when a board's latest read is incomplete, its previous complete read stays
visible. The snapshot block below always shows the current chart count and latest capture.

<!-- LATEST:BEGIN -->
| field | value |
|---|---|
| captured_at | `2026-12-26T09:35:06+08:00` |
| boards | 21 |
| fast board | netease 3778678 every 30 min · netease 3779629 every 30 min · netease 19723756 every 30 min · qq 27 every 30 min · qq 26 every 30 min · qq 4 every 30 min · qq 62 every 30 min · kugou 8888 every 30 min · kugou 74534 every 30 min · kugou 6666 every 30 min · douyin challenge every 30 min · kuwo 16 every 30 min · kuwo 17 every 30 min · kuwo 93 every 30 min · qishui 热歌榜 every 30 min · qishui 新歌榜 every 30 min · weibo hot every 30 min · bilibili music every 30 min · apple 热门歌曲排行 every 30 min |
| rows | 1878 |
| cross-platform songs | 12 |
| key_version | `2` |

Download: [`data/latest.json`](data/latest.json) · [`data/latest.csv`](data/latest.csv)
<!-- LATEST:END -->

## 2026-12-14 → 2026-12-21 周解读（周一信号榜）

用 12 月 14 日 17:35 与 12 月 21 日 17:35（Asia/Shanghai）两份公开快照对照：两端同为 21 块榜，
行数 1,879 → 1,877，按两端都读到的榜深截齐后同看 1,877 行。**本周新进**是王菲《尘埃》2026 专辑
版：12 月 14 日六个听歌平台都没有它，12 月 21 日已到 5 个平台、6 条榜位（QQ 音乐新歌榜第 5、
抖音热歌榜第 11，网易云新歌榜第 11，Apple 热门歌曲第 54，酷我新歌榜第 68，酷狗新歌榜第 94）。
它的本站首见从 12 月 16 日 07:56（网易云）开始；王菲 2016 版与家家的同名《尘埃》是不同录音／
曲目，不并计。

**同榜涨最猛**是 Got U / Nicholas Witt：QQ 音乐曲目 ID 746787224 在同一张新歌榜从 12 月 14 日
第 97 升到 12 月 21 日第 24（+73 位），同一 QQ 曲目在抖音热歌榜也从第 71 到第 14；次名是酷狗
飙升榜邓布利多第 88 → 第 18（+70），其余五个听歌平台当前没有 Got U。另有一条跨平台线：陈奕迅
《葡萄成熟时》从上周只在 Apple 热门歌曲第 77，到本周六个听歌平台都有记录（Apple 第 77 → 第 16，
QQ 音乐新歌榜第 1）。

同深度端点留存：B 站音乐区 97/97、Apple 热门歌曲 97/100、网易云热歌榜 94/99、酷我热歌榜 92/98、
QQ 音乐热歌榜 88/99；高换手的飙升榜为网易云 13/97、QQ 音乐 16/98、酷狗 7/99。以上只是两个时点
的公开榜位对照，不含播放量，也不证明因果或后续走势；首见指本仓公开快照记录，不是发行时间，
名次只在各自同榜比较。

数据：[12 月 14 日快照](data/2026-12-14/1735.json) · [12 月 21 日快照](data/2026-12-21/1735.json) · [最新快照](data/latest.json) · [每日拆榜](https://xingyuan.beer/daily/2026-12-21?src=github) · [站内趋势](https://xingyuan.beer/trends?src=github)

## 2026-12-14 → 2026-12-20 周解读（周日周回顾）

用 12 月 14 日 18:05 与 12 月 20 日 09:35（Asia/Shanghai）两份公开快照收尾：两端同为 21 块榜、
1,879 行、12 首跨平台歌曲。**本周主例是江辰《伞》**：12 月 14 日它在网易云、QQ 音乐、酷狗、
汽水 4 个平台的 6 条榜位上，到 12 月 20 日扩到 5 个平台（新增酷我飙升榜 12 月 19 日 14:48 首条
第 86）。同榜位次也往上走：网易云飙升榜第 4 → 第 1、热歌榜第 7 → 第 2，酷狗 TOP500 第 15 → 第 7，
汽水热歌榜第 2 → 第 3，QQ 音乐新歌榜第 13 → 第 29。它的抖音挑战话题「我的存在怎么变成了麻烦」
12 月 13 日 15:35 才首见第 33，12 月 14 日 04:05 到第 2，12 月 20 日 09:58 第 27；听歌榜首见
（网易云 11 月 12 日 09:40）早于话题约一个月，因此读作已传到听歌榜，不写成话题带火。

同深度端点留存：B 站音乐区 97/97、Apple 热门歌曲 93/100、网易云热歌榜 92/100、酷我热歌榜
88/100、QQ 音乐热歌榜 84/100；高换手的飙升榜为网易云 15/100、QQ 音乐 11/100、酷狗 7/100。
跨平台名单 12 首里 8 首两端都在，4 席换新。王菲《嗯》在本周覆盖到 5 个平台（网易云新歌第 20、
QQ 新歌第 7、酷狗新歌第 8、酷我新歌第 77、Apple 热门第 51），《雾》《嘿》各覆盖 2 个平台。
以上只是两个时点的公开榜位对照，不含播放量，也不证明因果或后续走势；首见指本仓公开快照记录，
不是发行时间，名次只在各自同榜比较。

数据：[12 月 14 日快照](data/2026-12-14/1805.json) · [12 月 20 日快照](data/2026-12-20/0935.json) · [最新快照](data/latest.json) · [每日拆榜](https://xingyuan.beer/daily/2026-12-20?src=github) · [站内趋势](https://xingyuan.beer/trends?src=github)

## 2026-12-14 → 2026-12-19 周解读（本周最值得看的一条）

这一周最值得看的是时间差的两端。**已到听歌榜的一侧**：Craig David《Insomnia》对应的抖音挑战话题
「蓝牙正在配对中」在 12 月 11 日 18:05 首次出现在本仓快照第 12 位，12 月 12 日 07:35 升到第 1，
12 月 19 日 01:35 第 33。听歌榜侧，QQ 音乐飙升榜 12 月 14 日 11:35 快照第 95；QQ 音乐新歌榜
12 月 16 日 11:35 快照第 77，12 月 19 日 01:35 第 47；网易云飙升榜 12 月 15 日 08:35 第 24，
12 月 16 日 07:25 第 23 后未见。同名边界：QQ 音乐新歌榜 12 月 19 日 01:35 另有辉星
《Insomnia (불면증)》第 55，按曲目 ID 与艺人分开，不并入这条记录。

**还在等待的一侧**：DJ阿杰《圣诞歌合集》的话题「圣诞节手势舞来了」12 月 12 日 20:35 到过第 1，
12 月 18 日 18:35 最后第 25，之后不在挑战榜前 50；六个听歌平台的快照到 12 月 19 日 01:35 都没有
同名同艺人匹配行。这只是本期样本的对照，不是固定天数承诺；首见指本仓公开快照记录，不是发行时间；
名次不是播放量，先后顺序不证明因果，也不预测后续。

本周跨平台名单还换三席：王菲的《雾》《嗯》《嘿》在 12 月 14 日 18:05 快照里未出现，12 月 19 日
01:35 已分别覆盖 6、5、5 个平台（《嘿》QQ 音乐新歌榜第 2，《嗯》网易云新歌榜第 9、酷狗新歌榜第 8）。
两份快照同为 21 块榜、1,879 行、12 首跨平台歌曲；同深度端点留存 B 站音乐区 97/97、Apple 热门歌曲
94/100、网易云热歌榜 85/100、QQ 音乐热歌榜 83/100，高换手的飙升榜网易云 8/100、QQ 7/100、酷狗 7/100。

数据：[12 月 14 日快照](data/2026-12-14/1805.json) · [12 月 19 日快照](data/2026-12-19/0135.json) · [最新快照](data/latest.json) · [每日拆榜](https://xingyuan.beer/daily/2026-12-19?src=github) · [星愿榜单](https://xingyuan.beer/?src=github)

## 2026-12-08 → 2026-12-14 周解读（亮屏到听歌榜）

**结论：不二 DoubleD《二十岁和淀粉肠》是本周可核验的亮屏 → 听歌榜样本：从抖音挑战话题首见到网易云飙升榜首见，公开快照记录到的间隔为 29 小时；此后汽水、QQ 也陆续出现同名同艺人歌曲。这个时间差只描述本次观察，不是上榜天数承诺，也不用于预测。**

证据链：挑战话题「听东北说唱二十岁和淀粉肠」于 12 月 7 日 17:35 首见第 21；12 月 8 日 22:35，网易云飙升榜首见不二 DoubleD 同名歌曲第 57，相隔 29 小时。12 月 9 日 17:35 汽水新歌榜首见第 47；12 月 11 日 12:35 QQ 音乐抖音热歌榜首见第 85，12 月 13 日 11:05 QQ 音乐新歌榜首见第 84。最新快照（12 月 14 日 18:05）中，它在 QQ 音乐新歌榜第 82、抖音热歌榜第 49。

首见指本站公开快照的首次记录，不是发行时间；挑战榜没有艺人字段，以上按同名话题与同名同艺人歌曲对照，先后顺序不证明因果。名次不是播放量，单一样本的时间差不代表其他歌曲也会复现。

数据：[挑战话题首见](data/2026-12-07/1735.json) · [网易云首见](data/2026-12-08/2235.json) · [汽水首见](data/2026-12-09/1735.json) · [最新快照](data/latest.json) · [星愿榜单](https://xingyuan.beer/?src=github)

## 2026-12-07 → 2026-12-13 周解读（周日周回顾）

周日用 12 月 7 日 08:35 与 12 月 13 日 09:35（Asia/Shanghai）两份公开快照收尾：两端
同有 21 块榜，原始总行数 1,856 → 1,879，跨平台歌曲均为 12 首。逐块截到两端较浅深度，
再按 `dedupe_key` 对照，可以看到不同榜单的端点留存差异：

| 榜单 | 12 月 7 日深度 | 12 月 13 日深度 | 两端同见 |
|---|---:|---:|---:|
| B 站音乐区 | 97 | 97 | 97 |
| Apple 热门歌曲 | 100 | 100 | 87 |
| 抖音挑战榜（话题） | 50 | 50 | 2 |

单曲层面，成龙《谢谢一辈子》在 QQ 音乐热歌榜从第 94 升至第 2，在酷狗 TOP500 从第 75
升至第 7；按相同 `dedupe_key` 汇总，覆盖平台从网易云、QQ、酷狗 3 个变为再加酷我、
汽水的 5 个。跨平台覆盖与单榜位次是两种观察，不能互相替代。

以上是两个时点的公开榜位对照，不含播放量，也不证明平台间因果或后续走势。“同见”不表示
中间一直没有离开，中途进出的条目不会出现在端点交集里；歌曲与话题分开读，榜深不同的
榜单只比较共同深度，避免把榜单扩容或收缩写成歌曲进出。

数据：[12 月 7 日快照](data/2026-12-07/0835.json) · [12 月 13 日快照](data/2026-12-13/0935.json) · [站内趋势](https://xingyuan.beer/trends?src=github)

## 2026-11-30 → 2026-12-06 周解读（传导状态）

本周更值得关注的是两首歌所处的不同段落。**发酵中候选：卓沅《One Step》**。挑战榜话题
「onestep搓手舞挑战」在本站记录中于 12 月 1 日 21:40 首见第 44；12 月 3 日 16:40，
汽水新歌榜出现《One Step》第 6，12 月 6 日 09:35 同榜第 7，当前挑战榜另一话题
「跳OneStep没有不帅的义务」第 26。网易云、QQ、酷狗、酷我、Apple 的最新快照均未见
同名歌曲，因此它目前仍只有亮屏侧信号；挑战榜没有艺人字段，题名对应不等于版本归属已核实。

**已传导：san源《孤独的自由》**。QQ 飙升榜从 12 月 2 日 21:40 第 65 到 12 月 3 日 21:40
同榜第 4（+61），12 月 4 日起网易云、酷狗、酷我也出现；最新酷狗 TOP500 第 78。挑战话题
「一个人孤独的自由」到 12 月 5 日 17:30 才首见第 13，晚于上述闭屏首见，不能把这个较晚的
话题写成此前闭屏上榜的原因。

**未起势无法从这份榜单反推点名**：公开数据只记录已上榜行，完全未上榜的歌没有字段可引用。
挑战榜条目按话题单列，以上名次只在各自同榜比较；首见是本站记录而非发行时间，也不预测后续。

数据：[12 月 1 日快照](data/2026-12-01/2140.json) · [12 月 2 日快照](data/2026-12-02/2140.json) · [12 月 3 日快照](data/2026-12-03/2140.json) · [最新快照](data/latest.json) · [站内趋势](https://xingyuan.beer/trends?src=github)

## Week of 2026-11-16 → 2026-11-23

Eighteen boards were live on both days (nineteen now; QQ Music's Douyin Hot Songs came online on
11-17 and is left out below). Read at the depth both days had, they held 1,058 distinct tracks a
week ago and 1,056 today: 459 arrived, 461 left, so 597 rows survived the week.
Bilibili kept all 97 rows, Apple Music 96 of 100, NetEase Hot Songs 92; the fast boards turn over
almost completely — Qishui's new-song board kept 1 of 48, Douyin's challenge board 3 of 50,
QQ Music's new-song board 7 of 100.

The largest same-board climb was Cherry Candy by Lunak, NetEase New Songs #97 → #19 (+78). The
widest runner was 赵本山's 《慌啥子嘛》 — three platforms a week ago, five now — followed by
林俊杰's 《美人鱼》 (2 → 4), then Viik潘唯奇's 《Kiss My Soul》 and 青蛙乐队's 《小跳蛙》
(1 → 3 each). Weibo's board went from 79 to 100 ranks during the week, so every count above stops
at the depth both days read.

One title can hide a crowd: on today's boards twelve different credited singers share the title
《慌啥子嘛》 — one original, eleven covers and remixes. `dedupe_key` keeps a different credited
singer apart on purpose, so "how many tracks" here always means "how many distinct recordings", not
"how many song names".

Live view: <https://xingyuan.beer/trends?src=github> · weekly report: <https://xingyuan.beer/reports?src=github>

## Week of 2026-11-23 → 2026-11-30 (Monday signals)

Nineteen boards were live on both days. At the depth both days read, 393 tracks arrived and 420
left; today's comparable list contains 1,041 distinct tracks. The new-arrival pick is 刘宇宁's
《临时角色 (Live)》: absent at the start of the week, now verified by title and artist on Kugou,
Kuwo, QQ Music and Weibo. It is No.1 on both Kugou Rising and Kugou New Songs. Weibo credits the
artist as 摩登兄弟刘宇宁; a different artist's same-title QQ row is not counted.

The biggest same-board climb is 马里奥's 《主角》 on QQ Music New Songs: #91 → #1 (+90).
These are endpoint observations, not play counts or evidence that a Douyin window is open. Songs
that arrived and left inside the week are invisible to this comparison, and two newly added Douyin
boards are excluded so new coverage is not mistaken for song movement.

Monday entry: <https://xingyuan.beer/daily/2026-11-30?src=github> · live view: <https://xingyuan.beer/trends?src=github>

## Week of 2026-11-30 → 2026-12-04 (Friday timing check)

AFÜ's 《一点点喜欢》 (*A Little Like*) shows why a time gap must be read platform by platform.
The Douyin Challenge topic 「谁在偷看我合拍挑战」 was first seen at No.28 at 01:00 on 12-02.
NetEase Rising listed the same track ID at No.16 at 09:40 on 12-03, 32 hours 40 minutes later.
But QQ Music had already listed the song at No.20 on 11-11. The observed gap therefore belongs
to NetEase; it is not evidence that the whole song first travelled from this week's topic.

At 09:40 on 12-04, QQ Music still had the song at No.29 while NetEase showed no matching row;
the topic was absent from the Challenge top 50 at 09:56. Record first and latest sightings for
each listening platform separately. First sightings describe this site's records, not release
dates; sequence does not prove causation, and ranks are not play counts.

Friday entry: <https://xingyuan.beer/daily/2026-12-04?src=github> · live view: <https://xingyuan.beer/trends?src=github>

## 2026-11-30 → 2026-12-05 周解读（周末对照）

12 月 5 日 09:40（Asia/Shanghai）的最新快照收录 21 块榜、1,777 行，12 首歌曲同时出现在至少两个平台；其中 7 首覆盖六个平台，且这 7 首在 11 月 30 日的同口径快照中也已覆盖六个平台。孙燕姿的《我不难过》《我怀念的》《开始懂了》都在其中；《我不难过》本周末在 Apple 热门歌曲第 1，QQ 音乐热歌榜和网易云热歌榜均为第 2。这些记录只说明公开榜单同见，不代表播放量或传播原因。

本周较明显的单曲变化来自江辰《成全》：可比集合里从网易云、QQ 两个平台增至网易云、QQ、酷狗、酷我四个平台。同一块榜对照，QQ 飙升榜从第 84 升至第 4（+80），网易云新歌榜从第 6 升至第 1；12 月 5 日 09:40，它还位于酷狗 TOP500 第 9。可以核实的是平台覆盖与位次变化，不能据此推断平台之间的因果或后续走势。

端点比较只保留两端同有的 21 块榜，并逐榜取较浅深度：B 站音乐区从 97 行变为 11 行，汽水新歌榜从 49 行变为 37 行，因此不会把深度收缩解释成歌曲离场；中途进出的歌曲也不会出现在两端对照里。

数据：[11 月 30 日快照](data/2026-11-30/0940.json) · [12 月 5 日快照](data/2026-12-05/0940.json) · [站内趋势](https://xingyuan.beer/trends?src=github)

## Files

| path | what |
|---|---|
| `data/latest.json` | the newest snapshot, same schema as `/charts.json` |
| `data/latest.csv` | flat table, one row per chart position |
| `data/<YYYY-MM-DD>/<HHMM>.json` | per-run archive (kept, never rewritten) |

## Schema (`data/latest.json`)

| field | meaning |
|---|---|
| `captured_at` | when the chart pages were read (Asia/Shanghai). Every number in the file refers to this moment. |
| `boards[]` | one object per chart: `platform`, `board`, `board_name`, `kind` (`base` / `rise`), `total`, `tracks[]` |
| `tracks[].rank` | position on that chart (platform's own numbering) |
| `tracks[].rank_delta` | `> 0` moved up, `< 0` moved down, `0` unchanged, `null` no previous run |
| `tracks[].is_new` | first appearance on that chart |
| `tracks[].streak` | consecutive runs on the chart |
| `tracks[].dedupe_key` | cross-platform identity key (title + lead artist, normalised). Same key = same song on different platforms. |
| `cross[]` | songs charting on two or more platforms in this run |
| `citation` | the preferred citation line for this snapshot |
| `limits` | what the snapshot does and does not contain. Files committed before 2026-11-19 carry an older sentence that denied bulk/history access; archives are never rewritten, so those files keep it verbatim. `data/latest.json`/`latest.csv` and every later archive state that bulk and per-run history live here. |

Chart depth is what we mirror from the site snapshot, capped at 100 rows per board; sizes
change with platform releases. We never pad a chart to a round number — read the current
depth from `data/latest.json`.

## What this is not

- No play counts, no revenue, no estimates — only published positions.
- No audio, no lyrics, no cover-art mirroring.
- No user data. Ever.

## Using it

```bash
curl -sL https://raw.githubusercontent.com/gezhongjian/xingyuan-charts-data/main/data/latest.json | jq '.boards | length'
```

If you quote this data, cite **Xingyuan Charts (星愿榜单)** with the `captured_at` value,
and link <https://xingyuan.beer/?src=github>.

## Update cadence

The mirror is refreshed hourly at :50 Asia/Shanghai from the site snapshot. All public
charts are collected every 30 minutes; when a board's latest read is incomplete, its previous
complete read stays visible. A missing run means the platforms blocked that collection — the
archive keeps the previous snapshot intact rather than writing a partial one.

## License

Data: CC BY 4.0 (attribution as above). The build scripts live in the site repository.
