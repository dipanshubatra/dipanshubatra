#!/usr/bin/env python3
"""Projects v12 'sticker-bomb poster': colour band + retro 3D title + die-cut browser sticker bursting out of the band,
big stats (no boxes), LIVE stamp. Simple animation: band wipe -> sticker drop -> title slam -> stats slam -> stamp.
Transform/opacity only, ~8 groups, loop 10s.   Outputs assets/ui/poster-novamart.svg, poster-cronvault.svg
Run: python3 scripts/gen_project_poster.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_project_cards as g
import gen_project_paper as gp

INK, PAPER, RED, CREAM = g.INK, g.PAPER, g.RED, g.CREAM
W, H, T = 1000, 332, 10.0

def pct(t):
    return f"{t / T * 100:.3f}"

CSS_K = []
CNT = [0]

def kf(t, d, frm, over=None):
    CNT[0] += 1
    k = f"p{CNT[0]}"
    a, b = pct(t), pct(t + d)
    mid = f"{pct(t + d * .7)}%{{opacity:1;transform:{over}}}" if over else ""
    CSS_K.append(f"@keyframes {k}{{0%,{a}%{{opacity:0;transform:{frm}}}{mid}{b}%,100%{{opacity:1;transform:none}}}}")
    return k

def build(p):
    CSS_K.clear(); CNT[0] = 0
    mirror, ac = p["mirror"], p["accent"]
    wx, wy, ww, wh = (492 if mirror else 36), 40, 440, 240
    cx0 = 44 if mirror else 524
    o = []
    def an(k, inner, style=""):
        o.append(f'<g class="an" style="animation-name:{k};{style}">{inner}</g>')
    # band
    band = (f'<g transform="rotate(-1.2 500 160)"><rect x="22" y="60" width="960" height="212" rx="10" fill="{ac}" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="22" y="248" width="960" height="24" rx="0" fill="{INK}" fill-opacity=".12"/></g>')
    an(kf(.1, .55, "scaleX(0)"), band, "transform-origin:0 50%")
    # die-cut sticker window
    tilt = -3 if mirror else 3
    win = (f'<g transform="rotate({tilt} {wx+ww/2} {wy+wh/2})">'
           f'<rect x="{wx-9}" y="{wy-9}" width="{ww+18}" height="{wh+18}" rx="22" fill="{INK}" fill-opacity=".35" transform="translate(8 9)"/>'
           f'<rect x="{wx-9}" y="{wy-9}" width="{ww+18}" height="{wh+18}" rx="22" fill="{CREAM}" stroke="{INK}" stroke-width="3.5"/>'
           f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14" fill="#0b0d12"/><g clip-path="url(#wc)">'
           f'<rect x="{wx}" y="{wy}" width="{ww}" height="32" fill="{PAPER}"/>')
    for i, col in enumerate(("#ff5f56", "#ffbd2e", "#27c93f")):
        win += f'<circle cx="{wx+18+i*18}" cy="{wy+16}" r="5.5" fill="{col}" stroke="{INK}" stroke-width="1.6"/>'
    win += (f'<rect x="{wx+78}" y="{wy+6}" width="{ww-170}" height="20" rx="10" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
            f'<text class="m" x="{wx+94}" y="{wy+20}" font-size="11" font-weight="700" fill="{INK}">{p["url"]}</text>'
            f'<circle cx="{wx+ww-70}" cy="{wy+16}" r="5" fill="#27c93f"/><text x="{wx+ww-59}" y="{wy+21}" font-size="12.5" font-weight="900" letter-spacing="1.4" fill="{RED}">LIVE</text>')
    win += (f'<image href="{g.b64(p["shot"])}" x="{wx}" y="{wy+32}" width="{ww}" height="{wh-32}" preserveAspectRatio="xMinYMin slice"/>'
            if p["shot"] else gp.mock(wx, wy, ww, wh)) + '</g></g>'
    an(kf(.55, .6, "translateY(-34px)", "translateY(5px)"), win)
    # tag
    an(kf(1.35, .35, "translateY(6px)"), f'<text class="m" x="{cx0}" y="86" font-size="12" font-weight="800" letter-spacing="2" fill="{INK}">{p["tag"]}</text>')
    # retro 3D title
    tl = p["tl"] + 40
    ex = "".join(f'<text x="{cx0+i}" y="{142+i}" font-size="62" font-weight="900" letter-spacing="-1" fill="{INK}" textLength="{tl}" lengthAdjust="spacingAndGlyphs">{p["name"]}</text>' for i in range(1, 7))
    front = (f'<text x="{cx0}" y="142" font-size="62" font-weight="900" letter-spacing="-1" fill="{CREAM}" stroke="{INK}" stroke-width="3" '
             f'paint-order="stroke" stroke-linejoin="round" textLength="{tl}" lengthAdjust="spacingAndGlyphs">{p["name"]}</text>')
    an(kf(.95, .5, "scale(1.6) rotate(-4deg)", "scale(.96)"), ex + front)
    # tagline + squiggle
    an(kf(1.4, .4, "translateY(8px)"),
       f'<text x="{cx0}" y="174" font-size="15.5" font-weight="800" fill="{INK}">{p["tagline"]}</text>'
       f'<path d="M{cx0} 183 q9 -7 18 0 t18 0 t18 0 t18 0 t18 0 t18 0 t18 0 t18 0 t18 0 t18 0" fill="none" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/>')
    # stats
    for i, (big, lab, col) in enumerate(p["metrics"]):
        x = cx0 + i * 148
        an(kf(1.8 + i * .25, .45, "scale(1.9) rotate(-6deg)", "scale(.94)"),
           f'<text x="{x}" y="232" font-size="40" font-weight="900" letter-spacing="-1.5" fill="{INK}">{big}</text>'
           f'<text class="m" x="{x+1}" y="250" font-size="9.5" font-weight="800" letter-spacing="1.1" fill="{INK}" fill-opacity=".75">{lab}</text>'
           f'<path d="M{x} 220 q{14 if i != 1 else 20} -5 {44 if i != 1 else 60} 0" fill="none" stroke="{INK}" stroke-width="0" />')
    # stack pill
    an(kf(2.7, .45, "scaleX(0)"), f'<rect x="{cx0-2}" y="284" width="436" height="30" rx="15" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
       f'<text class="m" x="{cx0+216}" y="303.5" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}">{p["stack"]}</text>', "transform-origin:0 50%")
    # stamp
    sx = cx0 + 392 if not mirror else cx0 + 392
    an(kf(3.1, .45, "scale(2.4) rotate(-14deg)", "scale(.9) rotate(8deg)"),
       f'<g transform="translate({sx} 80) rotate(8)"><rect x="-48" y="-19" width="96" height="38" rx="9" fill="{PAPER}" stroke="{RED}" stroke-width="3.8"/>'
       f'<text x="0" y="8" text-anchor="middle" font-size="22" font-weight="900" letter-spacing="2.5" fill="{RED}">LIVE</text></g>')
    root = "proot"
    CSS_K.append(f"@keyframes {root}{{0%,{pct(9.0)}%{{opacity:1}}{pct(9.6)}%,100%{{opacity:0}}}}")
    css = ("text{font-family:'Inter','Segoe UI',Helvetica,Arial,sans-serif}.m{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace}"
           f".an{{animation-duration:{T}s;animation-iteration-count:infinite;animation-fill-mode:both;animation-timing-function:cubic-bezier(.2,.9,.3,1.1);"
           "transform-box:fill-box;transform-origin:center}" + "".join(CSS_K))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{p["alt"]}">'
            f'<defs><clipPath id="wc"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14"/></clipPath></defs><style>{css}</style>'
            f'<g class="an" style="animation-name:{root};animation-timing-function:linear">{"".join(o)}</g></svg>')

if __name__ == "__main__":
    for fn, p in gp.PROJECTS.items():
        out = fn.replace("paper-", "poster-")
        svg = build(p)
        (g.OUT / out).write_text(svg, encoding="utf-8")
        print(out, len(svg), "bytes")
