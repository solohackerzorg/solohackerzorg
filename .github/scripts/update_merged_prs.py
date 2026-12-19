#!/usr/bin/env python3
"""Regenerate the merged-PR section of the profile README.

Queries the GitHub Search API for merged pull requests authored by the
repository owner in other people's repositories and rewrites the block
between the MERGED-PRS markers. Nothing about individual PRs is
hardcoded; future merges appear on the next run.
"""
import json
import os
import re
import sys
import urllib.parse
import urllib.request

OWNER = os.environ.get("PROFILE_OWNER", "solohackerzorg")
README = os.environ.get("README_PATH", "README.md")
LIMIT = int(os.environ.get("MERGED_PR_LIMIT", "20"))
START = "<!-- MERGED-PRS:START -->"
END = "<!-- MERGED-PRS:END -->"


def fetch_merged_prs(owner):
    # is:pr is the search qualifier GitHub honours here; type:pr returned
    # zero results through some search surfaces. Own repositories are
    # filtered out in render() so the section stays external-only.
    query = f"author:{owner} is:pr is:merged"
    items, page = [], 1
    while True:
        params = urllib.parse.urlencode(
            {"q": query, "per_page": 100, "page": page,
             "sort": "updated", "order": "desc"})
        req = urllib.request.Request(
            f"https://api.github.com/search/issues?{params}",
            headers={"Accept": "application/vnd.github+json",
                     "User-Agent": "profile-merged-prs"})
        token = os.environ.get("GITHUB_TOKEN")
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
        batch = data.get("items", [])
        items.extend(batch)
        if len(batch) < 100 or len(items) >= data.get("total_count", 0):
            return items
        page += 1


def render(items, limit=LIMIT):
    prs = []
    for it in items:
        merged_at = (it.get("pull_request") or {}).get("merged_at")
        if not merged_at:
            continue
        repo = it["repository_url"].rsplit("/repos/", 1)[-1]
        if repo.split("/", 1)[0].lower() == OWNER.lower():
            continue
        title = it["title"].replace("|", "\\|").strip()
        prs.append((merged_at, repo, it["number"], title, it["html_url"]))
    prs.sort(reverse=True)
    lines = [f"**{len(prs)} merged pull requests** in external projects"
             + (f", latest {min(limit, len(prs))} shown:" if len(prs) > limit else ":"),
             "",
             "| Pull request | Project | Merged |",
             "| --- | --- | --- |"]
    for merged_at, repo, number, title, url in prs[:limit]:
        lines.append(f"| [{title}]({url}) | [{repo}](https://github.com/{repo}) "
                     f"| {merged_at[:10]} |")
    return "\n".join(lines)


def main():
    with open(README, encoding="utf-8") as fh:
        text = fh.read()
    if START not in text or END not in text:
        sys.exit(f"markers {START} / {END} not found in {README}")
    block = f"{START}\n{render(fetch_merged_prs(OWNER))}\n{END}"
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), block,
                 text, flags=re.S)
    if new != text:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(new)
        print("README updated")
    else:
        print("README already up to date")


if __name__ == "__main__":
    main()
