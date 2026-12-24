"""Draws assets/garden.svg: one tulip for each public repository, coloured by its main language. Data come from the GitHub API.
Usage: GITHUB_TOKEN=... python scripts/garden.py <user>"""
import json, os, sys, urllib.request
from collections import Counter
from pathlib import Path

from tulip import *

QUERY = "query($u:String!){user(login:$u){repositories(first:100,privacy:PUBLIC,isFork:false,ownerAffiliations:OWNER){nodes{name primaryLanguage{name}}}}}"
SHADES = {"rose": "#DB8A9F", "deep": DEEP, "blush": "#F2BBC6", "cream": "#EBC7BE"}


def fetch(user):
    r = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": QUERY, "variables": {"u": user}}).encode(), {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-garden"})
    d = json.load(urllib.request.urlopen(r, timeout=30))
    if d.get("errors"): sys.exit(f"GitHub API: {d['errors']}")
    return [n["primaryLanguage"]["name"] for n in d["data"]["user"]["repositories"]["nodes"] if n["primaryLanguage"] and n["name"] != user]


def draw(langs):
    best = Counter(langs).most_common(); groups = best[:3] + ([("Other", sum(v for _, v in best[3:]))] if best[3:] else [])
    W, H, ground, left = 1000, 330, 236, 60; gap = 26; step = (W - 2 * left - gap * (len(groups) - 1)) / max(len(langs), 1); x = left; L = []; key = []; kx = left
    for (k, v), (tone, c) in zip(groups, SHADES.items()):
        for i in range(v):
            cx = x + step * (i + .5); h = (132, 104, 150, 118, 94)[i % 5]; b = (-1) ** i * 4
            L.append(f'{stem(cx, ground, cx, ground - h, b, 3)}<path d="M{cx:.1f},{ground}q{b * 4},{-h * .2:.0f} {b * 3},{-h * .45:.0f}" stroke="{SAGE}" stroke-width="4" fill="none" stroke-linecap="round"/>{head(cx, ground - h, .42, b, tone, False)}')
        x += step * v + gap; s = f"{k} {v}"
        key.append(f'<circle cx="{kx + 9}" cy="286" r="9" fill="{c}"/><text x="{kx + 28}" y="294" font-size="25" fill="{WINE}">{s}</text>'); kx += 70 + 13.5 * len(s)
    label = "One tulip for each public repository, by main language: " + ", ".join(f"{k} {v}" for k, v in groups)
    body = (f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="24" fill="{IVORY}" stroke="{ROSE}" stroke-width="1.5"/><path d="M{left - 16},{ground}H{W - left + 16}" stroke="{SAGE}" stroke-width="2.4" stroke-linecap="round"/>'
            f'{"".join(L)}<g font-family="Georgia,\'Times New Roman\',serif">{"".join(key)}</g>')
    return svg(W, H, body, label, f"<defs>{defs()}</defs>")


if __name__ == "__main__":
    (Path(__file__).parent.parent / "assets" / "garden.svg").write_text(draw(fetch(sys.argv[1])), encoding="utf-8", newline="\n")
