#!/usr/bin/env python3
"""Generate Release notes + append CHANGELOG.md from upstream commits (ZWRT and
Vantage theme) since the last successful build. Only Python stdlib is required.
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


def main():
    token = os.environ.get("GH_TOKEN", "")
    upstream = os.environ.get("UPSTREAM_REPO", "fxfall/ZWRT")
    vantage_repo = os.environ.get("VANTAGE_GH_REPO", "anothaDev/luci-theme-vantage")
    cur_sha = os.environ["UPSTREAM_SHA"]
    short = os.environ["UPSTREAM_SHORT"]
    up_date = os.environ.get("UPSTREAM_DATE", "")
    up_msg = os.environ.get("UPSTREAM_MSG", "")
    v_sha = os.environ.get("VANTAGE_SHA", "")
    v_short = os.environ.get("VANTAGE_SHORT", "")
    stamp = os.environ.get("STAMP", "")
    version = os.environ.get("VERSION", "")

    now_cn = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
    build_time = now_cn.strftime("%Y-%m-%d %H:%M")
    date_cn = now_cn.strftime("%Y-%m-%d")

    prev_sha, prev_v_sha = "", ""
    if os.path.exists(LAST_BUILT_PATH):
        try:
            state = json.load(open(LAST_BUILT_PATH, encoding="utf-8"))
            prev_sha = state.get("upstream_sha", "")
            prev_v_sha = state.get("vantage_sha", "")
        except Exception as e:
            print(f"[warn] 读取 last-built.json 失败: {e}")

    zwrt_commits, zwrt_url = get_commits(upstream, prev_sha, cur_sha, token, "ZWRT 上游")
    v_commits, v_url = get_commits(vantage_repo, prev_v_sha, v_sha, token, "Vantage 主题")

    notes = [
        f"## ZWRT · ZTE F7005MV3（{build_time} 北京时间）",
        "",
        f"- 上游：`{upstream}@{short}`（{up_date}）— {up_msg}",
        f"- 主题：`{vantage_repo}@{v_short}`（Vantage 默认 + 全部附属应用 + 简体中文，Design 预留）",
        f"- 固件版本：`{version}`",
        "",
        "### ZWRT 上游更新日志",
        "",
    ]
    if zwrt_commits:
        notes += [f"（{prev_sha[:12]} → {short}，{len(zwrt_commits)} 条提交）", ""] + commit_lines(zwrt_commits)
        if zwrt_url:
            notes += ["", f"[完整对比]({zwrt_url})"]
    elif prev_sha == cur_sha:
        notes.append("与上次构建的上游提交一致，无新增提交。")
    else:
        notes.append("首次记录本次构建的上游基线。")

    notes += ["", "### Vantage 主题更新日志", ""]
    if v_commits:
        notes += [f"（{prev_v_sha[:12]} → {v_short}，{len(v_commits)} 条提交）", ""] + commit_lines(v_commits)
        if v_url:
            notes += ["", f"[完整对比]({v_url})"]
    elif prev_v_sha == v_sha and prev_v_sha:
        notes.append("与上次构建的主题提交一致，无新增提交。")
    else:
        notes.append("首次记录本次构建的主题基线。")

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
    entry = f"## {date_cn} · `{short}` / Vantage `{v_short}` · {version}\n\n"
    entry += "**ZWRT 上游**\n\n"
    if zwrt_commits:
        entry += "\n".join(f"- `{c['sha'][:7]}` {c['commit']['message'].splitlines()[0]}" for c in zwrt_commits) + "\n"
    elif prev_sha == cur_sha:
        entry += "- 与上次构建一致，无新增提交。\n"
    else:
        entry += "- 首次记录构建基线。\n"
    entry += "\n**Vantage 主题**\n\n"
    if v_commits:
        entry += "\n".join(f"- `{c['sha'][:7]}` {c['commit']['message'].splitlines()[0]}" for c in v_commits) + "\n"
    elif prev_v_sha == v_sha and prev_v_sha:
        entry += "- 与上次构建一致，无新增提交。\n"
    else:
        entry += "- 首次记录构建基线。\n"
    entry += "\n"

    old = ""
    if os.path.exists(CHANGELOG_PATH):
        old = open(CHANGELOG_PATH, encoding="utf-8").read()
    if "# 更新日志" not in old:
        old = "# 更新日志\n\n> 自动记录每日构建对应的 `fxfall/ZWRT` 上游与 `anothaDev/luci-theme-vantage` 主题提交变更。\n\n" + old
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
