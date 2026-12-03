#!/usr/bin/env python3
"""Clean, compact profile visuals (static SVG, one restrained palette, no animation).
Reads cached stats via gen_analytics_sheet.load(). Writes assets/ui/c-*.svg.
Run from repo root: python3 scripts/gen_clean.py   (also run nightly by the localize workflow)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_analytics_sheet as s0

D = Path(__file__).resolve().parent.parent / "assets" / "ui"
BG, CARD, LINE = "#0d1117", "#161b22", "#30363d"
TX, MU = "#e6edf3", "#8b949e"
AC, GR, PU, OR, YE = "#58a6ff", "#3fb950", "#bc8cff", "#f0883e", "#e3b341"
SANS = "-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;")
def tw(s, size, mono=False, bold=False): return len(s) * size * (0.6 if mono else (0.6 if bold else 0.55))
def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="{SANS}">{body}</svg>\n')
def box(x, y, w, h, fill=CARD, stroke=LINE, rx=12, sw=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def t(x, y, s, size=16, fill=TX, wt=400, anchor="start", mono=False, ls=0, op=1):
    fam = f' font-family="{MONO}"' if mono else ""
    l = f' letter-spacing="{ls}"' if ls else ""
    o = f' fill-opacity="{op}"' if op != 1 else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{wt}" fill="{fill}" '
            f'text-anchor="{anchor}"{fam}{l}{o}>{esc(s)}</text>')
def chip(x, y, s, col=TX, size=13, mono=False, dot=None, h=28):
    w = round(tw(s, size, mono) + 26 + (16 if dot else 0))
    out = box(x, y, w, h, CARD, LINE, h / 2)
    tx = x + 13
    if dot:
        out += f'<circle cx="{x+18}" cy="{y+h/2}" r="4" fill="{dot}"/>'; tx = x + 31
    return out + t(tx, y + h / 2 + size * .35, s, size, col, 500, mono=mono), w
def num(v): return f"{int(str(v).replace(',', '')):,}"
def out(name, s): (D / name).write_text(s, encoding="utf-8"); print("wrote", name)

# ---------- headings, hero, buttons, about ----------
def heading(n, title):
    css = ("<style>.h{fill:#e6edf3}.l{stroke:#30363d}"
           "@media (prefers-color-scheme: light){.h{fill:#1f2328}.l{stroke:#d0d7de}}</style>")
    return svg(1000, 44, css + t(2, 30, n, 13, AC, 600, mono=True, ls=2).replace("<text ", '<text ', 1)
               + t(40, 31, title, 22, TX, 700).replace("<text ", '<text class="h" ', 1)
               + '<line class="l" x1="0" y1="42.5" x2="1000" y2="42.5" stroke-width="1"/>')

def hero():
    b = [box(.5, .5, 999, 247, CARD, LINE, 16),
         t(40, 62, "HI, I’M", 13, AC, 600, mono=True, ls=3),
         t(40, 118, "Dipanshu Batra", 54, TX, 800, ls=-1),
         t(40, 156, "Backend Engineer · Java & Spring Boot · Distributed Systems", 20, MU),
         t(40, 184, "Building secure & scalable backend systems.", 16, TX, op=.8)]
    x = 40
    for s, kw in [("Open to SDE & backend internships", dict(dot=GR)), ("ECSoC ’26 · Global Rank 4", {}),
                  ("7× hackathon winner", {}), ("Backend Intern @ Enginow", {})]:
        c, w = chip(x, 202, s, **kw); b.append(c); x += w + 10
    return svg(1000, 248, "".join(b))

BTNS = [("linkedin", "LinkedIn", AC), ("github", "GitHub", TX), ("leetcode", "LeetCode", OR),
        ("x", "X", TX), ("portfolio", "Portfolio", GR)]
def btn(label, col):
    w = round(tw(label, 15, bold=True) + 56)
    return svg(w, 38, box(.5, .5, w - 1, 37, CARD, LINE, 19) + f'<circle cx="23" cy="19" r="5" fill="{col}"/>'
               + t(38, 24, label, 15, TX, 600))

def about():
    b = [box(.5, .5, 999, 128, CARD, LINE, 14)]
    lines = ["B.Tech CSE student at JMIT Radaur (CGPA 7.9) and Backend Developer Intern at Enginow.",
             "I build secure, scalable Java / Spring Boot systems and care about the hard parts:",
             "exactly-once execution, concurrency, auth, caching and payments, all load-tested before I call them done."]
    for i, s in enumerate(lines): b.append(t(28, 42 + i * 30, s, 16, TX, op=.9))
    tiles = [("7×", "HACKATHON WINS", "national-level winner", YE), ("#4", "ECSOC ’26 GLOBAL RANK", "tier 1 developer", GR),
             ("16K+", "LINKEDIN FOLLOWERS", "building in public", AC), ("16+", "OPEN-SOURCE PROJECTS", "java / spring ecosystem", PU)]
    w = 238
    for i, (v, lab, sub, col) in enumerate(tiles):
        x = i * (w + 16)
        b += [box(x + .5, 144.5, w - 1, 98, CARD, LINE, 12), t(x + 20, 190, v, 38, col, 800),
              t(x + 20, 214, lab, 11, MU, 600, mono=True, ls=1), t(x + 20, 232, sub, 13, MU)]
    return svg(1000, 244, "".join(b))

# ---------- projects, stack, wins, journey, oss ----------
BOOK = [
    ("01", "NovaMart", "Distributed e-commerce platform · React + Spring Boot", AC,
     ["JWT rotation + Google OAuth2 + Redis OTP store", "Cashfree webhook signature checks, no double-charge",
      "Reservation-based inventory locking, no overselling"], "Java 17 · Spring Boot 3 · PostgreSQL · Redis · React",
     [("0%", "ERROR RATE"), ("182ms", "AVG LATENCY"), ("326ms", "P95 LATENCY"), ("5,250+", "CONCURRENT REQUESTS")]),
    ("02", "CronVault", "Multi-tenant distributed job scheduler", PU,
     ["Exactly-once execution via DB pessimistic locking", "Custom RBAC across tenants, with full audit log",
      "Per-tenant circuit breakers using Resilience4j"], "Java 21 · Spring Boot 3 · MySQL · Redis + Lua",
     [("0", "DUPLICATE RUNS"), ("9", "RBAC PERMISSIONS"), ("60s", "CRASH RECOVERY"), ("Exactly-once", "EXECUTION GUARANTEE")]),
]
PAGE = "#1c2128"
def page(x, left, inner):
    r = f'x="{x}" y="28" width="464" height="304" rx="6"'
    return f'<rect {r} fill="{PAGE}" stroke="{LINE}"/>' + inner + f'<rect {r} fill="url(#{"gl" if left else "gr"})"/>'

def left_page(i, x=36):
    n, name, sub, col, feats, stack, _ = BOOK[i]
    p = x + 28
    b = [t(p, 72, f"CHAPTER {n}", 11, col, 600, mono=True, ls=3), t(p, 122, name, 42, TX, 800, ls=-1), t(p, 148, sub, 14, MU),
         f'<line x1="{p}" y1="166" x2="{p+60}" y2="166" stroke="{col}" stroke-width="3" stroke-linecap="round"/>']
    for j, f in enumerate(feats):
        y = 198 + j * 28
        b += [f'<circle cx="{p+4}" cy="{y-4}" r="3.5" fill="{GR}"/>', t(p + 18, y, f, 13.5, TX, op=.92)]
    b += [t(p, 298, stack, 12, MU, mono=True), t(p, 320, str(i * 2 + 1), 11, MU, mono=True)]
    return page(x, True, "".join(b))

def right_page(i, x=500):
    n, name, sub, col, feats, stack, mets = BOOK[i]
    p, e = x + 36, x + 436
    lw = round(tw("LIVE", 11, True) + 42)
    live = box(e - lw, 54, lw, 24, BG, LINE, 12) + f'<circle class="pl" cx="{e-lw+15}" cy="66" r="4" fill="{GR}"/>' + t(e - lw + 27, 70, "LIVE", 11, GR, 600, mono=True, ls=1)
    b = [t(p, 72, "RESULTS", 11, col, 600, mono=True, ls=3), live]
    for j, (v, lab) in enumerate(mets):
        tx, ty = p + (j % 2) * 207, 96 + (j // 2) * 112
        b += [box(tx + .5, ty + .5, 192, 99, BG, LINE, 12), f'<rect x="{tx+18}" y="{ty+18}" width="20" height="3" rx="1.5" fill="{col}"/>',
              t(tx + 18, ty + 62, v, 22 if len(v) > 8 else 36, col, 800), t(tx + 18, ty + 84, lab, 10, MU, 600, mono=True, ls=1)]
    b.append(t(e, 320, str(i * 2 + 2), 11, MU, anchor="end", mono=True))
    return page(x, False, "".join(b))

def book():
    css = ("<style>.fr,.bk{transform-origin:500px 180px}.fr{animation:fr 12s infinite}.bk{animation:bk 12s infinite}"
           "@keyframes fr{0%,37.5%{transform:scaleX(1);animation-timing-function:ease-in}40.4%,90.4%{transform:scaleX(0);animation-timing-function:ease-out}93.3%,100%{transform:scaleX(1)}}"
           "@keyframes bk{0%,40.4%{transform:scaleX(0);animation-timing-function:ease-out}43.3%,87.5%{transform:scaleX(1);animation-timing-function:ease-in}90.4%,100%{transform:scaleX(0)}}"
           "@keyframes pl{0%,100%{opacity:1}50%{opacity:.25}}.pl{animation:pl 1.6s infinite}</style>")
    defs = ('<defs><linearGradient id="gl" x1="0" x2="1"><stop offset=".72" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></linearGradient>'
            '<linearGradient id="gr" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".45"/><stop offset=".28" stop-color="#000" stop-opacity="0"/></linearGradient></defs>')
    b = [f'<rect x="20" y="10" width="960" height="340" rx="16" fill="#0f1c33" stroke="{AC}" stroke-opacity=".55" stroke-width="2"/>']
    b += [f'<line x1="44" x2="496" y1="{y}" y2="{y}" stroke="{LINE}"/><line x1="504" x2="956" y1="{y}" y2="{y}" stroke="{LINE}"/>' for y in (337, 341)]
    b += [left_page(0), right_page(1), f'<g class="fr">{right_page(0)}</g>', f'<g class="bk">{left_page(1)}</g>',
          '<rect x="495" y="28" width="10" height="304" fill="#0b1220"/>',
          '<polygon points="942,28 958,28 958,78 950,68 942,78" fill="#f85149"/>']
    return svg(1000, 352, css + defs + "".join(b))

CATS = [("CORE", YE, ["Java 17 / 21", "Spring Boot 3", "Spring Security", "Hibernate / JPA", "REST APIs"]),
        ("SECURITY", PU, ["JWT rotation", "OAuth2", "RBAC", "Rate limiting · Bucket4j"]),
        ("SYSTEMS", AC, ["Distributed Systems", "Circuit Breakers", "Async Processing", "Resilience4j", "HikariCP"]),
        ("DATA", GR, ["PostgreSQL", "MySQL", "Redis · distributed locks"]),
        ("TOOLS", OR, ["Docker", "GitHub Actions", "Maven", "JUnit 5", "JMeter", "Postman", "Cashfree", "Cloudinary", "React"])]
def stack():
    b = [box(.5, .5, 999, 223, CARD, LINE, 14)]
    for i, (lab, col, items) in enumerate(CATS):
        y = 20 + i * 40
        b += [f'<circle cx="30" cy="{y+14}" r="4" fill="{col}"/>', t(44, y + 19, lab, 12, MU, 600, mono=True, ls=2)]
        x = 160
        for s in items:
            w = round(tw(s, 13) + 24)
            b += [box(x + .5, y + .5, w, 27, BG, LINE, 14), t(x + 12, y + 19, s, 13, TX, 500)]
            x += w + 8
    return svg(1000, 224, "".join(b))

WINS = [("GLOBAL RANK #4", "ECSoC ’26", "Tier 1 · 6/6 badges", GR),
        ("WINNER", "TechFrontier 2025", "IIIT Delhi · 500+ teams", YE), ("WINNER", "Hackastra", "NIT Durgapur", YE),
        ("WINNER", "Mukand Utsav 2K26", "national-level", YE), ("WINNER", "HackOrbit 2K26", "national-level", YE),
        ("WINNER", "Ideathon 2K26", "JMIT Radaur", YE), ("WINNER", "Shark Tank", "pitch competition", YE),
        ("FINALIST", "ByteVerse", "hackathon", AC)]
def wins():
    b, w = [], 238
    for i, (tag, title, sub, col) in enumerate(WINS):
        x, y = (i % 4) * (w + 16), (i // 4) * 108
        b += [box(x + .5, y + .5, w - 1, 99, CARD, col if i == 0 else LINE, 12, 1.5 if i == 0 else 1),
              f'<rect x="{x+20}" y="{y+22}" width="22" height="3" rx="1.5" fill="{col}"/>',
              t(x + 20, y + 46, tag, 11, col, 600, mono=True, ls=1.5), t(x + 20, y + 68, title, 17, TX, 700),
              t(x + 20, y + 87, sub, 13, MU)]
    return svg(1000, 208, "".join(b))

JOURNEY = [("2025–29", "B.Tech CSE", "JMIT Radaur · CGPA 7.9", True), ("2025–26", "Hackathon arc", "7 national-level wins", True),
           ("2025–26", "Open source", "118+ commits · 7 repos", True), ("SUMMER 2026", "ECSoC ’26", "Rank 4 · Tier 1 dev", True),
           ("SEP 2026 →", "Backend Intern", "@ Enginow · now", True), ("NEXT", "What’s next?", "Backend & SDE roles", False)]
def journey():
    b = [box(.5, .5, 999, 139, CARD, LINE, 14), f'<line x1="90" y1="52" x2="910" y2="52" stroke="{LINE}" stroke-width="2"/>']
    for i, (d, ti, sub, done) in enumerate(JOURNEY):
        cx = 90 + i * 164
        b.append(t(cx, 34, d, 11, MU, 600, "middle", True, 1))
        b.append(f'<circle cx="{cx}" cy="52" r="8" fill="{GR}"/>' if done else
                 f'<circle cx="{cx}" cy="52" r="7" fill="{BG}" stroke="{AC}" stroke-width="2" stroke-dasharray="3 3"/>')
        b += [t(cx, 88, ti, 15, TX, 700, "middle"), t(cx, 108, sub, 12.5, MU, anchor="middle")]
    return svg(1000, 140, "".join(b))

def oss():
    b = [box(.5, .5, 999, 139, CARD, LINE, 14)]
    for i, (nm, n, col) in enumerate([("MedTrack", 94, GR), ("MailGenie", 24, AC)]):
        y = 22 + i * 38
        bw = round(620 * n / 94)
        b += [t(28, y + 17, nm, 15, TX, 700), f'<rect x="180" y="{y+4}" width="620" height="16" rx="8" fill="{BG}"/>',
              f'<rect x="180" y="{y+4}" width="{bw}" height="16" rx="8" fill="{col}"/>',
              t(820, y + 17, f"{n} commits", 13, MU, mono=True)]
    b += [t(28, 111, "+ 16 other repos", 15, TX, 700),
          f'<rect x="180.5" y="98.5" width="619" height="16" rx="8" fill="none" stroke="{LINE}" stroke-dasharray="4 4"/>',
          t(820, 111, "Java & Spring", 13, MU, mono=True)]
    return svg(1000, 140, "".join(b))

# ---------- analytics, cta, main ----------
def stats_svg(st, langs, sk, lc):
    since = sk["since"].split(" - ")[0].split()
    tiles = [(num(st["Commits (all time)"]), "COMMITS · ALL TIME", YE), (num(st["Pull requests"]), "PULL REQUESTS", AC),
             (num(st["Public repos"]), "PUBLIC REPOS", PU), (sk["total"], "CONTRIBUTIONS", GR)]
    b, w = [], 238
    for i, (v, lab, col) in enumerate(tiles):
        x = i * (w + 16)
        b += [box(x + .5, .5, w - 1, 95, CARD, LINE, 12), t(x + 20, 54, v, 38, col, 800), t(x + 20, 80, lab, 10.5, MU, 600, mono=True, ls=1)]
    Y, H = 112, 206
    # languages
    b += [box(.5, Y + .5, 379, H - 1, CARD, LINE, 12), t(24, Y + 36, "TOP LANGUAGES · BY PUBLIC REPO", 11, MU, 600, mono=True, ls=1),
          f'<clipPath id="lc"><rect x="24" y="{Y+52}" width="332" height="14" rx="7"/></clipPath><g clip-path="url(#lc)">']
    cols, tot, x = [OR, AC, PU, YE, GR], sum(v for _, v in langs), 24
    for j, (nm, v) in enumerate(langs):
        sw = 332 * v / tot
        b.append(f'<rect x="{x:.1f}" y="{Y+52}" width="{sw:.1f}" height="14" fill="{cols[j%5]}"/>'); x += sw
    b.append('</g>')
    for j, (nm, v) in enumerate(langs):
        lx, ly = 24 + (j % 2) * 176, Y + 102 + (j // 2) * 32
        b += [f'<circle cx="{lx+5}" cy="{ly-5}" r="5" fill="{cols[j%5]}"/>', t(lx + 18, ly, nm, 15, TX, 600), t(lx + 18 + tw(nm, 15, bold=True) + 8, ly, f"{v:.0f}%", 13, MU, mono=True)]
    # leetcode
    X = 396
    cnt = [("EASY", int(lc["easy"].split("/")[0]), GR), ("MEDIUM", int(lc["medium"].split("/")[0]), YE), ("HARD", int(lc["hard"].split("/")[0]), OR)]
    mx = max(c for _, c, _ in cnt)
    b += [box(X + .5, Y + .5, 299, H - 1, CARD, LINE, 12), t(X + 24, Y + 36, "LEETCODE", 11, MU, 600, mono=True, ls=1),
          t(X + 24, Y + 82, lc["total"], 40, OR, 800), t(X + 24 + tw(lc["total"], 40, bold=True) + 10, Y + 82, "solved", 14, MU)]
    for j, (lab, c, col) in enumerate(cnt):
        y = Y + 108 + j * 26
        b += [t(X + 24, y + 12, lab, 10.5, MU, 600, mono=True, ls=1), f'<rect x="{X+90}" y="{y+2}" width="140" height="12" rx="6" fill="{BG}"/>',
              f'<rect x="{X+90}" y="{y+2}" width="{max(8, round(140*c/mx))}" height="12" rx="6" fill="{col}"/>', t(X + 276, y + 12, str(c), 12, TX, 600, "end", True)]
    b.append(t(X + 24, Y + 194, f"Contest rating {lc['rating']} · peak {lc['peak']}", 11.5, MU, mono=True))
    # streak
    X = 712
    b += [box(X + .5, Y + .5, 287, H - 1, CARD, LINE, 12), t(X + 24, Y + 36, "CONTRIBUTION STREAK", 11, MU, 600, mono=True, ls=1),
          t(X + 24, Y + 82, sk["longest"], 40, GR, 800), t(X + 24 + tw(sk["longest"], 40, bold=True) + 10, Y + 82, "days · longest", 14, MU),
          t(X + 24, Y + 104, sk["long_range"], 12.5, MU), f'<line x1="{X+24}" y1="{Y+126}" x2="{X+263}" y2="{Y+126}" stroke="{LINE}"/>',
          t(X + 24, Y + 162, f"{sk['cur']} days", 24, TX, 700), t(X + 24, Y + 184, f"current · {sk['cur_range']}", 12.5, MU)]
    return svg(1000, 318, "".join(b))

def cta():
    return svg(1000, 120, box(.5, .5, 999, 119, CARD, LINE, 16) + f'<circle cx="44" cy="36" r="5" fill="{GR}"/>'
               + t(60, 41, "OPEN TO WORK", 12, GR, 600, mono=True, ls=2) + t(40, 80, "Open to SDE & backend internships", 28, TX, 800)
               + t(40, 104, "Let’s build something reliable together.", 15, MU))

HEADS = [("about", "01", "About"), ("projects", "02", "Featured Projects"), ("stack", "03", "Tech Stack"),
         ("wins", "04", "Achievements"), ("journey", "05", "Journey"), ("oss", "06", "Open Source"), ("stats", "07", "GitHub Analytics")]
if __name__ == "__main__":
    st, langs, sk, lc = s0.load()
    for k, n, ti in HEADS: out(f"c-hd-{k}.svg", heading(n, ti))
    for k, lab, col in BTNS: out(f"c-btn-{k}.svg", btn(lab, col))
    out("c-hero.svg", hero()); out("c-about.svg", about()); out("c-stack.svg", stack()); out("c-wins.svg", wins())
    out("c-journey.svg", journey()); out("c-oss.svg", oss()); out("c-stats.svg", stats_svg(st, langs, sk, lc)); out("c-cta.svg", cta())
    out("c-book.svg", book())
