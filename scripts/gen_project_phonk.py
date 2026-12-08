#!/usr/bin/env python3
"""Projects v14 'PHONK': black VHS banner, chrome Impact title with RGB-split glitch, neon red/purple frame with the live site,
speed streaks, scanlines, REC HUD, hard-cut loop (8s). Few animated parts: glitch copies (steps), streaks, flash, stats punch.
Outputs assets/ui/phonk-novamart.svg, phonk-cronvault.svg.   Run: python3 scripts/gen_project_phonk.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_project_cards as g
import gen_project_paper as gp

W, H, T = 1000, 330, 8.0
CYAN = "#00e5ff"

def pct(t):
    return f"{t / T * 100:.3f}"

def bursts(times, a, b="none", w=.12):
    """keyframe body: value a during bursts, b otherwise (steps)."""
    s = [f"0%{{transform:{b}}}"]
    for t in times:
        s.append(f"{pct(t)}%{{transform:{a}}}{pct(t + w)}%{{transform:{b}}}")
    return "".join(s) + f"100%{{transform:{b}}}"

def build(p):
    P, S = p["primary"], CYAN
    css = ("text{font-family:'Inter','Segoe UI',Helvetica,Arial,sans-serif}.m{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace;font-weight:700}"
           ".imp{font-weight:900;font-family:Impact,'Haettenschweiler','Arial Narrow Bold','Arial Black',sans-serif}"
           f".an{{animation-duration:{T}s;animation-iteration-count:infinite;animation-fill-mode:both;animation-timing-function:steps(1,end);transform-box:fill-box;transform-origin:center}}"
           ".sk{animation:sk .9s linear infinite}@keyframes sk{from{transform:translateX(0)}to{transform:translateX(90px)}}"
           ".bl{animation:bl 1s steps(1,end) infinite}@keyframes bl{0%{opacity:1}50%{opacity:0}}")
    # root hard cut + flash
    css += f"@keyframes root{{0%,{pct(7.55)}%{{opacity:1}}{pct(7.56)}%,100%{{opacity:0}}}}"
    css += f"@keyframes flash{{0%{{opacity:.9}}{pct(.12)}%{{opacity:.5}}{pct(.2)}%,100%{{opacity:0}}}}"
    css += (f"@keyframes pulse{{0%,{pct(2.6)}%{{opacity:0}}{pct(2.62)}%{{opacity:.22}}{pct(2.72)}%{{opacity:0}}"
            f"{pct(5.0)}%{{opacity:0}}{pct(5.02)}%{{opacity:.22}}{pct(5.14)}%,100%{{opacity:0}}}}")
    css += (f"@keyframes bars{{0%,{pct(2.6)}%{{opacity:0}}{pct(2.62)}%{{opacity:1;transform:translateX(12px)}}{pct(2.72)}%{{opacity:0}}"
            f"{pct(5.0)}%{{opacity:0}}{pct(5.02)}%{{opacity:1;transform:translateX(-14px)}}{pct(5.14)}%,100%{{opacity:0}}}}")
    # title: flicker in, then glitch copies jitter in bursts
    css += (f"@keyframes tin{{0%,{pct(.28)}%{{opacity:0}}{pct(.3)}%{{opacity:1}}{pct(.38)}%{{opacity:0}}{pct(.44)}%{{opacity:1}}"
            f"{pct(.5)}%{{opacity:0}}{pct(.55)}%,100%{{opacity:1}}}}")
    css += f"@keyframes red{{{bursts([.6, 1.9, 3.4, 5.8, 6.6], 'translate(7px,-2px)', 'translate(3px,0)')}}}"
    css += f"@keyframes cyn{{{bursts([.6, 1.9, 3.4, 5.8, 6.6], 'translate(-7px,2px)', 'translate(-3px,0)')}}}"
    css += f"@keyframes jig{{{bursts([.6, 3.4, 5.8], 'translate(-5px,0)')}}}"
    css += (f"@keyframes frm{{0%,{pct(.02)}%{{opacity:0;transform:translateX(160px)}}{pct(.3)}%,100%{{opacity:1;transform:none}}}}")
    for i in range(3):
        a = .75 + i * .16
        css += (f"@keyframes st{i}{{0%,{pct(a)}%{{opacity:0;transform:scale(1.5)}}{pct(a+.1)}%,100%{{opacity:1;transform:none}}}}")
    css += (f"@keyframes hud{{0%,{pct(.45)}%{{opacity:0}}{pct(.5)}%,100%{{opacity:1}}}}"
            f"@keyframes tag{{0%,{pct(.6)}%{{opacity:0}}{pct(.64)}%{{opacity:1}}{pct(.7)}%{{opacity:0}}{pct(.74)}%,100%{{opacity:1}}}}"
            f"@keyframes stk{{0%,{pct(1.2)}%{{opacity:0}}{pct(1.24)}%,100%{{opacity:1}}}}")
    EASE = "animation-timing-function:cubic-bezier(.2,.9,.3,1)"
    F = [(600, 34), (976, 20), (976, 254), (562, 266)]
    fp = " ".join(f"{x},{y}" for x, y in F)
    streaks = "".join(f'<line x1="{x}" y1="330" x2="{x+90}" y2="0" stroke="{P if i % 2 == 0 else "#7c3aed"}" stroke-width="{2 if i % 3 else 4}" stroke-opacity="{.16 if i % 2 else .1}"/>'
                      for i, x in enumerate(range(-180, 1000, 90)))
    defs = (f'<clipPath id="card"><polygon points="0,0 1000,0 1000,296 966,330 0,330"/></clipPath><clipPath id="fr"><polygon points="{fp}"/></clipPath>'
            '<pattern id="sl" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="2" fill="#000" fill-opacity=".38"/></pattern>'
            '<linearGradient id="ch" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#e8e8ee"/><stop offset="1" stop-color="#9a9aa6"/></linearGradient>'
            '<linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".78"/></linearGradient>'
            '<radialGradient id="vg" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".7"/></radialGradient>')
    o = [f'<rect width="1000" height="330" fill="#08080a"/>',
         f'<g class="an" style="animation-name:jig;animation-duration:{T}s"></g>',
         f'<g class="sk">{streaks}</g>',
         f'<text class="imp" x="330" y="330" font-size="300" fill="none" stroke="{P}" stroke-width="2" stroke-opacity=".16">{p["num"]}</text>']
    # HUD
    o.append(f'<g class="an" style="animation-name:hud"><circle class="bl" cx="54" cy="36" r="5.5" fill="{P}"/>'
             f'<text class="m" x="66" y="41" font-size="13" fill="{P}" letter-spacing="2">REC</text>'
             f'<text class="m" x="116" y="41" font-size="12" fill="#fff" fill-opacity=".75" letter-spacing="1.5">PLAY ▶  PROJECT {p["num"]} / 02</text></g>')
    # title (chrome + RGB split)
    tl = p["tl"]
    ttxt = lambda col, extra="": f'<text class="imp" x="0" y="0" font-size="96" fill="{col}" textLength="{tl}" lengthAdjust="spacingAndGlyphs" {extra}>{p["name"]}</text>'
    o.append(f'<g transform="translate(52 150) skewX(-10)"><g class="an" style="animation-name:tin">'
             f'<g class="an" style="animation-name:cyn">{ttxt(S)}</g><g class="an" style="animation-name:red">{ttxt(P)}</g>'
             f'<g class="an" style="animation-name:jig">{ttxt("url(#ch)")}</g></g></g>')
    o.append(f'<g class="an" style="animation-name:stk"><text class="m" x="54" y="186" font-size="15" fill="{P}" letter-spacing="1.5">// {p["tagline"]}</text></g>')
    # stats (widths pinned so any fallback font can't collide)
    cx = 52
    for i, (big, lab) in enumerate(p["metrics"]):
        ln = 29 * len(big) + 6
        o.append(f'<g class="an" style="animation-name:st{i};{EASE}"><g transform="translate({cx} 250) skewX(-10)">'
                 f'<text class="imp" x="0" y="0" font-size="54" fill="url(#ch)" textLength="{ln}" lengthAdjust="spacingAndGlyphs">{big}</text></g>'
                 f'<text class="m" x="{cx+2}" y="272" font-size="11" fill="{P}" letter-spacing="1.8">{lab}</text></g>')
        nxt = cx + max(ln, int(len(lab) * 9.3)) + 46
        if i < 2:
            o.append(f'<line x1="{nxt-14}" y1="214" x2="{nxt-28}" y2="270" stroke="{P}" stroke-width="2.5" stroke-opacity=".7"/>')
        cx = nxt
    o.append(f'<g class="an" style="animation-name:stk"><text class="m" x="54" y="308" font-size="11.5" fill="#fff" fill-opacity=".6" letter-spacing="1.2">STACK: {p["stack"]}</text></g>')
    # frame with the site
    inner = f'<rect x="540" y="10" width="460" height="270" fill="#0b0d12"/>'
    inner += (f'<image href="{g.b64(p["shot"])}" x="560" y="20" width="426" height="248" preserveAspectRatio="xMinYMin slice"/>' if p["shot"]
              else gp.mock(556, -14, 424, 281))
    inner += (f'<rect x="540" y="10" width="460" height="270" fill="url(#dk)"/><rect x="540" y="10" width="460" height="270" fill="{P}" fill-opacity=".10"/>'
              f'<rect x="540" y="10" width="460" height="270" fill="url(#sl)"/>'
              f'<g class="an" style="animation-name:bars"><rect x="540" y="88" width="460" height="9" fill="{P}" fill-opacity=".7"/><rect x="540" y="176" width="460" height="6" fill="{S}" fill-opacity=".7"/></g>')
    o.append(f'<g class="an" style="animation-name:frm;{EASE}"><polygon points="{fp}" transform="translate(-5 4)" fill="none" stroke="{S}" stroke-width="2.5" stroke-opacity=".8"/>'
             f'<polygon points="{fp}" fill="none" stroke="{P}" stroke-width="12" stroke-opacity=".18"/>'
             f'<g clip-path="url(#fr)">{inner}</g><polygon points="{fp}" fill="none" stroke="{P}" stroke-width="3.5" stroke-linejoin="miter"/>'
             f'<g class="an" style="animation-name:tag"><rect x="884" y="34" width="80" height="26" fill="{P}" transform="skewX(-10) translate(5 0)"/>'
             f'<circle class="bl" cx="900" cy="47" r="4.5" fill="#fff"/><text class="m" x="910" y="52" font-size="13" fill="#fff" letter-spacing="1.5">LIVE</text></g>'
             f'<text class="m" x="580" y="250" font-size="22" fill="{P}" letter-spacing="2">&gt;&gt;&gt;</text></g>')
    o.append(f'<rect width="1000" height="330" fill="url(#vg)"/><rect width="1000" height="330" fill="url(#sl)" fill-opacity=".5"/>')
    o.append(f'<rect class="an" width="1000" height="330" fill="{P}" style="animation-name:pulse"/>')
    o.append(f'<rect class="an" width="1000" height="330" fill="#fff" style="animation-name:flash"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{p["alt"]}">'
            f'<defs>{defs}</defs><style>{css}</style><g clip-path="url(#card)"><g class="an" style="animation-name:root">{"".join(o)}</g></g>'
            f'<polygon points="0,0 1000,0 1000,296 966,330 0,330" fill="none" stroke="{P}" stroke-width="3"/></svg>')

PROJECTS = {
    "phonk-novamart.svg": dict(
        num="01", primary="#ff2442", shot="novamart.webp", name="NOVAMART", tl=430, tagline="CHARGED x1. ALWAYS.",
        metrics=[("0%", "ERROR RATE"), ("182ms", "AVG LATENCY"), ("326ms", "P95")],
        stack="JAVA 17 // SPRING BOOT 3 // REDIS // POSTGRESQL",
        alt="NovaMart: e-commerce that charges once. 0% error rate, 182ms average, 326ms P95. Java 17, Spring Boot 3, Redis, PostgreSQL."),
    "phonk-cronvault.svg": dict(
        num="02", primary="#a855f7", shot=None, name="CRONVAULT", tl=470, tagline="EVERY JOB. EXACTLY ONCE.",
        metrics=[("1x", "EXACTLY-ONCE"), ("9", "RBAC PERMS"), ("60s", "CRASH RECOVERY")],
        stack="JAVA 21 // SPRING BOOT 3 // REDIS+LUA // MYSQL",
        alt="CronVault: crash-safe cron scheduler, exactly-once runs, 9 RBAC permissions, 60 second crash recovery. Java 21, Spring Boot 3, Redis and Lua, MySQL."),
}

if __name__ == "__main__":
    for fn, p in PROJECTS.items():
        svg = build(p)
        (g.OUT / fn).write_text(svg, encoding="utf-8")
        print(fn, len(svg), "bytes")
