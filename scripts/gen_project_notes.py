#!/usr/bin/env python3
"""Polished animated notebook project cards for the GitHub profile."""
from pathlib import Path
import html
import math

ROOT = Path(__file__).resolve().parents[1]
UI = ROOT / "assets" / "ui"
W, H = 1000, 440

PROJECTS = [
    {
        "file": "project-note5-novamart.svg", "num": "01", "name": "NOVAMART",
        "kind": "DISTRIBUTED COMMERCE", "accent": "#ff7eb6", "highlight": "#ffe14d",
        "tagline": "Payments should happen once. Full stop.",
        "description": "Reliable checkout, payment verification and inventory consistency.",
        "flow": ["ORDER", "PAYMENT", "VERIFY", "INVENTORY"],
        "stats": [("0%", "ERROR RATE"), ("182ms", "AVG LATENCY"), ("326ms", "P95 LATENCY")],
        "stack": "JAVA 17  ·  SPRING BOOT 3  ·  REDIS  ·  POSTGRESQL",
        "proof": "5,250+ CONCURRENT REQUESTS", "note": "NO DOUBLE-CHARGES",
        "alt": "NovaMart distributed commerce project. Reliable checkout, payment verification and inventory consistency. Metrics: 0 percent error rate, 182ms average latency, 326ms P95 latency, 5,250 plus concurrent requests. Java 17, Spring Boot 3, Redis and PostgreSQL."
    },
    {
        "file": "project-note5-cronvault.svg", "num": "02", "name": "CRONVAULT",
        "kind": "DISTRIBUTED JOB ORCHESTRATION", "accent": "#b8f35b", "highlight": "#c4a7ff",
        "tagline": "If a worker crashes, the job still gets done.",
        "description": "Multi-tenant scheduling with safe execution and crash recovery.",
        "flow": ["SCHEDULE", "LOCK", "EXECUTE", "RECOVER"],
        "stats": [("1×", "EXACTLY-ONCE"), ("9", "RBAC PERMISSIONS"), ("60s", "CRASH RECOVERY")],
        "stack": "JAVA 21  ·  SPRING BOOT 3  ·  REDIS + LUA  ·  MYSQL",
        "proof": "ZERO DUPLICATE RUNS", "note": "TENANT-SAFE BY DESIGN",
        "alt": "CronVault multi-tenant distributed scheduler. Safe execution, tenant isolation and crash recovery. Exactly-once execution, 9 RBAC permissions, 60 second crash recovery and zero duplicate runs. Java 21, Spring Boot 3, Redis, Lua and MySQL."
    }
]

def e(v):
    return html.escape(str(v), quote=True)

