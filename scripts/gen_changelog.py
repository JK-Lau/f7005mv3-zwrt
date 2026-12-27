#!/usr/bin/env python3
"""Generate Release notes + append CHANGELOG.md from upstream commits (ZWRT,
Vantage, Carbon and MaoFan themes) since the last successful build.
Only Python stdlib is required.
"""
import datetime
import json
import os
import urllib.request

NOTES_PATH = os.environ.get("NOTES_PATH", "release-notes.md")
CHANGELOG_PATH = os.environ.get("CHANGELOG_PATH", "CHANGELOG.md")
LAST_BUILT_PATH = os.environ.get("LAST_BUILT_PATH", "config/last-built.json")


def api(path, token):
    url = "https://api.github.com" + path
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "f7005mv3-changelog",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_commits(repo, prev_sha, cur_sha, token, label):
    if not prev_sha or prev_sha == cur_sha:
        return [], ""
    try:
        cmp = api(f"/repos/{repo}/compare/{prev_sha}...{cur_sha}", token)
        commits = cmp.get("commits", [])
        print(f"[i] {label} 更新: {prev_sha[:12]} -> {cur_sha[:12]} ({len(commits)} 条提交)")
        return commits, cmp.get("html_url", "")
    except Exception as e:
        print(f"[warn] 获取 {label} compare 失败: {e}")
        return [], ""


def commit_lines(commits):
    return [f"- `{c['sha'][:7]}` {c['commit']['message'].splitlines()[0]} — {c['commit']['author']['name']}"
            for c in commits]


def section_lines(title, commits, prev_sha, cur_short, url, prev_equal):
    lines = ["", f"### {title}", ""]
    if commits:
        lines += [f"（{prev_sha[:12]} → {cur_short}，{len(commits)} 条提交）", ""] + commit_lines(commits)
        if url:
            lines += ["", f"[完整对比]({url})"]
    elif prev_equal:
        lines.append("与上次构建的提交一致，无新增提交。")
    else:
        lines.append("首次记录本次构建的基线。")
    return lines


def summary_lines(title, commits, prev_sha, cur_short, url, prev_equal):
    lines = [f"**{title}**", ""]
    if commits:
        lines += [f"- `{prev_sha[:12]}` → `{cur_short}`（{len(commits)} 条提交）"]
        if url:
            lines += [f"- [完整对比]({url})"]
    elif prev_equal:
        lines.append("- 与上次构建一致，无新增提交。")
    else:
        lines.append("- 首次记录构建基线。")
    lines.append("")
    return lines


