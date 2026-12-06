#!/usr/bin/env python3
"""Projects v10 (smooth): the finished card is STATIC; a crumpled-paper cover made of 4 flaps opens off it
(shake -> staggered unfold) and closes again. Only 4 simple groups animate (transform only), loop 12s.
Outputs assets/ui/paper2-novamart.svg, paper2-cronvault.svg.   Run: python3 scripts/gen_project_paper2.py"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_project_cards as g
import gen_project_paper as gp

INK, PAPER, RED = g.INK, g.PAPER, g.RED
YEL = g.YEL
W, H, T = 1000, 330, 12.0

def pct(t):
    return f"{t / T * 100:.3f}"

# flap k: open delay, move (dx, dy, rot)
FLAPS = [dict(od=.14, mv=(-250, -380, -16)), dict(od=0, mv=(-90, 390, 9)),
         dict(od=.07, mv=(90, -390, -9)), dict(od=.21, mv=(250, 380, 16))]
OPEN_T, CLOSE_T, DUR = 1.0, 10.9, .95

def flap_kf(k):
    f = FLAPS[k]
    dx, dy, r = f["mv"]
    away = f"translate({dx}px,{dy}px) rotate({r}deg)"
    s, e = OPEN_T + f["od"], OPEN_T + f["od"] + DUR
    cs, ce = CLOSE_T + (.21 - f["od"]), CLOSE_T + (.21 - f["od"]) + DUR
    sh = (f"{pct(.3)}%{{transform:translate(2px,-2px) rotate(.5deg)}}{pct(.5)}%{{transform:translate(-2px,2px) rotate(-.5deg)}}"
          f"{pct(.7)}%{{transform:translate(2px,0) rotate(.3deg)}}{pct(.9)}%{{transform:none}}")
    return (f"@keyframes fl{k}{{0%{{transform:none;opacity:1}}{sh}{pct(s)}%{{transform:none;opacity:1;}}"
            f"{pct(s + DUR * .8)}%{{opacity:1}}{pct(e)}%{{transform:{away};opacity:0}}"
            f"{pct(cs)}%{{transform:{away};opacity:0}}{pct(cs + .02)}%{{transform:{away};opacity:1}}"
            f"{pct(ce)}%,100%{{transform:none;opacity:1}}}}")

def cover(rng):
    cols, sub, rows = 4, 2, 5
    nx = cols * sub
    X = [W * i / nx for i in range(nx + 1)]
    Y = [H * j / rows for j in range(rows + 1)]
    V = [[(X[i] + (rng.uniform(-14, 14) if 0 < i < nx else 0), Y[j] + (rng.uniform(-18, 18) if 0 < j < rows else 0)) for j in range(rows + 1)] for i in range(nx + 1)]
    pal = ["#f4eedd", "#e6dec7", "#fffaf0", "#d3c9ac", "#ece4cd", "#f9f3e2", "#dcd3b8"]
    out = []
    for k in range(cols):
        tri = []
        for si in range(sub):
            i = k * sub + si
            for j in range(rows):
                a, b, c, d = V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1]
                for t in ([(a, b, c), (a, c, d)] if rng.random() < .5 else [(a, b, d), (b, c, d)]):
                    pts = " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in t)
                    tri.append(f'<polygon points="{pts}" fill="{rng.choice(pal)}" stroke="#8d835f" stroke-width="1" stroke-linejoin="round"/>')
        l, r = k * sub, (k + 1) * sub
        edge = ([V[l][j] for j in range(rows + 1)] + [V[i][rows] for i in range(l + 1, r + 1)] +
                [V[r][j] for j in range(rows - 1, -1, -1)] + [V[i][0] for i in range(r - 1, l, -1)])
        outline = " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in edge)
        tri.append(f'<polygon points="{outline}" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"/>')
        out.append(f'<g class="fl" style="animation-name:fl{k}">{"".join(tri)}</g>')
    return "".join(out)

def card(p, rng):
    mirror, ac = p["mirror"], p["accent"]
    wx, wy, ww, wh = (478 if mirror else 56), 50, 466, 232
    cx0 = 56 if mirror else 562
    ruled = "".join(f'<line x1="16" x2="984" y1="{y}" y2="{y}" stroke="#cfe0ee" stroke-width="1.3"/>' for y in range(46, 310, 26))
    o = [f'<g transform="rotate(-.6 500 165)">',
         f'<rect x="24" y="24" width="968" height="298" rx="6" fill="{INK}"/>',
         f'<rect x="16" y="16" width="968" height="298" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="3.5"/>',
         f'<g clip-path="url(#sc)">{ruled}<line x1="40" x2="40" y1="16" y2="314" stroke="#f0a1a1" stroke-width="2"/></g>']
    win = (f'<g transform="rotate({1 if mirror else -1} {wx+ww/2} {wy+wh/2})">'
           f'<rect x="{wx+9}" y="{wy+9}" width="{ww}" height="{wh}" rx="14" fill="{ac}"/>'
           f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14" fill="#0b0d12" stroke="{INK}" stroke-width="3.5"/>'
           f'<g clip-path="url(#wc)"><rect x="{wx}" y="{wy}" width="{ww}" height="34" fill="{PAPER}"/>')
    for i, col in enumerate(("#ff5f56", "#ffbd2e", "#27c93f")):
        win += f'<circle cx="{wx+20+i*20}" cy="{wy+17}" r="6" fill="{col}" stroke="{INK}" stroke-width="1.8"/>'
    win += (f'<rect x="{wx+86}" y="{wy+7}" width="{ww-190}" height="20" rx="10" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
            f'<text class="m" x="{wx+102}" y="{wy+21}" font-size="11.5" font-weight="700" fill="{INK}">{p["url"]}</text>'
            f'<circle cx="{wx+ww-82}" cy="{wy+17}" r="5" fill="#27c93f"/>'
            f'<text x="{wx+ww-70}" y="{wy+22}" font-size="13" font-weight="900" letter-spacing="1.5" fill="{RED}">LIVE</text>')
    win += (f'<image href="{g.b64(p["shot"])}" x="{wx}" y="{wy+34}" width="{ww}" height="{wh-34}" preserveAspectRatio="xMidYMin slice"/>'
            if p["shot"] else gp.mock(wx, wy, ww, wh))
    win += f'</g><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14" fill="none" stroke="{INK}" stroke-width="3.5"/></g>'
    o.append(win)
    o.append(f'<rect x="{cx0}" y="38" width="150" height="24" rx="12" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>'
             f'<text class="m" x="{cx0+75}" y="54.5" text-anchor="middle" font-size="11" font-weight="800" letter-spacing="1.2" fill="{INK}">{p["tag"]}</text>')
    o.append(f'<rect x="{cx0}" y="74" width="{p["tl"]+24}" height="56" rx="6" fill="{ac}" stroke="{INK}" stroke-width="3"/>'
             f'<text x="{cx0+12}" y="120" font-size="46" font-weight="900" letter-spacing="-1" fill="{INK}" textLength="{p["tl"]}" lengthAdjust="spacingAndGlyphs">{p["name"]}</text>')
    o.append(f'<text x="{cx0+2}" y="160" font-size="15.5" font-weight="700" fill="{INK}">{p["tagline"]}</text>'
             f'<path d="M{cx0+2} 169 q10 -7 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0" fill="none" stroke="{ac}" stroke-width="3.2" stroke-linecap="round"/>')
    for i, (big, lab, col) in enumerate(p["metrics"]):
        o.append(gp.msticker(cx0 + i * 136, 188, 124, 58, big, lab, col))
    o.append(f'<rect x="{cx0}" y="262" width="396" height="28" rx="14" fill="{INK}"/>'
             f'<text class="m" x="{cx0+198}" y="280.5" text-anchor="middle" font-size="12" font-weight="700" fill="#f1ede2">{p["stack"]}</text>')
    sx = wx + ww - 4 if not mirror else wx - 16
    sy = wy + wh - 30 if not mirror else wy + 92
    o.append(f'<g transform="translate({sx} {sy}) rotate({-10 if not mirror else 10})"><circle cx="4" cy="5" r="38" fill="{INK}"/>'
             f'<circle r="38" fill="{p["seal_col"]}" stroke="{INK}" stroke-width="3"/><circle r="31" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="3 4"/>'
             f'<text y="3" text-anchor="middle" font-size="{p["seal_size"]}" font-weight="900" letter-spacing="-1" fill="{INK}">{p["seal_big"]}</text>'
             f'<text class="m" y="15" text-anchor="middle" font-size="7.5" font-weight="800" letter-spacing=".8" fill="{INK}">{p["seal1"]}</text>'
             f'<text class="m" y="24" text-anchor="middle" font-size="7.5" font-weight="800" letter-spacing=".8" fill="{INK}">{p["seal2"]}</text></g>')
    o.append(f'<g clip-path="url(#sc)" opacity=".13">{gp.creases(rng, 16, 16, 968, 298)}</g>')
    for tx, ty, rot in ((-6, 22, -38), (912, 18, 36)):
        o.append(f'<g transform="translate({tx} {ty}) rotate({rot})"><rect width="86" height="24" fill="{YEL}" fill-opacity=".9" stroke="{INK}" stroke-width="1.6"/></g>')
    o.append('</g>')
    return "".join(o), (wx, wy, ww, wh)

def build(p):
    rng = random.Random(p["seed"])
    body, (wx, wy, ww, wh) = card(p, rng)
    css = ("text{font-family:'Inter','Segoe UI',Helvetica,Arial,sans-serif}.m{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace}"
           f".fl{{transform-box:fill-box;transform-origin:center;animation-duration:{T}s;animation-iteration-count:infinite;"
           "animation-timing-function:cubic-bezier(.65,0,.35,1);will-change:transform}"
           + "".join(flap_kf(k) for k in range(4)))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{p["alt"]}">'
            f'<defs><clipPath id="wc"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14"/></clipPath>'
            f'<clipPath id="sc"><rect x="16" y="16" width="968" height="298" rx="6"/></clipPath></defs><style>{css}</style>'
            f'{body}{cover(rng)}</svg>')

if __name__ == "__main__":
    for fn, p in gp.PROJECTS.items():
        out = fn.replace("paper-", "paper2-")
        svg = build(p)
        (g.OUT / out).write_text(svg, encoding="utf-8")
        print(out, len(svg), "bytes")
