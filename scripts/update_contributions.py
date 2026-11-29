#!/usr/bin/env python3
"""Refresh the public PR table using GitHub's GraphQL search API."""

import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote_plus
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START = "<!-- CONTRIBUTIONS:START -->"
END = "<!-- CONTRIBUTIONS:END -->"
SHANGHAI = timezone(timedelta(hours=8))
MIN_DISPLAY_STARS = 5

QUERY = """
query($query: String!, $cursor: String) {
  search(query: $query, type: ISSUE, first: 100, after: $cursor) {
    issueCount
    pageInfo { hasNextPage endCursor }
    nodes {
      ... on PullRequest {
        url
        createdAt
        mergedAt
        repository { nameWithOwner isPrivate stargazerCount owner { login } }
      }
    }
  }
}
"""


def get_token():
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        return token
    try:
        return subprocess.run(
            ["gh", "auth", "token"], check=True, capture_output=True, text=True
        ).stdout.strip()
    except (FileNotFoundError, subprocess.CalledProcessError) as exc:
        raise RuntimeError("GitHub authentication is required") from exc


def graphql(token, query, cursor):
    payload = json.dumps({"query": QUERY, "variables": {"query": query, "cursor": cursor}}).encode()
    request = Request(
        os.environ.get("GITHUB_GRAPHQL_URL", "https://api.github.com/graphql"),
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "User-Agent": "MindOfqc-profile-contributions",
        },
        method="POST",
    )
    try:
        with urlopen(request, timeout=30) as response:
            result = json.load(response)
    except HTTPError as exc:
        raise RuntimeError(f"GitHub API returned HTTP {exc.code}") from exc
    if result.get("errors"):
        raise RuntimeError("GitHub GraphQL returned an error: " + result["errors"][0].get("message", "unknown"))
    return result["data"]["search"]


def collect_prs(token, username):
    query = f"is:pr is:public author:{username} -user:{username} sort:created-desc"
    cursor = None
    seen = {}
    expected_count = None
    while True:
        page = graphql(token, query, cursor)
        if expected_count is None:
            expected_count = page["issueCount"]
            if expected_count > 1000:
                raise RuntimeError("More than 1,000 results; the search needs to be split before updating")
        for pr in page["nodes"]:
            if not pr or not pr.get("url") or not pr.get("repository"):
                raise RuntimeError("GitHub returned an incomplete PR record")
            seen[pr["url"]] = pr
        info = page["pageInfo"]
        if not info["hasNextPage"]:
            break
        if not info["endCursor"] or info["endCursor"] == cursor:
            raise RuntimeError("GitHub returned an invalid pagination cursor")
        cursor = info["endCursor"]
    if len(seen) != expected_count:
        raise RuntimeError(f"PR count changed during the query: expected {expected_count}, got {len(seen)}")
    return list(seen.values())


def render(prs, username):
    repositories = {}
    for pr in prs:
        repo = pr["repository"]
        if repo["isPrivate"] or repo["owner"]["login"].lower() == username.lower():
            continue
        name = repo["nameWithOwner"]
        entry = repositories.setdefault(name, {"stars": repo["stargazerCount"], "count": 0, "merged": 0, "last": pr})
        entry["count"] += 1
        entry["merged"] += bool(pr["mergedAt"])
        if pr["createdAt"] > entry["last"]["createdAt"]:
            entry["last"] = pr
    if not repositories:
        raise RuntimeError("No public contributions found; README was not changed")
    total_prs = sum(entry["count"] for entry in repositories.values())
    total_merged = sum(entry["merged"] for entry in repositories.values())
    repositories_with_merges = [
        item
        for item in repositories.items()
        if item[1]["merged"] > 0 and item[1]["stars"] > MIN_DISPLAY_STARS
    ]
    ranked = sorted(repositories_with_merges, key=lambda item: (-item[1]["stars"], -item[1]["count"], item[0].lower()))[:10]
    all_public_search = quote_plus(f"is:pr is:public author:{username} -user:{username}")
    merged_public_search = quote_plus(f"is:pr is:public is:merged author:{username} -user:{username}")
    lines = [
        f"我在 **{len(repositories)} 个公开仓库**中提交了 [**{total_prs} 个 PR**](https://github.com/search?q={all_public_search}&type=pullrequests)，其中 [**{total_merged} 个已合并**](https://github.com/search?q={merged_public_search}&type=pullrequests)。下表仅展示至少有 1 个已合并 PR 且 Stars 超过 5 的仓库，并按 Stars 排名前 10；单仓 PR 数包含开启、已合并和未合并关闭的 PR。",
        "",
        "| 开源仓库 | Stars | PR 数 | 已合并 | 最近 PR |",
        "| --- | ---: | ---: | ---: | --- |",
    ]
    for name, entry in ranked:
        base = f"https://github.com/{name}"
        search = quote_plus(f"is:pr author:{username}")
        merged_search = quote_plus(f"is:pr is:merged author:{username}")
        last = entry["last"]
        date = datetime.fromisoformat(last["createdAt"].replace("Z", "+00:00")).astimezone(SHANGHAI).date()
        lines.append(
            f"| [{name}]({base}) | {entry['stars']:,} | "
            f"[{entry['count']}]({base}/pulls?q={search}) | "
            f"[{entry['merged']}]({base}/pulls?q={merged_search}) | [{date}]({last['url']}) |"
        )
    date = datetime.now(SHANGHAI).date()
    lines.extend(["", f"<sub>数据来自 GitHub 公开 PR，不含本人仓库；最近 PR 按创建时间计算，每周自动更新。更新于 {date}（北京时间）。</sub>"])
    return "\n".join(lines), total_prs, total_merged, len(repositories)


def main():
    username = os.environ.get("GITHUB_REPOSITORY_OWNER", "MindOfqc")
    if not username.replace("-", "").isalnum():
        raise RuntimeError("Invalid GitHub username")
    current = README.read_text(encoding="utf-8")
    if current.count(START) != 1 or current.count(END) != 1 or current.index(START) > current.index(END):
        raise RuntimeError("Contribution section markers are missing or ambiguous")
    table, pr_count, merged_count, repo_count = render(collect_prs(get_token(), username), username)
    start = current.index(START) + len(START)
    end = current.index(END)
    updated = current[:start] + "\n\n" + table + "\n\n" + current[end:]
    if updated != current:
        README.write_text(updated, encoding="utf-8", newline="\n")
    print(f"Processed {pr_count} public PRs across {repo_count} repositories ({merged_count} merged)")


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, OSError, KeyError, ValueError) as exc:
        print(f"Could not update contributions: {exc}", file=sys.stderr)
        sys.exit(1)
