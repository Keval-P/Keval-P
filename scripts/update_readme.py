#!/usr/bin/env python3
"""Refresh the generated parts of README.md: Stack Exchange figures and the "updated on" date.

Only text between the <!--NAME:START--> and <!--NAME:END--> markers is replaced.
If the Stack Exchange API cannot be reached, the old figures are kept.
"""
import datetime, gzip, json, re, sys, urllib.request

README = "README.md"
SE_USER = 78733
SE_API = f"https://api.stackexchange.com/2.3/users/{SE_USER}"


def fetch(url):
    req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip", "User-Agent": "profile-readme"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
    return json.loads(gzip.decompress(data) if data[:2] == b"\x1f\x8b" else data)


def replace(text, name, value):
    pattern = re.compile(f"(<!--{name}:START-->).*?(<!--{name}:END-->)", re.S)
    if not pattern.search(text):
        sys.exit(f"marker {name} not found in {README}")
    return pattern.sub(lambda m: m.group(1) + value + m.group(2), text)


text = open(README, encoding="utf-8").read()
before = text
try:
    reputation = fetch(SE_API + "?site=ai")["items"][0]["reputation"]
    answers = fetch(SE_API + "/answers?site=ai&filter=total")["total"]
    text = replace(text, "SE", f"{answers} answers, {reputation} reputation")
except Exception as e:                      # keep the old figures rather than fail the run
    print(f"Stack Exchange lookup skipped: {e}")



# ---- GitHub figures, drawn here so the profile does not depend on third-party card services ----
import html, os, subprocess

LOGIN = "Keval-P"
BG, ACCENT, FG = "#000000", "#DC1D47", "#c9d1d9"
FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', sans-serif"


def gh(*args):
    """Call the GitHub API through the gh CLI (uses GH_TOKEN in CI, the local login otherwise)."""
    out = subprocess.run(["gh", "api", *args], check=True, capture_output=True, text=True).stdout
    return json.loads(out)


def card(title, width, height, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        f'role="img" aria-label="{html.escape(title)}">'
        f'<rect width="{width}" height="{height}" rx="6" fill="{BG}"/>'
        f'<text x="25" y="38" fill="{ACCENT}" font-family="{FONT}" font-size="18" font-weight="600">{html.escape(title)}</text>'
        f"{body}</svg>\n"
    )


def stats_card(d):
    rows = [
        ("Commits (past year)", d["contributionsCollection"]["totalCommitContributions"]),
        ("Pull requests", d["pullRequests"]["totalCount"]),
        ("Merged pull requests", d["merged"]["totalCount"]),
        ("Repositories contributed to (past year)", d["repositoriesContributedTo"]["totalCount"]),
    ]
    body = ""
    for i, (label, value) in enumerate(rows):
        y = 72 + i * 26
        body += (
            f'<circle cx="30" cy="{y - 5}" r="4" fill="{ACCENT}"/>'
            f'<text x="44" y="{y}" fill="{FG}" font-family="{FONT}" font-size="14">{html.escape(label)}</text>'
            f'<text x="425" y="{y}" fill="{FG}" font-family="{FONT}" font-size="14" font-weight="600" text-anchor="end">{value:,}</text>'
        )
    return card("Keval Pandya's GitHub stats", 450, 170, body)


def langs_card(d):
    sizes, colors = {}, {}
    for repo in d["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            name = e["node"]["name"]
            sizes[name] = sizes.get(name, 0) + e["size"]
            colors[name] = e["node"]["color"] or "#8b949e"
    top = sorted(sizes.items(), key=lambda kv: -kv[1])[:6]
    total = sum(v for _, v in top) or 1
    body, x, bar = "", 25.0, 300.0
    for name, size in top:
        w = bar * size / total
        body += f'<rect x="{x:.2f}" y="55" width="{w:.2f}" height="8" fill="{colors[name]}"/>'
        x += w
    for i, (name, size) in enumerate(top):
        cx, cy = 30 + (i % 2) * 150, 88 + (i // 2) * 25
        body += (
            f'<circle cx="{cx}" cy="{cy - 4}" r="5" fill="{colors[name]}"/>'
            f'<text x="{cx + 12}" y="{cy}" fill="{FG}" font-family="{FONT}" font-size="12">'
            f"{html.escape(name)} {100 * size / total:.1f}%</text>"
        )
    return card("Most used languages", 350, 170, body)


QUERY = """query($login:String!){user(login:$login){
  contributionsCollection{totalCommitContributions}
  pullRequests{totalCount}
  merged:pullRequests(states:MERGED){totalCount}
  repositoriesContributedTo(first:1,contributionTypes:[COMMIT,PULL_REQUEST]){totalCount}
  repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){
    nodes{languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}
}}"""


def write_if_changed(path, content):
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    if old != content:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w", encoding="utf-8").write(content)
        return True
    return False


assets_changed = False
try:
    user = gh("graphql", "-f", f"login={LOGIN}", "-f", f"query={QUERY}")["data"]["user"]
    assets_changed |= write_if_changed("assets/stats.svg", stats_card(user))
    assets_changed |= write_if_changed("assets/top-langs.svg", langs_card(user))
except Exception as e:                      # keep the old cards rather than fail the run
    print(f"GitHub stats skipped: {e}")

try:
    # merged pull requests in other people's public repositories, most-starred projects first
    items = gh("-X", "GET", "search/issues", "-f", f"q=author:{LOGIN} is:pr is:merged is:public -user:{LOGIN}",
               "-f", "per_page=100")["items"]
    by_repo = {}
    for it in items:
        by_repo.setdefault(it["repository_url"].split("/repos/")[1], []).append(it)
    stars = {r: gh(f"repos/{r}")["stargazers_count"] for r in by_repo}
    top = sorted(by_repo, key=lambda r: -stars[r])[:6]
    links = ", ".join(
        f'<a href="https://github.com/{r}/pulls?q=is%3Apr+is%3Amerged+author%3A{LOGIN}">{r}</a>' for r in top
    )
    if items:
        text = replace(text, "OSS", f"{len(items)} merged pull requests in {len(by_repo)} projects, including {links}")
except Exception as e:
    print(f"Open source lookup skipped: {e}")

if "--touch" in sys.argv or text != before or assets_changed:
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%a, %d %b %Y")
    text = replace(text, "UPDATED", f"Updated on {today}")
open(README, "w", encoding="utf-8").write(text)
print("README changed" if text != before else "README unchanged")
