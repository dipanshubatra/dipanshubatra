#!/usr/bin/env python3
"""Projects v5: compact doodle cards (1000x340). Tilted browser window + marker title + tagline note + 3 metric
stickers + stack pill + LIVE stamp. One-shot animation (~3.5s, then stays), only the green dot blinks.
Outputs assets/ui/card-novamart.svg, card-cronvault.svg.  Run from repo root: python3 scripts/gen_project_cards.py"""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "ui"
INK, PAPER, CREAM = "#14120f", "#fbf6e9", "#f5f1e6"
YEL, LIME, PINK, BLUE, ORG = "#ffd23f", "#b5f23d", "#ff7eb6", "#6cb8ff", "#ff9f43"
RED = "#e5383b"
CLS = ' class="dot"'
W, H = 1000, 340

CSS = """
text{font-family:'Inter','Segoe UI',Helvetica,Arial,sans-serif}
.m{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace}
.a{animation-fill-mode:both;animation-duration:.7s;animation-timing-function:cubic-bezier(.2,.9,.3,1.1);transform-box:fill-box;transform-origin:center}
@keyframes drop{0%{opacity:0;transform:translateY(-46px) scale(1.04)}60%{opacity:1;transform:translateY(7px)}80%{transform:translateY(-3px)}100%{opacity:1;transform:none}}
@keyframes slam{0%{opacity:0;transform:scale(2.3) rotate(-9deg)}55%{opacity:1;transform:scale(.9)}78%{transform:scale(1.07)}100%{opacity:1;transform:none}}
@keyframes fade{from{opacity:0;transform:translateY(9px)}to{opacity:1;transform:none}}
@keyframes swipe{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes blink{0%,100%{opacity:1}50%{opacity:.2}}
@keyframes cur{0%{opacity:0;transform:translate(70px,-60px)}30%{opacity:1}75%{transform:translate(0,0)}85%{transform:translate(0,0) scale(.8)}100%{opacity:1;transform:translate(0,0)}}
@keyframes rip{0%{opacity:0;transform:scale(.2)}20%{opacity:.7}100%{opacity:0;transform:scale(1)}}
.swipe{transform-origin:0 50%;animation-name:swipe;animation-duration:.55s;animation-timing-function:ease-out}
.dr{animation-name:draw;animation-duration:.8s;animation-timing-function:ease-out;animation-fill-mode:both}
.dot{animation:blink 1.4s ease-in-out infinite}
"""

def delay(s):
    return f"animation-delay:{s}s"

def b64(name):
    return "data:image/webp;base64," + base64.b64encode((ROOT / "assets" / "shots" / name).read_bytes()).decode()

def sticker(x, y, w, h, big, label, col, rot, dl):
    return (f'<g transform="translate({x+w/2} {y+h/2}) rotate({rot})"><g class="a" style="animation-name:slam;{delay(dl)}">'
            f'<rect x="{-w/2+4}" y="{-h/2+5}" width="{w}" height="{h}" rx="12" fill="{INK}"/>'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="12" fill="{col}" stroke="{INK}" stroke-width="3"/>'
            f'<text x="0" y="4" text-anchor="middle" font-size="30" font-weight="900" letter-spacing="-1" fill="{INK}">{big}</text>'
            f'<text class="m" x="0" y="{h/2-9}" text-anchor="middle" font-size="9.5" font-weight="800" letter-spacing="1" fill="{INK}" fill-opacity=".8">{label}</text>'
            f'</g></g>')

