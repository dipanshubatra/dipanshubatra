#!/usr/bin/env python3
"""ECSoC '26 as one level-up quest: rank, six badges on a track, a rocket climbing level by level."""
from pathlib import Path
import math, re

ROOT = Path(__file__).resolve().parents[1]
UI = ROOT / "assets" / "ui"
INK, CREAM = "#17181c", "#fffdf8"
PINK, YEL, LIME = "#ff7eb6", "#ffe14d", "#b8f35b"
LEVELS = (("CONTRIBUTOR", "#8fb0ff"), ("LEVEL 2", "#ffb266"), ("LEVEL 3", "#ffe14d"),
          ("LEVEL 4", "#8fe3f0"), ("LEVEL 5", "#c4a7ff"), ("MASTER", "#ff7373"))
X0, DX, Y, R, T = 90, 164, 312, 62, 9.0   # first badge, spacing, track height, radius, loop seconds


def box(x, y, w, h, fill, rx=14, rim=True):
    halo = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="none" stroke="#fff" stroke-width="10"/>' if rim else ""
    return halo + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="2.8"/>'


def text(x, y, s, size, weight=900, anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" {extra}>{s}</text>'


def build():
    art = re.findall(r'data:image/webp;base64,[A-Za-z0-9+/=]+', (UI / "ecsoc-map.svg").read_text(encoding="utf-8"))
    art = list(dict.fromkeys(art))
    assert len(art) == 6, len(art)
    css = ["text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace;fill:#17181c}",
           "@keyframes drop{from{opacity:0;transform:translateY(-30px) scale(.6)}to{opacity:1;transform:none}}",
           "@keyframes wiggle{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}.wiggle{transform-box:fill-box;transform-origin:center bottom;animation:wiggle 2.2s ease-in-out infinite}",
           "@keyframes flow{to{stroke-dashoffset:-40}}.flow{animation:flow .9s linear infinite}",
           "@keyframes spin{to{transform:rotate(360deg)}}.spin{animation:spin 14s linear infinite}",
           "@keyframes flame{50%{transform:scale(.7,1.6)}}.flame{transform-box:fill-box;transform-origin:center top;animation:flame .25s linear infinite}",
           "@keyframes twinkle{0%,100%{opacity:.15;transform:scale(.5)}50%{opacity:1;transform:scale(1)}}.tw{transform-box:fill-box;transform-origin:center;animation:twinkle 2s ease-in-out infinite}"]
    out = []
    # header: section tag, rank, tier
    out.append(f'<g transform="rotate(-2 150 62)">{box(30, 30, 240, 64, PINK)}{text(150, 74, "ECSoC ’26", 32)}</g>')
    out.append(box(300, 24, 420, 76, YEL) + text(532, 75, "GLOBAL RANK #4", 36))
    out.append(f'<g class="wiggle"><path d="M322 44 h30 v10 c0 14-7 22-15 22 s-15-8-15-22 Z M337 76 v8 M327 86 h20 M322 48 h-7 c0 10 5 14 10 14 M352 48 h7 c0 10-5 14-10 14" fill="{CREAM}" stroke="{INK}" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/></g>')
    out.append(box(750, 36, 220, 52, LIME, 26) + text(860, 68, "TIER 1 DEVELOPER", 15))
    out.append(text(500, 134, "Elite Coders Summer of Code 2026", 13, 700, extra='style="fill:#8b8f98"'))
    # track behind the badges, with energy flowing along it
    track = f"M{X0} {Y}H{X0 + 5 * DX}"
    out.append(f'<path d="{track}" stroke="#fff" stroke-width="22" stroke-linecap="round"/><path d="{track}" stroke="{INK}" stroke-width="17" stroke-linecap="round"/>'
               f'<path d="{track}" stroke="{PINK}" stroke-width="11" stroke-linecap="round"/><path class="flow" d="{track}" stroke="{CREAM}" stroke-width="4" stroke-linecap="round" stroke-dasharray="4 36"/>')
    # rays behind the master badge
    rays = "".join(f'<path d="M0 -{R+10} L7 -{R+28} L-7 -{R+28} Z" transform="rotate({k*30})" fill="{YEL}" stroke="{INK}" stroke-width="1.8"/>' for k in range(12))
    out.append(f'<g transform="translate({X0 + 5 * DX} {Y})"><g class="spin">{rays}</g></g>')
    for i, ((label, color), uri) in enumerate(zip(LEVELS, art)):
        x, land = X0 + i * DX, i * 1.2
        a, b, c = land / T * 100, (land + .25) / T * 100, (land + .7) / T * 100
        css.append(f"@keyframes hop{i}{{0%,{a:.2f}%{{transform:none}}{b:.2f}%{{transform:translateY(-14px) scale(1.09)}}{c:.2f}%,100%{{transform:none}}}}.hop{i}{{animation:hop{i} {T}s ease-out infinite}}")
        css.append(f"@keyframes ring{i}{{0%,{a:.2f}%{{opacity:0;transform:scale(1)}}{a+.3:.2f}%{{opacity:1}}{(land+.9)/T*100:.2f}%,100%{{opacity:0;transform:scale(1.35)}}}}.ring{i}{{opacity:0;animation:ring{i} {T}s ease-out infinite}}")
        clip = f'<clipPath id="b{i}"><circle cx="0" cy="0" r="{R-5}"/></clipPath>'
        out.append(f'<g transform="translate({x} {Y})"><g style="animation:drop .5s {i*.14:.2f}s backwards"><circle class="ring{i}" r="{R}" fill="none" stroke="{color}" stroke-width="7"/><g class="hop{i}">'
                   f'<circle r="{R+4}" fill="#fff"/><circle r="{R}" fill="{color}" stroke="{INK}" stroke-width="3"/>{clip}<image href="{uri}" x="{-R+5}" y="{-R+5}" width="{2*R-10}" height="{2*R-10}" preserveAspectRatio="xMidYMid slice" clip-path="url(#b{i})"/>'
                   f'<circle cx="44" cy="-44" r="14" fill="{LIME}" stroke="{INK}" stroke-width="2.6"/><path d="M37 -44 l5 5 l9 -10" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/></g></g></g>'
                   + box(x - 68, 394, 136, 32, color, 9) + text(x, 415, label, 12.5))
    # rocket jumps from badge to badge
    pts, times = [f"{X0} {Y-R-34}"], [0.0]
    for i in range(1, 6):
        x, prev, land = X0 + i * DX, X0 + (i - 1) * DX, i * 1.2
        for dt, p in ((-.55, f"{prev} {Y-R-34}"), (-.28, f"{(prev+x)/2:.0f} {Y-R-70}"), (0, f"{x} {Y-R-34}")):
            pts.append(p); times.append((land + dt) / T)
    pts += [f"{X0+5*DX} {Y-R-34}", f"{X0} {Y-R-34}"]; times += [8.3 / T, 1.0]
    rocket = (f'<path class="flame" d="M-6 13 Q0 32 6 13Z" fill="#ff9f1c" stroke="{INK}" stroke-width="2"/>'
              f'<path d="M0 -24 C13 -12 12 4 7 14 H-7 C-12 4 -13 -12 0 -24Z" fill="{CREAM}" stroke="{INK}" stroke-width="2.6"/>'
              f'<path d="M-8 4 L-17 17 L-7 14 M8 4 L17 17 L7 14" fill="{PINK}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/><circle cy="-7" r="5" fill="#8fb0ff" stroke="{INK}" stroke-width="2"/>')
    out.append(f'<g>{rocket}<animateTransform attributeName="transform" type="translate" dur="{T}s" repeatCount="indefinite" values="{";".join(pts)}" keyTimes="{";".join(f"{t:.4f}" for t in times)}"/></g>')
    # summary with sparkles
    out.append(box(200, 448, 600, 46, CREAM, 23) + text(500, 477, "6/6 BADGES UNLOCKED · every level, no skips.", 15, 800))
    for i, (x, y) in enumerate(((160, 160), (290, 120), (760, 126), (965, 170), (168, 470), (838, 466))):
        out.append(f'<g transform="translate({x} {y})"><path class="tw" style="animation-delay:-{i*.37:.2f}s" d="M0 -10Q2 -2 10 0Q2 2 0 10Q-2 2 -10 0Q-2 -2 0 -10Z" fill="{(YEL, PINK, LIME)[i%3]}" stroke="{INK}" stroke-width="1.5"/></g>')
    css.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    alt = "ECSoC ’26, Elite Coders Summer of Code 2026: Global Rank 4, Tier 1 Developer. All 6 of 6 badges unlocked, Contributor to Master."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="506" viewBox="0 0 1000 506" fill="none" role="img" aria-label="{alt}">'
            f'<style>{"".join(css)}</style>{"".join(out)}</svg>')


if __name__ == "__main__":
    out = UI / "ecsoc-quest.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
