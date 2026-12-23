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
        "file": "project-note3-novamart.svg", "num": "01", "name": "NOVAMART",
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
        "file": "project-note3-cronvault.svg", "num": "02", "name": "CRONVAULT",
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
    """Loud notebook motion on a 12s loop: drop, shake, stamp, paper plane, confetti, fling."""
    out = []
    def kf(cls, frames, ease="linear", extra="", origin=True):
        o = "transform-box:fill-box;transform-origin:center;" if origin else ""
        out.append(f"@keyframes {cls}{{{frames}}}.{cls}{{{o}{extra}animation:{cls} 12s {ease} infinite}}")
    def pop(cls, t, spin=14, big=2.6):
        h = f"opacity:0;transform:translate(0,-90px) scale({big}) rotate({spin}deg)"
        kf(cls, f"0%,{t}%{{{h}}}{t+2}%{{opacity:1;transform:translate(0,6px) scale(.72,.66) rotate({-spin/3}deg)}}"
                f"{t+3.5}%{{transform:translate(0,-12px) scale(1.18,1.24) rotate({spin/4}deg)}}{t+5}%{{transform:scale(.94,.92)}}"
                f"{t+6.5}%,100%{{opacity:1;transform:none}}")
    def draw(cls, t, end):
        kf(cls, f"0%,{t}%{{stroke-dashoffset:100;opacity:0}}{t+.2}%{{opacity:1}}{end}%,100%{{stroke-dashoffset:0;opacity:1}}",
           extra="stroke-dasharray:100;", origin=False)
    # whole card drops in, squashes, then gets flung off the page
    kf("card", "0%{transform:translateY(-470px) rotate(-9deg)}5%{transform:translateY(0) scale(1.02,.93)}"
               "7%{transform:translateY(-22px) rotate(1.5deg) scale(.99,1.03)}9%,92%{transform:none}"
               "94%{transform:translateX(30px) rotate(2deg)}100%{transform:translateX(-1100px) rotate(-18deg)}")
    jolts = "".join(f"{t}%{{transform:none}}{t+.5}%{{transform:translate(-9px,5px) rotate(-.8deg)}}"
                    f"{t+1}%{{transform:translate(8px,-4px) rotate(.7deg)}}{t+1.5}%{{transform:translate(-4px,2px)}}{t+2}%{{transform:none}}"
                    for t in (12, 48, 53, 58, 68))
    kf("shake", "0%{transform:none}" + jolts + "100%{transform:none}")
    pop("title", 10, -12, 3.2)
    for cls, x, t in (("ghost1", -16, 12), ("ghost2", 16, 12)):
        frames = f"0%,{t}%{{opacity:0}}" + "".join(
            f"{a}%{{opacity:.85;transform:translate({x*k}px,{x*k/4}px)}}{a+1}%{{opacity:0}}" for a, k in ((t+.5, 1), (t+2.5, -.6), (72, .7), (74.5, -.5)))
        kf(cls, frames + "100%{opacity:0}", "steps(2,end)")
    kf("burst", "0%,11.5%{opacity:0;transform:scale(.3)}13%{opacity:1;transform:scale(1)}17%,100%{opacity:0;transform:scale(1.35)}")
    draw("marker", 13, 18); pop("kind", 3, 6, 1.5); pop("tag", 17, 4, 1.4); pop("desc", 20, -3, 1.3)
    # flow boxes slam, then hop when the paper plane passes over them
    for i in range(4):
        t, hit = 23 + i * 3, 37 + i * 3
        kf(f"n{i}", f"0%,{t}%{{opacity:0;transform:translateY(-120px) rotate({-25 if i%2 else 25}deg)}}"
                    f"{t+2.5}%{{opacity:1;transform:translateY(5px) scale(1.15,.75)}}{t+4}%{{transform:translateY(-9px) scale(.95,1.1)}}"
                    f"{t+5}%,{hit}%{{opacity:1;transform:none}}{hit+1}%{{transform:translateY(-20px) scale(1.14) rotate(-6deg)}}"
                    f"{hit+2}%{{transform:translateY(4px) scale(1.08,.86) rotate(4deg)}}{hit+3}%,100%{{opacity:1;transform:none}}")
    for i in range(3): draw(f"c{i}", 27 + i * 3, 29 + i * 3)
    hops = "0%,35%{opacity:0;transform:translate(20px,190px) rotate(-30deg)}36%{opacity:1}"
    for i, x in enumerate((215, 425, 635, 845)):
        hops += f"{37.5+i*3}%{{opacity:1;transform:translate({x}px,205px) rotate(18deg)}}"
        if i < 3: hops += f"{39+i*3}%{{opacity:1;transform:translate({x+105}px,172px) rotate(-18deg)}}"
    kf("plane", hops + "50%{opacity:1;transform:translate(930px,110px) rotate(-40deg)}53%,100%{opacity:0;transform:translate(1080px,30px) rotate(-40deg)}", origin=False)
    for i in range(3):
        t = 46 + i * 5
        kf(f"metric{i}", f"0%,{t}%{{opacity:0;transform:scale(0) rotate(-540deg)}}{t+3}%{{opacity:1;transform:scale(1.35) rotate(12deg)}}"
                         f"{t+4.5}%{{transform:scale(.85,1.1) rotate(-7deg)}}{t+6}%,{78+i*2}%{{opacity:1;transform:none}}"
                         f"{80+i*2}%{{transform:scaleX(0)}}{82+i*2}%,100%{{opacity:1;transform:none}}")
    pop("annotation", 66, 35, 3.5); pop("star", 61, 180, 3)
    pop("foot", 62, 0, 1.2); draw("underline", 63, 70)
    for i in range(18):
        a = i * math.tau / 18
        dx, dy, far = math.cos(a), math.sin(a), 90 + (i % 3) * 45
        kf(f"bit{i}", f"0%,68%{{opacity:0;transform:translate(0,0) scale(.4)}}69%{{opacity:1}}"
                      f"76%{{opacity:1;transform:translate({dx*far:.0f}px,{dy*far*.6:.0f}px) rotate({200+i*30}deg) scale(1.3)}}"
                      f"86%,100%{{opacity:0;transform:translate({dx*far*1.15:.0f}px,{dy*far*.6+110:.0f}px) rotate({420+i*30}deg)}}", "ease-out")
    # hand-drawn "boil" jitter
    out.append("@keyframes boil{0%{transform:translate(0,0)}33%{transform:translate(1.6px,-1.4px) rotate(.5deg)}66%{transform:translate(-1.4px,1.2px) rotate(-.5deg)}}"
               ".boil{transform-box:fill-box;transform-origin:center;animation:boil .36s steps(1,end) infinite}"
               "@keyframes spin{to{transform:rotate(360deg)}}.spin{transform-box:fill-box;transform-origin:center;animation:spin 3s linear infinite}")
    out.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    return "".join(out)

