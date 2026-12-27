#!/usr/bin/env python3
"""Selected highlights as a trophy room: four objects on a shelf, each with its number."""
from gen_ecsoc_quest import UI, INK, CREAM, PINK, YEL, LIME, box, text

BLUE, PUR, GOLD = "#8fb0ff", "#c4a7ff", "#ffb703"
XS = (130, 376, 622, 868)
L = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
STAR = "M0-11 3-3 12-3 5 3 8 11 0 6-8 11-5 3-12-3-3-3Z"


def trophy():
    return (f'<g class="rock"><path d="M-44-62h-16c0 34 14 46 30 48M44-62h16c0 34-14 46-30 48" fill="none" {L}/>'
            f'<path d="M-44-76H44V-34C44-6 26 14 0 14S-44-6-44-34Z" fill="{YEL}" {L}/><path d="M-32-66v34c0 14 7 24 16 30" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M-9 14h18v22H-9Z" fill="{GOLD}" {L}/><path d="{STAR}" transform="translate(4 -34) scale(1.7)" fill="{CREAM}" {L}/></g>'
            f'{box(-30, 36, 60, 18, PINK, 5, False)}{box(-44, 54, 88, 16, INK, 4, False)}')


def medal():
    return (f'<g class="swing"><path d="M-40-86-10-18H14L-12-86Z" fill="{BLUE}" {L}/><path d="M40-86 10-18H-14L12-86Z" fill="{PINK}" {L}/>'
            f'<circle cy="20" r="49" fill="{GOLD}" {L}/><circle cy="20" r="36" fill="{YEL}" {L}/>{text(0, 33, "#4", 34)}</g>')


def phone():
    hearts = "".join(f'<g transform="translate({x} {y})"><path class="rise" style="animation-delay:-{d}s" d="M0 7C-16-4-9-18 0-9 9-18 16-4 0 7Z" fill="{c}" {L}/></g>'
                     for x, y, c, d in ((-58, 0, PINK, 0), (56, -18, "#ff7373", 1), (-50, -52, PUR, 2)))
    rows = "".join(f'<circle cx="-20" cy="{y}" r="7" fill="{c}" {L}/><path d="M-6 {y}H24" {L}/>' for y, c in ((-34, PINK), (-10, BLUE), (14, LIME)))
    return (f'<g class="bob">{box(-40, -74, 80, 144, INK, 16, False)}{box(-33, -60, 66, 110, CREAM, 8, False)}<path d="M-10-67h20" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
            f'{rows}{box(-24, 28, 48, 17, BLUE, 8, False)}{text(0, 40, "FOLLOW", 9)}<g class="ping"><circle cx="38" cy="-68" r="13" fill="#ff4d6d" {L}/>{text(38, -63, "+1", 12, extra=chr(115)+"tyle=" + chr(34) + "fill:#fff" + chr(34))}</g></g>{hearts}')


def boxes():
    def crate(x, y, color, mark, d):
        return f'<g transform="translate({x} {y})"><g class="hop" style="animation-delay:-{d}s">{box(-34, -28, 68, 56, color, 8, False)}<path d="M-34-12h68" {L}/>{text(0, 14, mark, 17)}</g></g>'
    return crate(-37, 42, BLUE, "{ }", 0) + crate(37, 42, LIME, "&lt;/&gt;", .5) + crate(0, -16, PUR, "PR", 1) + f'<g transform="translate(0 -68)"><g class="spin"><path d="{STAR}" transform="scale(1.5)" fill="{YEL}" {L}/></g></g>'


