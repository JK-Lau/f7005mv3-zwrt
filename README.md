# ZWRT · ZTE F7005MV3（每周六同步 / Carbon / Release）

> 每周六凌晨 04:44（北京时间）同步 `fxfall/ZWRT@master` 最新源码并编译 `zte_f7005mv3`，发行 Release 并更新 `CHANGELOG.md`。默认 Carbon、预留 Design / Vantage / MaoFan，不使用编译缓存。
>
> 本仓库主要以作者本人自用为主，配置与固件按个人设备需求定制；他人使用时请核对机型（ZTE ZXHN F7005MV3 / ZX279133）与分区布局，酌情参考。

## 构建内容

- 源码：[`fxfall/ZWRT`](https://github.com/fxfall/ZWRT) `master` 最新提交，仅追加 Vantage / MaoFan feeds、克隆 Carbon 与本机主题清单；不使用编译缓存，每次重新全量编译。
- 机型：`zte_f7005mv3`（ZX279133）；其余包保持上游默认。
- 主题：默认 **Carbon**，预留 **Design** / **Vantage** / **MaoFan**；其余主题已移除，仅 `luci-theme-bootstrap` 因上游 `luci → luci-light` 强制依赖而保留（非默认）。首启脚本 `files/etc/uci-defaults/zzzz-carbon-theme` 固定默认主题，可在 LuCI「系统 → 系统 → 语言和界面」切换（或 SSH `uci set luci.main.mediaurlbase='/luci-static/design'` / `'/luci-static/vantage'` / `'/luci-static/maofan'` 后 `uci commit luci`）。
- Carbon 打包自 [`mrjoechen/luci-theme-carbon`](https://github.com/mrjoechen/luci-theme-carbon)（其 Makefile 在仓库根目录，直接克隆到 `package/luci-theme-carbon/`，跟随最新 `main`）：`luci-theme-carbon` + 简体中文语言包 `luci-i18n-carbon-zh-cn`；自带安装脚本会被 `zzzz-carbon-theme` 覆盖，保持 Carbon 默认。
- Vantage 打包自 [`anothaDev/luci-theme-vantage`](https://github.com/anothaDev/luci-theme-vantage)（feed 方式），含全部 6 个主包 + 6 个简体中文语言包：

| 类别 | 包 |
| --- | --- |
| 主题与仪表盘 | `luci-theme-vantage`、`luci-app-vantage` |
| 附属应用 | `luci-app-vantage-aps`、`luci-app-vantage-tailscale`、`luci-app-vantage-traffic`、`luci-app-vantage-updater` |
| 简体中文 | 上述 6 个包对应的 `luci-i18n-vantage*-zh-cn` |
| 预留主题 | `luci-theme-design`（ZWRT 内置） |

- MaoFan 打包自 [`huladabang/luci-theme-maofan`](https://github.com/huladabang/luci-theme-maofan)（feed 方式，跟随最新 `main`），含 `luci-theme-maofan`、`luci-app-maofan`、`maofan-data`、`maofan-stun` 四个包，并启用 `nlbwmon` 作为单设备流量统计后端（支持月度统计，Carbon 仪表盘同样优先使用）；其 `30-luci-theme-maofan` 只注册主题、不切换默认。

## 触发与发行

- **定时**：每周六 **04:44（北京时间）**（`cron: 44 20 * * 5`，UTC 周五 20:44）自动同步最新上游并编译。
- **手动**：**Actions → 编译 ZWRT F7005MV3（每周六同步 / Carbon / 发行 Release）→ Run workflow**；推送 `main` 的构建配置改动也会触发（日志提交不会）。
- 编译成功后**自动发行 GitHub Release**（标记 latest），Release 说明与仓库 `CHANGELOG.md` 会分别列出自上次构建以来 `fxfall/ZWRT` 上游、`mrjoechen/luci-theme-carbon`、`anothaDev/luci-theme-vantage` 与 `huladabang/luci-theme-maofan` 的提交变更，并更新 `config/last-built.json` 作为下次日志起点。
- 无缓存全量编译约 45～90 分钟。

| 手动参数 | 默认 | 说明 |
| --- | --- | --- |
| `upstream_ref` | `master` | 上游版本，默认最新源码，可填分支/标签/SHA |
| `create_release` | `true` | 发行 GitHub Release，否则仅上传 Actions artifact |
| `check_only` | `false` | 只校验配置与包名，不下载、不编译 |

产物：`*-squashfs-sysupgrade.bin`（系统内升级）、`*-initramfs.itb`（首次刷机/救砖）、`*.manifest`、`config-zte_f7005mv3.txt`、`packages-zte_f7005mv3.txt`、`sha256sums.txt`。版本号含上游短 SHA 与日期。

## 文件结构

```
.github/workflows/build-zwrt-f7005mv3.yml  # 每周六同步编译与发行 Release
scripts/gen_changelog.py                   # 生成 Release 说明与 CHANGELOG.md
config/last-built.json                     # 上次构建的上游与主题 SHA（日志起点）
config/plugins.conf                        # 主题与 Vantage / Carbon / MaoFan 包清单
files/etc/uci-defaults/zzzz-carbon-theme   # 首启默认 Carbon
CHANGELOG.md                               # 上游与主题提交变更日志
README.md                                  # 本说明
```
