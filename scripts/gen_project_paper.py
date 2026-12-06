#!/usr/bin/env python3
"""Projects v9: 'crumpled paper opens'. A crumpled paper ball wobbles, pops open and unfolds into a notebook sheet
(creases stay faintly), then the project content lands on it. Loops every 13s (hold ~9s, then it crumples away).
Few animated parts, only opacity/transform. Outputs assets/ui/paper-novamart.svg, paper-cronvault.svg.
Run from repo root: python3 scripts/gen_project_paper.py"""
import math, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_project_cards as g

INK, PAPER, RED = g.INK, g.PAPER, g.RED
YEL, LIME, PINK, BLUE, ORG = g.YEL, g.LIME, g.PINK, g.BLUE, g.ORG
W, H, T = 1000, 330, 13.0
CX, CY = 500, 165

def pct(t):
    return f"{t / T * 100:.3f}"

def kf(name, t_in, d, frm, to, over=None):
    a, b, o1, o2 = pct(t_in), pct(t_in + d), pct(12.0), pct(12.6)
    mid = f"{pct(t_in + d * .65)}%{{opacity:1;transform:{over}}}" if over else ""
    return (f"@keyframes {name}{{0%,{a}%{{opacity:0;transform:{frm}}}{mid}{b}%{{opacity:1;transform:{to}}}"
            f"{o1}%{{opacity:1;transform:{to}}}{o2}%,100%{{opacity:0;transform:{to}}}}}")

BASE_CSS = f"""
text{{font-family:'Inter','Segoe UI',Helvetica,Arial,sans-serif}}
.m{{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace}}
.e{{transform-box:fill-box;transform-origin:center;animation-duration:{T}s;animation-iteration-count:infinite;animation-timing-function:ease-out;animation-fill-mode:both}}
.sw{{transform-origin:0 50%}}
.vb{{transform-box:view-box;transform-origin:{CX}px {CY}px;animation-duration:{T}s;animation-iteration-count:infinite;animation-fill-mode:both}}
@keyframes blink{{0%,100%{{opacity:1}}50%{{opacity:.2}}}}
.dot{{animation:blink 1.4s ease-in-out infinite}}
"""

def core_css():
    s = BASE_CSS
    # crumpled ball: pop, wobble, squash, burst open
    s += (f"@keyframes ball{{0%{{opacity:0;transform:scale(.3)}}{pct(.35)}%{{opacity:1;transform:scale(1)}}"
          f"{pct(.55)}%{{transform:rotate(-9deg) scale(1)}}{pct(.75)}%{{transform:rotate(8deg) scale(1)}}"
          f"{pct(.9)}%{{transform:rotate(-6deg) scale(1)}}{pct(1.05)}%{{opacity:1;transform:rotate(0) scale(.9)}}"
          f"{pct(1.6)}%{{opacity:0;transform:scale(1.35)}}100%{{opacity:0;transform:scale(1.35)}}}}")
    # sheet unfolds from the ball size, overshoots, settles with a small tilt, then crumples away
    s += (f"@keyframes sheet{{0%,{pct(1.0)}%{{opacity:0;transform:scale(.2) rotate(-30deg)}}"
          f"{pct(1.05)}%{{opacity:1;transform:scale(.22) rotate(-30deg)}}{pct(1.95)}%{{opacity:1;transform:scale(1.05) rotate(2deg)}}"
          f"{pct(2.4)}%{{opacity:1;transform:scale(1) rotate(-.8deg)}}{pct(12.0)}%{{opacity:1;transform:scale(1) rotate(-.8deg)}}"
          f"{pct(12.7)}%,100%{{opacity:0;transform:scale(.2) rotate(35deg)}}}}")
    s += (f"@keyframes crease{{0%,{pct(1.0)}%{{opacity:0}}{pct(1.05)}%{{opacity:.95}}{pct(2.7)}%{{opacity:.14}}"
          f"{pct(12.0)}%{{opacity:.14}}{pct(12.7)}%,100%{{opacity:.95}}}}")
    return s

