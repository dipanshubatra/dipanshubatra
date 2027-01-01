#!/usr/bin/env python3
"""Open source and GitHub analytics as a small galaxy. Reads the same cached stats, so it refreshes nightly."""
import sys, math, html
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_analytics_sheet as data
from gen_ecsoc_quest import UI, INK, CREAM, PINK, YEL, LIME, box, text

BLUE, PUR, ORG = "#8fb0ff", "#c4a7ff", "#ffb266"
L = f'stroke="{INK}" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"'
CX, CY, RX, RY, T = 300, 268, 226, 178, 24


def disc(r, color):
    return (f'<circle r="{r}" fill="{color}" stroke="#fff" stroke-width="10" paint-order="stroke"/><circle r="{r}" fill="{color}" {L}/>'
            f'<path d="M{-r*.68:.0f} {-r*.28:.0f}A{r*.74:.0f} {r*.74:.0f} 0 0 1 {-r*.12:.0f} {-r*.73:.0f}" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".75"/>')


def build():
    stats, langs, streak, leet = data.load()
    css = ["text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace;fill:#17181c}",
           "@keyframes spin{to{transform:rotate(360deg)}}.spin{animation:spin 30s linear infinite}",
           "@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.05)}}.pulse{animation:pulse 3s ease-in-out infinite}",
           "@keyframes dash{to{stroke-dashoffset:-40}}.orb{animation:dash 2s linear infinite}",
           "@keyframes tw{0%,100%{opacity:.15;transform:scale(.4)}50%{opacity:1;transform:scale(1)}}.tw{transform-box:fill-box;transform-origin:center;animation:tw 2.2s ease-in-out infinite}",
           "@keyframes seg{from{stroke-dasharray:0 100}}@keyframes fill{from{transform:scaleY(0)}}",
           "@keyframes hover{0%,100%{transform:translateY(2px)}50%{transform:translateY(-7px)}}.hover{animation:hover 2.6s ease-in-out infinite}",
           "@keyframes flame{50%{transform:scaleY(1.7)}}.flame{transform-box:fill-box;transform-origin:center top;animation:flame .25s linear infinite}"]
    path = f"M{CX} {CY-RY}a{RX} {RY} 0 1 1 -.1 0Z"
    out = [box(310, 10, 380, 46, INK, 23) + text(500, 40, "★ THE CODE GALAXY ★", 17, extra='style="fill:#ffe14d"')]
    # the sun: every contribution
    rays = "".join(f'<path d="M-9-94L0-116 9-94Z" transform="rotate({k*30})" fill="{ORG}" {L}/>' for k in range(12))
    out.append(f'<path class="orb" d="{path}" fill="none" stroke="#8b8f98" stroke-width="2.5" stroke-dasharray="4 16" stroke-linecap="round"/>')
    out.append(f'<g transform="translate({CX} {CY})"><g class="spin">{rays}</g><g class="pulse">{disc(86, YEL)}{text(0, 6, streak["total"], 38)}{text(0, 32, "contributions", 12.5)}</g></g>')
    # planets riding one orbit, a third of a turn apart
    for i, (num, label, color) in enumerate(((stats["Commits (all time)"], "commits", PINK), (stats["Pull requests"], "pull requests", BLUE), (stats["Public repos"], "public repos", LIME))):
        out.append(f'<g>{disc(58, color)}{text(0, 4, num, 25)}{text(0, 24, label, 9.5)}<animateMotion path="{path}" dur="{T}s" begin="-{i*T/3:.2f}s" repeatCount="indefinite"/></g>')
    # LeetCode ring
    parts = []
    for key, color, name in (("easy", LIME, "easy"), ("medium", YEL, "medium"), ("hard", PINK, "hard")):
        parts.append((int(leet[key].split("/")[0].strip().replace(",", "")), color, name))
    total, run = sum(p[0] for p in parts), 0.0
    out.append(box(590, 78, 390, 194, CREAM, 22) + text(612, 106, "LEETCODE", 13, 900, "start", 'letter-spacing="2"'))
    ring = f'<circle r="60" fill="none" stroke="{INK}" stroke-width="29"/>'
    for i, (n, color, name) in enumerate(parts):
        share = n / total * 100
        ring += (f'<circle r="60" pathLength="100" fill="none" stroke="{color}" stroke-width="23" stroke-dasharray="{share:.2f} {100-share:.2f}" stroke-dashoffset="{-run:.2f}" '
                 f'style="animation:seg 1.4s {i*.35:.2f}s ease-out backwards"/>')
        run += share
        y = 140 + i * 30
        out.append(f'<rect x="782" y="{y-13}" width="16" height="16" rx="5" fill="{color}" {L}/>' + text(808, y, f"{name} {n}", 13.5, 800, "start"))
    out.append(f'<g transform="translate(692 188)"><g transform="rotate(-90)">{ring}</g>{text(0, 4, leet["total"], 30)}{text(0, 22, "solved", 10.5)}</g>')
    out.append(text(782, 238, f"rating {leet['rating']} · peak {leet['peak']}", 10.5, 700, "start"))
    # languages as fuel tanks
    out.append(box(590, 292, 390, 176, CREAM, 22) + text(612, 320, "FUEL MIX", 13, 900, "start", 'letter-spacing="2"'))
    top = max(v for _, v in langs)
    for i, ((name, v), color) in enumerate(zip(langs, (YEL, BLUE, PINK, LIME, PUR))):
        x, h = 614 + i * 72, max(14, 86 * v / top)
        short = "JS" if name == "JavaScript" else name[:6]
        out.append(box(x, 336, 54, 90, "#eef0f4", 12, False) + f'<rect x="{x+4}" y="{422-h:.0f}" width="46" height="{h:.0f}" rx="9" fill="{color}" {L} style="transform-origin:0 422px;animation:fill 1.2s {i*.15:.2f}s cubic-bezier(.2,.9,.3,1.2) backwards"/>'
                   + text(x + 27, 442, short, 10.5) + text(x + 27, 458, f"{v:.0f}%", 10.5, 700))
    # open source rockets
    for i, (name, count, color) in enumerate((("MedTrack", "94 commits", PINK), ("MailGenie", "24 commits", YEL), ("Java / Spring", "16+ repos", LIME))):
        x = 180 + i * 320
        rocket = (f'<path class="flame" d="M-52-9Q-86 0-52 9Z" fill="#ff9f1c" {L}/><path d="M-42-18L-58-30-26-20ZM-42 18L-58 30-26 20Z" fill="{PUR}" {L}/>')
        out.append(f'<g transform="translate({x} 540)"><g class="hover" style="animation-delay:-{i*.8}s">{rocket}'
                   f'<path d="M-50-25H70Q128 0 70 25H-50Q-58 0-50-25Z" fill="{color}" stroke="#fff" stroke-width="9" paint-order="stroke"/><path d="M-50-25H70Q128 0 70 25H-50Q-58 0-50-25Z" fill="{color}" {L}/>'
                   f'<circle cx="84" r="9" fill="{CREAM}" {L}/>' + text(16, -2, name, 13) + text(16, 15, count, 10.5, 700) + '</g></g>')
    for i, (x, y) in enumerate(((36, 70), (556, 90), (40, 470), (566, 300), (530, 478), (200, 38), (820, 36), (974, 520), (330, 500), (660, 500))):
        out.append(f'<g transform="translate({x} {y})"><path class="tw" style="animation-delay:-{i*.31:.2f}s" d="M0-10Q2-2 10 0Q2 2 0 10Q-2 2-10 0Q-2-2 0-10Z" fill="{(YEL, PINK, LIME, BLUE)[i%4]}" stroke="{INK}" stroke-width="1.4"/></g>')
    css.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    alt = (f"Open source and GitHub: {streak['total']} contributions, {stats['Commits (all time)']} commits, {stats['Pull requests']} pull requests, {stats['Public repos']} public repos. "
           f"LeetCode {leet['total']} solved. MedTrack 94 commits, MailGenie 24 commits, 16+ Java and Spring repos.")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="580" viewBox="0 0 1000 580" role="img" aria-label="{html.escape(alt)}">'
            f'<style>{"".join(css)}</style>{"".join(out)}</svg>')


def main():
    out = UI / "code-galaxy.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)


if __name__ == "__main__":
    main()
