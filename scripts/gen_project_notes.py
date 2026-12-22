#!/usr/bin/env python3
"""Animated notebook/scribble project cards matching the profile's note artwork."""
from pathlib import Path
import html

ROOT = Path(__file__).resolve().parents[1]
UI = ROOT / "assets" / "ui"
W, H = 1000, 390

PROJECTS = [
    {
        "file": "project-note-novamart.svg",
        "num": "01",
        "name": "NOVAMART",
        "kind": "DISTRIBUTED COMMERCE",
        "accent": "#ff7eb6",
        "highlight": "#ffe14d",
        "tagline": "payments should happen once. full stop.",
        "description": "A commerce backend built around reliable checkout, payment verification and inventory consistency.",
        "flow": ["ORDER", "PAYMENT", "VERIFY", "INVENTORY"],
        "stats": [("0%", "ERROR RATE"), ("182ms", "AVG LATENCY"), ("326ms", "P95 LATENCY")],
        "stack": "JAVA 17  ·  SPRING BOOT 3  ·  REDIS  ·  POSTGRESQL",
        "proof": "5,250+ CONCURRENT REQUESTS",
        "note": "NO DOUBLE-CHARGES",
        "alt": "NovaMart distributed commerce project. Reliable checkout, payment verification and inventory consistency. Metrics: 0 percent error rate, 182ms average latency, 326ms P95 latency, 5,250 plus concurrent requests. Java 17, Spring Boot 3, Redis and PostgreSQL."
    },
    {
        "file": "project-note-cronvault.svg",
        "num": "02",
        "name": "CRONVAULT",
        "kind": "DISTRIBUTED JOB ORCHESTRATION",
        "accent": "#b8f35b",
        "highlight": "#c4a7ff",
        "tagline": "if a worker crashes, the job still gets done.",
        "description": "A multi-tenant scheduler designed for safe execution, tenant isolation and crash recovery.",
        "flow": ["SCHEDULE", "LOCK", "EXECUTE", "RECOVER"],
        "stats": [("1×", "EXACTLY-ONCE"), ("9", "RBAC PERMISSIONS"), ("60s", "CRASH RECOVERY")],
        "stack": "JAVA 21  ·  SPRING BOOT 3  ·  REDIS + LUA  ·  MYSQL",
        "proof": "ZERO DUPLICATE RUNS",
        "note": "TENANT-SAFE BY DESIGN",
        "alt": "CronVault multi-tenant distributed scheduler. Safe execution, tenant isolation and crash recovery. Exactly-once execution, 9 RBAC permissions, 60 second crash recovery and zero duplicate runs. Java 21, Spring Boot 3, Redis, Lua and MySQL."
    }
]

def e(s):
    return html.escape(str(s), quote=True)