def ball_svg(rng):
    n = 13
    outer, inner = [], []
    for i in range(n):
        a = 2 * math.pi * i / n + rng.uniform(-.14, .14)
        r = 66 + rng.uniform(-17, 13)
        outer.append((r * math.cos(a), r * math.sin(a)))
        a2 = a + rng.uniform(-.25, .25)
        r2 = r * rng.uniform(.38, .62)
        inner.append((r2 * math.cos(a2), r2 * math.sin(a2)))
    pal = ["#f4eedd", "#e6dec7", "#fffaf0", "#d3c9ac", "#ece4cd", "#f9f3e2", "#dcd3b8"]
    out = [f'<ellipse cx="6" cy="74" rx="58" ry="10" fill="{INK}" fill-opacity=".28"/>']
    def tri(a, b, c):
        out.append(f'<polygon points="{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f}" fill="{rng.choice(pal)}" stroke="#8d835f" stroke-width="1.4" stroke-linejoin="round"/>')
    hub = (rng.uniform(-6, 6), rng.uniform(-6, 6))
    for i in range(n):
        j = (i + 1) % n
        tri(outer[i], outer[j], inner[i] if rng.random() < .5 else inner[j])
        tri(outer[j] if True else outer[i], inner[i], inner[j])
        tri(hub, inner[i], inner[j])
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in outer)
    out.append(f'<polygon points="{poly}" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"/>')
    return f'<g transform="translate({CX} {CY})">{"".join(out)}</g>'

def creases(rng, x0, y0, w, h, cols=10, rows=3):
    grid = []
    for j in range(rows + 1):
        row = []
        for i in range(cols + 1):
            px, py = x0 + w * i / cols, y0 + h * j / rows
            if 0 < i < cols:
                px += rng.uniform(-18, 18)
            if 0 < j < rows:
                py += rng.uniform(-20, 20)
            row.append((px, py))
        grid.append(row)
    fills = [("#000", .06), ("#fff", .45), ("#000", .03), ("#7a6a3a", .09), ("#fff", .25)]
    out = []
    for j in range(rows):
        for i in range(cols):
            a, b, c, d = grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]
            tris = [(a, b, c), (a, c, d)] if rng.random() < .5 else [(a, b, d), (b, c, d)]
            for t in tris:
                col, op = rng.choice(fills)
                pts = " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in t)
                out.append(f'<polygon points="{pts}" fill="{col}" fill-opacity="{op}" stroke="#8d835f" stroke-width="1" stroke-opacity=".5" stroke-linejoin="round"/>')
    return "".join(out)

def msticker(x, y, w, h, big, label, col):
    return (f'<rect x="{x+4}" y="{y+5}" width="{w}" height="{h}" rx="12" fill="{INK}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{col}" stroke="{INK}" stroke-width="3"/>'
            f'<text x="{x+w/2}" y="{y+34}" text-anchor="middle" font-size="30" font-weight="900" letter-spacing="-1" fill="{INK}">{big}</text>'
            f'<text class="m" x="{x+w/2}" y="{y+h-9}" text-anchor="middle" font-size="9.5" font-weight="800" letter-spacing="1" fill="{INK}" fill-opacity=".8">{label}</text>')

def mock(wx, wy, ww, wh):
    ix, iy = wx + 3, wy + 34
    rows = [("send-invoices", "*/5 * * * *", "DONE", LIME), ("sync-orders", "0 * * * *", "RUNNING", BLUE),
            ("nightly-backup", "0 2 * * *", "LOCKED", PINK), ("email-digest", "30 8 * * 1", "QUEUED", ORG)]
    s = [f'<rect x="{ix}" y="{iy}" width="{ww-6}" height="{wh-37}" fill="#0b0d12"/>',
         f'<rect x="{ix+14}" y="{iy+13}" width="14" height="14" rx="3" fill="none" stroke="{LIME}" stroke-width="2.5" transform="rotate(45 {ix+21} {iy+20})"/>',
         f'<text x="{ix+38}" y="{iy+26}" font-size="15" font-weight="800" fill="#fff">CronVault</text>',
         f'<rect x="{ix+ww-150}" y="{iy+10}" width="56" height="22" rx="11" fill="none" stroke="#fff" stroke-width="1.5"/>',
         f'<text x="{ix+ww-122}" y="{iy+25}" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">Login</text>',
         f'<rect x="{ix+ww-88}" y="{iy+10}" width="68" height="22" rx="11" fill="{LIME}"/>',
         f'<text x="{ix+ww-54}" y="{iy+25}" text-anchor="middle" font-size="11" font-weight="800" fill="{INK}">Signup</text>']
    for i, (n, cx, st, col) in enumerate(rows):
        ry = iy + 44 + i * 35
        s.append(f'<rect x="{ix+14}" y="{ry}" width="{ww-34}" height="28" rx="8" fill="#171a22" stroke="#262b36" stroke-width="1.5"/>'
                 f'<text class="m" x="{ix+28}" y="{ry+19}" font-size="12" font-weight="700" fill="#e8e8e8">{n}</text>'
                 f'<text class="m" x="{ix+ww-246}" y="{ry+19}" font-size="11" fill="#8b93a5">{cx}</text>'
                 f'<rect x="{ix+ww-124}" y="{ry+5}" width="80" height="18" rx="9" fill="{col}"/>'
                 f'<text x="{ix+ww-84}" y="{ry+18}" text-anchor="middle" font-size="10" font-weight="900" letter-spacing=".8" fill="{INK}"{" class=\"dot\"" if st == "RUNNING" else ""}>{st}</text>')
    return "".join(s)

