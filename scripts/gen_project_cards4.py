#!/usr/bin/env python3
"""Projects v8: v7's clean layout + 4 premium touches: accent backdrop circle, a paper window peeking behind,
a one-time glass shine across the window, and a round seal sticker with a real stat.
One-shot (~3.5s). Outputs assets/ui/card4-novamart.svg, card4-cronvault.svg.
Run from repo root: python3 scripts/gen_project_cards4.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_project_cards as g
import gen_project_cards2 as g2

INK, PAPER, RED = g.INK, g.PAPER, g.RED
YEL, LIME, PINK = g.YEL, g.LIME, g.PINK
W, H = 1000, 312
delay = g.delay

EXTRA4 = """
@keyframes shine{0%{opacity:0;transform:translateX(0) skewX(-20deg)}12%{opacity:1}100%{opacity:0;transform:translateX(760px) skewX(-20deg)}}
@keyframes pop{0%{opacity:0;transform:scale(.4)}100%{opacity:1;transform:none}}
"""

def seal(cx, cy, col, big, big_size, l1, l2, rot, dl):
    return (f'<g transform="translate({cx} {cy}) rotate({rot})"><g class="a" style="animation-name:slam;{delay(dl)}">'
            f'<circle cx="4" cy="5" r="38" fill="{INK}"/><circle r="38" fill="{col}" stroke="{INK}" stroke-width="3"/>'
            f'<circle r="31" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="3 4"/>'
            f'<text x="0" y="3" text-anchor="middle" font-size="{big_size}" font-weight="900" letter-spacing="-1" fill="{INK}">{big}</text>'
            f'<text class="m" x="0" y="15" text-anchor="middle" font-size="7.5" font-weight="800" letter-spacing=".8" fill="{INK}">{l1}</text>'
            f'<text class="m" x="0" y="24" text-anchor="middle" font-size="7.5" font-weight="800" letter-spacing=".8" fill="{INK}">{l2}</text>'
            f'</g></g>')

def build(p):
    g2.CNT[0] = 0
    mirror = p["mirror"]
    wx, wy, ww, wh = (454 if mirror else 36), 40, 510, 252
    cx0 = 36 if mirror else 586
    tilt = 1.5 if mirror else -1.5
    ac = p["accent"]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{p["alt"]}">',
         f'<defs><clipPath id="wc"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14"/></clipPath>'
         f'<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".38"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
         f'<style>{g.CSS}{g2.EXTRA}{EXTRA4}</style>']
    # backdrop circle + paper window peeking behind
    bcx = wx + ww - 70 if not mirror else wx + 70
    o.append(f'<circle class="a" cx="{bcx}" cy="{wy+60}" r="112" fill="{ac}" fill-opacity=".22" style="animation-name:pop;{delay(0)};animation-duration:.9s"/>')
    o.append(f'<g transform="rotate({-tilt*2.4} {wx+ww/2} {wy+wh/2})"><rect class="a" x="{wx+16}" y="{wy-12}" width="{ww}" height="{wh}" rx="14" fill="#efe6cf" stroke="{INK}" stroke-width="3.5" style="animation-name:fade;{delay(.05)}"/></g>')
    # main window
    o.append(f'<g transform="rotate({tilt} {wx+ww/2} {wy+wh/2})"><g class="a" style="animation-name:drop;{delay(.15)}">')
    o.append(f'<rect x="{wx+9}" y="{wy+9}" width="{ww}" height="{wh}" rx="14" fill="{ac}"/>')
    o.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14" fill="#0b0d12" stroke="{INK}" stroke-width="3.5"/>')
    o.append(f'<g clip-path="url(#wc)"><rect x="{wx}" y="{wy}" width="{ww}" height="34" fill="{PAPER}"/>')
    for i, col in enumerate(("#ff5f56", "#ffbd2e", "#27c93f")):
        o.append(f'<circle cx="{wx+20+i*20}" cy="{wy+17}" r="6" fill="{col}" stroke="{INK}" stroke-width="1.8"/>')
    o.append(f'<rect x="{wx+86}" y="{wy+7}" width="{ww-190}" height="20" rx="10" fill="#fff" stroke="{INK}" stroke-width="1.8"/>')
    o.append(f'<text class="m" x="{wx+102}" y="{wy+21}" font-size="11.5" font-weight="700" fill="{INK}">{p["url"]}</text>')
    o.append(f'<circle class="dot" cx="{wx+ww-82}" cy="{wy+17}" r="5" fill="#27c93f"/>'
             f'<text x="{wx+ww-70}" y="{wy+22}" font-size="13" font-weight="900" letter-spacing="1.5" fill="{RED}">LIVE</text>')
    if p["shot"]:
        o.append(f'<image href="{g.b64(p["shot"])}" x="{wx}" y="{wy+34}" width="{ww}" height="{wh-34}" preserveAspectRatio="xMidYMin slice"/>')
    else:
        o.append(g.mock_cron(wx, wy, ww, wh))
    o.append(f'<rect class="a" x="{wx-140}" y="{wy-10}" width="110" height="{wh+20}" fill="url(#sh)" style="animation-name:shine;animation-duration:1.1s;animation-timing-function:ease-in-out;{delay(2.9)}"/>')
    o.append('</g>')
    o.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14" fill="none" stroke="{INK}" stroke-width="3.5"/></g></g>')
    # seal
    sx = wx + ww - 6 if not mirror else wx - 8
    sy = wy + wh - 36 if not mirror else wy + 112
    o.append(seal(sx, sy, p["seal_col"], p["seal_big"], p["seal_size"], p["seal1"], p["seal2"], -10 if not mirror else 10, 2.6))
    # cursor + ripple
    tx, ty = p["click"]
    o.append(f'<g transform="translate({tx} {ty})"><circle class="a" r="24" fill="none" stroke="{LIME}" stroke-width="3" style="animation-name:rip;animation-duration:.7s;{delay(2.4)}"/>'
             f'<g class="a" style="animation-name:cur;animation-duration:.9s;animation-timing-function:ease-out;{delay(1.6)}">'
             f'<path d="M0 0 L0 18 L4.8 13.8 L8 21 L10.8 19.8 L7.6 12.8 L14 12.8 Z" fill="#fff" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/></g></g>')
    # text column
    o.append(f'<g class="a" style="animation-name:fade;{delay(.3)}"><rect x="{cx0}" y="30" width="150" height="24" rx="12" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>'
             f'<text class="m" x="{cx0+75}" y="46.5" text-anchor="middle" font-size="11" font-weight="800" letter-spacing="1.2" fill="{INK}">{p["tag"]}</text></g>')
    o.append(f'<rect class="a swipe" x="{cx0}" y="66" width="{p["tl"]+24}" height="56" rx="6" fill="{ac}" stroke="{INK}" stroke-width="3" style="{delay(.5)}"/>'
             f'<text class="a" x="{cx0+12}" y="112" font-size="46" font-weight="900" letter-spacing="-1" fill="{INK}" textLength="{p["tl"]}" lengthAdjust="spacingAndGlyphs" style="animation-name:fade;{delay(.8)}">{p["name"]}</text>')
    o.append(f'<g class="a" style="animation-name:fade;{delay(1.0)}"><rect x="{cx0+4}" y="143" width="376" height="38" rx="6" fill="{INK}"/>'
             f'<rect x="{cx0}" y="138" width="376" height="38" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="2.5"/>'
             f'<text x="{cx0+14}" y="162.5" font-size="14.5" font-weight="700" fill="{INK}">{p["tagline"]}</text></g>')
    for i, (vals, lab, col) in enumerate(p["metrics"]):
        o.append(g2.rsticker(cx0 + i * 129, 196, 118, 58, vals, lab, col, 0, 1.2 + i * .2))
    o.append(f'<g class="a" style="animation-name:fade;{delay(2.0)}"><rect x="{cx0}" y="268" width="376" height="28" rx="14" fill="{INK}"/>'
             f'<text class="m" x="{cx0+188}" y="286.5" text-anchor="middle" font-size="12" font-weight="700" fill="#f1ede2">{p["stack"]}</text></g>')
    o.append('</svg>')
    return "".join(o)

PROJECTS = {
    "card4-novamart.svg": dict(g2.PROJECTS["card2-novamart.svg"], click=(120, 244),
        seal_col=PINK, seal_big="5,250+", seal_size=16, seal1="CONCURRENT", seal2="REQUESTS"),
    "card4-cronvault.svg": dict(g2.PROJECTS["card2-cronvault.svg"], click=(740, 194),
        seal_col=YEL, seal_big="0", seal_size=32, seal1="DUPLICATE", seal2="RUNS"),
}

if __name__ == "__main__":
    for fn, p in PROJECTS.items():
        svg = build(p)
        (g.OUT / fn).write_text(svg, encoding="utf-8")
        print(fn, len(svg), "bytes")
