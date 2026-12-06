#!/usr/bin/env python3
"""Projects v7 (clean): one tilted browser window + marker title + tagline + 3 metric stickers + stack + LIVE badge.
No ghost text, no confetti, no bubble. One-shot (~3s), only the green dot blinks.
Outputs assets/ui/card3-novamart.svg, card3-cronvault.svg.  Run from repo root: python3 scripts/gen_project_cards3.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_project_cards as g
import gen_project_cards2 as g2

INK, PAPER, RED = g.INK, g.PAPER, g.RED
YEL, LIME, PINK = g.YEL, g.LIME, g.PINK
W, H = 1000, 312
delay = g.delay

def build(p):
    g2.CNT[0] = 0
    mirror = p["mirror"]
    wx, wy, ww, wh = (454 if mirror else 36), 40, 510, 252
    cx0 = 36 if mirror else 586
    tilt = 1.5 if mirror else -1.5
    ac = p["accent"]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{p["alt"]}">',
         f'<defs><clipPath id="wc"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14"/></clipPath></defs>'
         f'<style>{g.CSS}{g2.EXTRA}</style>']
    o.append(f'<g transform="rotate({tilt} {wx+ww/2} {wy+wh/2})"><g class="a" style="animation-name:drop;{delay(.1)}">')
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
    o.append('</g>')
    o.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14" fill="none" stroke="{INK}" stroke-width="3.5"/></g></g>')
    # cursor + ripple
    tx, ty = p["click"]
    o.append(f'<g transform="translate({tx} {ty})"><circle class="a" r="24" fill="none" stroke="{LIME}" stroke-width="3" style="animation-name:rip;animation-duration:.7s;{delay(2.7)}"/>'
             f'<g class="a" style="animation-name:cur;animation-duration:.9s;animation-timing-function:ease-out;{delay(1.9)}">'
             f'<path d="M0 0 L0 18 L4.8 13.8 L8 21 L10.8 19.8 L7.6 12.8 L14 12.8 Z" fill="#fff" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/></g></g>')
    # text column (no tilts, shared left edge)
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
    "card3-novamart.svg": dict(g2.PROJECTS["card2-novamart.svg"], click=(120, 236)),
    "card3-cronvault.svg": dict(g2.PROJECTS["card2-cronvault.svg"], click=(740, 190)),
}

if __name__ == "__main__":
    for fn, p in PROJECTS.items():
        svg = build(p)
        (g.OUT / fn).write_text(svg, encoding="utf-8")
        print(fn, len(svg), "bytes")