def build(p):
    rng = random.Random(p["seed"])
    mirror = p["mirror"]
    ac = p["accent"]
    wx, wy, ww, wh = (478 if mirror else 56), 50, 466, 232
    cx0 = 56 if mirror else 562
    kfs, els = [], []
    def E(name, t_in, d, frm, to, inner, over=None, cls="e"):
        kfs.append(kf(name, t_in, d, frm, to, over))
        els.append(f'<g class="{cls}" style="animation-name:{name}">{inner}</g>')
    # ---- sheet content ----
    win = (f'<rect x="{wx+9}" y="{wy+9}" width="{ww}" height="{wh}" rx="14" fill="{ac}"/>'
           f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14" fill="#0b0d12" stroke="{INK}" stroke-width="3.5"/>'
           f'<g clip-path="url(#wc)"><rect x="{wx}" y="{wy}" width="{ww}" height="34" fill="{PAPER}"/>')
    for i, col in enumerate(("#ff5f56", "#ffbd2e", "#27c93f")):
        win += f'<circle cx="{wx+20+i*20}" cy="{wy+17}" r="6" fill="{col}" stroke="{INK}" stroke-width="1.8"/>'
    win += (f'<rect x="{wx+86}" y="{wy+7}" width="{ww-190}" height="20" rx="10" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
            f'<text class="m" x="{wx+102}" y="{wy+21}" font-size="11.5" font-weight="700" fill="{INK}">{p["url"]}</text>'
            f'<circle class="dot" cx="{wx+ww-82}" cy="{wy+17}" r="5" fill="#27c93f"/>'
            f'<text x="{wx+ww-70}" y="{wy+22}" font-size="13" font-weight="900" letter-spacing="1.5" fill="{RED}">LIVE</text>')
    if p["shot"]:
        win += f'<image href="{g.b64(p["shot"])}" x="{wx}" y="{wy+34}" width="{ww}" height="{wh-34}" preserveAspectRatio="xMidYMin slice"/>'
    else:
        win += mock(wx, wy, ww, wh)
    win += f'</g><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14" fill="none" stroke="{INK}" stroke-width="3.5"/>'
    E("kwin", 2.1, .65, "translateY(-36px) scale(1.04)", "translateY(0)", f'<g transform="rotate({1 if mirror else -1} {wx+ww/2} {wy+wh/2})">{win}</g>', over="translateY(6px)")
    E("ktag", 2.3, .4, "translateY(8px)", "translateY(0)",
      f'<rect x="{cx0}" y="38" width="150" height="24" rx="12" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>'
      f'<text class="m" x="{cx0+75}" y="54.5" text-anchor="middle" font-size="11" font-weight="800" letter-spacing="1.2" fill="{INK}">{p["tag"]}</text>')
    E("ksw", 2.5, .5, "scaleX(0)", "scaleX(1)",
      f'<rect x="{cx0}" y="74" width="{p["tl"]+24}" height="56" rx="6" fill="{ac}" stroke="{INK}" stroke-width="3"/>', cls="e sw")
    E("kname", 2.8, .45, "translateY(8px)", "translateY(0)",
      f'<text x="{cx0+12}" y="120" font-size="46" font-weight="900" letter-spacing="-1" fill="{INK}" textLength="{p["tl"]}" lengthAdjust="spacingAndGlyphs">{p["name"]}</text>')
    E("ktl", 3.0, .45, "translateY(8px)", "translateY(0)",
      f'<text x="{cx0+2}" y="160" font-size="15.5" font-weight="700" fill="{INK}">{p["tagline"]}</text>'
      f'<path d="M{cx0+2} 169 q10 -7 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0" fill="none" stroke="{ac}" stroke-width="3.2" stroke-linecap="round"/>')
    for i, (big, lab, col) in enumerate(p["metrics"]):
        E(f"km{i}", 3.25 + i * .2, .5, "scale(2) rotate(-8deg)", "scale(1) rotate(0)", msticker(cx0 + i * 136, 188, 124, 58, big, lab, col), over="scale(.93)")
    E("kstack", 4.1, .4, "translateY(8px)", "translateY(0)",
      f'<rect x="{cx0}" y="262" width="396" height="28" rx="14" fill="{INK}"/>'
      f'<text class="m" x="{cx0+198}" y="280.5" text-anchor="middle" font-size="12" font-weight="700" fill="#f1ede2">{p["stack"]}</text>')
    sx = wx + ww - 4 if not mirror else wx - 16
    sy = wy + wh - 30 if not mirror else wy + 92
    E("kseal", 4.4, .5, "scale(2.2) rotate(-12deg)", "scale(1) rotate(0)",
      f'<g transform="translate({sx} {sy}) rotate({-10 if not mirror else 10})"><circle cx="4" cy="5" r="38" fill="{INK}"/><circle r="38" fill="{p["seal_col"]}" stroke="{INK}" stroke-width="3"/>'
      f'<circle r="31" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="3 4"/>'
      f'<text y="3" text-anchor="middle" font-size="{p["seal_size"]}" font-weight="900" letter-spacing="-1" fill="{INK}">{p["seal_big"]}</text>'
      f'<text class="m" y="15" text-anchor="middle" font-size="7.5" font-weight="800" letter-spacing=".8" fill="{INK}">{p["seal1"]}</text>'
      f'<text class="m" y="24" text-anchor="middle" font-size="7.5" font-weight="800" letter-spacing=".8" fill="{INK}">{p["seal2"]}</text></g>', over="scale(.9)")
    # ---- sheet (paper) ----
    ruled = "".join(f'<line x1="16" x2="984" y1="{y}" y2="{y}" stroke="#cfe0ee" stroke-width="1.3"/>' for y in range(46, 310, 26))
    paper = (f'<rect x="24" y="24" width="968" height="298" rx="6" fill="{INK}"/>'
             f'<rect x="16" y="16" width="968" height="298" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="3.5"/>'
             f'<g clip-path="url(#sc)">{ruled}<line x1="40" x2="40" y1="16" y2="314" stroke="#f0a1a1" stroke-width="2"/></g>')
    tape = "".join(f'<g transform="translate({tx} {ty}) rotate({rot})"><rect width="86" height="24" fill="{YEL}" fill-opacity=".9" stroke="{INK}" stroke-width="1.6"/></g>'
                   for tx, ty, rot in ((-6, 22, -38), (912, 18, 36)))
    cre = f'<g class="e" style="animation-name:kcre;animation-timing-function:linear" clip-path="url(#sc)">{creases(rng, 16, 16, 968, 298)}</g>'
    css = core_css() + "".join(kfs) + "@keyframes kcre{0%{opacity:0}}"  # placeholder replaced below
    css = core_css().replace("@keyframes crease", "@keyframes kcre") + "".join(kfs)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{p["alt"]}">',
         f'<defs><clipPath id="wc"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14"/></clipPath>'
         f'<clipPath id="sc"><rect x="16" y="16" width="968" height="298" rx="6"/></clipPath></defs><style>{css}</style>',
         f'<g class="vb" style="animation-name:ball">{ball_svg(rng)}</g>',
         f'<g class="vb" style="animation-name:sheet">{paper}{"".join(els)}{cre}{tape}</g>',
         '</svg>']
    return "".join(o)

