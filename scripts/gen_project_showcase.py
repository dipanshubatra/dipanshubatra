#!/usr/bin/env python3
"""Premium phonk/editorial project showcases for the GitHub profile.

Creates two consistent, compact SVG case studies. The visual language is
dark, high-contrast and kinetic, with restrained accent colours and a
single entrance sequence. No perpetual glitch, glow or scanline loops.
"""
from pathlib import Path
import base64
import html

ROOT = Path(__file__).resolve().parents[1]
UI = ROOT / "assets" / "ui"
SHOTS = ROOT / "assets" / "shots"
W, H = 1000, 390

PROJECTS = [
    {
        "file": "showcase-novamart.svg",
        "num": "01",
        "name": "NOVAMART",
        "eyebrow": "DISTRIBUTED COMMERCE",
        "accent": "#ff5964",
        "accent_dim": "#ff5964",
        "tagline": "A checkout flow that means it when it says paid once.",
        "flow": ["CHECKOUT", "PAYMENT", "INVENTORY"],
        "metrics": [("0%", "ERROR RATE"), ("182ms", "AVG LATENCY"), ("326ms", "P95 LATENCY")],
        "proof": "5,250+ CONCURRENT REQUESTS",
        "stack": "JAVA 17  /  SPRING BOOT 3  /  REDIS  /  POSTGRESQL",
        "shot": "novamart.webp",
        "alt": "NovaMart distributed e-commerce platform. 0 percent error rate, 182ms average latency, 326ms P95 latency and 5,250 plus concurrent requests. Java 17, Spring Boot 3, Redis and PostgreSQL.",
        "caption": "LIVE PRODUCT INTERFACE  /  COMMERCE",
    },
    {
        "file": "showcase-cronvault.svg",
        "num": "02",
        "name": "CRONVAULT",
        "eyebrow": "DISTRIBUTED JOB ORCHESTRATION",
        "accent": "#c4ef69",
        "accent_dim": "#c4ef69",
        "tagline": "Crash-safe scheduling. Every job gets one execution.",
        "flow": ["SCHEDULE", "LOCK", "EXECUTE", "RECOVER"],
        "metrics": [("1×", "EXACTLY-ONCE"), ("9", "RBAC PERMISSIONS"), ("60s", "CRASH RECOVERY")],
        "proof": "ZERO DUPLICATE RUNS",
        "stack": "JAVA 21  /  SPRING BOOT 3  /  REDIS + LUA  /  MYSQL",
        "shot": None,
        "alt": "CronVault multi-tenant distributed job scheduler. Exactly-once execution, 9 RBAC permissions, 60 second crash recovery and zero duplicate runs. Java 21, Spring Boot 3, Redis, Lua and MySQL.",
        "caption": "CONTROL PLANE  /  JOB EXECUTION",
    },
]

def esc(value):
    return html.escape(str(value), quote=True)

def screenshot_data(filename):
    path = SHOTS / filename
    return base64.b64encode(path.read_bytes()).decode("ascii")

def dashboard(accent):
    # A purpose-built interface visual for CronVault; no fabricated project metrics.
    rows = [
        ("invoice-sync", "*/5 * * * *", "DONE", "#c4ef69"),
        ("order-reconcile", "0 * * * *", "RUNNING", "#77b7ff"),
        ("nightly-backup", "0 2 * * *", "LOCKED", "#ff9b70"),
        ("email-digest", "30 8 * * 1", "QUEUED", "#c7a4ff"),
    ]
    out = [
        '<rect x="548" y="84" width="424" height="214" fill="#101318"/>',
        '<text x="566" y="108" class="mono" font-size="10" fill="#a3a7b0" letter-spacing="1.4">TENANT / ACME-WORKSPACE</text>',
        '<text x="566" y="132" font-size="17" font-weight="700" fill="#f1f1ed">Job execution</text>',
        '<text x="947" y="131" text-anchor="end" class="mono" font-size="10" fill="#8d929b">4 ACTIVE</text>',
        '<line x1="566" y1="145" x2="954" y2="145" stroke="#2b3038"/>',
        '<text x="566" y="163" class="mono" font-size="9" fill="#777e89">JOB</text>',
        '<text x="775" y="163" class="mono" font-size="9" fill="#777e89">SCHEDULE</text>',
        '<text x="937" y="163" text-anchor="end" class="mono" font-size="9" fill="#777e89">STATE</text>',
    ]
    y = 182
    for name, cron, status, color in rows:
        out += [
            f'<rect x="558" y="{y-17}" width="404" height="31" rx="4" fill="#171b22"/>',
            f'<text x="570" y="{y+3}" class="mono" font-size="11" fill="#e5e7eb">{name}</text>',
            f'<text x="775" y="{y+3}" class="mono" font-size="10" fill="#9298a3">{cron}</text>',
            f'<rect x="866" y="{y-10}" width="82" height="18" rx="9" fill="{color}" fill-opacity=".13" stroke="{color}" stroke-opacity=".6"/>',
            f'<circle cx="878" cy="{y-1}" r="3" fill="{color}"/>',
            f'<text x="887" y="{y+3}" class="mono" font-size="8.5" font-weight="700" fill="{color}">{status}</text>',
        ]
        y += 29
    out += [
        '<text x="566" y="290" class="mono" font-size="9" fill="#7e8590">LOCK OWNER  /  TENANT-SCOPED  /  AUDIT TRAIL</text>',
    ]
    return "".join(out)

