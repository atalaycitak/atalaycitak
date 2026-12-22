#!/usr/bin/env python3
"""Builds the SVGs used in README.md. No dependencies: python3 scripts/build.py

GitHub shows README images in a sandbox without network access, so fonts and
pictures are embedded. Motion is CSS only and stops for prefers-reduced-motion.
"""
import base64
import math
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"


def b64(path):
    return base64.b64encode((OUT / path).read_bytes()).decode()


def art(name):
    return f"data:image/jpeg;base64,{b64(f'art/{name}.jpg')}"


FONT = "".join(
    "@font-face{font-family:Inter;font-weight:100 900;"
    f"src:url(data:font/woff2;base64,{b64(f'fonts/{f}')}) format('woff2');unicode-range:{r}}}"
    for f, r in [
        ("inter-tr-var.woff2", "U+011E-011F,U+0130-0131,U+015E-015F"),
        ("inter-latin-var.woff2", "U+0000-00FF,U+2000-206F,U+2122,U+2190-2193"),
    ]
)
BASE = FONT + "text{font-family:Inter,-apple-system,'Segoe UI',sans-serif;fill:#f3f5f9}"
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

# Same time-of-day palettes as atalaycitak.com
PALETTES = {
    "night": dict(top="#05070f", bottom="#121a33", ribbon="#a9b8ff", glow="#8fa3ff"),
    "day": dict(top="#0a1c36", bottom="#1d4a73", ribbon="#bdebff", glow="#9fe3ff"),
}

PROJECTS = [
    ("draw90", "Draw90", "1v1 online football card duel", "ON THE APP STORE", "#3ddc84"),
    ("range-duel", "Range Duel", "Fast 1v1 shooting-range duels", "ON THE APP STORE", "#3ddc84"),
    ("kansei", "Kansei", "One-thumb drift duels", "IN APP REVIEW", "#ffc36b"),
    ("scheus", "Scheus", "Calm help for panic and anxiety", "IN APP REVIEW", "#ffc36b"),
    ("market-race", "Market Race", "Kart racing in a supermarket", "IN DEVELOPMENT", "#8fa3ff"),
    ("mevduat", "Deposit Pricing", "Rate decisions with audited AI notes", "OPEN SOURCE", "#7fd6ff"),
]

CHIP_WIDTH = {"ON THE APP STORE": 146, "IN APP REVIEW": 122, "IN DEVELOPMENT": 138, "OPEN SOURCE": 119}


def wave(width, period, amp, y, phase=0.0):
    """Periodic wave, one period wider than the canvas, so it can loop."""
    pts = []
    x = 0
    while x <= width + period:
        a = 2 * math.pi * x / period + phase
        pts.append(f"{x:.0f} {y + amp * math.sin(a) + amp * .35 * math.sin(2 * a + 1):.1f}")
        x += 12
    return "M" + "L".join(pts)