def motion():
    """Refined notebook motion on a 14s loop: stamp, controlled impact shake, traced pipeline, stickers."""
    out = []
    def kf(cls, frames, ease="cubic-bezier(.22,.8,.3,1)", origin=True):
        o = "transform-box:fill-box;transform-origin:center;" if origin else ""
        out.append(f"@keyframes {cls}{{{frames}}}.{cls}{{{o}animation:{cls} 14s {ease} infinite}}")
    def enter(cls, t, hidden, over="none", dur=4):
        kf(cls, f"0%,{t}%{{opacity:0;transform:{hidden}}}{t+dur*.7}%{{opacity:1;transform:{over}}}{t+dur}%,100%{{opacity:1;transform:none}}")
    def draw(cls, t, end):
        kf(cls, f"0%,{t}%{{stroke-dashoffset:100;opacity:0}}{t+.2}%{{opacity:1}}{end}%,100%{{stroke-dashoffset:0;opacity:1}}", origin=False)
        out.append(f".{cls}{{stroke-dasharray:100}}")
    # the paper stays put; only the ink fades out before the loop restarts
    kf("content", "0%{opacity:0}2%,93%{opacity:1}98%,100%{opacity:0}", "linear", False)
    # one damped shake per big impact: title stamp and last metric
    jolts = "".join(f"{t}%{{transform:none}}{t+.6}%{{transform:translate(-4px,2px)}}{t+1.2}%{{transform:translate(3px,-1.5px)}}"
                    f"{t+1.8}%{{transform:translate(-1.5px,.8px)}}{t+2.4}%{{transform:translate(.6px,0)}}{t+3}%{{transform:none}}"
                    for t in (9, 62))
    kf("shake", "0%{transform:none}" + jolts + "100%{transform:none}", "linear", False)
    enter("kind", 2, "translateX(-18px)")
    enter("title", 5.5, "scale(1.45) rotate(-3deg)", "scale(.975)", 5)
    kf("burst", "0%,9%{opacity:0;transform:scale(.8)}10.5%{opacity:.7;transform:scale(1)}15%,100%{opacity:0;transform:scale(1.14)}")
    draw("marker", 11, 18); enter("tag", 13, "translateY(12px)"); enter("desc", 16, "translateY(10px)")
    # boxes rise in, then lift gently and get ticked as the plane passes
    for i in range(4):
        t, hit = 19 + i * 2.5, 36 + i * 5
        kf(f"n{i}", f"0%,{t}%{{opacity:0;transform:translateY(22px) scale(.94)}}{t+3}%{{opacity:1;transform:translateY(-3px) scale(1.02)}}"
                    f"{t+4.5}%,{hit}%{{opacity:1;transform:none}}{hit+1.5}%{{transform:translateY(-7px) scale(1.04)}}{hit+4}%,100%{{opacity:1;transform:none}}")
        kf(f"ok{i}", f"0%,{hit}%{{opacity:0;transform:scale(0)}}{hit+2}%{{opacity:1;transform:scale(1.25)}}{hit+3.5}%,100%{{opacity:1;transform:none}}")
    for i in range(3): draw(f"c{i}", 22 + i * 2.5, 25 + i * 2.5)
    hops = "0%,32%{opacity:0;transform:translate(125px,203px) rotate(5deg)}34%{opacity:1}"
    for i, x in enumerate((217, 427, 637, 847)):
        hops += f"{36+i*5}%{{opacity:1;transform:translate({x}px,201px) rotate(4deg)}}"
        if i < 3: hops += f"{38.5+i*5}%{{opacity:1;transform:translate({x+105}px,197px) rotate(-3deg)}}"
    kf("plane", hops + "56%,100%{opacity:0;transform:translate(960px,190px) rotate(-18deg)}", "linear", False)
    draw("trail", 34, 55)
    for i in range(3):
        enter(f"metric{i}", 52 + i * 4, "translateY(-34px) scale(1.18) rotate(-5deg)", "translateY(2px) scale(.97) rotate(1deg)", 5)
    enter("annotation", 66, "scale(1.6) rotate(12deg)", "scale(.95) rotate(-2deg)", 5)
    enter("star", 68, "scale(0) rotate(-180deg)", "scale(1.2) rotate(10deg)", 6)
    enter("foot", 70, "translateY(8px)"); draw("underline", 71, 80)
    for i in range(10):
        a = i * math.tau / 10
        dx, dy = math.cos(a) * 92, math.sin(a) * 42
        kf(f"bit{i}", f"0%,68%{{opacity:0;transform:translate(0,0)}}69%{{opacity:1}}"
                      f"74%{{opacity:1;transform:translate({dx:.0f}px,{dy:.0f}px)}}79%,100%{{opacity:0;transform:translate({dx*1.2:.0f}px,{dy*1.2+8:.0f}px)}}")
    out.append("@keyframes glint{0%,100%{transform:none}50%{transform:scale(1.12) rotate(14deg)}}"
               ".spin{transform-box:fill-box;transform-origin:center;animation:glint 2.8s ease-in-out infinite}")
    out.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    return "".join(out)

def effects(a, h):
    ring = "".join(f'<path d="M{172*math.cos(k*math.tau/12):.0f} {48*math.sin(k*math.tau/12):.0f} L{196*math.cos(k*math.tau/12):.0f} {62*math.sin(k*math.tau/12):.0f}"/>' for k in range(12))
    bits = "".join(f'<g class="bit{i}" opacity="0"><circle r="{4 if i%2 else 3}" fill="{(a, h, "#17181c")[i%3]}"/></g>' for i in range(10))
    route = "M125 203 Q170 195 217 201 Q322 193 427 201 Q532 193 637 201 Q742 193 847 201"
    checks = "".join(f'<g transform="translate({x} 211)"><g class="ok{i}"><circle r="10" fill="{a}" stroke="#17181c" stroke-width="2"/>'
                     f'<path d="M-4 0 L-1 4 L5 -4" fill="none" stroke="#17181c" stroke-width="2.4" stroke-linecap="round"/></g></g>'
                     for i, x in enumerate((292, 502, 712, 922)))
    return (f'<g transform="translate(290 108)"><g class="burst" opacity="0" stroke="#17181c" stroke-width="2.5" stroke-linecap="round">{ring}</g></g>'
            f'<g class="content"><mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="440"><path class="trail" pathLength="100" d="{route}" fill="none" stroke="#fff" stroke-width="8"/></mask>'
            f'<path d="{route}" mask="url(#m)" fill="none" stroke="#17181c" stroke-width="2" stroke-dasharray="3 7" stroke-linecap="round" opacity=".55"/>{checks}</g>'
            f'<g transform="translate(835 76)">{bits}</g>'
            f'<g class="plane" opacity="0"><path d="M-15 -7 L17 0 L-15 8 L-7 1 Z" fill="#fffdf8" stroke="#17181c" stroke-width="2.2" stroke-linejoin="round"/></g>')