def mock_cron(wx, wy, ww, wh):
    ix, iy = wx + 3, wy + 34
    rows = [("send-invoices", "*/5 * * * *", "DONE", LIME), ("sync-orders", "0 * * * *", "RUNNING", BLUE),
            ("nightly-backup", "0 2 * * *", "LOCKED", PINK), ("email-digest", "30 8 * * 1", "QUEUED", ORG)]
    s = [f'<rect x="{ix}" y="{iy}" width="{ww-6}" height="{wh-37}" fill="#0b0d12"/>',
         f'<g class="a" style="animation-name:fade;{delay(1.0)}">'
         f'<rect x="{ix+14}" y="{iy+14}" width="14" height="14" rx="3" fill="none" stroke="{LIME}" stroke-width="2.5" transform="rotate(45 {ix+21} {iy+21})"/>'
         f'<text x="{ix+38}" y="{iy+27}" font-size="15" font-weight="800" fill="#fff">CronVault</text>'
         f'<rect x="{ix+ww-150}" y="{iy+11}" width="56" height="22" rx="11" fill="none" stroke="#fff" stroke-width="1.5"/>'
         f'<text x="{ix+ww-122}" y="{iy+26}" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">Login</text>'
         f'<rect x="{ix+ww-88}" y="{iy+11}" width="68" height="22" rx="11" fill="{LIME}"/>'
         f'<text x="{ix+ww-54}" y="{iy+26}" text-anchor="middle" font-size="11" font-weight="800" fill="{INK}">Signup</text></g>']
    for i, (n, cx, st, col) in enumerate(rows):
        ry = iy + 48 + i * 40
        s.append(f'<g class="a" style="animation-name:fade;{delay(1.2 + i * .25)}">'
                 f'<rect x="{ix+14}" y="{ry}" width="{ww-34}" height="32" rx="8" fill="#171a22" stroke="#262b36" stroke-width="1.5"/>'
                 f'<text class="m" x="{ix+28}" y="{ry+21}" font-size="12.5" font-weight="700" fill="#e8e8e8">{n}</text>'
                 f'<text class="m" x="{ix+ww-250}" y="{ry+21}" font-size="11.5" fill="#8b93a5">{cx}</text>'
                 f'<rect x="{ix+ww-130}" y="{ry+6}" width="84" height="20" rx="10" fill="{col}"/>'
                 f'<text x="{ix+ww-88}" y="{ry+20}" text-anchor="middle" font-size="10.5" font-weight="900" letter-spacing=".8" fill="{INK}"'
                 f'{CLS if st == "RUNNING" else ""}>{st}</text></g>')
    return "".join(s)

