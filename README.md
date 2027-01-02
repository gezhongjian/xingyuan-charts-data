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

Data site: <https://data.xingyuan.beer/> · Daily reads: <https://data.xingyuan.beer/daily> · Weekly reads: <https://data.xingyuan.beer/reports>

This repository is the public data mirror of <https://data.xingyuan.beer/>: the same chart
snapshot, one JSON/CSV file per run. It is refreshed hourly at :50 Asia/Shanghai from the
site snapshot. The site's public charts are collected every 30 minutes; when a board's
latest read is incomplete, its previous complete read stays visible. **Archives are kept
for the last 7 days only** — the same 7-day window the data site publishes. Older history,
bulk exports and API access go through the cooperation mailbox (see
[Earlier history, bulk data, API](#earlier-history-bulk-data-api)).
The snapshot block below always shows the current chart count and latest capture.

<!-- LATEST:BEGIN -->
| field | value |
|---|---|
| captured_at | `2027-01-02T09:35:22+08:00` |
| boards | 21 |
| fast board | netease 3778678 every 30 min · netease 3779629 every 30 min · netease 19723756 every 30 min · qq 27 every 30 min · qq 26 every 30 min · qq 4 every 30 min · qq 62 every 30 min · kugou 8888 every 30 min · kugou 74534 every 30 min · kugou 6666 every 30 min · douyin challenge every 30 min · kuwo 16 every 30 min · kuwo 17 every 30 min · kuwo 93 every 30 min · qishui 热歌榜 every 30 min · qishui 新歌榜 every 30 min · weibo hot every 30 min · bilibili music every 30 min · apple 热门歌曲排行 every 30 min |
| rows | 1878 |
| cross-platform songs | 12 |
| key_version | `2` |

Download: [`data/latest.json`](data/latest.json) · [`data/latest.csv`](data/latest.csv)
<!-- LATEST:END -->

## Weekly read · 周末合集：话题热 ≠ 已到听歌榜（近 7 天窗口对照）

周末最值得看的一条对比：同样把抖音话题做热，朱婧汐《寂寞烟火》已经传到听歌软件，
而 Bát Phương Lai Tài 的手势舞话题还停留在话题侧。

- **已传到听歌榜的样本**：话题「跨年的烟火绽放天空」在近 7 天公开窗口起点当天 14:05 以第 49 名进入抖音挑战榜，
  原声识曲指向朱婧汐《寂寞烟火》（网易云曲目 29357087，平台曲目时长 4 分 32 秒）。QQ 飙升榜在窗口起点次日 11:05
  首见第 34，12-31 14:35 汽水热歌榜首见第 30，到 01-02 09:35（UTC+8）已升到汽水热歌榜第 4；同一版录音当前同时出现在
  汽水热歌榜（第 4）、QQ 新歌榜（第 9）、QQ 飙升榜（第 12）、QQ 热歌榜（第 44）、网易云热歌榜（第 76）、
  酷狗 TOP500（第 100）共 **4 个平台、6 张榜**。它在挑战榜侧识曲原声最高到过第 4，但 01-02 09:35 已不在前 50。
- **仍在话题侧的样本**：「新年将至手势舞」在窗口内一直在挑战榜、最高第 1，今早第 11，其原声识曲为
  Bát Phương Lai Tài（Nguyễn Tuấn Đạt，网易云曲目 2684841041）；01-02 09:35 在六个听歌平台 16 张榜仍是 **0 条**。
  话题到过榜首并不自动等于歌曲已被听歌榜确认。
- **同名不同版本别并算**：《寂寞烟火》在听歌榜另有蓝心羽演唱版（时长 4 分 12 秒，当前酷我飙升榜第 27、QQ 飙升榜第 68），
  与朱婧汐版（4 分 32 秒）不是同一录音；计算跨平台覆盖或首见时间时，应按「平台 + 曲目编号 + 艺人 + 时长」对齐。

以上只是公开榜单在两个时点的名次对照，不含播放量，不证明话题带火歌曲，也不预测后续走势；「首见」仅指本仓窗口内快照记录。
想核对自己正在听的歌，可看 [每日拆榜（最近 7 天）](https://data.xingyuan.beer/daily?src=github)、
[周报](https://data.xingyuan.beer/reports?src=github) 与 [全部榜单及 24 小时升降](https://data.xingyuan.beer/?src=github)，
或直接从 [最新快照](data/latest.json) 与 [2027-01-02 09:35 快照](data/2027-01-02/0935.json) 取数复算。

## Files

| path | what |
|---|---|
| `data/latest.json` | the newest snapshot (same schema as the site snapshot) |
| `data/latest.csv` | flat table, one row per chart position |
| `data/<YYYY-MM-DD>/<HHMM>.json` | per-run archive — only the last 7 days are kept, older directories are pruned on each refresh |
| `cli/xingyuan.py` | zero-dependency CLI over `data/latest.json` (see [`cli/README.md`](cli/README.md)) |

## Schema (`data/latest.json`)

| field | meaning |
|---|---|
| `captured_at` | when the chart pages were read (Asia/Shanghai). Every number in the file refers to this moment. |
| `boards[]` | one object per chart: `platform`, `board`, `board_name`, `kind` (`base` / `rise`), `total`, `tracks[]` |
| `tracks[].rank` | position on that chart (platform's own numbering) |
| `tracks[].rank_delta` | `> 0` moved up, `< 0` moved down, `0` unchanged, `null` no previous run |
| `tracks[].is_new` | first appearance on that chart |
| `tracks[].dedupe_key` | cross-platform identity key (title + lead artist, normalised). Same key = same song on different platforms. |
| `cross[]` | songs charting on two or more platforms in this run |
| `citation` | the preferred citation line for this snapshot |
| `limits` | what the snapshot does and does not contain. |

Chart depth is what we mirror from the site snapshot, capped at 100 rows per board; sizes
change with platform releases. We never pad a chart to a round number — read the current
depth from `data/latest.json`.

## What this is not

- No play counts, no revenue, no estimates — only published positions.
- No audio, no lyrics, no cover-art mirroring.
- No user data. Ever.
- No history beyond the 7-day window: older snapshots are not published anywhere in this
  repository (they are pruned, not hidden).

## Using it

```bash
curl -sL https://raw.githubusercontent.com/gezhongjian/xingyuan-charts-data/main/data/latest.json | jq '.boards | length'
python3 cli/xingyuan.py risers --limit 5 --table
```

If you quote this data, cite **Xingyuan Charts (星愿榜单)** with the `captured_at` value,
and link <https://data.xingyuan.beer/?src=github>.

## Earlier history, bulk data, API

Everything in this repository is the site's 7-day public window. For older history, bulk
exports or API access, email **xingyuan20261026@126.com** — the same cooperation entry as
the data site footer (<https://data.xingyuan.beer/#coop>) — and say what you need it for.
Please do not send keys, passwords or other secrets by email; attachments are not processed
automatically.

## Update cadence

The mirror is refreshed hourly at :50 Asia/Shanghai from the site snapshot. All public
charts are collected every 30 minutes; when a board's latest read is incomplete, its previous
complete read stays visible. A missing run means the platforms blocked that collection — the
archive keeps the previous snapshot intact rather than writing a partial one. Archives older
than 7 days are removed on each refresh.

## License

Data: CC BY 4.0 (attribution as above). The build scripts live in the site repository.