PROJECTS = {
    "paper-novamart.svg": dict(
        seed=11, mirror=False, accent=YEL, shot="novamart.webp", url="martnova.vercel.app", name="NOVAMART", tl=300,
        tag="01 · FEATURED", tagline="e-commerce that never double-charges you.",
        metrics=[("0%", "ERROR RATE", LIME), ("182ms", "AVG LATENCY", YEL), ("326ms", "P95 LATENCY", PINK)],
        stack="Java 17 · Spring Boot 3 · Redis · PostgreSQL",
        seal_col=PINK, seal_big="5,250+", seal_size=16, seal1="CONCURRENT", seal2="REQUESTS",
        alt="NovaMart: 0% error rate, 182ms average and 326ms P95 latency, zero double-charges, 5,250+ concurrent requests. Java 17, Spring Boot 3, Redis, PostgreSQL."),
    "paper-cronvault.svg": dict(
        seed=23, mirror=True, accent=LIME, shot=None, url="cron-vaul-frontend.vercel.app", name="CRONVAULT", tl=330,
        tag="02 · FEATURED", tagline="a scheduler that runs every job exactly once.",
        metrics=[("1x", "EXACTLY-ONCE", LIME), ("9", "RBAC PERMS", YEL), ("60s", "CRASH RECOVERY", PINK)],
        stack="Java 21 · Spring Boot 3 · Redis+Lua · MySQL",
        seal_col=YEL, seal_big="0", seal_size=32, seal1="DUPLICATE", seal2="RUNS",
        alt="CronVault: exactly-once job runs, 9 RBAC permissions, 60 second crash recovery, zero duplicate runs. Java 21, Spring Boot 3, Redis and Lua, MySQL."),
}

if __name__ == "__main__":
    for fn, p in PROJECTS.items():
        svg = build(p)
        (g.OUT / fn).write_text(svg, encoding="utf-8")
        print(fn, len(svg), "bytes")
