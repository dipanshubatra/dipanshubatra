#!/usr/bin/env python3
"""Polished animated notebook project cards for the GitHub profile."""
from pathlib import Path
import html

ROOT = Path(__file__).resolve().parents[1]
UI = ROOT / "assets" / "ui"
W, H = 1000, 400

PROJECTS = [
    {
        "file": "project-note-novamart.svg", "num": "01", "name": "NOVAMART",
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
        "file": "project-note-cronvault.svg", "num": "02", "name": "CRONVAULT",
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

def build(p):
    a, h = p["accent"], p["highlight"]
    nodes = []
    xs = [142, 352, 562, 772]
    for i, label in enumerate(p["flow"]):
        x = xs[i]
        nodes.append(f"""
        <g class="node n{i}">
          <rect x="{x}" y="211" width="150" height="42" rx="9" fill="#fffdf8" stroke="#17181c" stroke-width="2.2"/>
          <text x="{x+75}" y="237" text-anchor="middle" class="mono node-label">{e(label)}</text>
          <path d="M{x+9} 259 Q{x+45} 264 {x+78} 259 T{x+141} 259" fill="none" stroke="{a}" stroke-width="2.8" stroke-linecap="round"/>
        </g>""")
        if i < 3:
            nodes.append(f"""
            <g class="connector c{i}">
              <path d="M{x+157} 232 C{x+170} 218 {x+183} 246 {x+195} 232" fill="none" stroke="#17181c" stroke-width="2.4" stroke-linecap="round"/>
              <path d="M{x+186} 224 L{x+196} 232 L{x+185} 239" fill="none" stroke="#17181c" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
              <path class="travel" d="M{x+158} 232 C{x+171} 218 {x+183} 246 {x+195} 232" fill="none" stroke="{a}" stroke-width="2.4" stroke-linecap="round"/>
            </g>""")
    metrics = []
    mx = [145, 390, 635]
    for i, (value, label) in enumerate(p["stats"]):
        x = mx[i]
        fill = h if i == 1 else a
        metrics.append(f"""
        <g class="metric metric{i}">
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
    @keyframes enter{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:translateY(0)}}}}
    .node,.metric,.annotation{{opacity:0;transform-box:fill-box;transform-origin:center;animation:enter .72s cubic-bezier(.2,.75,.25,1) forwards}}
    .n0{{animation-delay:.12s}}.n1{{animation-delay:.22s}}.n2{{animation-delay:.32s}}.n3{{animation-delay:.42s}}
    .metric0{{animation-delay:.48s}}.metric1{{animation-delay:.58s}}.metric2{{animation-delay:.68s}}
    .annotation{{animation-delay:.82s}}
    @keyframes markerDraw{{0%{{stroke-dashoffset:100}}55%,100%{{stroke-dashoffset:0}}}}
    .marker{{stroke-dasharray:100;stroke-dashoffset:100;animation:markerDraw 1.4s cubic-bezier(.25,.7,.25,1) .1s both}}
    @keyframes underlineDraw{{0%{{stroke-dashoffset:100}}65%,100%{{stroke-dashoffset:0}}}}
    .underline{{stroke-dasharray:100;stroke-dashoffset:100;animation:underlineDraw 1.8s ease-out .55s both}}
    @keyframes dashFlow{{to{{stroke-dashoffset:-28}}}}
    .travel{{stroke-dasharray:3 8;animation:dashFlow 2.4s linear infinite}}
    @keyframes starFloat{{0%,100%{{transform:translateY(0) rotate(-5deg)}}50%{{transform:translateY(-4px) rotate(5deg)}}}}
    .star{{transform-box:fill-box;transform-origin:center;animation:starFloat 5s ease-in-out infinite}}
    @keyframes noteSway{{0%,100%{{transform:rotate(2deg)}}50%{{transform:rotate(0deg)}}}}
    .tape{{transform-box:fill-box;transform-origin:center;animation:noteSway 6s ease-in-out infinite}}
    @media(prefers-reduced-motion:reduce){{.node,.metric,.annotation,.marker,.underline,.travel,.star,.tape{{animation:none;opacity:1;stroke-dashoffset:0}}}}
    """
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(p["alt"])}">
<style>{css}</style>
<rect x="30" y="24" width="950" height="352" rx="15" fill="{a}" opacity=".95"/>
<rect x="20" y="14" width="950" height="352" rx="15" class="paper"/>
<g opacity=".48">
 <path d="M20 58H970 M20 94H970 M20 130H970 M20 166H970 M20 202H970 M20 238H970 M20 274H970 M20 310H970 M20 346H970" stroke="#b8c6dc" stroke-width="1"/>
 <path d="M112 14V366" stroke="#ed8585" stroke-width="1.5"/>
</g>
<g fill="#17181c"><circle cx="55" cy="75" r="7"/><circle cx="55" cy="117" r="7"/><circle cx="55" cy="159" r="7"/><circle cx="55" cy="201" r="7"/><circle cx="55" cy="243" r="7"/><circle cx="55" cy="285" r="7"/></g>
<g class="tape" transform="rotate(-2 223 30)">
 <path d="M139 12 L311 12 L307 39 L143 39 Z" fill="{h}" opacity=".94"/>
 <text x="225" y="30" text-anchor="middle" class="mono" font-size="10.5" font-weight="800" letter-spacing="1.8" fill="#17181c">PROJECT FILE / {p["num"]}</text>
</g>
<text x="925" y="42" text-anchor="end" class="mono" font-size="10.5" letter-spacing="1.4" fill="#6c7077">FIELD NOTES  /  ENGINEERING</text>
<text x="139" y="78" class="mono" font-size="10.5" font-weight="800" letter-spacing="2" fill="#42454b">{e(p["kind"])}</text>
<path class="marker" pathLength="100" d="M135 111 Q270 101 420 108 T700 105" fill="none" stroke="{a}" stroke-width="34" stroke-linecap="round" opacity=".82"/>
<text x="139" y="130" font-size="57" font-weight="900" letter-spacing="-2.7" fill="#17181c">{e(p["name"])}</text>
<text x="141" y="158" font-size="18" font-weight="750" fill="#17181c">{e(p["tagline"])}</text>
<text x="141" y="184" font-size="13.5" fill="#53565d">{e(p["description"])}</text>
<g>{''.join(nodes)}</g>
<g>{''.join(metrics)}</g>
<text x="140" y="389" class="mono" font-size="10" font-weight="750" letter-spacing=".45" fill="#45484f">{e(p["stack"])}</text>
<text x="925" y="389" text-anchor="end" class="mono" font-size="10" font-weight="800" letter-spacing=".45" fill="#17181c">{e(p["proof"])}</text>
<path class="underline" pathLength="100" d="M140 394 Q220 387 300 394 T460 394 T620 394 T780 394 T925 394" fill="none" stroke="{a}" stroke-width="3.5" stroke-linecap="round"/>
<g class="star" transform="translate(906 118)">
 <path d="M0 -22 L6 -6 L22 0 L6 6 L0 22 L-6 6 L-22 0 L-6 -6 Z" fill="{h}" stroke="#17181c" stroke-width="2.3" stroke-linejoin="round"/>
</g>
<g class="annotation" transform="rotate(5 825 78)">
 <rect x="773" y="61" width="125" height="26" rx="4" fill="{h}" stroke="#17181c" stroke-width="1.8"/>
 <text x="835" y="78" text-anchor="middle" class="mono" font-size="9" font-weight="800" fill="#17181c">{e(p["note"])}</text>
</g>
<path class="underline" pathLength="100" d="M748 162 Q800 144 861 160 M848 150 L862 160 L845 165" fill="none" stroke="#17181c" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="20" y="14" width="950" height="352" rx="15" fill="none" stroke="#17181c" stroke-width="2.8"/>
</svg>'''

if __name__ == "__main__":
    for p in PROJECTS:
        out = UI / p["file"]
        out.write_text(build(p), encoding="utf-8")
        print(f"{out.name}: {out.stat().st_size:,} bytes")