def hero(palette):
    p = PALETTES[palette]
    w, h = 846, 346
    items = PROJECTS[:5]
    n, step, dur = len(items), 84, 20
    cx, cy = 500, 142  # the selected row sits here

    ribbons = ""
    for i, (per, amp, y, ph, sw, op, t) in enumerate([
        (900, 20, 296, 0.0, 34, .07, 26), (900, 20, 296, 0.0, 1.8, .95, 26),
        (720, 13, 302, 1.4, 1.1, .5, 34), (1080, 17, 298, 2.6, 1, .32, 42),
        (640, 11, 302, 4.0, .9, .25, 21),
    ]):
        ribbons += (f'<path d="{wave(w, per, amp, y, ph)}" fill="none" stroke="{p["ribbon"]}" stroke-width="{sw}" '
                    f'opacity="{op}" style="animation:r{i} {t}s linear infinite"/>')
    css = "".join(f"@keyframes r{i}{{to{{transform:translateX(-{per}px)}}}}"
                  for i, per in enumerate([900, 900, 720, 1080, 640]))

    # The list steps up one row at a time and ends on a copy of the first row.
    hold, slot = .8, 100 / n
    ease = "animation-timing-function:cubic-bezier(.3,0,.1,1);"
    keys = ""
    for k in range(n):
        keys += f"{k * slot:.2f}%,{(k + hold) * slot:.2f}%{{{ease}transform:translateY({-k * step}px)}}"
    css += f"@keyframes list{{{keys}100%{{transform:translateY({-n * step}px)}}}}.list{{animation:list {dur}s infinite}}"

    rows = ""
    for k in range(-1, n + 2):
        key, title, sub, *_ = items[k % n]
        on, off = "opacity:1;transform:scale(1)", "opacity:.3;transform:scale(.72)"
        frames = []
        for s in range(n + 1):
            state = on if s == k else off
            frames.append((s * slot, state))
            if s < n:
                frames.append(((s + hold) * slot, state))
        css += f"@keyframes i{k + 1}{{" + "".join(f"{t:.2f}%{{{ease}{s}}}" for t, s in frames) + "}"
        rows += (
            f'<g transform="translate({cx} {cy + k * step})"><g style="{on if k == 0 else off};animation:i{k + 1} {dur}s infinite">'
            f'<g clip-path="url(#tile)"><image href="#" class="a-{key}" x="-52" y="-32" width="104" height="64" preserveAspectRatio="xMidYMid slice"/></g>'
            f'<rect x="-32" y="-32" width="64" height="64" rx="15" fill="none" stroke="#fff" stroke-opacity=".28"/>'
            f'<text x="52" y="-3" font-size="23" font-weight="600">{escape(title)}</text>'
            f'<text x="52" y="20" font-size="14" fill-opacity=".72">{escape(sub)}</text></g></g>'
        )
    # Each picture is embedded once and reused.
    defs = ""
    for key, *_ in items:
        defs += f'<image id="p-{key}" href="{art('thumb/' + key)}" x="-52" y="-32" width="104" height="64" preserveAspectRatio="xMidYMid slice"/>'
        rows = rows.replace(
            f'<image href="#" class="a-{key}" x="-52" y="-32" width="104" height="64" preserveAspectRatio="xMidYMid slice"/>',
            f'<use href="#p-{key}"/>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="Atalay Çıtak, AI-native mobile and game developer">
<style>{BASE}{css}
@keyframes glow{{50%{{opacity:.55}}}}.glow{{animation:glow 7s ease-in-out infinite}}
@keyframes boot{{from{{opacity:0;transform:translateY(10px)}}}}.b{{animation:boot 1.1s cubic-bezier(.2,.7,.2,1) backwards}}
{STILL}</style>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p['top']}"/><stop offset="1" stop-color="{p['bottom']}"/></linearGradient>
<radialGradient id="gl"><stop offset="0" stop-color="{p['glow']}" stop-opacity=".42"/><stop offset="1" stop-color="{p['glow']}" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset=".2" stop-color="#fff"/><stop offset=".62" stop-color="#fff"/><stop offset=".8" stop-color="#000"/></linearGradient>
<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="url(#fade)"/></mask>
<clipPath id="card"><rect width="{w}" height="{h}" rx="18"/></clipPath>
<clipPath id="tile"><rect x="-32" y="-32" width="64" height="64" rx="15"/></clipPath>
{defs}</defs>
<g clip-path="url(#card)">
<rect width="{w}" height="{h}" fill="url(#bg)"/>
<ellipse class="glow" cx="{cx}" cy="{cy}" rx="230" ry="150" fill="url(#gl)"/>
{ribbons}
<g mask="url(#m)"><g class="list">{rows}</g></g>
<text class="b" x="44" y="140" font-size="54" font-weight="300" letter-spacing="-1.6">Atalay Çıtak</text>
<text class="b" style="animation-delay:.25s" x="47" y="176" font-size="17" font-weight="500" fill-opacity=".8">AI-native mobile &amp; game developer</text>
</g></svg>'''


def card(key, title, sub, status, color, delay):
    w, h = 408, 250
    cw = CHIP_WIDTH[status]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}: {escape(sub)}">
<style>{BASE}
@keyframes sheen{{0%,72%{{transform:translateX(-260px) skewX(-18deg)}}92%,100%{{transform:translateX(620px) skewX(-18deg)}}}}
.sheen{{transform:translateX(-260px) skewX(-18deg);animation:sheen 9s ease-in-out {delay}s infinite}}
@keyframes zoom{{50%{{transform:scale(1.06)}}}}.art{{transform-origin:50% 40%;animation:zoom 18s ease-in-out {delay}s infinite}}
@keyframes dot{{50%{{opacity:.35}}}}.dot{{animation:dot 2.4s ease-in-out infinite}}
{STILL}</style>
<defs>
<linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset=".3" stop-color="#05070f" stop-opacity="0"/><stop offset=".72" stop-color="#05070f" stop-opacity=".86"/><stop offset="1" stop-color="#05070f" stop-opacity=".97"/></linearGradient>
<linearGradient id="l"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".2"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="c"><rect width="{w}" height="{h}" rx="16"/></clipPath>
</defs>
<g clip-path="url(#c)">
<rect width="{w}" height="{h}" fill="#05070f"/>
<image class="art" href="{art(key)}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice"/>
<rect width="{w}" height="{h}" fill="url(#s)"/>
<rect class="sheen" width="130" height="{h}" fill="url(#l)"/>
<rect x="14" y="14" width="{cw}" height="26" rx="13" fill="#05070f" fill-opacity=".82"/>
<circle class="dot" cx="28" cy="27" r="4" fill="{color}"/>
<text x="39" y="31" font-size="10.5" font-weight="600" letter-spacing=".5">{status}</text>
<text x="20" y="207" font-size="27" font-weight="650" letter-spacing="-.5">{escape(title)}</text>
<text x="20" y="231" font-size="15" fill-opacity=".84">{escape(sub)}</text>
</g><rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="15.5" fill="none" stroke="#8fa3ff" stroke-opacity=".3"/></svg>'''


if __name__ == "__main__":
    for name in PALETTES:
        (OUT / f"hero-{name}.svg").write_text(hero(name))
    for i, project in enumerate(PROJECTS):
        (OUT / f"card-{project[0]}.svg").write_text(card(*project, delay=i * .9))
    for f in sorted(OUT.glob("*.svg")):
        print(f.name, f"{f.stat().st_size // 1024} KB")
