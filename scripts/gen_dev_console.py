#!/usr/bin/env python3
"""GitHub analytics and open source in one compact handheld-console card. Uses the same cached stats."""
import sys, html
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_analytics_sheet as data

ROOT = Path(__file__).resolve().parents[1]
INK, CREAM = "#17181c", "#fffdf8"
PINK, YEL, BLUE, LIME, PUR = "#ff7eb6", "#ffe14d", "#8fb0ff", "#b8f35b", "#c4a7ff"
LINE = f'stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"'
REPOS = (("MedTrack", "94 commits", PINK), ("MailGenie", "24 commits", YEL), ("Java / Spring", "16+ repos", LIME))


def box(x, y, w, h, fill, rx=10, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {LINE} {extra}/>'


def text(x, y, s, size=12, weight=800, anchor="middle"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{html.escape(str(s))}</text>'


def build():
    stats, langs, streak, leet = data.load()
    css = ("text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace;fill:#17181c}"
           "@keyframes press{0%,8%,100%{transform:none}4%{transform:translateY(4px)}}.press{animation:press 2.6s infinite}"
           "@keyframes hop{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}.hop{animation:hop 2.4s ease-in-out infinite}"
           "@keyframes blink{50%{opacity:.2}}.blink{animation:blink 1.4s steps(1) infinite}"
           "@keyframes shine{0%,60%{transform:translateX(0)}90%,100%{transform:translateX(900px)}}.shine{animation:shine 6s ease-in-out infinite}"
           "@keyframes pop{0%,12%,100%{transform:scale(1)}6%{transform:scale(1.12)}}.pop{transform-box:fill-box;transform-origin:center;animation:pop 6s ease-in-out infinite}"
           "@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    b = [box(20, 12, 960, 316, PUR, 46, 'style="stroke:#fff;stroke-width:10"'), box(20, 12, 960, 316, PUR, 46)]
    # controls: d-pad on the left, A/B on the right
    b.append(f'<path d="M62 120 h26 v-26 h30 v26 h26 v30 h-26 v26 h-30 v-26 h-26 Z" fill="{INK}" transform="translate(-6 8)"/>')
    b.append(f'<g class="press">{box(880, 118, 50, 50, PINK, 25)}{text(905, 150, "A", 17, 900)}</g>')
    b.append(f'<g class="press" style="animation-delay:1.3s">{box(908, 182, 50, 50, YEL, 25)}{text(933, 214, "B", 17, 900)}</g>')
    b.append(text(97, 232, "DEV BOY", 14, 900) + f'<circle class="blink" cx="97" cy="58" r="6" fill="{LIME}" {LINE}/>')
    # screen
    b.append(box(166, 30, 690, 280, INK, 20) + box(178, 42, 666, 256, "#f7f3e9", 12))
    b.append(text(196, 66, "PLAYER: dipanshubatra", 12.5, 900, "start") + text(826, 66, "OPEN SOURCE + GITHUB", 11, 800, "end"))
    tiles = ((stats["Commits (all time)"], "commits", YEL), (stats["Pull requests"], "pull requests", PINK),
             (stats["Public repos"], "public repos", BLUE), (streak["total"], "contributions", LIME))
    for i, (num, label, color) in enumerate(tiles):
        x = 196 + i * 160
        b.append(f'<g class="pop" style="animation-delay:{i*.3}s">' + box(x, 78, 150, 62, color, 10)
                 + text(x + 75, 109, num, 25, 900) + text(x + 75, 130, label, 10.5, 800) + '</g>')
    # languages bar
    total, x = sum(v for _, v in langs), 196.0
    for (name, v), color in zip(langs, (YEL, BLUE, PINK, LIME, PUR)):
        w = 630 * v / total
        label = f"{name} {v:.0f}%" if w > len(name) * 7 + 30 else name[:2] if name != "JavaScript" else "JS"
        b.append(box(round(x, 1), 152, round(w, 1), 26, color, 4) + text(round(x + w / 2, 1), 170, label, 11, 800))
        x += w
    # leetcode health bars
    b.append(text(196, 204, f"LEETCODE  {leet['total']} solved", 12, 900, "start") + text(826, 204, f"rating {leet['rating']} · peak {leet['peak']}", 11, 700, "end"))
    for i, (name, key, color) in enumerate((("easy", "easy", LIME), ("med", "medium", YEL), ("hard", "hard", PINK))):
        x = 196 + i * 214
        done, of = (int(v.strip().replace(",", "")) for v in leet[key].split("/"))
        b.append(text(x, 227, f"{name} {done}", 11, 800, "start") + box(x, 233, 200, 12, CREAM, 6)
                 + box(x, 233, max(12, round(200 * done / of)), 12, color, 6))
    # open source cartridges
    for i, (name, count, color) in enumerate(REPOS):
        x = 196 + i * 214
        b.append(f'<g class="hop" style="animation-delay:-{i*.7}s"><path d="M{x} 255 h200 v28 h-10 v8 h-180 v-8 h-10 Z" fill="{color}" {LINE}/>'
                 + text(x + 14, 275, name, 11.5, 900, "start") + text(x + 188, 275, count, 10.5, 800, "end") + '</g>')
    b.append(f'<clipPath id="s"><rect x="178" y="42" width="666" height="256" rx="12"/></clipPath><g clip-path="url(#s)"><path class="shine" d="M60 42 h46 l-90 260 h-46 Z" fill="#fff" opacity=".28"/></g>')
    alt = (f"Open source and GitHub: {tiles[0][0]} commits, {tiles[1][0]} pull requests, {tiles[2][0]} public repos, {tiles[3][0]} contributions. "
           f"LeetCode {leet['total']} solved. MedTrack 94 commits, MailGenie 24 commits, 16+ Java and Spring repos.")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="340" viewBox="0 0 1000 340" role="img" aria-label="{html.escape(alt)}">'
            f'<style>{css}</style>{"".join(b)}</svg>')


def main():
    out = ROOT / "assets" / "ui" / "dev-console.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)


if __name__ == "__main__":
    main()
