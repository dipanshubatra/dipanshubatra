#!/usr/bin/env python3
"""Tech stack as one tidy notebook page, matching the project cards."""
from pathlib import Path
import html

ROOT = Path(__file__).resolve().parents[1]
INK = "#17181c"
ROWS = [
    ("CORE", "#ffe14d", ["Java 17 / 21", "Spring Boot 3", "Spring Security", "Hibernate / JPA", "REST APIs"]),
    ("SECURITY", "#ff7eb6", ["JWT rotation", "OAuth2", "RBAC", "Rate limiting · Bucket4j"]),
    ("SYSTEMS", "#8fb0ff", ["Distributed Systems", "Circuit Breakers", "Async Processing", "Resilience4j", "HikariCP"]),
    ("DATA", "#b8f35b", ["PostgreSQL", "MySQL", "Redis · distributed locks"]),
    ("TOOLS", "#c4a7ff", ["Docker", "GitHub Actions", "Maven", "JUnit 5", "JMeter", "Postman", "Cashfree", "Cloudinary", "React"]),
]
LEFT, RIGHT, GAP, CH = 250, 940, 14, 7.9


def build():
    css = ["text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace;fill:#17181c}"]
    body, rules, y, t = [], [], 98, 3.0

    def anim(name, at, start):
        css.append(f"@keyframes {name}{{0%,{at:.1f}%{{opacity:0;transform:{start}}}{at+2.6:.1f}%{{opacity:1;transform:translate(0,-3px) scale(1.06)}}"
                   f"{at+4:.1f}%,93%{{opacity:1;transform:none}}98%,100%{{opacity:0;transform:none}}}}"
                   f".{name}{{transform-box:fill-box;transform-origin:center;animation:{name} 14s ease-out infinite}}")

    for r, (label, color, items) in enumerate(ROWS):
        anim(f"l{r}", t, "translate(-40px,0) rotate(-8deg)")
        body.append(f'<g class="l{r}"><path d="M134 {y} H228 L222 {y+9} L228 {y+18} L222 {y+27} L228 {y+36} H134 L140 {y+27} L134 {y+18} L140 {y+9} Z" fill="{color}" stroke="{INK}" stroke-width="2"/>'
                    f'<text x="181" y="{y+23}" text-anchor="middle" font-size="11.5" font-weight="800" letter-spacing="1.4">{label}</text></g>')
        x = LEFT
        for i, item in enumerate(items):
            w = round(len(item) * CH + 28)
            if x + w > RIGHT:
                x, y = LEFT, y + 48
            anim(f"c{r}_{i}", t + 1.5 + i * 1.3, "translate(0,-24px) scale(.6)")
            body.append(f'<g class="c{r}_{i}"><rect x="{x+4}" y="{y+4}" width="{w}" height="36" rx="9" fill="{color}"/>'
                        f'<rect x="{x}" y="{y}" width="{w}" height="36" rx="9" fill="#fffdf8" stroke="{INK}" stroke-width="2.2"/>'
                        f'<text x="{x+w/2}" y="{y+23}" text-anchor="middle" font-size="13" font-weight="700">{html.escape(item)}</text></g>')
            x += w + GAP
        y += 62
        t += 9
        if r < len(ROWS) - 1:
            rules.append(f'<path d="M134 {y-13} q18 -6 36 0 t36 0" fill="none" stroke="{color}" stroke-width="3" stroke-linecap="round"/>')

    anim("chai", 58, "scale(2) rotate(18deg)")
    H = y + 58
    body.append(f'<g transform="rotate(-3 850 {y+12})"><g class="chai"><rect x="766" y="{y-3}" width="168" height="30" rx="5" fill="#ffe14d" stroke="{INK}" stroke-width="2"/>'
                f'<text x="850" y="{y+17}" text-anchor="middle" font-size="11.5" font-weight="800">+ chai, obviously</text></g></g>')
    css.append("@keyframes sweep{0%,62%{stroke-dashoffset:100;opacity:0}62.2%{opacity:1}76%,93%{stroke-dashoffset:0;opacity:1}98%,100%{stroke-dashoffset:0;opacity:0}}"
               ".sweep{stroke-dasharray:100;animation:sweep 14s linear infinite}@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    lines = "".join(f"M20 {v}H970 " for v in range(58, H - 40, 36))
    holes = "".join(f'<circle cx="55" cy="{v}" r="7" fill="{INK}"/>' for v in range(80, H - 60, 46))
    alt = "Tech stack. " + " ".join(f"{l.title()}: {', '.join(i)}." for l, _, i in ROWS)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{H}" viewBox="0 0 1000 {H}" role="img" aria-label="{html.escape(alt)}">
<style>{"".join(css)}</style>
<rect x="30" y="24" width="950" height="{H-34}" rx="15" fill="#c4a7ff"/>
<rect x="20" y="14" width="950" height="{H-34}" rx="15" fill="#f7f3e9" stroke="{INK}" stroke-width="2.8"/>
<path d="{lines}" stroke="#b8c6dc" opacity=".45"/><path d="M112 14V{H-20}" stroke="#ed8585" stroke-width="1.5" opacity=".6"/>{holes}
<g transform="rotate(-2 223 30)"><path d="M139 12H311L307 39H143Z" fill="#ffe14d"/><text x="225" y="30" text-anchor="middle" font-size="10.5" font-weight="800" letter-spacing="1.8">TOOLBOX / STACK</text></g>
<text x="940" y="46" text-anchor="end" font-size="10.5" letter-spacing="1.4" opacity=".65">FIELD NOTES  /  ENGINEERING</text>
{"".join(rules)}{"".join(body)}
<path class="sweep" pathLength="100" d="M134 {H-40} q60 -8 120 0 t120 0 t120 0 t120 0 t120 0" fill="none" stroke="#ff7eb6" stroke-width="3.5" stroke-linecap="round"/>
</svg>'''


if __name__ == "__main__":
    out = ROOT / "assets" / "ui" / "stack-sheet.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