def build(p):
    ac = p["accent"]
    # Project preview is either the actual NovaMart screenshot or a clean,
    # purpose-built CronVault control-plane illustration.
    if p["shot"]:
        visual = (
            '<image href="data:image/webp;base64,' + screenshot_data(p["shot"]) +
            '" x="548" y="84" width="424" height="214" preserveAspectRatio="xMinYMin slice"/>'
        )
    else:
        visual = dashboard(ac)

    flow = []
    x = 42
    for i, label in enumerate(p["flow"]):
        flow.append(f'<text x="{x}" y="204" class="mono" font-size="10" font-weight="700" letter-spacing=".8" fill="#c7c8cb">{esc(label)}</text>')
        if i < len(p["flow"]) - 1:
            flow.append(f'<path d="M{x + len(label)*6.3 + 8} 200 l9 0 m-4 -4 l4 4 -4 4" fill="none" stroke="{ac}" stroke-width="1.5"/>')
        x += len(label) * 6.3 + 42

    metrics = []
    mx = 42
    for i, (value, label) in enumerate(p["metrics"]):
        metrics.append(
            f'<g class="metric m{i}"><text x="{mx}" y="282" class="number">{esc(value)}</text>'
            f'<text x="{mx+1}" y="302" class="mono metric-label">{esc(label)}</text></g>'
        )
        if i < 2:
            metrics.append(f'<line x1="{mx+119}" y1="258" x2="{mx+119}" y2="307" stroke="#34363c" stroke-width="1"/>')
        mx += 137

    defs = f"""
    <defs>
      <clipPath id="screenClip"><rect x="548" y="84" width="424" height="214" rx="5"/></clipPath>
      <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
        <path d="M32 0H0V32" fill="none" stroke="#fff" stroke-opacity=".035" stroke-width="1"/>
      </pattern>
      <linearGradient id="screenShade" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#000" stop-opacity="0"/>
        <stop offset="1" stop-color="#000" stop-opacity=".18"/>
      </linearGradient>
    </defs>
    """
    css = f"""
    text {{ font-family: Inter, 'Segoe UI', Arial, sans-serif; }}
    .mono {{ font-family: 'Fira Code', 'SFMono-Regular', Consolas, monospace; }}
    .eyebrow {{ font-size: 10px; font-weight: 700; letter-spacing: 2px; fill: {ac}; }}
    .title {{ font-size: 59px; font-weight: 900; letter-spacing: -2.8px; fill: #f4f2ed; }}
    .tagline {{ font-size: 16px; fill: #c4c5c8; }}
    .number {{ font-size: 34px; font-weight: 800; letter-spacing: -1.2px; fill: #f4f2ed; }}
    .metric-label {{ font-size: 9px; letter-spacing: 1.25px; fill: {ac}; }}
    .stack {{ font-size: 10px; letter-spacing: .45px; fill: #a5a7ad; }}
    .reveal {{ opacity: 0; animation: rise .72s cubic-bezier(.2,.75,.25,1) forwards; }}
    .r1 {{ animation-delay: .08s; }} .r2 {{ animation-delay: .2s; }}
    .r3 {{ animation-delay: .34s; }} .r4 {{ animation-delay: .48s; }}
    .m0 {{ animation-delay: .48s; }} .m1 {{ animation-delay: .61s; }} .m2 {{ animation-delay: .74s; }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(13px); }} to {{ opacity: 1; transform: translateY(0); }} }}
    @keyframes draw {{ from {{ stroke-dashoffset: 520; }} to {{ stroke-dashoffset: 0; }} }}
    .draw {{ stroke-dasharray: 520; stroke-dashoffset: 520; animation: draw 1.15s ease-out .18s forwards; }}
    .scan {{ opacity: 0; animation: scan 1.25s ease-out .55s 1 both; }}
    @keyframes scan {{ 0% {{ opacity: 0; transform: translateX(-420px); }} 35% {{ opacity: .13; }} 100% {{ opacity: 0; transform: translateX(420px); }} }}
    @media (prefers-reduced-motion: reduce) {{
      .reveal, .draw, .scan {{ animation: none; opacity: 1; stroke-dashoffset: 0; }}
    }}
    """
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(p["alt"])}">
{defs}
<style>{css}</style>
<rect width="1000" height="390" fill="#0b0d10"/>
<rect width="1000" height="390" fill="url(#grid)"/>
<rect x="0" y="0" width="5" height="390" fill="{ac}"/>
<text x="42" y="38" class="mono eyebrow">{esc(p["eyebrow"])}  /  CASE {p["num"]}</text>
<text x="958" y="38" text-anchor="end" class="mono" font-size="10" letter-spacing="1.2" fill="#8f939b">LIVE SYSTEM  <tspan fill="{ac}">●</tspan></text>
<text x="405" y="178" text-anchor="middle" font-size="126" font-weight="900" letter-spacing="-8" fill="none" stroke="{ac}" stroke-opacity=".13" stroke-width="1.4">{p["num"]}</text>
<text x="42" y="92" class="title reveal r1">{esc(p["name"])}</text>
<text x="42" y="126" class="tagline reveal r2">{esc(p["tagline"])}</text>
<g class="reveal r3">{"".join(flow)}</g>
<line x1="42" y1="226" x2="470" y2="226" stroke="#34363c"/>
<g>{"".join(metrics)}</g>
<text x="42" y="341" class="mono stack">{esc(p["stack"])}</text>
<text x="42" y="365" class="mono" font-size="9" letter-spacing="1.3" fill="{ac}">{esc(p["proof"])}</text>
<g class="reveal r4">
  <rect x="532" y="66" width="456" height="252" rx="8" fill="#050607" stroke="#383b42" stroke-width="1.5"/>
  <rect x="548" y="84" width="424" height="214" rx="5" fill="#101318"/>
  <g clip-path="url(#screenClip)">{visual}<rect x="548" y="84" width="424" height="214" fill="url(#screenShade)"/></g>
  <rect x="548" y="84" width="424" height="214" rx="5" fill="none" stroke="#555861" stroke-opacity=".65"/>
  <rect x="548" y="84" width="424" height="24" fill="#1b1e24"/>
  <circle cx="564" cy="96" r="3.5" fill="#ff625d"/><circle cx="576" cy="96" r="3.5" fill="#e9b44c"/><circle cx="588" cy="96" r="3.5" fill="#75c879"/>
  <text x="760" y="100" text-anchor="middle" class="mono" font-size="8.5" fill="#a8abb2">{'martnova.vercel.app' if p['shot'] else 'cron-vaul-frontend.vercel.app'}</text>
  <rect class="scan" x="548" y="84" width="34" height="214" fill="#fff"/>
</g>
<text x="548" y="337" class="mono" font-size="9" letter-spacing="1.3" fill="#858a93">{esc(p["caption"])}</text>
<path class="draw" d="M532 326 H988" fill="none" stroke="{ac}" stroke-width="2"/>
<text x="958" y="365" text-anchor="end" class="mono" font-size="9" letter-spacing="1.1" fill="#666b74">DIPANSHU BATRA  /  BACKEND SYSTEMS</text>
<rect x=".5" y=".5" width="999" height="389" fill="none" stroke="#292c32"/>
</svg>'''

if __name__ == "__main__":
    for project in PROJECTS:
        output = UI / project["file"]
        output.write_text(build(project), encoding="utf-8")
        print(f"{output.name}: {output.stat().st_size:,} bytes")