def build(p):
    a, h = p["accent"], p["highlight"]
    flow = []
    positions = [130, 340, 550, 760]
    for i, label in enumerate(p["flow"]):
        x = positions[i]
        flow.append(f'<g class="{"step-static" if i == 0 else "step step"+str(i)}"><rect x="{x}" y="197" width="160" height="38" rx="8" fill="#fffdf6" stroke="#15151a" stroke-width="2.4"/><text x="{x+80}" y="221" text-anchor="middle" class="m" font-size="12" font-weight="700" fill="#15151a">{e(label)}</text><path d="M{x+7} 240 Q{x+45} 244 {x+83} 240 T{x+151} 240" fill="none" stroke="{a}" stroke-width="2.8" stroke-linecap="round"/></g>')
        if i < 3:
            flow.append(f'<path class="arrow arr{i}" d="M{x+166} 216 C{x+177} 204 {x+185} 228 {x+196} 216 M{x+190} 209 L{x+198} 216 L{x+188} 222" fill="none" stroke="#15151a" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
    stats = []
    sx = [72, 370, 668]
    rotations = [-1.4, 1.1, -0.8]
    for i, (val, label) in enumerate(p["stats"]):
        x=sx[i]
        stats.append(f'<g class="metric met{i}" transform="rotate({rotations[i]} {x+112} 306)"><rect x="{x+4}" y="270" width="220" height="64" rx="9" fill="#15151a"/><rect x="{x}" y="266" width="220" height="64" rx="9" fill="{h if i==1 else a}" stroke="#15151a" stroke-width="2.7"/><text x="{x+14}" y="294" font-size="27" font-weight="900" fill="#15151a">{e(val)}</text><text x="{x+14}" y="315" class="m" font-size="10" font-weight="700" letter-spacing="1.1" fill="#15151a">{e(label)}</text><path d="M{x+172} 280 q12 -9 25 0" fill="none" stroke="#15151a" stroke-width="2.2" stroke-linecap="round"/></g>')
    css=f"""
    text{{font-family:'Inter','Segoe UI',Helvetica,Arial,sans-serif}}
    .m{{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace}}
    @keyframes draw{{0%,4%{{stroke-dashoffset:100}}16%,86%{{stroke-dashoffset:0}}96%,100%{{stroke-dashoffset:100}}}}
    .draw{{stroke-dasharray:100;stroke-dashoffset:100;animation:draw 14s ease-in-out infinite}}
    @keyframes marker{{0%,5%{{stroke-dashoffset:100}}17%,86%{{stroke-dashoffset:0}}96%,100%{{stroke-dashoffset:100}}}}
    .marker{{stroke-dasharray:100;stroke-dashoffset:100;animation:marker 14s ease-out infinite}}
    @keyframes pop{{0%,7%{{opacity:0;transform:translateY(12px) rotate(-2deg) scale(.94)}}13%,86%{{opacity:1;transform:translateY(0) rotate(0) scale(1)}}96%,100%{{opacity:0;transform:translateY(7px) scale(.97)}}}}
    .step,.metric{{transform-box:fill-box;transform-origin:center;animation:pop 14s ease-in-out infinite}}
    .step-static{{opacity:1;transform:none}}
    .step1{{animation-delay:.18s}}.step2{{animation-delay:.36s}}.step3{{animation-delay:.54s}}
    .met0{{animation-delay:.3s}}.met1{{animation-delay:.48s}}.met2{{animation-delay:.66s}}
    @keyframes wiggle{{0%,80%,100%{{transform:rotate(0)}}84%{{transform:rotate(8deg)}}88%{{transform:rotate(-6deg)}}92%{{transform:rotate(2deg)}}}}
    .star{{transform-box:fill-box;transform-origin:center;animation:wiggle 5s ease-in-out infinite}}
    @keyframes blink{{0%,45%,100%{{opacity:1}}50%{{opacity:.25}}}}
    .spark{{animation:blink 1.8s steps(1) infinite}}
    @media(prefers-reduced-motion:reduce){{.draw,.marker,.step,.metric,.star,.spark{{animation:none;opacity:1;stroke-dashoffset:0}}}}
    """
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(p["alt"])}">
<style>{css}</style>
<g transform="rotate(-.45 500 185)">
<rect x="27" y="20" width="956" height="360" rx="13" fill="{a}"/>
<rect x="18" y="11" width="956" height="360" rx="13" fill="#f6f1e7" stroke="#15151a" stroke-width="3"/>
<g opacity=".8">
<path d="M18 54 H974 M18 88 H974 M18 122 H974 M18 156 H974 M18 190 H974 M18 224 H974 M18 258 H974 M18 292 H974 M18 326 H974" stroke="#c9d3ea" stroke-width="1"/>
<path d="M104 11 V337" stroke="#ff6b6b" stroke-width="1.6" stroke-opacity=".8"/>
</g>
<g fill="#15151a" stroke="#15151a" stroke-width="2"><circle cx="53" cy="72" r="8"/><circle cx="53" cy="112" r="8"/><circle cx="53" cy="152" r="8"/><circle cx="53" cy="192" r="8"/><circle cx="53" cy="232" r="8"/><circle cx="53" cy="272" r="8"/></g>
<g transform="rotate(-2 200 27)"><rect x="135" y="4" width="178" height="28" fill="{h}" fill-opacity=".9"/><text x="224" y="23" text-anchor="middle" class="m" font-size="11" font-weight="700" letter-spacing="2" fill="#15151a">PROJECT FILE / {p["num"]}</text></g>
<text x="930" y="40" text-anchor="end" class="m" font-size="11" letter-spacing="1.4" fill="#686b72">SHIPPED SYSTEMS · FIELD NOTES</text>
<text x="135" y="76" class="m" font-size="11" font-weight="700" letter-spacing="2" fill="#15151a">{e(p["kind"])}</text>
<path class="marker" pathLength="100" d="M132 105 Q270 99 420 104 T706 102" fill="none" stroke="{a}" stroke-width="44" stroke-linecap="round" stroke-opacity=".92"/>
<text x="135" y="124" font-size="58" font-weight="900" letter-spacing="-2.5" fill="#15151a">{e(p["name"])}</text>
<text x="137" y="151" font-size="18" font-weight="700" fill="#15151a">{e(p["tagline"])}</text>
<text x="137" y="176" font-size="13.5" fill="#45464a">{e(p["description"])}</text>
<g>{''.join(flow)}</g>
<g>{''.join(stats)}</g>
<text x="135" y="362" class="m" font-size="10.5" font-weight="700" letter-spacing=".55" fill="#45464a">{e(p["stack"])}</text>
<text x="930" y="362" text-anchor="end" class="m" font-size="10.5" font-weight="700" fill="#15151a">{e(p["proof"])}</text>
<path class="draw" pathLength="100" d="M134 369 Q190 361 246 369 T358 369 T470 369 T582 369 T694 369 T806 369 T918 369" fill="none" stroke="{a}" stroke-width="4" stroke-linecap="round"/>
<g class="star" transform="translate(900 118)"><path d="M0 -24 L7 -7 L25 0 L7 7 L0 25 L-7 7 L-25 0 L-7 -7 Z" fill="{h}" stroke="#15151a" stroke-width="2.5" stroke-linejoin="round"/></g>
<g transform="rotate(7 820 75)"><rect x="785" y="58" width="108" height="27" rx="3" fill="{a}" stroke="#15151a" stroke-width="2"/><text x="839" y="76" text-anchor="middle" class="m" font-size="10" font-weight="700" fill="#15151a">{e(p["note"])}</text></g>
<path class="draw" pathLength="100" d="M746 158 C788 140 832 144 865 160 M850 148 L866 160 L848 165" fill="none" stroke="#15151a" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
<text x="873" y="185" class="m" font-size="9" fill="#6b6b70" transform="rotate(5 873 185)">the important bit ↗</text>
<path d="M18 371 L974 371" stroke="#15151a" stroke-width="2"/>
</g>
</svg>'''

if __name__ == "__main__":
    for p in PROJECTS:
        out = UI / p["file"]
        out.write_text(build(p), encoding="utf-8")
        print(f"{out.name}: {out.stat().st_size:,} bytes")
