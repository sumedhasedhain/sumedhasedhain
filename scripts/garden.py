"""Draws assets/garden.svg: one tulip for each week of the past year, taller for more contributions, and the languages of the public
repositories. Numbers come from the GitHub API. Usage: GITHUB_TOKEN=... python scripts/garden.py <user>"""
import json, os, sys, urllib.request
from collections import Counter
from datetime import date
from pathlib import Path

from tulip import *

QUERY = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}
 repositories(first:100,privacy:PUBLIC,isFork:false,ownerAffiliations:OWNER){totalCount nodes{primaryLanguage{name}}}}}"""
FONT = "font-family=\"Georgia,'Times New Roman',serif\""
SHADES = (DEEP, "#DB8A9F", "#F2BBC6", "#8FA082", "#C8D2BC")


def fetch(user):
    r = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": QUERY, "variables": {"u": user}}).encode(), {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-garden"})
    d = json.load(urllib.request.urlopen(r, timeout=30))
    if d.get("errors"): sys.exit(f"GitHub API: {d['errors']}")
    return d["data"]["user"]


def languages(repos, top=4):
    """Repositories by main language. Counting bytes would mislead: one repository contains a copy of installed packages."""
    n = Counter(r["primaryLanguage"]["name"] for r in repos if r["primaryLanguage"]); best = n.most_common(); rest = sum(v for _, v in best[top:])
    return best[:top] + ([("Other", rest)] if rest else [])


def draw(user):
    cal = user["contributionsCollection"]["contributionCalendar"]; weeks = [w["contributionDays"] for w in cal["weeks"]][-53:]; count = [sum(d["contributionCount"] for d in w) for w in weeks]
    W, H, ground, left = 1000, 520, 318, 44; step = (W - 2 * left) / len(weeks); most = max(count) or 1; L = []; month = None
    T = lambda x, y, s, size=20, c=WINE, a="start": f'<text x="{x:.0f}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{a}">{s}</text>'
    for i, (w, n) in enumerate(zip(weeks, count)):
        x = left + step * (i + .5); m = w[0]["date"][:7]
        if m != month and (i == 0 or i > 2) and i < len(weeks) - 2 and int(m[5:]) % 2 == 1: L.append(T(x, ground + 28, date.fromisoformat(w[0]["date"]).strftime("%b"), 18, "#8A4A5E", "middle"))
        month = m
        if not n: L.append(f'<path d="M{x:.1f},{ground}q-1,-7 -6,-10M{x:.1f},{ground}q1,-7 6,-10" stroke="{SAGE}" stroke-width="2" fill="none" stroke-linecap="round"/>'); continue
        h = 26 + 118 * (n / most) ** .5; b = (-1) ** i * 3; tone = ("blush", "rose", "deep")[min(2, int(3 * (n / most) ** .5))]
        L.append(f'<g><title>Week of {w[0]["date"]}: {n}</title>{stem(x, ground, x, ground - h, b, 2.6)}<path d="M{x:.1f},{ground}q{b * 4},{-h * .2:.0f} {b * 3},{-h * .45:.0f}" stroke="{SAGE}" stroke-width="3.4" fill="none" stroke-linecap="round"/>{head(x, ground - h, .24 + .1 * (n / most) ** .5, b, tone, False)}</g>')
    total = cal["totalContributions"]; repos = user["repositories"]["totalCount"]; lang = languages(user["repositories"]["nodes"])
    bar = []; key = []; x = left; kx = left; full = W - 2 * left; known = sum(v for _, v in lang) or 1
    for (k, v), c in zip(lang, SHADES):
        bar.append(f'<rect x="{x:.1f}" y="416" width="{v / known * full - 3:.1f}" height="16" rx="3" fill="{c}"/>'); x += v / known * full
        label = f"{k} {v}"; key.append(f'<circle cx="{kx + 7:.0f}" cy="463" r="7" fill="{c}"/>' + T(kx + 22, 470, label)); kx += 46 + 11.2 * len(label)
    label = f"{total} contributions in the past year, {repos} public repositories. Main languages: " + ", ".join(f"{k} {v}" for k, v in lang)
    body = (f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="24" fill="{IVORY}" stroke="{ROSE}" stroke-width="1.5"/><g {FONT}>{T(left, 76, total, 50)}{T(left, 106, "contributions in the past year", 20, "#8A4A5E")}'
            f'{T(W - left, 76, repos, 50, WINE, "end")}{T(W - left, 106, "public repositories", 20, "#8A4A5E", "end")}<path d="M{left - 8},{ground}H{W - left + 8}" stroke="{SAGE}" stroke-width="2.4" stroke-linecap="round"/>{"".join(L)}'
            f'{T(left, 398, "main language, by number of public repositories", 20, "#8A4A5E")}{"".join(bar)}{"".join(key)}</g>')
    return svg(W, H, body, label, f"<defs>{defs(('rose', 'blush', 'deep'))}</defs>")


if __name__ == "__main__":
    (Path(__file__).parent.parent / "assets" / "garden.svg").write_text(draw(fetch(sys.argv[1])), encoding="utf-8", newline="\n")
