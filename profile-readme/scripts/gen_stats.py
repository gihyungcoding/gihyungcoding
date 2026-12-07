#!/usr/bin/env python3
"""GitHub 프로필 통계 SVG 생성기 (표준 라이브러리만 사용).

GitHub Actions에서 GITHUB_TOKEN으로 GraphQL API를 호출해
assets/stats.svg, assets/langs.svg 를 만든다.
STATS_MOCK=1 이면 API 호출 없이 예시 데이터로 렌더링한다(미리보기용).
"""
import json
import os
import urllib.request
from html import escape

USER = os.environ.get("GH_USER", "gihyungcoding")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT_DIR = os.environ.get("OUT_DIR", "assets")

QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    followers { totalCount }
    pullRequests { totalCount }
    issues { totalCount }
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
    }
    repositories(first: 100, after: $cursor, ownerAffiliations: OWNER, isFork: false) {
      pageInfo { hasNextPage endCursor }
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
"""


def graphql(variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if "errors" in body:
        raise SystemExit(f"GraphQL error: {body['errors']}")
    return body["data"]["user"]


def collect():
    if os.environ.get("STATS_MOCK"):
        return (
            {"stars": 12, "commits": 842, "prs": 37, "issues": 9, "followers": 15},
            [("Java", "#b07219", 61.2), ("Python", "#3572A5", 18.4), ("Shell", "#89e051", 9.1),
             ("JavaScript", "#f1e05a", 6.3), ("HTML", "#e34c26", 5.0)],
        )
    cursor, stars, langs, user = None, 0, {}, None
    while True:
        user = graphql({"login": USER, "cursor": cursor})
        repos = user["repositories"]
        for repo in repos["nodes"]:
            stars += repo["stargazerCount"]
            for e in repo["languages"]["edges"]:
                name = e["node"]["name"]
                size, color = langs.get(name, (0, e["node"]["color"] or "#8b949e"))
                langs[name] = (size + e["size"], color)
        if not repos["pageInfo"]["hasNextPage"]:
            break
        cursor = repos["pageInfo"]["endCursor"]
    cc = user["contributionsCollection"]
    stats = {
        "stars": stars,
        "commits": cc["totalCommitContributions"] + cc["restrictedContributionsCount"],
        "prs": user["pullRequests"]["totalCount"],
        "issues": user["issues"]["totalCount"],
        "followers": user["followers"]["totalCount"],
    }
    total = sum(s for s, _ in langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1][0])[:6]
    return stats, [(n, c, s * 100 / total) for n, (s, c) in top]


FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
W, H = 495, 195


def frame(title, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <radialGradient id="g" cx="100%" cy="0%" r="80%">
      <stop offset="0" stop-color="#1f6feb" stop-opacity="0.22"/>
      <stop offset="1" stop-color="#1f6feb" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="#0d1117" stroke="#30363d"/>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="url(#g)"/>
  <text x="24" y="38" font-family="{MONO}" font-size="13" fill="#7d8590">{escape(title)}</text>
{body}
</svg>
'''


def stats_svg(s):
    items = [("Commits (1y)", s["commits"]), ("Pull Requests", s["prs"]), ("Stars", s["stars"]),
             ("Issues", s["issues"])]
    rows = []
    for i, (label, value) in enumerate(items):
        col, row = i % 2, i // 2
        x, y = 24 + col * 236, 76 + row * 60
        rows.append(
            f'  <text x="{x}" y="{y}" font-family="{FONT}" font-size="13" fill="#8b949e">{label}</text>\n'
            f'  <text x="{x}" y="{y + 30}" font-family="{FONT}" font-size="26" font-weight="700" fill="#e6edf3">{value:,}</text>'
        )
    return frame(f"~/{USER} $ stats", "\n".join(rows))


def langs_svg(langs):
    bar_x, bar_w, parts, x = 24, W - 48, [], 24.0
    for _, color, pct in langs:
        w = bar_w * pct / 100
        parts.append(f'    <rect x="{x:.2f}" y="56" width="{w:.2f}" height="10" fill="{color}"/>')
        x += w
    bar = (f'  <clipPath id="bar"><rect x="{bar_x}" y="56" width="{bar_w}" height="10" rx="5"/></clipPath>\n'
           f'  <g clip-path="url(#bar)">\n' + "\n".join(parts) + "\n  </g>")
    legend = []
    for i, (name, color, pct) in enumerate(langs):
        col, row = i % 2, i // 2
        x, y = 24 + col * 236, 100 + row * 30
        legend.append(
            f'  <circle cx="{x + 5}" cy="{y - 4}" r="5" fill="{color}"/>\n'
            f'  <text x="{x + 18}" y="{y}" font-family="{FONT}" font-size="13" fill="#e6edf3">{escape(name)}'
            f' <tspan fill="#7d8590">{pct:.1f}%</tspan></text>'
        )
    return frame(f"~/{USER} $ top-languages", bar + "\n" + "\n".join(legend))


def main():
    stats, langs = collect()
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "stats.svg"), "w", encoding="utf-8") as f:
        f.write(stats_svg(stats))
    with open(os.path.join(OUT_DIR, "langs.svg"), "w", encoding="utf-8") as f:
        f.write(langs_svg(langs))
    print("generated", stats, [n for n, _, _ in langs])


if __name__ == "__main__":
    main()
