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


T = 12                      # one loop in seconds: intro in the first 3 s, then everything stays readable


def p(sec):
    return f"{sec / T * 100:.2f}%"


def intro(css, name, at, hidden, over="none", dur=.55, origin="center"):
    """Enter once per loop, hold, then fade out just before the restart."""
    css.append(f"@keyframes {name}{{0%,{p(at)}{{opacity:0;transform:{hidden}}}{p(at+dur*.7)}{{opacity:1;transform:{over}}}{p(at+dur)},95%{{opacity:1;transform:none}}98.5%,100%{{opacity:0;transform:none}}}}"
               f".{name}{{transform-box:fill-box;transform-origin:{origin};animation:{name} {T}s cubic-bezier(.22,.8,.3,1) infinite}}")


def rolling(css, key, value, cx, y, size, at):
    """Digits spin and settle on the real number."""
    value, adv, lh = str(value), size * .6, size * 1.2
    x, out = cx - adv * len(value) / 2, []
    for i, ch in enumerate(value):
        mid = x + i * adv + adv / 2
        if not ch.isdigit():
            out.append(text(round(mid, 1), y, ch, size, 900))
            continue
        turns = 10 + i * 3
        column = "".join(text(round(mid, 1), round(y - k * lh, 1), (int(ch) - k) % 10, size, 900) for k in range(turns + 1))
        n = f"{key}{i}"
        css.append(f"@keyframes {n}{{0%,{p(at)}{{transform:translateY({turns*lh:.0f}px)}}{p(at+1.2+i*.18)},100%{{transform:none}}}}.{n}{{animation:{n} {T}s cubic-bezier(.15,.75,.2,1) infinite}}")
        out.append(f'<clipPath id="c{n}"><rect x="{mid-adv/2:.1f}" y="{y-size*.86:.1f}" width="{adv:.1f}" height="{size*1.08:.1f}"/></clipPath><g clip-path="url(#c{n})"><g class="{n}">{column}</g></g>')
    return "".join(out)


def runner(css):
    """A little bot hopping over bugs in the header."""
    css.append("@keyframes scroll{from{transform:translateX(0)}to{transform:translateX(-190px)}}.bug{animation:scroll 1.6s linear infinite}"
               "@keyframes jump{0%,30%,78%,100%{transform:none}54%{transform:translateY(-6px)}}.jump{animation:jump 1.6s ease-in-out infinite}"
               "@keyframes legs{50%{transform:scaleY(.35)}}.leg{transform-box:fill-box;transform-origin:top;animation:legs .28s steps(1) infinite}")
    bug = (f'<g class="bug"><g transform="translate(560 68)"><circle r="4" fill="{PINK}" {LINE}/><path d="M-7 -3 L-3 0 M-7 4 L-3 2 M7 -3 L3 0 M7 4 L3 2" stroke="{INK}" stroke-width="1.6"/></g></g>')
    bot = (f'<g transform="translate(420 0)"><g class="jump">{box(-8, 53, 16, 13, BLUE, 4)}<circle cx="3" cy="58" r="2" fill="{INK}"/><path d="M0 53 v-4" {LINE}/>'
           f'<rect class="leg" x="-6" y="66" width="4" height="7" fill="{INK}"/><rect class="leg" style="animation-delay:-.14s" x="3" y="66" width="4" height="7" fill="{INK}"/></g></g>')
    ground = f'<path d="M385 74 H575" stroke="{INK}" stroke-width="2" stroke-dasharray="8 5"/>'
    return f'<clipPath id="run"><rect x="385" y="42" width="190" height="34"/></clipPath><g clip-path="url(#run)">{ground}{bug}{bot}</g>'


