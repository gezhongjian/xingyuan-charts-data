# xingyuan — 星愿榜单 CLI

九平台中文音乐榜单的命令行客户端。**零依赖**（Python 3.9+ 标准库），专为「人和 agent 都能直接跑」设计：默认输出 JSON，`--table` 给人看。

数据源只有一份：本仓的 [`data/latest.json`](../data/latest.json)——与 <https://data.xingyuan.beer/> 同一份公开快照，**只覆盖最近 7 天**（更早的历史数据不在本仓、也不在数据站）。

## 安装

```bash
# 直接用，不安装（在仓库根目录下）
python3 cli/xingyuan.py risers --limit 5 --table

# 或放进 PATH
curl -O https://raw.githubusercontent.com/gezhongjian/xingyuan-charts-data/main/cli/xingyuan.py
chmod +x xingyuan.py && mv xingyuan.py ~/.local/bin/xingyuan
```

## 用法

```bash
xingyuan charts --platform netease --limit 5              # 按榜取前 N（--board 热歌榜 可筛榜名）
xingyuan charts --platform netease --board 热歌榜 --table
xingyuan risers --limit 10 --table                        # 涨得最快的
xingyuan cross --min 4 --table                            # 跨平台同时在榜（≥4 个平台）
xingyuan song "雨爱" --table                               # 单曲在各榜的名次
```

## 给 agent 的约定

- 默认输出 JSON 数组；出错输出 `{"ok": false, "error": "..."}`，退出码非 0，不用解析栈。
- `--source` 或 `XINGYUAN_SOURCE` 可指向 raw URL 或本地文件（默认仓内 `data/latest.json`）：
  `xingyuan --source https://raw.githubusercontent.com/gezhongjian/xingyuan-charts-data/main/data/latest.json risers`
- 数据契约：`data/latest.json`（字段见仓库 [README](../README.md#schema-datalatestjson)）。
  榜单口径与每日解读见 <https://data.xingyuan.beer/> 与 <https://data.xingyuan.beer/daily>。
- 更早的历史数据、批量导出或 API 接入：发邮件 **xingyuan20261026@126.com**（与数据站
  <https://data.xingyuan.beer/#coop> 同一个「商务合作」入口），说明用途即可；请勿在邮件里
  发送密钥、密码等敏感信息，我们不自动处理附件。

## 数据来源与边界

榜单来自九个平台的**公开榜单页**，每 30 分钟一班只读快照（归档只保留最近 7 天）；不登录、
不绕过风控、不转售音频。只引用名次与名次变化，不构成收益承诺。
