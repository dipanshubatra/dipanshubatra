#!/usr/bin/env python3
"""Projects v6 (crazier): ghost outline name, halftone patch, tilted browser window, comic bubble, 'receipt' sticky,
odometer metric stickers, starburst LIVE stamp + confetti. One-shot (~4s) then still. Only the dot blinks.
Outputs assets/ui/card2-novamart.svg, card2-cronvault.svg.  Run from repo root: python3 scripts/gen_project_cards2.py"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_project_cards as g

INK, PAPER, CREAM, RED = g.INK, g.PAPER, g.CREAM, g.RED
YEL, LIME, PINK, BLUE, ORG = g.YEL, g.LIME, g.PINK, g.BLUE, g.ORG
W, H = 1000, 352
delay = g.delay

EXTRA = """
@keyframes roll{from{transform:translateY(0)}to{transform:translateY(-102px)}}
@keyframes conf{0%{opacity:0;transform:translate(0,0) scale(.3)}15%{opacity:1}100%{opacity:0;transform:translate(var(--dx),var(--dy)) rotate(var(--r)) scale(1)}}
@keyframes ghost{from{opacity:0;transform:translateY(14px)}to{opacity:.3;transform:none}}
@keyframes bub{0%{opacity:0;transform:scale(.2) rotate(-12deg)}60%{opacity:1;transform:scale(1.12)}100%{opacity:1;transform:none}}
"""

def burst(r1=54, r2=38, n=12):
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n
        pts.append(f"{r*math.cos(a):.1f},{r*math.sin(a):.1f}")
    return " ".join(pts)

CNT = [0]

def rsticker(x, y, w, h, vals, label, col, rot, dl):
    CNT[0] += 1
    cid = f"rc{CNT[0]}"
    lines = "".join(f'<text x="0" y="{4+34*k}" text-anchor="middle" font-size="30" font-weight="900" letter-spacing="-1" fill="{INK}">{v}</text>'
                    for k, v in enumerate(vals))
    return (f'<g transform="translate({x+w/2} {y+h/2}) rotate({rot})"><g class="a" style="animation-name:slam;{delay(dl)}">'
            f'<rect x="{-w/2+4}" y="{-h/2+5}" width="{w}" height="{h}" rx="12" fill="{INK}"/>'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="12" fill="{col}" stroke="{INK}" stroke-width="3"/>'
            f'<clipPath id="{cid}"><rect x="{-w/2+6}" y="-22" width="{w-12}" height="34"/></clipPath>'
            f'<g clip-path="url(#{cid})"><g style="animation:roll 1.1s cubic-bezier(.3,.7,.2,1) both;animation-delay:{dl+.4}s">{lines}</g></g>'
            f'<text class="m" x="0" y="{h/2-9}" text-anchor="middle" font-size="9.5" font-weight="800" letter-spacing="1" fill="{INK}" fill-opacity=".8">{label}</text>'
            f'</g></g>')

CONF = [(58, -52, 200, YEL), (-60, -46, -160, PINK), (72, 8, 120, LIME), (-70, 20, -220, BLUE), (30, 62, 300, ORG),
        (-28, 66, -90, LIME), (84, -20, 60, PINK), (-84, -8, -40, YEL), (10, -74, 180, BLUE), (-12, 78, 250, YEL)]

def build(p):
    CNT[0] = 0
    mirror = p["mirror"]
    wx, wy, ww, wh = (440 if mirror else 34), 54, 526, 250
    cx0 = 34 if mirror else 592
    tilt = 2 if mirror else -2
    ac = p["accent"]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{p["alt"]}">',
         f'<defs><clipPath id="wc"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14"/></clipPath>'
         f'<pattern id="ht" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="2.3" fill="{ac}"/></pattern></defs>'
         f'<style>{g.CSS}{EXTRA}</style>']
    # ghost outline name + halftone
    o.append(f'<text class="a" x="30" y="338" font-size="150" font-weight="900" fill="none" stroke="{ac}" stroke-width="2.5" '
             f'textLength="940" lengthAdjust="spacingAndGlyphs" style="animation-name:ghost;animation-duration:1s;{delay(0)}" transform="rotate(-2 500 280)">{p["name"]}</text>')
    hx = wx - 24 if not mirror else wx + ww - 170
    o.append(f'<g transform="rotate({-5 if not mirror else 5} {hx+90} {wy+240})"><rect class="a" x="{hx}" y="{wy+150}" width="190" height="150" fill="url(#ht)" opacity=".55" style="animation-name:fade;{delay(.3)}"/></g>')
    # window
    o.append(f'<g transform="rotate({tilt} {wx+ww/2} {wy+wh/2})"><g class="a" style="animation-name:drop;{delay(.1)}">')
    o.append(f'<rect x="{wx+12}" y="{wy+12}" width="{ww}" height="{wh}" rx="14" fill="{ac}"/>')
    o.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14" fill="#0b0d12" stroke="{INK}" stroke-width="3.5"/>')
    o.append(f'<g clip-path="url(#wc)"><rect x="{wx}" y="{wy}" width="{ww}" height="34" fill="{PAPER}"/>')
    for i, col in enumerate(("#ff5f56", "#ffbd2e", "#27c93f")):
        o.append(f'<circle cx="{wx+20+i*20}" cy="{wy+17}" r="6" fill="{col}" stroke="{INK}" stroke-width="1.8"/>')
    o.append(f'<rect x="{wx+86}" y="{wy+7}" width="{ww-110}" height="20" rx="10" fill="#fff" stroke="{INK}" stroke-width="1.8"/>')
    o.append(f'<text class="m" x="{wx+102}" y="{wy+21}" font-size="11.5" font-weight="700" fill="{INK}">{p["url"]}</text>')
    if p["shot"]:
        o.append(f'<image href="{g.b64(p["shot"])}" x="{wx}" y="{wy+34}" width="{ww}" height="{wh-34}" preserveAspectRatio="xMidYMin slice"/>')
    else:
        o.append(g.mock_cron(wx, wy, ww, wh))
    o.append('</g>')
    o.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14" fill="none" stroke="{INK}" stroke-width="3.5"/></g></g>')
    # tape
    o.append(f'<g transform="translate({wx+ww/2-40} {wy-10}) rotate({-4 if mirror else 4})"><g class="a" style="animation-name:fade;{delay(.7)}">'
             f'<rect width="84" height="22" fill="{YEL}" fill-opacity=".92" stroke="{INK}" stroke-width="1.5"/></g></g>')
    # receipt sticky peeking out of the window corner
    nx = wx + ww - 128 if not mirror else wx - 30
    ny = wy + wh - 40 if not mirror else wy + wh - 12
    o.append(f'<g transform="translate({nx} {ny}) rotate({6 if not mirror else -6})"><g class="a" style="animation-name:slam;{delay(2.8)}">'
             f'<rect x="5" y="6" width="156" height="58" rx="5" fill="{INK}"/><rect width="156" height="58" rx="5" fill="{PAPER}" stroke="{INK}" stroke-width="2.8"/>'
             f'<text class="m" x="12" y="19" font-size="10.5" font-weight="800" letter-spacing="1" fill="{INK}" fill-opacity=".7">{p["sticky1"]}</text>'
             f'<rect x="9" y="26" width="138" height="24" rx="4" fill="{LIME}"/>'
             f'<text x="78" y="44" text-anchor="middle" font-size="16" font-weight="900" fill="{INK}">{p["sticky2"]}</text></g></g>')
    # comic bubble above window
    bx = wx + 12 if not mirror else wx + ww - 214
    o.append(f'<g transform="translate({bx} {wy-38}) rotate(-3)"><g class="a" style="animation-name:bub;{delay(2.6)}">'
             f'<path d="M6 6 H190 Q202 6 202 18 V30 Q202 42 190 42 H48 L30 58 L34 42 H18 Q6 42 6 30 V18 Q6 6 18 6 Z" fill="{INK}" transform="translate(4 4)"/>'
             f'<path d="M6 6 H190 Q202 6 202 18 V30 Q202 42 190 42 H48 L30 58 L34 42 H18 Q6 42 6 30 V18 Q6 6 18 6 Z" fill="{PINK}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
             f'<text x="104" y="30" text-anchor="middle" font-size="15" font-weight="900" fill="{INK}">{p["bubble"]}</text></g></g>')
    # cursor + ripple
    tx, ty = p["click"]
    o.append(f'<g transform="translate({tx} {ty})"><circle class="a" r="26" fill="none" stroke="{LIME}" stroke-width="3" style="animation-name:rip;animation-duration:.7s;{delay(3.1)}"/>'
             f'<g class="a" style="animation-name:cur;animation-duration:.9s;animation-timing-function:ease-out;{delay(2.3)}">'
             f'<path d="M0 0 L0 18 L4.8 13.8 L8 21 L10.8 19.8 L7.6 12.8 L14 12.8 Z" fill="#fff" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/></g></g>')
    # text column
    o.append(f'<g transform="translate({cx0} 32) rotate(-3)"><g class="a" style="animation-name:fade;{delay(.4)}">'
             f'<rect width="150" height="24" rx="12" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>'
             f'<text class="m" x="75" y="16.5" text-anchor="middle" font-size="11" font-weight="800" letter-spacing="1.2" fill="{INK}">{p["tag"]}</text></g></g>')
    o.append(f'<g transform="rotate(-1.5 {cx0+160} 100)"><rect class="a swipe" x="{cx0-8}" y="68" width="{p["tl"]+22}" height="58" rx="6" fill="{ac}" stroke="{INK}" stroke-width="3" style="{delay(.7)}"/>'
             f'<text class="a" x="{cx0+3}" y="115" font-size="48" font-weight="900" letter-spacing="-1" fill="{INK}" textLength="{p["tl"]}" lengthAdjust="spacingAndGlyphs" style="animation-name:fade;{delay(1.0)}">{p["name"]}</text></g>')
    o.append(f'<g transform="translate({cx0} 146) rotate(1)"><g class="a" style="animation-name:fade;{delay(1.3)}">'
             f'<rect x="4" y="5" width="372" height="40" rx="6" fill="{INK}"/><rect width="372" height="40" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="2.5"/>'
             f'<text x="14" y="25.5" font-size="14.5" font-weight="700" fill="{INK}">{p["tagline"]}</text></g></g>')
    for i, (vals, lab, col) in enumerate(p["metrics"]):
        o.append(rsticker(cx0 + i * 128, 206, 118, 62, vals, lab, col, (-3, 2, -2)[i], 1.6 + i * .25))
    o.append(f'<g class="a" style="animation-name:fade;{delay(2.4)}"><rect x="{cx0}" y="290" width="372" height="30" rx="15" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>'
             f'<text class="m" x="{cx0+186}" y="309" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}">{p["stack"]}</text></g>')
    # doodles
    sx = cx0 + 332 if not mirror else cx0 + 330
    o.append(f'<path class="dr" d="M{sx} 22 l6 14 l15 2 l-11 10 l3 15 l-13 -8 l-13 8 l3 -15 l-11 -10 l15 -2 z" fill="none" stroke="{ac}" stroke-width="3" stroke-linejoin="round" stroke-dasharray="130" stroke-dashoffset="130" style="{delay(1.0)}"/>')
    for (qx, qy, dl) in ((cx0 + 262, 40, 1.3), (cx0 + 392, 150, 1.6)):
        o.append(f'<path class="dr" d="M{qx} {qy-9} V{qy+9} M{qx-9} {qy} H{qx+9}" stroke="{CREAM}" stroke-width="3" stroke-linecap="round" fill="none" stroke-dasharray="20" stroke-dashoffset="20" style="{delay(dl)}"/>')
    # stamp: starburst + LIVE + confetti
    sx2 = wx + ww - 64 if not mirror else wx + 46
    sy2 = wy - 2
    o.append(f'<g transform="translate({sx2} {sy2})">')
    for k, (dx, dy, rr, col) in enumerate(CONF):
        shape = f'<rect x="-5" y="-3" width="10" height="6" fill="{col}" stroke="{INK}" stroke-width="1.5"/>' if k % 2 else f'<circle r="5" fill="{col}" stroke="{INK}" stroke-width="1.5"/>'
        o.append(f'<g class="a" style="--dx:{dx}px;--dy:{dy}px;--r:{rr}deg;animation:conf .9s ease-out both;animation-delay:{3.15+k*.02:.2f}s">{shape}</g>')
    o.append(f'<g class="a" style="animation-name:slam;{delay(3.0)}"><polygon points="{burst()}" fill="{YEL}" stroke="{INK}" stroke-width="3" stroke-linejoin="round" transform="rotate(-8)"/></g>')
    o.append(f'<g transform="rotate({-10 if not mirror else 10})"><g class="a" style="animation-name:slam;{delay(3.08)}">'
             f'<rect x="-46" y="-17" width="92" height="34" rx="8" fill="{PAPER}" stroke="{RED}" stroke-width="3.5"/>'
             f'<circle class="dot" cx="-27" cy="0" r="5" fill="#27c93f"/>'
             f'<text x="8" y="7" text-anchor="middle" font-size="19" font-weight="900" letter-spacing="2" fill="{RED}">LIVE</text></g></g></g>')
    o.append('</svg>')
    return "".join(o)

PROJECTS = {
    "card2-novamart.svg": dict(
        mirror=False, accent=YEL, shot="novamart.webp", url="martnova.vercel.app", name="NOVAMART", tl=300,
        tag="01 · FEATURED", tagline="e-commerce that never double-charges you.",
        metrics=[(["73%", "41%", "12%", "0%"], "ERROR RATE", LIME), (["905ms", "640ms", "388ms", "182ms"], "AVG LATENCY", YEL),
                 (["1.4s", "920ms", "610ms", "326ms"], "P95 LATENCY", PINK)],
        stack="Java 17 · Spring Boot 3 · Redis · PostgreSQL", click=(130, 258),
        bubble="0 errors. no cap.", sticky1="ORDER #1042", sticky2="CHARGED x1 ✓",
        alt="NovaMart: 0% error rate, 182ms average and 326ms P95 latency, zero double-charges. Java 17, Spring Boot 3, Redis, PostgreSQL."),
    "card2-cronvault.svg": dict(
        mirror=True, accent=LIME, shot=None, url="cron-vaul-frontend.vercel.app", name="CRONVAULT", tl=330,
        tag="02 · FEATURED", tagline="a scheduler that runs every job exactly once.",
        metrics=[(["9x", "5x", "3x", "1x"], "EXACTLY-ONCE", LIME), (["4", "6", "8", "9"], "RBAC PERMS", YEL),
                 (["600s", "240s", "90s", "60s"], "CRASH RECOVERY", PINK)],
        stack="Java 21 · Spring Boot 3 · Redis+Lua · MySQL", click=(760, 196),
        bubble="crash? back in 60s", sticky1="RUN #4821", sticky2="FIRED x1 ✓",
        alt="CronVault: exactly-once job runs, 9 RBAC permissions, 60 second crash recovery. Java 21, Spring Boot 3, Redis and Lua, MySQL."),
}

if __name__ == "__main__":
    for fn, p in PROJECTS.items():
        svg = build(p)
        (g.OUT / fn).write_text(svg, encoding="utf-8")
        print(fn, len(svg), "bytes")