def build():
    stats, langs, streak, leet = data.load()
    css = [("text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace;fill:#17181c}"
           "@keyframes press{0%,8%,100%{transform:none}4%{transform:translateY(4px)}}.press{animation:press 2.6s infinite}"
           "@keyframes hop{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}.hop{animation:hop 2.4s ease-in-out infinite}"
           "@keyframes blink{50%{opacity:.2}}.blink{animation:blink 1.4s steps(1) infinite}"
           "@keyframes shine{0%,60%{transform:translateX(0)}90%,100%{transform:translateX(900px)}}.shine{animation:shine 6s ease-in-out infinite}"
           "@keyframes pop{0%,12%,100%{transform:scale(1)}6%{transform:scale(1.12)}}.pop{transform-box:fill-box;transform-origin:center;animation:pop 6s ease-in-out infinite}"
           "@media(prefers-reduced-motion:reduce){*{animation:none!important}}")]
    b = [box(20, 12, 960, 316, PUR, 46, 'style="stroke:#fff;stroke-width:10"'), box(20, 12, 960, 316, PUR, 46)]
    # controls: d-pad on the left, A/B on the right
    b.append(f'<path d="M62 120 h26 v-26 h30 v26 h26 v30 h-26 v26 h-30 v-26 h-26 Z" fill="{INK}" transform="translate(-6 8)"/>')
    css.append(f"@keyframes nudge{{0%,20%,30%,45%,55%,70%,80%,95%,100%{{transform:none}}25%,50%,75%{{transform:translateX(5px)}}}}.nudge{{animation:nudge {T/2}s ease-in-out infinite}}"
               "@keyframes eq{50%{transform:scaleY(.3)}}.eq{transform-box:fill-box;transform-origin:bottom;animation:eq .7s ease-in-out infinite}")
    b.append(f'<g class="nudge"><path d="M108 130 l12 9 l-12 9 Z" fill="{CREAM}"/></g>')
    b.append("".join(f'<rect class="eq" style="animation-delay:-{i*.17:.2f}s" x="{70+i*12}" y="254" width="7" height="{22+(i%3)*6}" rx="3" fill="{INK}"/>' for i in range(5)))
    b.append(f'<g class="press">{box(880, 118, 50, 50, PINK, 25)}{text(905, 150, "A", 17, 900)}</g>')
    b.append(f'<g class="press" style="animation-delay:1.3s">{box(908, 182, 50, 50, YEL, 25)}{text(933, 214, "B", 17, 900)}</g>')
    b.append(text(97, 236, "DEV BOY", 14, 900) + f'<circle class="blink" cx="97" cy="58" r="6" fill="{LIME}" {LINE}/>')
    # screen
    b.append(box(166, 30, 690, 280, INK, 20) + box(178, 42, 666, 256, "#f7f3e9", 12))
    b.append(text(196, 66, "PLAYER: dipanshubatra", 12.5, 900, "start") + text(826, 66, "OPEN SOURCE + GITHUB", 11, 800, "end") + runner(css))
    tiles = ((stats["Commits (all time)"], "commits", YEL), (stats["Pull requests"], "pull requests", PINK),
             (stats["Public repos"], "public repos", BLUE), (streak["total"], "contributions", LIME))
    for i, (num, label, color) in enumerate(tiles):
        x = 196 + i * 160
        intro(css, f"tile{i}", .35 + i * .18, "translateY(-26px) scale(.7)", "translateY(3px) scale(1.05)")
        b.append(f'<g class="tile{i}">' + box(x, 78, 150, 62, color, 10)
                 + rolling(css, f"n{i}_", num, x + 75, 109, 25, .5 + i * .18) + text(x + 75, 130, label, 10.5, 800) + '</g>')
    # selector hops from tile to tile, in step with the d-pad
    css.append("@keyframes sel{0%,20%{transform:translateX(0)}25%,45%{transform:translateX(160px)}50%,70%{transform:translateX(320px)}75%,95%{transform:translateX(480px)}100%{transform:translateX(0)}}"
               f".sel{{animation:sel {T/2}s cubic-bezier(.5,0,.2,1) infinite}}@keyframes ants{{to{{stroke-dashoffset:-24}}}}.ants{{animation:ants .8s linear infinite}}")
    intro(css, "selin", 2.3, "none")
    b.append(f'<g class="selin"><g class="sel"><rect class="ants" x="192" y="74" width="158" height="70" rx="13" fill="none" stroke="{INK}" stroke-width="2.6" stroke-dasharray="7 5"/></g></g>')
    # languages bar
    total, x = sum(v for _, v in langs), 196.0
    for (name, v), color in zip(langs, (YEL, BLUE, PINK, LIME, PUR)):
        w = 630 * v / total
        label = f"{name} {v:.0f}%" if w > len(name) * 7 + 30 else name[:2] if name != "JavaScript" else "JS"
        n = f"lang{int(x)}"
        intro(css, n, 1.1 + (x - 196) / 630 * .9, "scaleX(0)", "scaleX(1.03)", .5, "left")
        b.append(f'<g class="{n}">' + box(round(x, 1), 152, round(w, 1), 26, color, 4) + text(round(x + w / 2, 1), 170, label, 11, 800) + "</g>")
        x += w
    # leetcode health bars
    b.append(text(196, 204, f"LEETCODE  {leet['total']} solved", 12, 900, "start") + text(826, 204, f"rating {leet['rating']} · peak {leet['peak']}", 11, 700, "end"))
    for i, (name, key, color) in enumerate((("easy", "easy", LIME), ("med", "medium", YEL), ("hard", "hard", PINK))):
        x = 196 + i * 214
        done, of = (int(v.strip().replace(",", "")) for v in leet[key].split("/"))
        b.append(text(x, 227, f"{name} {done}", 11, 800, "start") + box(x, 233, 200, 12, CREAM, 6)
                 )
        intro(css, f"hp{i}", 1.8 + i * .25, "scaleX(0)", "scaleX(1.18)", .9, "left")
        b.append(f'<g class="hp{i}">' + box(x, 233, max(12, round(200 * done / of)), 12, color, 6) + "</g>")
    # open source cartridges
    for i, (name, count, color) in enumerate(REPOS):
        x = 196 + i * 214
        intro(css, f"cart{i}", 2.2 + i * .3, "translateY(48px)", "translateY(-9px)", .6)
        b.append(f'<g class="cart{i}"><g class="hop" style="animation-delay:-{i*.7}s"><path d="M{x} 255 h200 v28 h-10 v8 h-180 v-8 h-10 Z" fill="{color}" {LINE}/>'
                 + text(x + 14, 275, name, 11.5, 900, "start") + text(x + 188, 275, count, 10.5, 800, "end") + '</g></g>')
    b.append(f'<clipPath id="s"><rect x="178" y="42" width="666" height="256" rx="12"/></clipPath><g clip-path="url(#s)"><path class="shine" d="M60 42 h46 l-90 260 h-46 Z" fill="#fff" opacity=".28"/></g>')
    alt = (f"Open source and GitHub: {tiles[0][0]} commits, {tiles[1][0]} pull requests, {tiles[2][0]} public repos, {tiles[3][0]} contributions. "
           f"LeetCode {leet['total']} solved. MedTrack 94 commits, MailGenie 24 commits, 16+ Java and Spring repos.")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="340" viewBox="0 0 1000 340" role="img" aria-label="{html.escape(alt)}">'
            f'<style>{"".join(css)}</style>{"".join(b)}</svg>')


def main():
    out = ROOT / "assets" / "ui" / "dev-console2.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)


if __name__ == "__main__":
    main()
