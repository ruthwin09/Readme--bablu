#!/usr/bin/env python3
"""Refresh BABLU evolution card using public GitHub data. Never invent metrics."""
import datetime
import html
import json
import os
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

QUERY = """
query {
  user(login: "ruthwin09") {
    contributionsCollection {
      contributionCalendar { totalContributions }
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes {
        languages(first: 15) {
          edges { size node { name } }
        }
      }
    }
  }
}
"""

def collect():
    token = os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("No GitHub token available (GH_TOKEN/GITHUB_TOKEN)")
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY}).encode("utf-8"),
        headers={
            "Authorization": "Bearer " + token,
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "User-Agent": "BABLU-stats-workflow",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors"):
        raise RuntimeError(str(payload["errors"]))
    user = payload["data"]["user"]
    contributions = user["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    repositories = user["repositories"]
    languages = {}
    for repo in repositories["nodes"]:
        for edge in repo["languages"]["edges"]:
            language = edge["node"]["name"]
            languages[language] = languages.get(language, 0) + edge["size"]
    total = sum(languages.values())
    top_languages = [
        {"name": name, "percent": round(size / total * 100, 1)}
        for name, size in sorted(languages.items(), key=lambda item: -item[1])[:5]
    ] if total else []
    return {
        "contributions": contributions,
        "repositories": repositories["totalCount"],
        "languages": top_languages,
        "updated": datetime.datetime.now(datetime.timezone.utc).date().isoformat(),
    }

def render(data):
    thresholds = [0, 100, 500, 1000, 2500, 5000]
    stages = ["Baby BABLU", "Coding Companion", "Developer BABLU",
              "Cyber BABLU", "Legendary BABLU", "Ultimate BABLU"]
    n = data["contributions"]
    level = max(i for i, minimum in enumerate(thresholds) if n >= minimum)
    data["stage"] = stages[level]
    data["level"] = level + 1
    progress = 1 if level == 5 else (n - thresholds[level]) / (thresholds[level + 1] - thresholds[level])
    esc = lambda value: html.escape(str(value), quote=True)
    bars = []
    for index, lang in enumerate(data["languages"]):
        y = 220 + index * 25
        pct = lang["percent"]
        bars.append(
            f'<text x="32" y="{y}" fill="#e3def7" font-size="14">{esc(lang["name"])}</text>'
            f'<rect x="190" y="{y-11}" width="{min(300, pct*3):.1f}" height="11" rx="5" fill="#aa83f6"/>'
            f'<text x="520" y="{y}" fill="#c7c1da" font-size="14">{pct}%</text>'
        )
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="720" height="385" viewBox="0 0 720 385">
<rect width="720" height="385" rx="18" fill="#101019"/>
<g font-family="Arial,sans-serif">
<text x="32" y="42" fill="#b19aff" font-size="20" font-weight="bold">BABLU / EVOLUTION</text>
<text x="32" y="82" fill="#ffffff" font-size="27" font-weight="bold">{esc(data["stage"])}</text>
<text x="32" y="116" fill="#d4d0e2" font-size="15">Annual contributions: {n}  |  Public non-fork repos: {data["repositories"]}</text>
<rect x="32" y="138" width="656" height="13" rx="6" fill="#302641"/>
<rect x="32" y="138" width="{656*progress:.1f}" height="13" rx="6" fill="#aa83f6"/>
<text x="32" y="184" fill="#b19aff" font-size="15">LANGUAGE MIX / PUBLIC REPOS (FIRST 100)</text>
{''.join(bars)}
<text x="32" y="366" fill="#9993a9" font-size="12">Refreshed {esc(data["updated"])} · past 12 months · GitHub GraphQL</text>
</g></svg>"""
    (ASSETS / "stats.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    (ASSETS / "stats.svg").write_text(svg, encoding="utf-8")

if __name__ == "__main__":
    render(collect())
