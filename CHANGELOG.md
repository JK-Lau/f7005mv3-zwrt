# 更新日志

> 自动记录每日构建对应的 `fxfall/ZWRT` 上游与 `anothaDev/luci-theme-vantage` 主题提交变更。

## 2026-12-26 · `f12059a` / Vantage `ddccdf3` · SNAPSHOT-f12059a-261226-0519

**ZWRT 上游**

- `ee62cd3` zte: zx279132: add zte-oc support and 1600 MHz CPU OPP
- `d7e7ef9` zte: zx279132: enable G100 10G/2.5G/1G SFP SerDes & XPCS link support
- `c9f4f56` zte: pon: add GN28L96 BOSA, tag 2182 SN and DT i2c phandle support for G100
- `ace6daf` zte: zx279132: add ZTE ZXHN G100 board support
- `df89a7d` zte: cmdc_hx5-fm1pro: align Wi-Fi power rails and drop stale bob-chip-reset hog (#555)
- `8eead68` zte-fttrd: relock a lone slave when OMCI provisioning keeps timing out (#564)
- `5260e91` zte-fttrd: do not provision a slave again only because its MIB sync is 0 (#558)
- `981e4c6` luci-app-prism: Mihomo geosite-cn.mrs CN DNS rule-set and auto-update (#559)
- `b52e904` zte: zx279133: keep the automatic CCI clock at or below 688 MHz (#561)
- `e7c1c3a` zte: zx279133: fix the T-CONT handling of PON flows (#530)
- `f48e958` procd: cherry pick security fixes
- `2666a8a` ustream-ssl: cherry pick security fixes
- `a52e9ab` dnsmasq: cherrypick upstream to fix CVEs/vulns+bug (4)
- `8df51fd` hostapd: fix security problems
- `4817819` nat46: update to Git HEAD (2026-12-14)
- `ed737ae` ca-certificates: update to 20261130
- `172241f` libiwinfo: update to Git HEAD (2026-12-08)
- `1ce866f` libiwinfo: update to Git HEAD (2026-12-16)
- `d202d87` odhcpd: update to Git openwrt-25.12 (2026-12-14)
- `67ef358` zte: add MT7993 / Connac3 WOE offload for G100S/G100P (PR #483)
- `aa4a406` zte: add ZX279133 ASoC TDM/PCM controller driver (PR #532)
- `2160be0` zmesh: add slave radio settings, live state reporting, and mesh-wide band switch (PR #543)
- `a7a53ad` zte: zx279132: fix G100 PON TX port routing, WAN arbitration, and OMCI fallback
- `ccb0a51` zte: g100: hold onboard SLIC and unused FTTR FPGA in hardware reset
- `048520e` zte: add ZXHN F7615TV3 (vid=142) board profile and DTS (PR #595)
- `a7159fc` ASoC: zte: zx279133-tdm: fix the architecture dependency (PR #580)
- `c463c52` zte-fttrd: stock receiver setup by default on G7615AV5 chip ID 0xffffffff (PR #598)
- `414bc48` firewall4, zte: fix conntrack helpers with fullcone and align conntrack timeouts (PR #573)
- `d79008e` zmesh: 802.11k beacon steering, ping-pong lock, bound clients, drop no-op options (PR #572)
- `784c024` zte: IPTV: bypass STB DNS redirect, router ports, quick leave, 256 mcast entries (PR #574)
- `235c595` mt76: mt7915: send ADDBA of an offloaded station past its queue (PR #584)
- `7198cbf` zte-loopd: add optional LAN loop detection daemon package (PR #579)
- `1c8aa5a` zmesh: isolated guest Wi-Fi, additional networks, MAC ACL, and schedule rules (PR #571)
- `235f0e0` zte: zx279133: fix WLTBL BSS index position and skip offload port on removed AP (#576)
- `f0bd107` zte: zx279133: align XMAC/SMAC init with stock and enable ethtool -r on GE ports (#577)
- `4172ac0` zte: netfilter: retire offloaded flows on bridge FDB MAC moves (#585)
- `50503ae` zte: zx279133: program SPA MACs for pure Wi-Fi bridges (#594)
- `2fb27bc` zte: zx279133: enable 802.3x RX PAUSE flow control on direct 1G GE ports (#596)
- `714ed84` zte: trust RX checksum only on XMAC RX_IPC ports and verify TUN GSO segments (#575)
- `ea634dc` zte: zx279133: unify ONU thermal trips and stock 125C critical limit
- `a42384d` zte: zx279201: fix MFD GPIO direction bits and add G7615V2 led-fttr
- `b71ecd0` ubootenv-nvram: replace removed platform_driver.remove_new with remove
- `8bfd630` zte: g1615-cmcc: fix 2.5G PHY reset GPIO to gpio1.0
- `235d0a4` base-files: sysupgrade: use per-invocation temp file for CONFFILES
- `2a3e5d8` fwupdate: match GitHub releases by device model
- `96fc7c1` zte: add support for ZTE ZXEN G100P-17N3 256M
- `42c34b3` zmesh: tpds: decrypt multi-fragment per-frame encrypted CMDUs
- `7bcd5ed` zmesh: aimesh: fix zero-injection port check and filter loopback LLDP IP
- `79eaa99` zte-audit: alert lifecycle, tmpfs runtime store and session-bound controls (#586)
- `4b0d1b1` luci-app-prism: add dedicated node_dns for proxy server domains
- `f12059a` zte-pon-tools: support chip-verified /etc/zte-pon/bob/ override

**Vantage 主题**

- 与上次构建一致，无新增提交。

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