def extras(a, h, name):
    """Second motion layer: rocket, data packets, title shine, marker circle, margin doodles, sparkles."""
    css, out = [], []
    def kf(cls, frames, dur=14, ease="linear", origin=True, delay=0):
        o = "transform-box:fill-box;transform-origin:center;" if origin else ""
        css.append(f"@keyframes {cls}{{{frames}}}.{cls}{{{o}animation:{cls} {dur}s {ease} {delay}s infinite}}")
    ink = 'fill="none" stroke="#17181c" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"'
    # data packets racing through the arrows
    kf("live", "0%,55%{opacity:0}58%,100%{opacity:1}")
    dots = ""
    for i in range(3):
        for j in range(2):
            kf(f"pk{i}{j}", "0%{transform:translate(0,0);opacity:0}15%,85%{opacity:1}100%{transform:translate(42px,0);opacity:0}", 1.1, origin=False, delay=i*.35+j*.55)
            dots += f'<circle class="pk{i}{j}" opacity="0" cx="{297+i*210}" cy="232" r="4.5" fill="{a}" stroke="#17181c" stroke-width="1.5"/>'
    out.append(f'<g class="live">{dots}</g>')
    # shine sweeping across the title
    kf("shine", "0%,24%{transform:translateX(0)}34%,76%{transform:translateX(640px)}76.1%{transform:translateX(0)}86%,100%{transform:translateX(640px)}", origin=False)
    out.append(f'<clipPath id="tc"><text x="139" y="130" font-family="Inter,Segoe UI,Helvetica,Arial,sans-serif" font-size="57" font-weight="900" letter-spacing="-2.7">{e(name)}</text></clipPath>'
               f'<g clip-path="url(#tc)"><g class="shine"><path d="M70 70 h34 l-28 76 h-34 Z M116 70 h11 l-28 76 h-11 Z" fill="{h}"/></g></g>')
    # hand-drawn circle around the last metric
    kf("lasso", "0%,74%{stroke-dashoffset:100;opacity:0}74.2%{opacity:1}81%,100%{stroke-dashoffset:0;opacity:1}", origin=False)
    css.append(".lasso{stroke-dasharray:100}")
    out.append(f'<path class="lasso" pathLength="100" d="M650 284 C720 270 866 276 862 318 C858 364 700 366 646 350 C606 334 628 288 700 281" {ink}/>')
    # rocket: pops in, idles with flickering flame, then launches up the page
    kf("rocket", "0%,64%{opacity:0;transform:translate(0,60px) scale(0)}68%{opacity:1;transform:translate(0,-6px) scale(1.15)}70%,80%{opacity:1;transform:none}"
                 "81%{transform:translate(-3px,2px)}82%{transform:translate(3px,4px)}83%{transform:translate(-2px,6px)}92%,100%{opacity:1;transform:translate(12px,-380px) rotate(8deg)}",
       ease="ease-in", origin=False)
    kf("flame", "0%,100%{transform:scale(1,1)}50%{transform:scale(.8,1.6)}", .28)
    out.append(f'<g transform="translate(910 318)"><g class="rocket" opacity="0"><g class="flame"><path d="M-8 24 Q0 52 8 24 Z" fill="#ff9f1c" stroke="#17181c" stroke-width="2"/></g>'
               f'<path d="M0 -34 C18 -16 16 10 10 24 H-10 C-16 10 -18 -16 0 -34 Z" fill="#fffdf8" stroke="#17181c" stroke-width="2.4"/>'
               f'<path d="M-11 8 L-23 28 L-10 24 M11 8 L23 28 L10 24" fill="{a}" stroke="#17181c" stroke-width="2.2" stroke-linejoin="round"/>'
               f'<circle cy="-8" r="7" fill="{h}" stroke="#17181c" stroke-width="2.2"/></g></g>')
    # margin doodles draw themselves, then wiggle
    doodles = ("M92 74 L80 96 H92 L82 118", "M86 160 c10 -12 24 4 10 12 c-18 10 -30 -18 -8 -26 c26 -8 36 32 8 40",
               "M90 232 l5 12 13 1 -10 9 3 13 -11 -7 -11 7 3 -13 -10 -9 13 -1 Z", "M80 318 q10 -16 20 0 t-4 22 m-8 -8 l8 8 l9 -7")
    for i, d in enumerate(doodles):
        t = 14 + i * 12
        kf(f"dd{i}", f"0%,{t}%{{stroke-dashoffset:100;opacity:0}}{t+.2}%{{opacity:1}}{t+6}%,100%{{stroke-dashoffset:0;opacity:1}}", origin=False)
        kf(f"wg{i}", "0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}", 1.6 + i * .3, "ease-in-out")
        css.append(f".dd{i}{{stroke-dasharray:100}}")
        out.append(f'<g class="wg{i}"><path class="dd{i}" pathLength="100" d="{d}" {ink}/></g>')
    # twinkling sparkles
    for i, (x, y) in enumerate(((505, 66), (600, 140), (735, 118), (945, 190), (870, 268))):
        kf(f"tw{i}", "0%,100%{opacity:0;transform:scale(.2) rotate(0deg)}50%{opacity:1;transform:scale(1) rotate(90deg)}", 1.8 + i * .35, "ease-in-out", delay=i*.4)
        out.append(f'<g transform="translate({x} {y})"><path class="tw{i}" opacity="0" d="M0 -11 Q2 -2 11 0 Q2 2 0 11 Q-2 2 -11 0 Q-2 -2 0 -11 Z" fill="{(a, h)[i%2]}" stroke="#17181c" stroke-width="1.5"/></g>')
    css.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    return f'<style>{"".join(css)}</style><g class="content">{"".join(out)}</g>'