def build():
    css = ["text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace;fill:#17181c}",
           "@keyframes drop{from{opacity:0;transform:translateY(-50px) scale(.7)}to{opacity:1;transform:none}}",
           "@keyframes rock{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}.rock{transform-origin:0 36px;animation:rock 2.6s ease-in-out infinite}",
           "@keyframes swing{0%,100%{transform:rotate(9deg)}50%{transform:rotate(-9deg)}}.swing{transform-origin:0 -86px;animation:swing 3s ease-in-out infinite}",
           "@keyframes bob{0%,100%{transform:translateY(2px)}50%{transform:translateY(-6px)}}.bob{animation:bob 3.2s ease-in-out infinite}",
           "@keyframes rise{0%{opacity:0;transform:translateY(18px) scale(.5)}30%{opacity:1}100%{opacity:0;transform:translateY(-34px) scale(1.1)}}.rise{animation:rise 3s ease-out infinite}",
           "@keyframes ping{0%,70%,100%{transform:scale(1)}82%{transform:scale(1.35)}}.ping{transform-box:fill-box;transform-origin:center;animation:ping 2s infinite}",
           "@keyframes hop{0%,70%,100%{transform:none}80%{transform:translateY(-9px)}}.hop{animation:hop 2.4s ease-in-out infinite}",
           "@keyframes spin{to{transform:rotate(360deg)}}.spin{animation:spin 7s linear infinite}",
           "@keyframes beam{0%,100%{opacity:.14}50%{opacity:.34}}.beam{animation:beam 3.4s ease-in-out infinite}",
           "@keyframes tick{to{transform:translateX(-900px)}}.tick{animation:tick 22s linear infinite}",
           "@keyframes tw{0%,100%{opacity:.1;transform:scale(.4)}50%{opacity:1;transform:scale(1)}}.tw{transform-box:fill-box;transform-origin:center;animation:tw 2.2s ease-in-out infinite}"]
    cards = (("7×", "HACKATHON WINS", "national-level winner", YEL, trophy()), ("#4", "ECSoC ’26 RANK", "tier 1 developer", PINK, medal()),
             ("16K+", "LINKEDIN FOLLOWERS", "building in public", BLUE, phone()), ("16+", "OPEN-SOURCE PROJECTS", "java / spring ecosystem", LIME, boxes()))
    out = [box(330, 14, 340, 50, CREAM, 25) + text(500, 46, "★ THE TROPHY ROOM ★", 18, extra='letter-spacing="2"')]
    for i, (num, label, sub, color, art) in enumerate(cards):
        x = XS[i]
        out.append(f'<path class="beam" style="animation-delay:-{i*.8}s" d="M{x-22} 78H{x+22}L{x+96} 300H{x-96}Z" fill="{color}"/>{box(x-28, 72, 56, 14, INK, 7, False)}')
        out.append(f'<g transform="translate({x} 222)"><g style="animation:drop .6s {i*.15:.2f}s cubic-bezier(.2,.9,.3,1.3) backwards">{art}</g></g>')
        out.append(box(x - 112, 322, 224, 108, color, 16) + text(x, 370, num, 42) + text(x, 397, label, 13.5) + text(x, 416, sub, 11, 700))
    out.append(box(16, 296, 968, 18, CREAM, 8))
    names = "TECHFRONTIER 2025 · IIIT DELHI   ★   HACKASTRA · NIT DURGAPUR   ★   MUKAND UTSAV 2K26   ★   "
    strip = "".join(text(30 + k * 900, 470, names, 13, 800, "start", 'textLength="900" lengthAdjust="spacingAndGlyphs" xml:space="preserve"') for k in range(3))
    out.append(box(16, 448, 968, 34, CREAM, 17) + f'<clipPath id="t"><rect x="28" y="448" width="944" height="34"/></clipPath><g clip-path="url(#t)"><g class="tick">{strip}</g></g>')
    for i, (x, y) in enumerate(((60, 120), (222, 90), (290, 200), (500, 130), (715, 100), (770, 250), (955, 150), (250, 30), (740, 34))):
        out.append(f'<g transform="translate({x} {y})"><path class="tw" style="animation-delay:-{i*.33:.2f}s" d="M0-10Q2-2 10 0Q2 2 0 10Q-2 2-10 0Q-2-2 0-10Z" fill="{(YEL, PINK, LIME)[i%3]}" {L}/></g>')
    css.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    alt = "Selected highlights: 7 hackathon wins, ECSoC ’26 global rank 4, 16K+ LinkedIn followers, 16+ open-source projects."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="496" viewBox="0 0 1000 496" fill="none" role="img" aria-label="{alt}">'
            f'<style>{"".join(css)}</style>{"".join(out)}</svg>')


if __name__ == "__main__":
    out = UI / "trophy-room.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
