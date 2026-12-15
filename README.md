# Shadowrocket 分流配置

基于 [DustinWin/ruleset_geodata](https://github.com/DustinWin/ruleset_geodata)
mihomo 内核 emoji 图标版改写的 Shadowrocket 配置。

- `Shadowrocket.conf`：主配置，`update-url` 指向本仓库，可直接订阅导入。
- `rules/*.list`：DustinWin mihomo-ruleset 的 `.list` 版经
  `scripts/convert.py` 转换后的小火箭格式
  （域名集 `+.example.com` -> `.example.com`，IP 集转 `IP-CIDR/IP-CIDR6` 行）。
- GitHub Actions 每天北京时间 04:30 自动同步上游并重新转换。

说明：

- `fakeip-filter` 在 mihomo 里是 fake-ip 排除名单，小火箭没有 fake-ip，
  这里等价处理为直连组 `📌 fakeip 过滤`。
- `cn` 全量版 10.8 万条对 iOS 太重，使用 `cn-lite`，另有 `cnip` 与
  `GEOIP,CN` 兜底。
- `applications` 是 PROCESS-NAME 规则，iOS 用不了，未包含。
- 旧分流（LingJingMaster / blackmatrix7）已全部去掉，
  只保留 DustinWin 规则集、地区组与 AND 特殊规则（WebRTC、苹果推送端口）。