def build(p):
    a, h = p["accent"], p["highlight"]
    nodes = []
    xs = [142, 352, 562, 772]
    for i, label in enumerate(p["flow"]):
        x = xs[i]
        nodes.append(f"""
        <g class="n{i}">
          <rect x="{x}" y="211" width="150" height="42" rx="9" fill="#fffdf8" stroke="#17181c" stroke-width="2.2"/>
          <text x="{x+75}" y="237" text-anchor="middle" class="mono node-label">{e(label)}</text>
          <path d="M{x+9} 259 Q{x+45} 264 {x+78} 259 T{x+141} 259" fill="none" stroke="{a}" stroke-width="2.8" stroke-linecap="round"/>
        </g>""")
        if i < 3:
            nodes.append(f"""
            <g>
              <path class="c{i}" pathLength="100" d="M{x+157} 232 C{x+170} 218 {x+183} 246 {x+195} 232" fill="none" stroke="#17181c" stroke-width="2.4" stroke-linecap="round"/>
              <path class="c{i}" pathLength="100" d="M{x+186} 224 L{x+196} 232 L{x+185} 239" fill="none" stroke="#17181c" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
            </g>""")
    metrics = []
    mx = [145, 390, 635]
    for i, (value, label) in enumerate(p["stats"]):
        x = mx[i]
        fill = h if i == 1 else a
        metrics.append(f"""
        <g class="metric{i}">
          <rect x="{x+3}" y="292" width="220" height="61" rx="9" fill="#17181c" opacity=".13"/>
          <rect x="{x}" y="288" width="220" height="61" rx="9" fill="{fill}" stroke="#17181c" stroke-width="2.2"/>
          <text x="{x+15}" y="316" class="metric-value">{e(value)}</text>
          <text x="{x+16}" y="337" class="mono metric-label">{e(label)}</text>
          <path d="M{x+177} 301 q12 -8 24 0" fill="none" stroke="#17181c" stroke-width="2" stroke-linecap="round"/>
        </g>""")
    css = f"""
    text{{font-family:'Inter','Segoe UI',Helvetica,Arial,sans-serif}}
    .mono{{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace}}
    .paper{{fill:#f7f3e9;stroke:#17181c;stroke-width:2.8}}
    .node-label{{font-size:12px;font-weight:800;letter-spacing:1px;fill:#17181c}}
    .metric-value{{font-size:28px;font-weight:900;letter-spacing:-1px;fill:#17181c}}
    .metric-label{{font-size:9.5px;font-weight:800;letter-spacing:1.25px;fill:#17181c}}
    {motion()}
    """
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(p["alt"])}">
<style>{css}</style>
<g class="shake">
<rect x="30" y="24" width="950" height="396" rx="15" fill="{a}" opacity=".95"/>
<rect x="20" y="14" width="950" height="396" rx="15" class="paper"/>
<g opacity=".48">
 <path d="M20 58H970 M20 94H970 M20 130H970 M20 166H970 M20 202H970 M20 238H970 M20 274H970 M20 310H970 M20 346H970 M20 382H970" stroke="#b8c6dc" stroke-width="1"/>
 <path d="M112 14V410" stroke="#ed8585" stroke-width="1.5"/>