def effects(a, h):
    burst = "".join(f'<path d="M{150*math.cos(k*math.tau/12)+0:.0f} {48*math.sin(k*math.tau/12):.0f} L{215*math.cos(k*math.tau/12):.0f} {74*math.sin(k*math.tau/12):.0f}"/>' for k in range(12))
    bits = []
    for i in range(18):
        c = (a, h, "#17181c")[i % 3]
        shape = (f'<rect x="-6" y="-4" width="12" height="8" fill="{c}"/>', f'<circle r="5" fill="{c}"/>',
                 f'<path d="M-9 0 Q-4 -9 0 0 T9 0" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round"/>')[i % 3]
        bits.append(f'<g class="bit{i}" opacity="0">{shape}</g>')
    return (f'<g transform="translate(290 108)"><g class="burst" opacity="0" stroke="#17181c" stroke-width="4" stroke-linecap="round">{burst}</g></g>'
            f'<g transform="translate(835 90)">{"".join(bits)}</g>'
            f'<g class="plane" opacity="0"><path d="M-24 -12 L26 0 L-24 14 L-12 1 Z" fill="#fffdf8" stroke="#17181c" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<path d="M-12 1 L26 0" stroke="#17181c" stroke-width="2"/><path d="M-34 -6 h-16 M-36 6 h-24" stroke="{a}" stroke-width="3" stroke-linecap="round"/></g>')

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
            <g class="boil">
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
<g class="card"><g class="shake">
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
<text class="kind mono" x="139" y="78" font-size="10.5" font-weight="800" letter-spacing="2" fill="#42454b">{e(p["kind"])}</text>
<path class="marker" pathLength="100" d="M135 111 Q270 101 420 108 T700 105" fill="none" stroke="{a}" stroke-width="34" stroke-linecap="round" opacity=".82"/>
<text class="ghost1" opacity="0" x="139" y="130" font-size="57" font-weight="900" letter-spacing="-2.7" fill="{a}">{e(p["name"])}</text>
<text class="ghost2" opacity="0" x="139" y="130" font-size="57" font-weight="900" letter-spacing="-2.7" fill="{h}">{e(p["name"])}</text>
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
<rect x="20" y="14" width="950" height="396" rx="15" fill="none" stroke="#17181c" stroke-width="2.8"/>
{effects(a, h)}
</g></g>
</svg>'''

if __name__ == "__main__":
    for p in PROJECTS:
        out = UI / p["file"]
        out.write_text(build(p), encoding="utf-8")
        print(f"{out.name}: {out.stat().st_size:,} bytes")