def build(p):
    mirror = p["mirror"]
    wx, wy, ww, wh = (440 if mirror else 34), 50, 526, 250
    cx0 = 34 if mirror else 592        # text column x
    tilt = 2 if mirror else -2
    ac = p["accent"]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{p["alt"]}">',
         f'<defs><clipPath id="wc"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14"/></clipPath></defs><style>{CSS}</style>']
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
        o.append(f'<image href="{b64(p["shot"])}" x="{wx}" y="{wy+34}" width="{ww}" height="{wh-34}" preserveAspectRatio="xMidYMin slice"/>')
    else:
        o.append(mock_cron(wx, wy, ww, wh))
    o.append('</g>')
    o.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14" fill="none" stroke="{INK}" stroke-width="3.5"/></g></g>')
    # tape on window
    o.append(f'<g transform="translate({wx+ww/2-40} {wy-10}) rotate({-4 if mirror else 4})"><g class="a" style="animation-name:fade;{delay(.7)}">'
             f'<rect width="84" height="22" fill="{YEL}" fill-opacity=".92" stroke="{INK}" stroke-width="1.5"/></g></g>')
    # cursor + ripple
    tx, ty = p["click"]
    o.append(f'<g transform="translate({tx} {ty})"><circle class="a" r="26" fill="none" stroke="{LIME}" stroke-width="3" style="animation-name:rip;animation-duration:.7s;{delay(3.1)}"/>'
             f'<g class="a" style="animation-name:cur;animation-duration:.9s;animation-timing-function:ease-out;{delay(2.3)}">'
             f'<path d="M0 0 L0 18 L4.8 13.8 L8 21 L10.8 19.8 L7.6 12.8 L14 12.8 Z" fill="#fff" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/></g></g>')
    # text column
    o.append(f'<g transform="translate({cx0} 34) rotate(-3)"><g class="a" style="animation-name:fade;{delay(.4)}">'
             f'<rect x="0" y="0" width="150" height="24" rx="12" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>'
             f'<text class="m" x="75" y="16.5" text-anchor="middle" font-size="11" font-weight="800" letter-spacing="1.2" fill="{INK}">{p["tag"]}</text></g></g>')
    o.append(f'<g transform="rotate(-1.5 {cx0+160} 104)"><rect class="a swipe" x="{cx0-8}" y="72" width="{p["tl"]+22}" height="58" rx="6" fill="{ac}" stroke="{INK}" stroke-width="3" style="{delay(.7)}"/>'
             f'<text class="a" x="{cx0+3}" y="119" font-size="48" font-weight="900" letter-spacing="-1" fill="{INK}" textLength="{p["tl"]}" lengthAdjust="spacingAndGlyphs" style="animation-name:fade;{delay(1.0)}">{p["name"]}</text></g>')
    o.append(f'<g transform="translate({cx0} 150) rotate(1)"><g class="a" style="animation-name:fade;{delay(1.3)}">'
             f'<rect x="4" y="5" width="372" height="40" rx="6" fill="{INK}"/><rect width="372" height="40" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="2.5"/>'
             f'<text x="14" y="25.5" font-size="14.5" font-weight="700" fill="{INK}">{p["tagline"]}</text></g></g>')
    for i, (big, lab, col) in enumerate(p["metrics"]):
        o.append(sticker(cx0 + i * 128, 206, 118, 58, big, lab, col, (-3, 2, -2)[i], 1.6 + i * .25))
    o.append(f'<g class="a" style="animation-name:fade;{delay(2.3)}"><rect x="{cx0}" y="284" width="372" height="30" rx="15" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>'
             f'<text class="m" x="{cx0+186}" y="303" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}">{p["stack"]}</text></g>')
    # doodles (draw once)
    sx = cx0 + 330 if not mirror else cx0 + 322
    o.append(f'<path class="dr" d="M{sx} 30 l6 14 l15 2 l-11 10 l3 15 l-13 -8 l-13 8 l3 -15 l-11 -10 l15 -2 z" fill="none" stroke="{ac}" stroke-width="3" stroke-linejoin="round" stroke-dasharray="130" stroke-dashoffset="130" style="{delay(1.0)}"/>')
    # stamp
    stx = wx + ww - 70 if not mirror else wx + 40
    o.append(f'<g transform="translate({stx} {wy-4}) rotate({-10 if not mirror else 10})"><g class="a" style="animation-name:slam;{delay(3.0)}">'
             f'<rect x="-52" y="-20" width="104" height="40" rx="9" fill="{PAPER}" stroke="{RED}" stroke-width="4"/>'
             f'<circle class="dot" cx="-30" cy="0" r="6" fill="#27c93f"/>'
             f'<text x="8" y="8" text-anchor="middle" font-size="22" font-weight="900" letter-spacing="2" fill="{RED}">LIVE</text></g></g>')
    o.append('</svg>')
    return "".join(o)

PROJECTS = {
    "card-novamart.svg": dict(
        mirror=False, accent=YEL, shot="novamart.webp", url="martnova.vercel.app", name="NOVAMART", tl=300,
        tag="01 · FEATURED", tagline="e-commerce that never double-charges you.",
        metrics=[("0%", "ERROR RATE", LIME), ("182ms", "AVG LATENCY", YEL), ("326ms", "P95 LATENCY", PINK)],
        stack="Java 17 · Spring Boot 3 · Redis · PostgreSQL", click=(130, 262),
        alt="NovaMart: 0% error rate, 182ms average and 326ms P95 latency, zero double-charges. Java 17, Spring Boot 3, Redis, PostgreSQL."),
    "card-cronvault.svg": dict(
        mirror=True, accent=LIME, shot=None, url="cron-vaul-frontend.vercel.app", name="CRONVAULT", tl=330,
        tag="02 · FEATURED", tagline="a scheduler that runs every job exactly once.",
        metrics=[("1x", "EXACTLY-ONCE", LIME), ("9", "RBAC PERMS", YEL), ("60s", "CRASH RECOVERY", PINK)],
        stack="Java 21 · Spring Boot 3 · Redis+Lua · MySQL", click=(760, 200),
        alt="CronVault: exactly-once job runs, 9 RBAC permissions, 60 second crash recovery. Java 21, Spring Boot 3, Redis and Lua, MySQL."),
}

if __name__ == "__main__":
    for fn, p in PROJECTS.items():
        svg = build(p)
        (OUT / fn).write_text(svg, encoding="utf-8")
        print(fn, len(svg), "bytes")
