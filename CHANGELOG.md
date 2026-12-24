# 更新日志

> 自动记录每日构建对应的 `fxfall/ZWRT` 上游与 `anothaDev/luci-theme-vantage` 主题提交变更。

## 2026-12-25 · `d8a3519` / Vantage `ddccdf3` · SNAPSHOT-d8a3519-261224-2324

**ZWRT 上游**

- `9c8fbbc` zte: sg651h: drop duplicate GPIO led-lan1 node (#544)
- `c5abef2` luci-app-zmesh: do not call an agent "Controller" in its own pages (#524)
- `b1888ec` mt76/zte-woe: host-CPU backpressure fallback instead of dropping DDR frames
- `e0f393e` zte: hx5-fm1pro: fix inverted opsd-gpios polarity (#551)
- `1854aa4` wifi-scripts, hostapd: set the transmit power per radio on a shared wiphy (#542)
- `cedee31` zx279133: crypto: queue requests when the SEC ring is full (#533)
- `53e0348` zte: test that the L2 bridge does not punt untagged frames (#549)
- `7a90469` fix: harden prism profile paths/permissions and flowproxy DNS resilience (#550)
- `7ca22bf` luci-app-zte-audit: refine console UI, polling lifecycle and rendering (#552)
- `e035ba4` zte: wifi: move a stuck RX BA session to software reorder and back (#482)
- `d8a3519` zmesh: wireless backhaul for ZWRT slaves (off by default) (#523)

**Vantage 主题**

- 与上次构建一致，无新增提交。

## 2026-12-24 · `c8f9570` / Vantage `ddccdf3` · 初始基线

**ZWRT 上游**

- 初始基线：`fxfall/ZWRT@c8f9570536e7705602ce6d0833e222b63999298b`

**Vantage 主题**

- 初始基线：`anothaDev/luci-theme-vantage@ddccdf3108eebf44edc9e320734b8a24f5a98160`