</g>
<g fill="#17181c"><circle cx="55" cy="75" r="7"/><circle cx="55" cy="117" r="7"/><circle cx="55" cy="159" r="7"/><circle cx="55" cy="201" r="7"/><circle cx="55" cy="243" r="7"/><circle cx="55" cy="285" r="7"/></g>
<g transform="rotate(-2 223 30)">
 <path d="M139 12 L311 12 L307 39 L143 39 Z" fill="{h}" opacity=".94"/>
 <text x="225" y="30" text-anchor="middle" class="mono" font-size="10.5" font-weight="800" letter-spacing="1.8" fill="#17181c">PROJECT FILE / {p["num"]}</text>
</g>
<text x="925" y="42" text-anchor="end" class="mono" font-size="10.5" letter-spacing="1.4" fill="#6c7077">FIELD NOTES  /  ENGINEERING</text>
<g class="content">
<text class="kind mono" x="139" y="78" font-size="10.5" font-weight="800" letter-spacing="2" fill="#42454b">{e(p["kind"])}</text>
<path class="marker" pathLength="100" d="M135 111 Q270 101 420 108 T700 105" fill="none" stroke="{a}" stroke-width="34" stroke-linecap="round" opacity=".82"/>
<text class="title" x="139" y="130" font-size="57" font-weight="900" letter-spacing="-2.7" fill="#17181c">{e(p["name"])}</text>
<text class="tag" x="141" y="158" font-size="18" font-weight="750" fill="#17181c">{e(p["tagline"])}</text>
<text class="desc" x="141" y="184" font-size="13.5" fill="#53565d">{e(p["description"])}</text>
<g>{''.join(nodes)}</g>
<g>{''.join(metrics)}</g>
<text x="140" y="383" class="mono foot" font-size="10" font-weight="750" letter-spacing=".45" fill="#45484f">{e(p["stack"])}</text>
<text x="925" y="383" text-anchor="end" class="mono foot" font-size="10" font-weight="800" letter-spacing=".45" fill="#17181c">{e(p["proof"])}</text>
<path class="underline" pathLength="100" d="M140 397 Q220 392 300 397 T460 394 T620 394 T780 394 T925 397" fill="none" stroke="{a}" stroke-width="3.5" stroke-linecap="round"/>
<g transform="translate(906 118)"><g class="star"><g class="spin">
 <path d="M0 -22 L6 -6 L22 0 L6 6 L0 22 L-6 6 L-22 0 L-6 -6 Z" fill="{h}" stroke="#17181c" stroke-width="2.3" stroke-linejoin="round"/>
</g></g></g>
<g transform="rotate(5 835 74)"><g class="annotation">
 <rect x="773" y="61" width="125" height="26" rx="4" fill="{h}" stroke="#17181c" stroke-width="1.8"/>
 <text x="835" y="78" text-anchor="middle" class="mono" font-size="9" font-weight="800" fill="#17181c">{e(p["note"])}</text>
</g></g>
<path class="underline" pathLength="100" d="M748 162 Q800 144 861 160 M848 150 L862 160 L845 165" fill="none" stroke="#17181c" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
</g>
<rect x="20" y="14" width="950" height="396" rx="15" fill="none" stroke="#17181c" stroke-width="2.8"/>
{effects(a, h)}
{extras(a, h, p["name"])}
</g>
</svg>'''

if __name__ == "__main__":
    for p in PROJECTS:
        out = UI / p["file"]
        out.write_text(build(p), encoding="utf-8")
        print(f"{out.name}: {out.stat().st_size:,} bytes")
