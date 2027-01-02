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
| captured_at | `2027-01-02T08:35:05+08:00` |
| boards | 21 |
| fast board | netease 3778678 every 30 min · netease 3779629 every 30 min · netease 19723756 every 30 min · qq 27 every 30 min · qq 26 every 30 min · qq 4 every 30 min · qq 62 every 30 min · kugou 8888 every 30 min · kugou 74534 every 30 min · kugou 6666 every 30 min · douyin challenge every 30 min · kuwo 16 every 30 min · kuwo 17 every 30 min · kuwo 93 every 30 min · qishui 热歌榜 every 30 min · qishui 新歌榜 every 30 min · weibo hot every 30 min · bilibili music every 30 min · apple 热门歌曲排行 every 30 min |
| rows | 1878 |
| cross-platform songs | 12 |
| key_version | `2` |

Download: [`data/latest.json`](data/latest.json) · [`data/latest.csv`](data/latest.csv)
<!-- LATEST:END -->

## Weekly read · 2026-12-27 → 2027-01-01（周五对照：发酵与确认的时间差）

用 12 月 27 日 09:35 与 1 月 1 日 09:35（Asia/Shanghai）两份公开快照做本周对照：两端同为
21 块榜、1,878 行，六个听歌平台 16 张榜各 1,500 行；`cross` 跨平台名单都是 12 首，其中
8 首两端都在，4 席换新（《天份》《演员》《婚书烬 (Live)》《慢性病 (Live)》新进名单）。

这周最能说明**亮屏到闭屏有时间差**的是凤凰传奇《拜新年》：抖音挑战榜话题「冬至好运来手势舞」
在本仓更早的快照里已出现（更早记录不在公开窗口内），原声识别为《拜新年》（网易云曲目
354576）；听歌榜侧，酷我飙升榜 12 月 30 日 09:05 出现第 72，1 月 1 日 09:35 升到第 24，
本仓窗口内的快照里它也只在酷我飙升榜有记录。反过来，同期的多首手势舞话题（如 Bát Phương
Lai Tài 对应的「新年将至手势舞」）在挑战榜上挂了好多天，六个听歌平台的 16 张榜仍是 0 条，
说明「发酵中」和「已到听歌榜」是两种不同阶段，不能只凭一边的名次下结论。

同一周里还有一组稳定的反差：**热歌榜留存高，飙升榜换手快**。按两端同榜前 N 行交集算，
Apple 热门歌曲留 93/100、酷我热歌榜 86/98、网易云热歌榜 82/99、QQ 音乐热歌榜 81/99；
飙升榜则只有网易云 31/99、QQ 音乐 11/98、酷我 9/93、酷狗 3/99。同榜端点涨幅靠前的是
五空八戒《只为见你一面(男版)》（酷我飙升榜 95 → 18，+77）、网络歌手《人生棋子 (沧桑童声版)》
（酷狗 TOP500 95 → 22，+73）、禾一一《北京没有你(温柔戏腔)》（酷我飙升榜 89 → 20，+69）、
薛之谦《天份》（QQ 音乐热歌榜 91 → 23，+68）。这些只是两个时点的公开榜位对照，不含播放量，
也不证明谁带火谁或后续走势；首见指本仓公开快照记录，不是发行时间，名次只在各自同榜比较
（跨榜名次不可比），留存按两端截齐的前 N 行交集计算。

数据：[12 月 27 日快照](data/2026-12-27/0935.json) · [1 月 1 日快照](data/2027-01-01/0935.json) · [最新快照](data/latest.json) · [每日拆榜 01-01](https://data.xingyuan.beer/daily/2027-01-01?src=github) · [全部榜单](https://data.xingyuan.beer/?src=github)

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
