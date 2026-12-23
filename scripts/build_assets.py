#!/usr/bin/env python3
"""Draw the static artwork in assets/: hero, agent diagram, stack, project cards, game tiles.

    python scripts/build_assets.py

Everything is drawn in a dark and a light version, and the wide pieces also get a narrow
layout for phones. The output is deterministic, so a rebuild without edits changes nothing.
"""
import json
import random

from svgkit import CHAR, DATA, ROOT, THEMES, rect, svg, text, write

ASSETS = ROOT / "assets"
ICONS = json.loads((DATA / "icons.json").read_text(encoding="utf-8"))

# 5x7 glyphs, the same ones the Breakout level uses
FONT = {
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "I": [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
}


# ─── hero ────────────────────────────────────────────────────────────────

LINES = [
    "multi-agent orchestration with LangGraph + MCP",
    "RAG that gives a model something real to cite",
    "evals that score artifacts, never stdout",
    "Python + Go services behind React frontends",
]


def hero(t, narrow):
    rng = random.Random(1230)
    if narrow:
        w, h, cols, pitch, ox, oy = 480, 292, 43, 10.6, 13, 18
        name_y, name_size, role_y, role_size, line_y, line_size = 168, 32, 200, 19, 250, 14.5
    else:
        w, h, cols, pitch, ox, oy = 1000, 332, 55, 17, 34, 30
        name_y, name_size, role_y, role_size, line_y, line_size = 242, 42, 242, 21, 300, 19

    word = "KRISHNA"
    start = (cols - (len(word) * 6 - 1)) // 2
    lit = {}
    for i, ch in enumerate(word):
        for r in range(7):
            for x in range(5):
                if FONT[ch][r][x] == "#":
                    lit[start + i * 6 + x, r + 1] = rng.choice([1, 2, 2, 3, 3, 3])

    size = pitch * 0.8
    body = [
        f'<defs><radialGradient id="g" cx=".5" cy="0" r="1"><stop stop-color="{t["bg2"]}"/>'
        f'<stop offset="1" stop-color="{t["bg"]}"/></radialGradient></defs>',
        rect(0.5, 0.5, w - 1, h - 1, 14, "url(#g)", t["line"]),
    ]
    for c in range(cols):
        dim, bright = [], []
        for r in range(9):
            x, y = ox + c * pitch, oy + r * pitch
            level = lit.get((c, r))
            dim.append(rect(x, y, size, size, size * 0.2, t["empty"]))
            if level is not None:
                bright.append(rect(x, y, size, size, size * 0.2, t["greens"][level]))
        body.append("".join(dim))
        if bright:
            body.append(f'<g class="on" style="animation-delay:{c * 0.028:.2f}s">{"".join(bright)}</g>')
        # a scan line that crosses the board now and then
        body.append(
            f'<rect class="scan" x="{ox + c * pitch:g}" y="{oy:g}" width="{size:g}" height="{9 * pitch - (pitch - size):g}" '
            f'rx="{size * 0.2:g}" fill="{t["accent"]}" style="animation-delay:{2.5 + c * 0.028:.2f}s"/>'
        )

    left = ox
    right = ox + cols * pitch - (pitch - size)
    body.append(text(left, name_y, "Krishna Gopal V.S", name_size, t["text"], 700))
    if narrow:
        body.append(text(left, role_y, "Full-Stack AI Engineer", role_size, t["accent"], 700))
    else:
        body.append(text(right, role_y, "Full-Stack AI Engineer", role_size, t["accent"], 700, "end"))
    body.append(
        f'<path d="M{left} {line_y - line_size * 2:g}H{right:g}" stroke="{t["line"]}"/>'
    )

    cycle = 5 * len(LINES)
    css = [
        "@keyframes on{from{opacity:0}to{opacity:1}}.on{animation:on .5s ease-out backwards}"
        "@keyframes scan{0%,6%,100%{opacity:0}2%{opacity:.34}}.scan{opacity:0;animation:scan 9s linear infinite}"
        "@keyframes blink{50%{opacity:0}}.cur{animation:blink 1s steps(1) infinite}"
    ]
    cw = line_size * CHAR
    body.append(text(left, line_y, "$", line_size, t["good"], 700))
    tx = left + 2 * cw
    for i, line in enumerate(LINES):
        n = len(line)
        full = n * cw
        a, b = 100 * i / len(LINES), 100 * (i + 1) / len(LINES)
        typed, held = a + 8, b - 1.5
        # reveal by sliding a clip rect; the cursor rides on its right edge
        css.append(
            f"@keyframes t{i}{{0%{{transform:translateX({-full - 40 if i else -full:g}px);animation-timing-function:step-end}}"
            f"{a:g}%{{transform:translateX({-full:g}px);animation-timing-function:steps({n})}}"
            f"{typed:g}%{{transform:none;animation-timing-function:step-end}}"
            f"{held:g}%,100%{{transform:translateX({-full - 40:g}px)}}}}"
            f".t{i}{{animation:t{i} {cycle}s infinite;transform:translateX({'0' if i == 0 else f'{-full - 40:g}px'})}}"
        )
        body.append(
            f'<clipPath id="c{i}"><rect class="t{i}" x="{tx:g}" y="{line_y - line_size:g}" width="{full:g}" height="{line_size * 1.5:g}"/></clipPath>'
            f'<g clip-path="url(#c{i})">{text(tx, line_y, line, line_size, t["text"])}</g>'
            f'<clipPath id="k{i}"><rect x="{tx:g}" y="0" width="{w - tx:g}" height="{h}"/></clipPath>'
            f'<g clip-path="url(#k{i})"><g class="t{i}"><rect class="cur" x="{tx + full + 3:g}" y="{line_y - line_size * 0.82:g}" '
            f'width="{cw * 0.9:g}" height="{line_size:g}" fill="{t["accent"]}"/></g></g>'
        )
    return svg(w, h, "Krishna Gopal V.S, Full-Stack AI Engineer", "".join(css), body,
               "The name KRISHNA lights up on a contribution graph above a terminal prompt.")


# ─── agent diagram ───────────────────────────────────────────────────────

AGENTS = ["text", "image", "audio", "video", "docs"]
PHASE = 3.2  # seconds per request


def agents(t, narrow):
    if narrow:
        w, h = 480, 640
        fs, sub = 15, 12.5
        node = {
            "prompt": (240, 38, 190, 40), "router": (240, 122, 250, 56),
            "state": (240, 378, 210, 56), "gate": (240, 490, 250, 56), "ship": (240, 574, 190, 40),
            "rag": (68, 378, 106, 56), "mcp": (412, 378, 106, 56),
        }
        for i, a in enumerate(AGENTS):
            node[a] = (56 + i * 92, 246, 80, 56)
    else:
        w, h = 1000, 500
        fs, sub = 17, 14
        node = {
            "prompt": (120, 62, 170, 50), "router": (500, 62, 280, 62),
            "state": (500, 322, 250, 62), "gate": (500, 430, 280, 62), "ship": (880, 430, 170, 50),
            "rag": (170, 322, 230, 62), "mcp": (830, 322, 230, 62),
        }
        for i, a in enumerate(AGENTS):
            node[a] = (120 + i * 190, 192, 160, 62)

    labels = {
        "prompt": ("prompt", None), "router": ("router", "LangGraph"),
        "state": ("graph state", "checkpoints"), "gate": ("human gate", "approve or send back"),
        "ship": ("shipped", None),
        "rag": ("memory", "RAG"), "mcp": ("tools", "MCP"),
        **{a: (a, "agent") for a in AGENTS},
    }

    def edge(a, b):
        """Path from the bottom of a to the top of b, or side to side when they share a row."""
        ax, ay, aw, ah = node[a]
        bx, by, bw, bh = node[b]
        if abs(ay - by) < 5:
            s = 1 if bx > ax else -1
            return (ax + s * aw / 2, ay), f"H{bx - s * bw / 2:g}", (bx - s * bw / 2, by)
        s = 1 if by > ay else -1
        x1, y1, x2, y2 = ax, ay + s * ah / 2, bx, by - s * bh / 2
        m = (y1 + y2) / 2
        return (x1, y1), (f"V{y2:g}" if x1 == x2 else f"C{x1:g} {m:g} {x2:g} {m:g} {x2:g} {y2:g}"), (x2, y2)

    def chain(*names):
        d = []
        for a, b in zip(names, names[1:]):
            (x, y), seg, _ = edge(a, b)
            d.append(f"M{x:g} {y:g}{seg}")
        return "".join(d)

    body = [rect(0.5, 0.5, w - 1, h - 1, 14, t["bg"], t["line"])]
    wires = [chain("prompt", "router"), chain("state", "gate"), chain("gate", "ship"),
             chain("state", "rag"), chain("state", "mcp")]
    wires += [chain("router", a, "state") for a in AGENTS]
    body.append(f'<path d="{"".join(wires)}" fill="none" stroke="{t["line"]}" stroke-width="2"/>')

    total = PHASE * len(AGENTS)
    pct = lambda phase, frac: 100 * (phase + frac) / len(AGENTS)
    css = [
        "@keyframes flow{to{stroke-dashoffset:-24}}.flow{stroke-dasharray:3 9;animation:flow 1.4s linear infinite}"
        ".hot,.p{opacity:0}.l0{opacity:1}.lg{opacity:0}"
    ]
    # state <-> memory/tools is always chatting
    body.append(
        f'<path class="flow" d="{chain("rag", "state")}{chain("state", "mcp")}" fill="none" stroke="{t["violet"]}" stroke-width="2"/>'
    )

    # each request is a chain of hops; a hop is one dash sliding along one edge
    hop_css = {}
    for i, a in enumerate(AGENTS):
        hops = [("prompt", "router"), ("router", a), (a, "state"), ("state", "gate"), ("gate", "ship")]
        if a == "video":  # one request fails first and gets retried
            hops[2:2] = [(a, "router"), ("router", a)]
        for j, (p, q) in enumerate(hops):
            f0, f1 = pct(i, 0.04 + 0.78 * j / len(hops)), pct(i, 0.04 + 0.78 * (j + 1) / len(hops))
            failed = a == "video" and j == 2
            key = f"h{i}{j}"
            hop_css[key] = (
                f"@keyframes {key}{{0%,{f0:.2f}%{{stroke-dashoffset:16;opacity:0}}{f0 + 0.01:.2f}%{{opacity:1;stroke-dashoffset:16}}"
                f"{f1:.2f}%{{opacity:1;stroke-dashoffset:-100}}{f1 + 0.01:.2f}%,100%{{opacity:0;stroke-dashoffset:-100}}}}"
                f".{key}{{animation:{key} {total}s linear infinite}}"
            )
            body.append(
                f'<path class="p {key}" d="{chain(p, q)}" pathLength="100" fill="none" stroke="{t["bad"] if failed else t["accent"]}" '
                f'stroke-width="4" stroke-linecap="round" stroke-dasharray="16 400"/>'
            )
    css += hop_css.values()

    for name, (x, y, nw, nh) in node.items():
        core = name in ("router", "state", "gate")
        body.append(rect(x - nw / 2, y - nh / 2, nw, nh, 10, t["panel"], t["line"], 'stroke-width="1.5"'))
        if name in AGENTS:
            i = AGENTS.index(name)
            a0, a1 = pct(i, 0.2), pct(i, 0.62)
            css.append(f"@keyframes a{i}{{0%,{a0:.2f}%,{a1 + 2:.2f}%,100%{{opacity:0}}{a0 + 1:.2f}%,{a1:.2f}%{{opacity:1}}}}"
                       f".a{i}{{animation:a{i} {total}s linear infinite}}")
            body.append(rect(x - nw / 2, y - nh / 2, nw, nh, 10, "none", t["accent"], f'stroke-width="2.5" class="hot a{i}"'))
        title, small = labels[name]
        col = t["accent"] if core else t["violet"] if name in ("rag", "mcp") else t["text"]
        if small:
            body.append(text(x, y - 3, title, fs, col, 700, "middle"))
            body.append(text(x, y + sub + 3, small, sub, t["muted"], 400, "middle"))
        else:
            body.append(text(x, y + fs * 0.35, title, fs, col, 700, "middle"))

    # status line under the diagram
    logs = ["text: drafted, approved, shipped", "image: rendered, approved, shipped",
            "audio: narrated, approved, shipped", "video: failed once, retried, shipped",
            "docs: cited sources, approved, shipped"]
    lx, ly, anchor = (w / 2, h - 18, "middle") if narrow else (35, 436, "start")
    for i, line in enumerate(logs):
        a0, a1 = pct(i, 0.0), pct(i, 1.0)
        css.append(f"@keyframes l{i}{{0%{{opacity:{1 if i == 0 else 0}}}{a0:.2f}%{{opacity:1}}{a1 - 0.3:.2f}%{{opacity:1}}{a1 - 0.29:.2f}%,100%{{opacity:0}}}}"
                   f".l{i}{{animation:l{i} {total}s step-end infinite}}")
        if narrow:
            body.append(text(lx, ly, line, 13, t["muted"], 400, anchor, f'class="lg l{i}"'))
        else:
            kind, rest = line.split(": ")
            parts = rest.split(", ")
            body.append(f'<g class="lg l{i}">' + text(lx, ly - 14, f"$ {kind}", 15, t["text"], 700)
                        + text(lx, ly + 8, ", ".join(parts[:-1]) + ",", 14, t["muted"])
                        + text(lx, ly + 28, parts[-1], 14, t["muted"]) + "</g>")
    return svg(w, h, "How I build agents", "".join(css), body,
               "A prompt enters a LangGraph router, which picks a text, image, audio, video or docs agent. "
               "The result lands in checkpointed graph state backed by RAG memory and MCP tools, "
               "passes a human approval gate and ships. Failed runs go back to the router for a retry.")


# ─── stack ───────────────────────────────────────────────────────────────

STACK = [
    ("agents", ["LangGraph", "LangChain", "MCP", "n8n", "Ollama", "Claude Code", "OpenClaw"]),
    ("models + rag", ["Gemini", "Hugging Face", "Whisper", "PageIndex", "ComfyUI"]),
    ("ml + data", ["PyTorch", "TensorFlow", "scikit-learn", "XGBoost", "pandas", "NetworkX"]),
    ("languages", ["Python", "TypeScript", "JavaScript", "Go", "SQL"]),
    ("web", ["React", "Next.js", "Node.js", "Flask", "Streamlit", "Plotly"]),
    ("stores", ["PostgreSQL", "MySQL", "MongoDB", "Redis", "ChromaDB", "Pinecone"]),
    ("ship it", ["AWS", "Docker", "Linux", "Git", "pytest", "Postman"]),
]


def luminance(hex_):
    ch = [int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = (c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in ch)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def stack(t, narrow):
    w = 480 if narrow else 1000
    fs, icon, ch, gap, pad = (14, 15, 32, 7, 16) if narrow else (14.5, 17, 38, 7, 24)
    label_w = 0 if narrow else 130
    side = 12 if narrow else 9
    y, body = pad, []
    for label, items in STACK:
        if narrow:
            body.append(text(pad, y + 14, label, 13, t["accent"], 700))
            y += 24
        else:
            body.append(text(pad, y + ch / 2 + 5, label, 15.5, t["accent"], 700))
        x = pad + label_w
        for name in items:
            cw = side + icon + 7 + len(name) * fs * CHAR + side
            if x + cw > w - pad:
                x = pad + label_w
                y += ch + gap
            body.append(rect(x, y, cw, ch, 8, t["panel"], t["line"]))
            iy = y + (ch - icon) / 2
            if name in ICONS:
                col = ICONS[name]["hex"]
                if contrast(col, t["panel"]) < 2.6:  # brand colour would vanish on this background
                    col = t["text"]
                body.append(f'<path transform="translate({x + side:g} {iy:g}) scale({icon / 24:g})" fill="{col}" d="{ICONS[name]["path"]}"/>')
            else:  # no licensed logo available: a plain contribution square
                body.append(rect(x + side + icon * 0.15, iy + icon * 0.15, icon * 0.7, icon * 0.7, 3, t["greens"][2]))
            body.append(text(x + side + icon + 7, y + ch / 2 + fs * 0.35, name, fs, t["text"]))
            x += cw + gap
        y += ch + (14 if narrow else 16)
    h = round(y - (14 if narrow else 16) + pad)
    body.insert(0, rect(0.5, 0.5, w - 1, h - 1, 14, t["bg"], t["line"]))
    return svg(w, h, "Tech stack", "", body, "; ".join(f"{k}: {', '.join(v)}" for k, v in STACK))


# ─── project cards ───────────────────────────────────────────────────────

def art_orchestrator(t):
    out, css = [], "@keyframes f{to{stroke-dashoffset:-20}}.f{stroke-dasharray:4 6;animation:f 1.2s linear infinite}"
    ys = [20, 40, 60, 80]
    for i, (y, name) in enumerate(zip(ys, ["text", "image", "audio", "video"])):
        d = f"M150 50C200 50 200 {y} 250 {y}"
        out.append(f'<path d="{d}" fill="none" stroke="{t["line"]}" stroke-width="2"/>')
        out.append(f'<path class="f" d="{d}" fill="none" stroke="{t["accent"]}" stroke-width="2" style="animation-delay:-{i * .4:g}s"/>')
        out.append(rect(250, y - 8, 62, 16, 5, t["bg"], t["line"]) + text(281, y + 4, name, 11, t["text"], 400, "middle"))
    out.append(rect(86, 34, 64, 32, 8, t["bg"], t["accent"], 'stroke-width="2"') + text(118, 54, "route", 12.5, t["accent"], 700, "middle"))
    return css, out


def art_email(t):
    css = "@keyframes w{0%,15%{transform:scaleX(0)}45%,90%{transform:none}100%{transform:scaleX(0)}}.w{transform-origin:226px 0;animation:w 6s ease-out infinite}"
    out = []
    for i in range(3):
        x, y = 62 + i * 10, 16 + i * 14
        out.append(rect(x, y, 84, 40, 5, t["bg"], t["line"], 'stroke-width="1.5"'))
        out.append(f'<path d="M{x} {y + 3}l42 20 42-20" fill="none" stroke="{t["muted"]}" stroke-width="1.5"/>')
    out.append(f'<path d="M180 50h22m-7-6 7 6-7 6" fill="none" stroke="{t["accent"]}" stroke-width="2"/>')
    out.append(rect(214, 16, 124, 68, 6, t["bg"], t["accent"], 'stroke-width="1.5"'))
    for i, n in enumerate([56, 98, 88, 44]):
        out.append(rect(226, 28 + i * 13, n, 5, 2.5, t["accent"] if i == 0 else t["muted"], None, f'class="w" style="animation-delay:{i * .35:g}s"'))
    return css, out


def art_tutor(t):
    css = "@keyframes v{50%{transform:scaleY(.25)}}.v{transform-origin:0 50px;animation:v 1.3s ease-in-out infinite}"
    rng, out = random.Random(7), []
    out.append(rect(44, 18, 110, 64, 6, t["bg"], t["line"], 'stroke-width="1.5"'))
    out.append(f'<path d="M58 66C74 66 78 32 98 32s24 34 42 34" fill="none" stroke="{t["violet"]}" stroke-width="2.5"/><path d="M56 70h88" stroke="{t["muted"]}"/>')
    out.append(f'<path d="M168 50h22m-7-6 7 6-7 6" fill="none" stroke="{t["accent"]}" stroke-width="2"/>')
    for i in range(18):
        n = rng.randint(12, 58)
        out.append(rect(206 + i * 8, 50 - n / 2, 4, n, 2, t["accent"], None, f'class="v" style="animation-delay:-{rng.random() * 1.3:.2f}s"'))
    return css, out


def art_reviews(t):
    css = "@keyframes r{0%,40%{opacity:0}55%,92%{opacity:1}}.r{animation:r 5s infinite}"
    ring = [(262, 26), (306, 38), (310, 72), (270, 82), (238, 56)]
    free = [(66, 30), (102, 66), (140, 28), (168, 74), (196, 34)]
    out = []
    for a, b in [(0, 1), (1, 3), (2, 4), (2, 1)]:
        out.append(f'<path d="M{free[a][0]} {free[a][1]}L{free[b][0]} {free[b][1]}" stroke="{t["line"]}" stroke-width="1.5"/>')
    out.append(f'<path d="M196 34L238 56" stroke="{t["line"]}" stroke-width="1.5"/>')
    pairs = [(a, b) for a in range(5) for b in range(a + 1, 5)]
    d = "".join(f"M{ring[a][0]} {ring[a][1]}L{ring[b][0]} {ring[b][1]}" for a, b in pairs)
    out.append(f'<path d="{d}" stroke="{t["line"]}" stroke-width="1.5"/><path class="r" d="{d}" stroke="{t["bad"]}" stroke-width="1.5"/>')
    out += [f'<circle cx="{x}" cy="{y}" r="6" fill="{t["bg"]}" stroke="{t["muted"]}" stroke-width="2"/>' for x, y in free + ring]
    out.append('<g class="r">' + "".join(f'<circle cx="{x}" cy="{y}" r="6.5" fill="{t["bad"]}"/>' for x, y in ring)
               + text(328, 54, "ring", 12, t["bad"], 700) + "</g>")
    return css, out


def art_fraud(t):
    css = "@keyframes b{0%{transform:scaleX(0)}18%,92%{transform:none}100%{transform:scaleX(0)}}.b{transform-origin:200px 0;animation:b 6s ease-out infinite}"
    out = []
    for i, (name, n) in enumerate([("amount vs usual", 118), ("new device", 74), ("tx last hour", 46), ("home country", -52)]):
        y = 14 + i * 20
        out.append(text(186 if n > 0 else 140, y + 9, name, 11, t["muted"], 400, "end"))
        out.append(rect(200 if n > 0 else 200 + n, y, abs(n), 11, 3, t["bad"] if n > 0 else t["accent"], None, f'class="b" style="animation-delay:{i * .2:g}s"'))
    out.append(f'<path d="M200 8V94" stroke="{t["muted"]}" stroke-width="1.5"/>')
    return css, out


def art_store(t):
    css = "@keyframes d{0%,20%{transform:none;opacity:1}55%{transform:translate(118px,6px) scale(.5);opacity:1}62%,99%{transform:translate(118px,6px) scale(.5);opacity:0}}.d{transform-origin:178px 50px;transform-box:view-box;animation:d 4s ease-in infinite}"
    out = []
    for i in range(3):
        x = 52 + i * 52
        out.append(rect(x, 22, 44, 56, 6, t["bg"], t["line"], 'stroke-width="1.5"'))
        cls = ' class="d"' if i == 2 else ""
        out.append(f'<g{cls}>{rect(x + 9, 30, 26, 22, 4, [t["violet"], t["accent"], t["good"]][i])}</g>')
        out.append(rect(x + 9, 60, 26, 4, 2, t["muted"]) + rect(x + 9, 68, 16, 4, 2, t["line"]))
    out.append(f'<path d="M262 28h12l10 34h42l9-24H278" fill="none" stroke="{t["text"]}" stroke-width="2.5" stroke-linejoin="round"/>'
               f'<circle cx="290" cy="74" r="4.5" fill="{t["text"]}"/><circle cx="320" cy="74" r="4.5" fill="{t["text"]}"/>')
    return css, out


CARDS = {
    "orchestrator": ("MultiModal AI Orchestrator", "private repo", ["Routes each prompt to a text, image, audio", "or video workflow, with RAG as memory."],
                     "LangGraph / MCP / n8n / Next.js", art_orchestrator),
    "email": ("Contextual Email Assistant", "", ["Reads the whole Gmail thread, then drafts", "in your voice from replies you really sent."],
              "Gemini / LangChain / Streamlit", art_email),
    "tutor": ("Multi-Modal Personal Tutor", "", ["Type, speak or photograph a maths or physics", "problem and hear the working read back."],
              "Gemini / Whisper / TTS / Streamlit", art_tutor),
    "reviews": ("Fake Review Detector", "", ["Weighs wording against behaviour, finds", "review rings, and gives a reason per flag."],
                "scikit-learn / NetworkX / Dash", art_reviews),
    "fraud": ("Fraud Insight Dashboard", "", ["Rules plus boosted trees over synthetic", "card data, with exact Shapley values."],
              "scikit-learn / pandas / Plotly Dash", art_fraud),
    "store": ("StyleSpace E-Commerce", "", ["Full storefront: search, cart, wishlist,", "orders and JWT auth over a Go REST API."],
              "Next.js / Redux Toolkit / Go Fiber", art_store),
}


def card(t, key):
    title, badge, lines, tech, art = CARDS[key]
    css, drawing = art(t)
    w, h = 400, 232
    body = [
        rect(1, 1, w - 2, h - 2, 12, t["bg"], t["line"], 'stroke-width="1.5"'),
        f'<path d="M1.75 104V13A11.25 11.25 0 0 1 13 1.75H387A11.25 11.25 0 0 1 398.25 13V104Z" fill="{t["panel"]}"/>',
        f'<path d="M1 104H399" stroke="{t["line"]}" stroke-width="1.5"/>',
        f'<g transform="translate(0 2)">{"".join(drawing)}</g>',
        text(18, 133, title, 17, t["text"], 700),
    ]
    if badge:
        body.append(text(382, 133, badge, 11, t["muted"], 400, "end"))
    for i, line in enumerate(lines):
        body.append(text(18, 158 + i * 19, line, 13.4, t["muted"]))
    body.append(text(18, 212, tech, 12.5, t["accent"], 700))
    return svg(w, h, title, css, body, " ".join(lines) + " " + tech)


# ─── tic-tac-toe tiles ───────────────────────────────────────────────────

def tile(kind):
    """One look for both themes: the board is a little arcade screen."""
    t = THEMES["dark"]
    free = kind.isdigit()
    body = [rect(2, 2, 92, 92, 14, t["panel"] if free else "#10162b", t["line"], 'stroke-width="2"')]
    css = ""
    if kind == "x":
        body.append(f'<path d="M30 30L66 66M66 30L30 66" stroke="{t["accent"]}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "o":
        body.append('<circle cx="48" cy="48" r="20" fill="none" stroke="#f778ba" stroke-width="10"/>')
    else:
        css = "@keyframes p{50%{opacity:.35}}.p{animation:p 2.4s ease-in-out infinite}"
        body.append(rect(12, 12, 72, 72, 8, "none", t["greens"][2], 'stroke-width="2" stroke-dasharray="6 6" class="p"'))
        body.append(text(48, 57, kind, 26, t["muted"], 700, "middle"))
    title = {"x": "X", "o": "O"}.get(kind, f"Free square {kind}")
    return svg(96, 96, title, css, body)


def main():
    for theme, t in THEMES.items():
        for name, draw in (("hero", hero), ("agents", agents), ("stack", stack)):
            write(ASSETS / f"{name}-{theme}.svg", draw(t, False))
            write(ASSETS / f"{name}-{theme}-narrow.svg", draw(t, True))
        for key in CARDS:
            write(ASSETS / "cards" / f"{key}-{theme}.svg", card(t, key))
    for kind in ["x", "o", *"123456789"]:
        write(ASSETS / "ttt" / f"{kind}.svg", tile(kind))


if __name__ == "__main__":
    main()
