#!/usr/bin/env python3
"""Projects v13 'comic spread': 3 slanted panels per project -> problem (shocked face + bubble + SFX) / hero (speed lines,
3D title, die-cut site sticker, burst) / proof (big stats + stack caption). Transform/opacity only, loop 11s.
Outputs assets/ui/comic-novamart.svg, comic-cronvault.svg.   Run: python3 scripts/gen_project_comic.py"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_project_cards as g

INK, PAPER, RED, CREAM = g.INK, g.PAPER, g.RED, g.CREAM
YEL, LIME, PINK, BLUE, ORG = g.YEL, g.LIME, g.PINK, g.BLUE, g.ORG
W, H, T = 1000, 340, 11.0
PA = [(20, 20), (330, 20), (316, 320), (6, 320)]
PB = [(346, 20), (676, 20), (662, 320), (332, 320)]
PC = [(692, 20), (980, 20), (966, 320), (678, 320)]

def pct(t):
    return f"{t / T * 100:.3f}"

def pts(p):
    return " ".join(f"{x},{y}" for x, y in p)

def burst(cx, cy, r1, r2, n=11, rot=0):
    out = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n + rot
        out.append(f"{cx + r*math.cos(a):.1f},{cy + r*math.sin(a):.1f}")
    return " ".join(out)

class KF:
    def __init__(self):
        self.css, self.n = [], 0
    def mk(self, t, d, frm, over=None):
        self.n += 1
        k = f"c{self.n}"
        a, b = pct(t), pct(t + d)
        mid = f"{pct(t + d * .7)}%{{opacity:1;transform:{over}}}" if over else ""
        self.css.append(f"@keyframes {k}{{0%,{a}%{{opacity:0;transform:{frm}}}{mid}{b}%,100%{{opacity:1;transform:none}}}}")
        return k

def face(cx, cy, r):
    return (f'<g transform="translate({cx} {cy})"><circle r="{r}" fill="{CREAM}" stroke="{INK}" stroke-width="3.5"/>'
            f'<circle cx="{-r*.36:.1f}" cy="{-r*.12:.1f}" r="{r*.24:.1f}" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
            f'<circle cx="{r*.36:.1f}" cy="{-r*.12:.1f}" r="{r*.24:.1f}" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
            f'<circle cx="{-r*.33:.1f}" cy="{-r*.1:.1f}" r="{r*.08:.1f}" fill="{INK}"/><circle cx="{r*.39:.1f}" cy="{-r*.1:.1f}" r="{r*.08:.1f}" fill="{INK}"/>'
            f'<path d="M{-r*.65:.1f} {-r*.55:.1f} L{-r*.15:.1f} {-r*.42:.1f} M{r*.65:.1f} {-r*.55:.1f} L{r*.15:.1f} {-r*.42:.1f}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="{r*.45:.1f}" rx="{r*.26:.1f}" ry="{r*.34:.1f}" fill="{INK}"/>'
            f'<ellipse cx="0" cy="{r*.6:.1f}" rx="{r*.15:.1f}" ry="{r*.14:.1f}" fill="{PINK}"/>'
            f'<path d="M{r*.95:.1f} {-r*.5:.1f} q9 14 0 22 q-9 -8 0 -22z" fill="{BLUE}" stroke="{INK}" stroke-width="2"/></g>')

def bubble(x, y, w, h, tx, ty, lines, size=14.5):
    d = (f"M{x+14} {y} H{x+w-14} Q{x+w} {y} {x+w} {y+14} V{y+h-14} Q{x+w} {y+h} {x+w-14} {y+h} H{x+46} L{tx} {ty} L{x+26} {y+h} "
         f"H{x+14} Q{x} {y+h} {x} {y+h-14} V{y+14} Q{x} {y} {x+14} {y} Z")
    t = "".join(f'<text x="{x+w/2}" y="{y+26+i*(size+5)}" text-anchor="middle" font-size="{size}" font-weight="900" fill="{INK}">{ln}</text>' for i, ln in enumerate(lines))
    return f'<path d="{d}" transform="translate(4 5)" fill="{INK}"/><path d="{d}" fill="{CREAM}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>{t}'

def sfx(x, y, txt, rot, col, size=30):
    return (f'<text class="sfx" x="{x}" y="{y}" font-size="{size}" fill="{col}" stroke="{INK}" stroke-width="6" paint-order="stroke" stroke-linejoin="round" '
            f'transform="rotate({rot} {x} {y})">{txt}</text>')

def mini_mock(x, y, w, h):
    iy = y + 32
    rows = [("send-invoices", "DONE", LIME), ("sync-orders", "RUNNING", BLUE), ("email-digest", "QUEUED", ORG)]
    s = [f'<rect x="{x}" y="{iy}" width="{w}" height="{h-32}" fill="#0b0d12"/>',
         f'<text x="{x+12}" y="{iy+20}" font-size="12.5" font-weight="800" fill="#fff">CronVault</text>',
         f'<rect x="{x+w-70}" y="{iy+6}" width="58" height="19" rx="9.5" fill="{LIME}"/><text x="{x+w-41}" y="{iy+19}" text-anchor="middle" font-size="9.5" font-weight="800" fill="{INK}">Signup</text>']
    for i, (n, st, col) in enumerate(rows):
        ry = iy + 32 + i * 25
        s.append(f'<rect x="{x+10}" y="{ry}" width="{w-20}" height="21" rx="6" fill="#171a22" stroke="#262b36" stroke-width="1.2"/>'
                 f'<text class="m" x="{x+20}" y="{ry+14.5}" font-size="9.5" font-weight="700" fill="#e8e8e8">{n}</text>'
                 f'<rect x="{x+w-88}" y="{ry+3}" width="70" height="15" rx="7.5" fill="{col}"/>'
                 f'<text x="{x+w-53}" y="{ry+14}" text-anchor="middle" font-size="8.5" font-weight="900" letter-spacing=".6" fill="{INK}">{st}</text>')
    return "".join(s)

def build(p):
    K = KF()
    ac = p["accent"]
    defs = (f'<clipPath id="cA"><polygon points="{pts(PA)}"/></clipPath><clipPath id="cB"><polygon points="{pts(PB)}"/></clipPath>'
            f'<clipPath id="cC"><polygon points="{pts(PC)}"/></clipPath><clipPath id="wc"><rect x="396" y="150" width="236" height="138" rx="12"/></clipPath>'
            f'<pattern id="ht" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="4.5" cy="4.5" r="2" fill="{INK}" fill-opacity=".22"/></pattern>')
    def panel(pp, cid, col, kname, inner, tx):
        return (f'<g class="an" style="animation-name:{kname}"><polygon points="{pts(pp)}" fill="{col}"/>'
                f'<g clip-path="url(#{cid})">{inner}</g><polygon points="{pts(pp)}" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></g>')
    def an(k, inner, style=""):
        return f'<g class="an" style="animation-name:{k};{style}">{inner}</g>'
    # ---------- panel A: the problem ----------
    a = f'<rect x="0" y="190" width="190" height="140" fill="url(#ht)"/>'
    a += f'<rect x="30" y="32" width="{p["capw"]}" height="26" fill="{YEL}" stroke="{INK}" stroke-width="3"/><text class="m" x="{30+p["capw"]/2}" y="49.5" text-anchor="middle" font-size="11" font-weight="800" fill="{INK}">{p["cap"]}</text>'
    a += face(84, 118, 34)
    a += an(K.mk(.85, .4, "scale(.3)", "scale(1.06)"), bubble(128, 78, 178, 70, 112, 118, p["bubble"]))
    if p["kind"] == "nova":
        a += (f'<rect x="72" y="244" width="204" height="52" rx="14" fill="{LIME}" stroke="{INK}" stroke-width="4"/>'
              f'<text x="174" y="279" text-anchor="middle" font-size="24" font-weight="900" letter-spacing="1" fill="{INK}">PAY NOW</text>'
              f'<path d="M180 196 L180 234 L170 224 M180 234 L190 224" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
              f'<path d="M150 214 l-12 -6 M156 204 l-8 -10 M208 214 l12 -6 M202 204 l8 -10" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>')
        a += an(K.mk(1.2, .4, "scale(2.2) rotate(-14deg)", "scale(.92)"), sfx(60, 206, "CLICK CLICK!", -9, PINK, 26))
    else:
        a += (f'<polygon points="{burst(222, 232, 50, 34, 11)}" fill="{ORG}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
              f'<rect x="64" y="196" width="150" height="96" rx="8" fill="#2a2e38" stroke="{INK}" stroke-width="4"/>'
              f'<rect x="76" y="210" width="126" height="16" rx="4" fill="#3b404d"/><rect x="76" y="232" width="126" height="16" rx="4" fill="#3b404d"/>'
              f'<text x="139" y="276" text-anchor="middle" font-size="22" font-weight="900" fill="{RED}">x_x</text>'
              f'<circle cx="104" cy="180" r="13" fill="{CREAM}" stroke="{INK}" stroke-width="3"/><circle cx="126" cy="170" r="17" fill="{CREAM}" stroke="{INK}" stroke-width="3"/><circle cx="152" cy="178" r="12" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>')
        a += an(K.mk(1.2, .4, "scale(2.2) rotate(-14deg)", "scale(.92)"), sfx(194, 242, "BOOM!", 8, YEL, 34))
    # ---------- panel B: the hero ----------
    spokes = "".join(f'<polygon points="504,150 {504+520*math.cos(i*math.pi/14):.0f},{150+520*math.sin(i*math.pi/14):.0f} {504+520*math.cos((i+.5)*math.pi/14):.0f},{150+520*math.sin((i+.5)*math.pi/14):.0f}" fill="#fff" fill-opacity=".34"/>' for i in range(28))
    b = spokes
    ex = "".join(f'<text x="{366+i}" y="{98+i}" font-size="52" font-weight="900" letter-spacing="-1" fill="{INK}" textLength="300" lengthAdjust="spacingAndGlyphs">{p["name"]}</text>' for i in range(1, 7))
    front = f'<text x="366" y="98" font-size="52" font-weight="900" letter-spacing="-1" fill="{CREAM}" stroke="{INK}" stroke-width="3" paint-order="stroke" stroke-linejoin="round" textLength="300" lengthAdjust="spacingAndGlyphs">{p["name"]}</text>'
    b += an(K.mk(1.3, .5, "scale(1.7) rotate(-5deg)", "scale(.96)"), ex + front)
    b += an(K.mk(1.75, .35, "translateY(8px)"), f'<text x="368" y="132" font-size="15" font-weight="900" fill="{INK}">{p["tagline"]}</text>'
            f'<path d="M368 141 q9 -7 18 0 t18 0 t18 0 t18 0 t18 0 t18 0 t18 0 t18 0 t18 0" fill="none" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/>')
    win = (f'<g transform="rotate(-3 514 219)"><rect x="387" y="141" width="254" height="156" rx="18" fill="{INK}" fill-opacity=".35" transform="translate(7 8)"/>'
           f'<rect x="387" y="141" width="254" height="156" rx="18" fill="{CREAM}" stroke="{INK}" stroke-width="3.5"/>'
           f'<rect x="396" y="150" width="236" height="138" rx="12" fill="#0b0d12"/><g clip-path="url(#wc)"><rect x="396" y="150" width="236" height="26" fill="{PAPER}"/>')
    for i, col in enumerate(("#ff5f56", "#ffbd2e", "#27c93f")):
        win += f'<circle cx="{410+i*14}" cy="163" r="4.5" fill="{col}" stroke="{INK}" stroke-width="1.4"/>'
    win += f'<rect x="456" y="154" width="120" height="18" rx="9" fill="#fff" stroke="{INK}" stroke-width="1.4"/><text class="m" x="464" y="166.5" font-size="8.5" font-weight="700" fill="{INK}">{p["udisp"]}</text>'
    win += f'<circle cx="594" cy="163" r="3.6" fill="#27c93f"/><text x="601" y="167" font-size="9.5" font-weight="900" letter-spacing="1" fill="{RED}">LIVE</text>'
    win += (f'<image href="{g.b64(p["shot"])}" x="396" y="176" width="236" height="112" preserveAspectRatio="xMinYMin slice"/>' if p["shot"]
            else mini_mock(396, 150, 236, 138))
    win += '</g></g>'
    b += an(K.mk(1.9, .55, "translateY(-30px)", "translateY(5px)"), win)
    b += an(K.mk(2.5, .45, "scale(2.2) rotate(-14deg)", "scale(.9)"),
            f'<polygon points="{burst(632, 262, 46, 33, 10, .2)}" fill="{PINK}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<text x="632" y="259" text-anchor="middle" font-size="11.5" font-weight="900" fill="{INK}">{p["bl1"]}</text>'
            f'<text x="632" y="276" text-anchor="middle" font-size="17" font-weight="900" fill="{INK}">x1 ✓</text>')
    # ---------- panel C: the proof ----------
    c = f'<rect x="990" y="20" width="0" height="0"/><rect x="760" y="0" width="240" height="120" fill="url(#ht)"/>'
    for i, (big, lab, col) in enumerate(p["metrics"]):
        y0 = 76 + i * 74
        c += an(K.mk(2.1 + i * .25, .45, "scale(1.8) rotate(-6deg)", "scale(.94)"),
                f'<text x="722" y="{y0}" font-size="44" font-weight="900" letter-spacing="-1.5" fill="{INK}">{big}</text>'
                f'<text class="m" x="724" y="{y0+16}" font-size="10.5" font-weight="800" letter-spacing="1.3" fill="{INK}" fill-opacity=".8">{lab}</text>'
                f'<path d="M722 {y0+25} q10 -6 20 0 t20 0 t20 0 t20 0 t20 0 t20 0" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>')
    c += (f'<rect x="716" y="268" width="232" height="46" fill="{CREAM}" stroke="{INK}" stroke-width="3.2"/>'
          f'<text class="m" x="728" y="287" font-size="11.5" font-weight="800" fill="{INK}">{p["stack1"]}</text>'
          f'<text class="m" x="728" y="304" font-size="11.5" font-weight="800" fill="{INK}">{p["stack2"]}</text>')
    body = (panel(PA, "cA", BLUE, K.mk(.15, .55, "translateX(-80px)", "translateX(5px)"), a, 0) +
            panel(PB, "cB", ac, K.mk(.6, .55, "translateY(-80px)", "translateY(5px)"), b, 0) +
            panel(PC, "cC", PINK, K.mk(1.0, .55, "translateX(80px)", "translateX(-5px)"), c, 0))
    K.css.append(f"@keyframes croot{{0%,{pct(9.6)}%{{opacity:1}}{pct(10.3)}%,100%{{opacity:0}}}}")
    css = ("text{font-family:'Inter','Segoe UI',Helvetica,Arial,sans-serif}.m{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace}"
           ".sfx{font-family:Impact,'Haettenschweiler','Arial Black',sans-serif;font-style:italic;letter-spacing:1px}"
           f".an{{animation-duration:{T}s;animation-iteration-count:infinite;animation-fill-mode:both;animation-timing-function:cubic-bezier(.2,.9,.3,1.1);"
           "transform-box:fill-box;transform-origin:center}" + "".join(K.css))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{p["alt"]}">'
            f'<defs>{defs}</defs><style>{css}</style><g class="an" style="animation-name:croot;animation-timing-function:linear">{body}</g></svg>')

PROJECTS = {
    "comic-novamart.svg": dict(
        kind="nova", accent=YEL, shot="novamart.webp", url="martnova.vercel.app", udisp="martnova.vercel.app", name="NOVAMART",
        cap="MEANWHILE, AT CHECKOUT…", capw=206, bubble=["wait... did it charge", "me TWICE?!"],
        tagline="charged x1. always.", bl1="CHARGED",
        metrics=[("0%", "ERROR RATE", 0), ("182ms", "AVG LATENCY", 0), ("326ms", "P95 LATENCY", 0)],
        stack1="Java 17 · Spring Boot 3", stack2="Redis · PostgreSQL",
        alt="NovaMart comic: a customer fears a double charge, NovaMart charges once. 0% error rate, 182ms average and 326ms P95 latency. Java 17, Spring Boot 3, Redis, PostgreSQL."),
    "comic-cronvault.svg": dict(
        kind="cron", accent=LIME, shot=None, url="cron-vaul-frontend.vercel.app", udisp="cron-vaul-frontend…", name="CRONVAULT",
        cap="3AM. PRODUCTION…", capw=160, bubble=["the server just", "DIED mid-job!!"],
        tagline="every job. exactly once.", bl1="FIRED",
        metrics=[("1x", "EXACTLY-ONCE", 0), ("9", "RBAC PERMS", 0), ("60s", "CRASH RECOVERY", 0)],
        stack1="Java 21 · Spring Boot 3", stack2="Redis+Lua · MySQL",
        alt="CronVault comic: the server dies mid-job, CronVault recovers in 60 seconds and runs the job exactly once. 9 RBAC permissions. Java 21, Spring Boot 3, Redis and Lua, MySQL."),
}

if __name__ == "__main__":
    for fn, p in PROJECTS.items():
        svg = build(p)
        (g.OUT / fn).write_text(svg, encoding="utf-8")
        print(fn, len(svg), "bytes")
