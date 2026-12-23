"""Shared pieces for the profile's SVGs: colours, the embedded font, small helpers.

Standard library only, so the scheduled workflow can run it without installing anything.
"""
import base64
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(__file__).resolve().parent / "data"

THEMES = {
    "dark": {
        "bg": "#0d1117", "bg2": "#151a33", "panel": "#161b22", "line": "#30363d",
        "text": "#e6edf3", "muted": "#9198a1", "accent": "#24c6dc", "violet": "#a594f9",
        "warn": "#f0883e", "bad": "#ff7b72", "good": "#39d353", "empty": "#1b212b",
        "greens": ["#0e4429", "#006d32", "#26a641", "#39d353"],
    },
    "light": {
        "bg": "#ffffff", "bg2": "#e9f6fa", "panel": "#f6f8fa", "line": "#d1d9e0",
        "text": "#1f2328", "muted": "#59636e", "accent": "#0a7285", "violet": "#5b4bb5",
        "warn": "#b35900", "bad": "#cf222e", "good": "#1a7f37", "empty": "#e6eaee",
        "greens": ["#9be9a8", "#40c463", "#30a14e", "#216e39"],
    },
}

CHAR = 0.6  # JetBrains Mono advance width, in em


def font_css():
    """SVGs shown through <img> can't load web fonts, so the subset travels inside the file."""
    faces = []
    for name, weight in (("regular", 400), ("bold", 700)):
        data = base64.b64encode((DATA / f"jetbrains-mono-{name}.woff2").read_bytes()).decode()
        faces.append(
            f"@font-face{{font-family:JBM;font-weight:{weight};font-display:swap;"
            f"src:url(data:font/woff2;base64,{data}) format('woff2')}}"
        )
    return "".join(faces) + "text{font-family:JBM,ui-monospace,Menlo,Consolas,monospace;white-space:pre}"


def text(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    return (
        f'<text x="{x:g}" y="{y:g}" font-size="{size:g}" fill="{fill}" font-weight="{weight}" '
        f'text-anchor="{anchor}"{" " + extra if extra else ""}>{escape(s)}</text>'
    )


def rect(x, y, w, h, r, fill, stroke=None, extra=""):
    s = f' stroke="{stroke}"' if stroke else ""
    return (
        f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{fill}"{s}'
        f'{" " + extra if extra else ""}/>'
    )


def svg(w, h, title, css, body, desc=""):
    """Wrap a drawing. Every animation is switched off for people who ask for less motion."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
        f"<title>{escape(title)}</title>" + (f"<desc>{escape(desc)}</desc>" if desc else "") +
        f"<style>{font_css()}{css}"
        "@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>"
        + "".join(body) + "</svg>\n"
    )


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")
