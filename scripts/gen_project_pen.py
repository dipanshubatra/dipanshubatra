#!/usr/bin/env python3
"""Projects v11 (pen-drawn): a marker/pen DRAWS each card. Hand-wobbly outlines trace themselves, then colour floods in;
a marker swipes the title. Doodle style like the other sections, no big sheet, few animated parts, loop 12s.
Outputs assets/ui/pen-novamart.svg, pen-cronvault.svg.   Run: python3 scripts/gen_project_pen.py"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_project_cards as g
import gen_project_paper as gp

INK, PAPER, RED, CREAM = g.INK, g.PAPER, g.RED, g.CREAM
YEL, LIME, PINK = g.YEL, g.LIME, g.PINK
W, H, T = 1000, 322, 12.0

def pct(t):
    return f"{t / T * 100:.3f}"

class KF:
    def __init__(self):
        self.css = []
        self.n = 0
    def name(self):
        self.n += 1
        return f"k{self.n}"
    def draw(self, t, d):
        k, a, b = self.name(), pct(t), pct(t + d)
        self.css.append(f"@keyframes {k}{{0%,{a}%{{stroke-dasharray:100;stroke-dashoffset:100}}{b}%,100%{{stroke-dasharray:100;stroke-dashoffset:0}}}}")
        return k
    def fade(self, t, d, frm="none"):
        k, a, b = self.name(), pct(t), pct(t + d)
        self.css.append(f"@keyframes {k}{{0%,{a}%{{opacity:0;transform:{frm}}}{b}%,100%{{opacity:1;transform:none}}}}")
        return k
    def wipe(self, t, d):
        k, a, b = self.name(), pct(t), pct(t + d)
        self.css.append(f"@keyframes {k}{{0%,{a}%{{transform:scaleX(0)}}{b}%,100%{{transform:scaleX(1)}}}}")
        return k
    def pen(self, t, d, dist):
        k, a, a2, b, c = self.name(), pct(t), pct(t + .01), pct(t + d), pct(t + d + .25)
        self.css.append(f"@keyframes {k}{{0%,{a}%{{opacity:0;transform:translateX(0)}}{a2}%{{opacity:1;transform:translateX(0)}}"
                        f"{b}%{{opacity:1;transform:translateX({dist}px)}}{c}%,100%{{opacity:0;transform:translateX({dist}px)}}}}")
        return k

def wob(x, y, w, h, r, rng, j=1.5):
    p = lambda px, py: f"{px + rng.uniform(-j, j):.1f} {py + rng.uniform(-j, j):.1f}"
    return (f"M{p(x+r,y)} L{p(x+w/2,y)} L{p(x+w-r,y)} Q{p(x+w,y)} {p(x+w,y+r)} L{p(x+w,y+h/2)} L{p(x+w,y+h-r)} "
            f"Q{p(x+w,y+h)} {p(x+w-r,y+h)} L{p(x+w/2,y+h)} L{p(x+r,y+h)} Q{p(x,y+h)} {p(x,y+h-r)} L{p(x,y+h/2)} L{p(x,y+r)} "
            f"Q{p(x,y)} {p(x+r+8,y+1)}")

def build(p):
    rng = random.Random(p["seed"])
    K = KF()
    mirror, ac = p["mirror"], p["accent"]
    wx, wy, ww, wh = (480 if mirror else 30), 38, 490, 240
    cx0 = 36 if mirror else 562
    o = []
    def an(k, inner, extra=""):
        o.append(f'<g class="an" style="animation-name:{k}">{inner}</g>' if not extra else f'<g class="an" style="animation-name:{k}" {extra}>{inner}</g>')
    def dr(k, d, col, sw):
        o.append(f'<path class="an" pathLength="100" d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" style="animation-name:{k}"/>')
    # ---- window: outline draws, then body + content flood in ----
    an(K.fade(1.2, .5), f'<rect x="{wx+10}" y="{wy+10}" width="{ww}" height="{wh}" rx="14" fill="{ac}" fill-opacity=".38"/>')
    body = (f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14" fill="#0b0d12"/><g clip-path="url(#wc)">'
            f'<rect x="{wx}" y="{wy}" width="{ww}" height="34" fill="{PAPER}"/>')
    for i, col in enumerate(("#ff5f56", "#ffbd2e", "#27c93f")):
        body += f'<circle cx="{wx+20+i*20}" cy="{wy+17}" r="6" fill="{col}" stroke="{INK}" stroke-width="1.8"/>'
    body += (f'<rect x="{wx+86}" y="{wy+7}" width="{ww-190}" height="20" rx="10" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
             f'<text class="m" x="{wx+102}" y="{wy+21}" font-size="11.5" font-weight="700" fill="{INK}">{p["url"]}</text>'
             f'<circle cx="{wx+ww-82}" cy="{wy+17}" r="5" fill="#27c93f"/>'
             f'<text x="{wx+ww-70}" y="{wy+22}" font-size="13" font-weight="900" letter-spacing="1.5" fill="{RED}">LIVE</text>')
    body += (f'<image href="{g.b64(p["shot"])}" x="{wx}" y="{wy+34}" width="{ww}" height="{wh-34}" preserveAspectRatio="xMidYMin slice"/>'
             if p["shot"] else gp.mock(wx, wy, ww, wh)) + '</g>'
    an(K.fade(1.1, .6), body)
    dr(K.draw(.2, 1.1), wob(wx, wy, ww, wh, 14, rng, 1.8), ac, 4.5)
    # ---- tag pill ----
    an(K.fade(2.0, .3), f'<rect x="{cx0}" y="34" width="150" height="26" rx="13" fill="{PAPER}"/>'
       f'<text class="m" x="{cx0+75}" y="51.5" text-anchor="middle" font-size="11" font-weight="800" letter-spacing="1.2" fill="{INK}">{p["tag"]}</text>')
    dr(K.draw(1.6, .45), wob(cx0, 34, 150, 26, 13, rng, 1), CREAM, 2.6)
    # ---- title: marker swipe + pen ----
    tw = p["tl"] + 24
    sw = K.wipe(2.3, .6)
    o.append(f'<rect class="an" x="{cx0}" y="72" width="{tw}" height="56" rx="6" fill="{ac}" style="animation-name:{sw};transform-origin:0 50%;animation-timing-function:cubic-bezier(.3,0,.3,1)"/>')
    an(K.fade(2.8, .4, "translateY(8px)"),
       f'<text x="{cx0+12}" y="118" font-size="46" font-weight="900" letter-spacing="-1" fill="{INK}" textLength="{p["tl"]}" lengthAdjust="spacingAndGlyphs">{p["name"]}</text>')
    pen = K.pen(2.3, .6, tw)
    o.append(f'<g transform="translate({cx0} 100)"><g class="an" style="animation-name:{pen};animation-timing-function:cubic-bezier(.3,0,.3,1)">'
             f'<g transform="rotate(32)"><polygon points="0,0 -6,-16 6,-16" fill="{INK}"/>'
             f'<rect x="-8" y="-62" width="16" height="46" rx="3" fill="{CREAM}" stroke="{INK}" stroke-width="2.6"/>'
             f'<rect x="-8" y="-62" width="16" height="14" rx="3" fill="{ac}" stroke="{INK}" stroke-width="2.6"/></g></g></g>')
    # ---- tagline note ----
    an(K.fade(3.6, .35), f'<rect x="{cx0}" y="142" width="392" height="38" rx="8" fill="{PAPER}"/>'
       f'<text x="{cx0+14}" y="166.5" font-size="14.8" font-weight="700" fill="{INK}">{p["tagline"]}</text>')
    dr(K.draw(3.1, .55), wob(cx0, 142, 392, 38, 8, rng, 1.2), CREAM, 2.6)
    # ---- metric stickers ----
    for i, (big, lab, col) in enumerate(p["metrics"]):
        x = cx0 + i * 136
        t0 = 4.1 + i * .3
        an(K.fade(t0 + .45, .3), f'<rect x="{x}" y="194" width="124" height="58" rx="12" fill="{col}"/>'
           f'<text x="{x+62}" y="228" text-anchor="middle" font-size="30" font-weight="900" letter-spacing="-1" fill="{INK}">{big}</text>'
           f'<text class="m" x="{x+62}" y="245" text-anchor="middle" font-size="9.5" font-weight="800" letter-spacing="1" fill="{INK}" fill-opacity=".8">{lab}</text>')
        dr(K.draw(t0, .5), wob(x, 194, 124, 58, 12, rng, 1.2), col, 3.4)
    # ---- stack pill (wipe) ----
    sk = K.wipe(5.3, .5)
    o.append(f'<g class="an" style="animation-name:{sk};transform-origin:0 50%"><rect x="{cx0}" y="268" width="392" height="28" rx="14" fill="{PAPER}"/>'
             f'<text class="m" x="{cx0+196}" y="286.5" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}">{p["stack"]}</text></g>')
    # ---- seal ----
    sx = wx + ww - 6 if not mirror else wx - 16
    sy = wy + wh - 30 if not mirror else wy + 92
    o.append(f'<g transform="translate({sx} {sy}) rotate({-10 if not mirror else 10})">')
    an(K.fade(6.1, .35, "scale(.7)"), f'<circle r="38" fill="{p["seal_col"]}"/><circle r="31" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="3 4"/>'
       f'<text y="3" text-anchor="middle" font-size="{p["seal_size"]}" font-weight="900" letter-spacing="-1" fill="{INK}">{p["seal_big"]}</text>'
       f'<text class="m" y="15" text-anchor="middle" font-size="7.5" font-weight="800" letter-spacing=".8" fill="{INK}">{p["seal1"]}</text>'
       f'<text class="m" y="24" text-anchor="middle" font-size="7.5" font-weight="800" letter-spacing=".8" fill="{INK}">{p["seal2"]}</text>')
    o.append(f'<circle class="an" pathLength="100" r="38" fill="none" stroke="{p["seal_col"]}" stroke-width="4" style="animation-name:{K.draw(5.6, .5)}"/></g>')
    # ---- doodles ----
    stx = cx0 + 322 if not mirror else cx0 + 330
    dr(K.draw(6.4, .6), f"M{stx} 20 l6 14 l15 2 l-11 10 l3 15 l-13 -8 l-13 8 l3 -15 l-11 -10 l15 -2 z", ac, 3)
    dr(K.draw(6.8, .4), f"M{cx0+262} 22 V40 M{cx0+253} 31 H{cx0+271}", CREAM, 3)
    root = K.name()
    K.css.append(f"@keyframes {root}{{0%,{pct(11.0)}%{{opacity:1}}{pct(11.7)}%,100%{{opacity:0}}}}")
    css = ("text{font-family:'Inter','Segoe UI',Helvetica,Arial,sans-serif}.m{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace}"
           f".an{{animation-duration:{T}s;animation-iteration-count:infinite;animation-fill-mode:both;animation-timing-function:cubic-bezier(.5,0,.3,1);"
           "transform-box:fill-box;transform-origin:center}" + "".join(K.css))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{p["alt"]}">'
            f'<defs><clipPath id="wc"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14"/></clipPath></defs><style>{css}</style>'
            f'<g class="an" style="animation-name:{root}">{"".join(o)}</g></svg>')

if __name__ == "__main__":
    for fn, p in gp.PROJECTS.items():
        out = fn.replace("paper-", "pen-")
        svg = build(p)
        (g.OUT / out).write_text(svg, encoding="utf-8")
        print(out, len(svg), "bytes")
