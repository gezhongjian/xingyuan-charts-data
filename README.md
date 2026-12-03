# Xingyuan Charts · public chart data (China's 9 music platforms)

Machine-readable snapshots of the **public charts** on nine Chinese music platforms —
NetEase Cloud Music, QQ Music, Kugou, Kuwo, Qishui, Douyin, Weibo, Bilibili and Apple
Music. Every chart the site publishes is included: hot/rising boards, new-song boards,
and the Douyin challenge board.

This repository is the data mirror of <https://xingyuan.beer/charts.json>. It is refreshed
hourly at :50 Asia/Shanghai from the site snapshot. The full chart set is collected at
09:40 and 21:40 China time; boards on their own schedule (the Douyin challenge board is
refreshed every 30 minutes) are mirrored at their latest capture. The snapshot block below
always shows the current chart count and any board that updates on its own schedule.

<!-- LATEST:BEGIN -->
| field | value |
|---|---|
| captured_at | `2026-12-03T17:30:05+08:00` |
| boards | 21 |
| fast board | douyin challenge every 30 min |
| rows | 1865 |
| cross-platform songs | 12 |
| key_version | `2` |

Download: [`data/latest.json`](data/latest.json) · [`data/latest.csv`](data/latest.csv)
<!-- LATEST:END -->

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

## Week of 2026-11-30 → 2026-12-03 (Thursday artist watch)

KOKIA's 《ありがとう・・・》 (*Arigatou*) gives a complete bright-to-listening path this week.
The Douyin Challenge topic 「日漫神曲刻进青春记忆」 was first seen at No.43 at 09:30 on 11-29.
QQ Music Rising confirmed the same track at No.90 at 21:40 that day, 12 hours 10 minutes later;
Kugou TOP500 followed at No.78 at 21:40 on 12-01. The artist, core title and site track identifier
match across the sound and chart rows.

The topic remained at No.32 at 09:57 on 12-03, but none of QQ Music, NetEase, Kugou, Kuwo or Apple
Music showed the song in the 09:40 public-chart capture. Reaching a listening chart is therefore
not the same as remaining there today. First sightings describe this site's records, not release
dates; sequence does not prove causation, observed gaps are not fixed windows, and ranks are not
play counts.

Artist entry: <https://xingyuan.beer/daily/2026-12-03?src=github> · live view: <https://xingyuan.beer/trends?src=github>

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

The mirror is refreshed hourly at :50 Asia/Shanghai from the site snapshot. The full chart
set is collected twice a day (09:40 and 21:40 China time); the Douyin challenge board is
refreshed every 30 minutes and appears at its latest capture. A missing run means the
platforms blocked that collection — the archive keeps the previous snapshot intact rather
than writing a partial one.

## License

Data: CC BY 4.0 (attribution as above). The build scripts live in the site repository.
