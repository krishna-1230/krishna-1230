#!/usr/bin/env python3
"""Draw the activity panel and save the contribution calendar.

    GITHUB_TOKEN=... python scripts/stats.py <output-dir>

Writes activity-{dark,light}[-narrow].svg plus contributions.json, which the browser games
fall back to when the public contributions API is down. Only public repositories are read.
"""
import json
import os
import sys
import urllib.request
from datetime import date
from pathlib import Path

from svgkit import CHAR, THEMES, rect, svg, text, write

USER = os.environ.get("GITHUB_REPOSITORY_OWNER") or "krishna-1230"
# notebooks count their embedded outputs and markup isn't really code, so both would skew the bars
SKIP_LANGUAGES = {"Jupyter Notebook", "HTML", "CSS", "Batchfile", "Shell", "Dockerfile"}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
LEVELS = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection { contributionCalendar {
      totalContributions
      weeks { contributionDays { date contributionCount contributionLevel } }
    } }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      nodes { languages(first: 20) { edges { size node { name } } } }
    }
  }
}"""


def fetch(token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(req, timeout=30) as res:
        payload = json.load(res)
    if payload.get("errors") or not payload.get("data", {}).get("user"):
        raise SystemExit(f"GitHub API error: {payload.get('errors') or 'no such user'}")
    return payload["data"]["user"]


def summarise(user):
    calendar = user["contributionsCollection"]["contributionCalendar"]
    weeks = [[(d["date"], d["contributionCount"], LEVELS[d["contributionLevel"]]) for d in w["contributionDays"]]
             for w in calendar["weeks"]]
    days = [d for w in weeks for d in w]

    longest = run = 0
    for _, count, _ in days:
        run = run + 1 if count else 0
        longest = max(longest, run)

    sizes = {}
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name not in SKIP_LANGUAGES:
                sizes[name] = sizes.get(name, 0) + edge["size"]
    whole = sum(sizes.values()) or 1
    languages = sorted(((n, s / whole) for n, s in sizes.items()), key=lambda x: (-x[1], x[0]))[:4]

    return {
        "total": calendar["totalContributions"],
        "active": sum(1 for d in days if d[1]),
        "longest": longest,
        "best": max(days, key=lambda d: d[1]),
        "weeks": [(w[0][0], sum(d[1] for d in w)) for w in weeks],
        "days": days,
        "languages": languages,
    }


def pretty(iso):
    d = date.fromisoformat(iso)
    return f"{MONTHS[d.month - 1]} {d.day}"


def panel(t, s, narrow):
    w, h = (480, 560) if narrow else (1000, 330)
    pad = 20 if narrow else 28
    body = [rect(0.5, 0.5, w - 1, h - 1, 14, t["bg"], t["line"])]

    # headline numbers
    tiles = [
        (f"{s['total']:,}", "contributions, last year"),
        (str(s["active"]), "active days"),
        (str(s["longest"]), "longest streak, days"),
        (str(s["best"][1]), f"best day, {pretty(s['best'][0])}"),
    ]
    for i, (value, label) in enumerate(tiles):
        if narrow:
            x, y = pad + (i % 2) * 226, 50 + (i // 2) * 72
        else:
            x, y = pad + [0, 276, 460, 708][i], 58
        body.append(text(x, y, value, 34 if narrow else 38, t["text"], 700))
        body.append(text(x, y + 23, label, 13 if narrow else 15, t["muted"]))

    # contributions per week, one hue because it is one series
    cx, cw = pad, (w - 2 * pad) if narrow else 590
    top, base = (228, 344) if narrow else (152, 276)
    peak = max(1, max(n for _, n in s["weeks"]))
    step = cw / len(s["weeks"])
    body.append(text(cx, top - 14, "per week", 13 if narrow else 14, t["accent"], 700))
    hi = max(range(len(s["weeks"])), key=lambda i: s["weeks"][i][1])
    last_label = -99
    for i, (start, n) in enumerate(s["weeks"]):
        x = cx + i * step
        bw = max(2, step - 2)
        if n:
            bh = max(3, (base - top - 14) * n / peak)
            r = min(3, bw / 2)
            body.append(
                f'<path class="b" style="animation-delay:{i * 0.012:.3f}s" fill="{t["accent"]}" '
                f'd="M{x:.2f} {base}v{-(bh - r):.2f}q0 {-r:g} {r:g} {-r:g}h{bw - 2 * r:.2f}q{r:g} 0 {r:g} {r:g}v{bh - r:.2f}z"/>'
            )
        else:
            body.append(rect(round(x, 2), base - 1.5, round(bw, 2), 1.5, 0, t["line"]))
        month = int(start[5:7])
        if (i == 0 or int(s["weeks"][i - 1][0][5:7]) != month) and i - last_label >= (8 if narrow else 4) and i < len(s["weeks"]) - 2:
            body.append(text(x, base + 20, MONTHS[month - 1], 12 if narrow else 13, t["muted"]))
            last_label = i
    lx = min(max(cx + hi * step + step / 2, cx + 12), cx + cw - 12)
    body.append(text(lx, top + 8, str(peak), 13, t["text"], 700, "middle"))

    # languages by share of code in public repos
    gx, gw = (pad, w - 2 * pad) if narrow else (680, 292)
    gy = 398 if narrow else 138
    body.append(text(gx, gy, "public code by language", 13 if narrow else 14, t["accent"], 700))
    size = 14 if narrow else 14.5
    name_w = 11 * size * CHAR
    bar_w = gw - name_w - 4.5 * size * CHAR
    most = s["languages"][0][1] if s["languages"] else 1
    for i, (name, share) in enumerate(s["languages"]):
        y = gy + 30 + i * (32 if narrow else 34)
        body.append(text(gx, y, name, size, t["text"]))
        body.append(rect(gx + name_w, y - 10, round(bar_w * share / most, 1), 11, 3, t["accent"]))
        body.append(text(gx + gw, y, f"{share:.0%}", size, t["text"], 700, "end"))

    css = ("@keyframes b{from{transform:scaleY(0)}}"
           f".b{{transform-origin:0 {base}px;animation:b .6s ease-out backwards}}")
    desc = (f"{s['total']} contributions in the last year across {s['active']} active days. Longest streak {s['longest']} days. "
            f"Best day {pretty(s['best'][0])} with {s['best'][1]}. Public code: "
            + ", ".join(f"{n} {p:.0%}" for n, p in s["languages"]) + ".")
    return svg(w, h, "GitHub activity", css, body, desc)


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise SystemExit("GITHUB_TOKEN is not set")
    out = Path(sys.argv[1])
    s = summarise(fetch(token))
    for theme, t in THEMES.items():
        write(out / f"activity-{theme}.svg", panel(t, s, False))
        write(out / f"activity-{theme}-narrow.svg", panel(t, s, True))
    snapshot = {
        "total": {"lastYear": s["total"]},
        "contributions": [{"date": d, "count": c, "level": lv} for d, c, lv in s["days"]],
    }
    write(out / "contributions.json", json.dumps(snapshot, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