def main():
    token = os.environ.get("GH_TOKEN", "")
    upstream = os.environ.get("UPSTREAM_REPO", "fxfall/ZWRT")
    vantage_repo = os.environ.get("VANTAGE_GH_REPO", "anothaDev/luci-theme-vantage")
    carbon_repo = os.environ.get("CARBON_GH_REPO", "mrjoechen/luci-theme-carbon")
    maofan_repo = os.environ.get("MAOFAN_GH_REPO", "huladabang/luci-theme-maofan")
    cur_sha = os.environ["UPSTREAM_SHA"]
    short = os.environ["UPSTREAM_SHORT"]
    up_date = os.environ.get("UPSTREAM_DATE", "")
    up_msg = os.environ.get("UPSTREAM_MSG", "")
    v_sha = os.environ.get("VANTAGE_SHA", "")
    v_short = os.environ.get("VANTAGE_SHORT", "")
    c_sha = os.environ.get("CARBON_SHA", "")
    c_short = os.environ.get("CARBON_SHORT", "")
    m_sha = os.environ.get("MAOFAN_SHA", "")
    m_short = os.environ.get("MAOFAN_SHORT", "")
    stamp = os.environ.get("STAMP", "")
    version = os.environ.get("VERSION", "")

    now_cn = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
    build_time = now_cn.strftime("%Y-%m-%d %H:%M")
    date_cn = now_cn.strftime("%Y-%m-%d")

    prev_sha, prev_v_sha, prev_c_sha, prev_m_sha = "", "", "", ""
    if os.path.exists(LAST_BUILT_PATH):
        try:
            state = json.load(open(LAST_BUILT_PATH, encoding="utf-8"))
            prev_sha = state.get("upstream_sha", "")
            prev_v_sha = state.get("vantage_sha", "")
            prev_c_sha = state.get("carbon_sha", "")
            prev_m_sha = state.get("maofan_sha", "")
        except Exception as e:
            print(f"[warn] 读取 last-built.json 失败: {e}")

    zwrt_commits, zwrt_url = get_commits(upstream, prev_sha, cur_sha, token, "ZWRT 上游")
    v_commits, v_url = get_commits(vantage_repo, prev_v_sha, v_sha, token, "Vantage 主题")
    c_commits, c_url = get_commits(carbon_repo, prev_c_sha, c_sha, token, "Carbon 主题")
    m_commits, m_url = get_commits(maofan_repo, prev_m_sha, m_sha, token, "MaoFan 主题")

    notes = [
        f"## ZWRT · ZTE F7005MV3（{build_time} 北京时间）",
        "",
        f"- 上游：`{upstream}@{short}`（{up_date}）— {up_msg}",
        f"- 主题：Carbon `@{c_short}`（默认），`{vantage_repo}@{v_short}`（含全部附属应用 + 简体中文），"
        f"`{maofan_repo}@{m_short}`，Design 预留",
        f"- 固件版本：`{version}`",
    ]
    notes += section_lines("ZWRT 上游更新日志", zwrt_commits, prev_sha, short, zwrt_url, prev_sha == cur_sha)
    notes += section_lines("Vantage 主题更新日志", v_commits, prev_v_sha, v_short, v_url,
                           bool(prev_v_sha) and prev_v_sha == v_sha)
    notes += section_lines("Carbon 主题更新日志", c_commits, prev_c_sha, c_short, c_url,
                           bool(prev_c_sha) and prev_c_sha == c_sha)
    notes += section_lines("MaoFan 主题更新日志", m_commits, prev_m_sha, m_short, m_url,
                           bool(prev_m_sha) and prev_m_sha == m_sha)
    notes += [
        "",
        "### 固件文件",
        "- `*-squashfs-sysupgrade.bin`：已运行 ZWRT 时系统内升级",
        "- `*-initramfs.itb`：首次刷机 / U-Boot / 救砖",
        "- `*.manifest` / `config-zte_f7005mv3.txt` / `packages-zte_f7005mv3.txt` / `sha256sums.txt`",
        "",
    ]
    with open(NOTES_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(notes))

    # 追加到仓库 CHANGELOG.md（倒序，最新在上）
    entry = (f"## {date_cn} · `{short}` / Carbon `{c_short}` / Vantage `{v_short}` / "
             f"MaoFan `{m_short}` · {version}\n\n")
    entry += "".join(summary_lines("ZWRT 上游", zwrt_commits, prev_sha, short, zwrt_url, prev_sha == cur_sha))
    entry += "".join(summary_lines("Vantage 主题", v_commits, prev_v_sha, v_short, v_url,
                                   bool(prev_v_sha) and prev_v_sha == v_sha))
    entry += "".join(summary_lines("Carbon 主题", c_commits, prev_c_sha, c_short, c_url,
                                   bool(prev_c_sha) and prev_c_sha == c_sha))
    entry += "".join(summary_lines("MaoFan 主题", m_commits, prev_m_sha, m_short, m_url,
                                   bool(prev_m_sha) and prev_m_sha == m_sha))

    old = ""
    if os.path.exists(CHANGELOG_PATH):
        old = open(CHANGELOG_PATH, encoding="utf-8").read()
    if "# 更新日志" not in old:
        old = (
            "# 更新日志\n\n> 自动记录每周六构建对应的 `fxfall/ZWRT` 上游、`mrjoechen/luci-theme-carbon`、"
            "`anothaDev/luci-theme-vantage` 与 `huladabang/luci-theme-maofan` 主题提交变更。\n\n" + old
        )
    intro, sections, cur = [], [], None
    for line in old.splitlines():
        if line.startswith("## "):
            if cur is not None:
                sections.append("\n".join(cur).rstrip())
            cur = [line]
        elif cur is None:
            intro.append(line)
        else:
            cur.append(line)
    if cur is not None:
        sections.append("\n".join(cur).rstrip())
    sections.insert(0, entry.rstrip())
    # 保留最近 100 条分段，避免文件无限增长
    new_text = "\n".join(intro).rstrip() + "\n\n" + "\n\n".join(sections[:100]).rstrip() + "\n"
    with open(CHANGELOG_PATH, "w", encoding="utf-8") as f:
        f.write(new_text)

    state = {
        "upstream_sha": cur_sha,
        "upstream_short": short,
        "vantage_sha": v_sha,
        "vantage_short": v_short,
        "carbon_sha": c_sha,
        "carbon_short": c_short,
        "maofan_sha": m_sha,
        "maofan_short": m_short,
        "built_at": now_cn.strftime("%Y-%m-%dT%H:%M:%S+08:00"),
        "version": version,
    }
    os.makedirs(os.path.dirname(LAST_BUILT_PATH) or ".", exist_ok=True)
    with open(LAST_BUILT_PATH, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"[OK] 已生成 {NOTES_PATH}、{CHANGELOG_PATH}、{LAST_BUILT_PATH}")


if __name__ == "__main__":
    main()
