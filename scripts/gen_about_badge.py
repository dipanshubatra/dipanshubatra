#!/usr/bin/env python3
"""About me as a swinging developer ID badge plus the hard parts, as die-cut stickers."""
from pathlib import Path
import html

ROOT = Path(__file__).resolve().parents[1]
INK, CREAM = "#17181c", "#fffdf8"
PINK, YEL, BLUE, LIME, PUR = "#ff7eb6", "#ffe14d", "#8fb0ff", "#b8f35b", "#c4a7ff"
LINE = f'stroke="{INK}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"'


def box(x, y, w, h, fill, rx=12, rim=True):
    halo = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="none" stroke="#fff" stroke-width="10"/>' if rim else ""
    return halo + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {LINE}/>'


def text(x, y, s, size, weight=800, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" {extra}>{html.escape(s)}</text>'


def badge():
    strap = (f'<path d="M128 -4 L170 112 L212 -4" fill="none" stroke="{INK}" stroke-width="19" stroke-linejoin="round"/>'
             f'<path d="M128 -4 L170 112 L212 -4" fill="none" stroke="{PUR}" stroke-width="13" stroke-linejoin="round"/>')
    clip = box(152, 100, 36, 30, "#c9cdd6", 7, False)
    face = (f'<circle cx="170" cy="222" r="52" fill="{BLUE}" {LINE}/>'
            f'<path d="M138 262 Q170 238 202 262 Q188 274 170 274 Q152 274 138 262Z" fill="{PINK}" {LINE}/>'
            f'<ellipse cx="170" cy="221" rx="28" ry="33" fill="#f2c29b" {LINE}/>'
            f'<path d="M141 215 C136 180 162 176 176 180 C196 176 207 194 199 215 C192 196 180 200 170 196 C158 204 148 198 141 215Z" fill="{INK}"/>'
            f'<path d="M145 232 C148 258 192 258 195 232 C186 246 180 238 170 240 C160 238 154 246 145 232Z" fill="{INK}"/>'
            f'<g class="blink"><circle cx="158" cy="218" r="3" fill="{INK}"/><circle cx="182" cy="218" r="3" fill="{INK}"/></g>'
            f'<g fill="none" stroke="{INK}" stroke-width="2.2"><rect x="147" y="209" width="21" height="17" rx="6"/><rect x="172" y="209" width="21" height="17" rx="6"/><path d="M168 216 H172"/></g>'
            f'<path d="M161 243 Q170 249 179 243" fill="none" stroke="{CREAM}" stroke-width="2.6" stroke-linecap="round"/>')
    bars, x = "", 82
    for i, w in enumerate((3, 1, 2, 4, 1, 1, 3, 2, 1, 4, 2, 1, 3, 1, 2, 4, 1, 3, 1, 2, 3, 1, 4, 2)):
        bars += f'<rect x="{x}" y="398" width="{w*1.7:.1f}" height="24" fill="{INK}"/>'
        x += w * 1.7 + 3.2
    body = (box(40, 120, 260, 330, CREAM, 20) + f'<path d="M40 162 V140 Q40 120 60 120 H280 Q300 120 300 140 V162 Z" fill="{YEL}" {LINE}/>'
            + text(170, 147, "DEVELOPER PASS", 14, 900, "middle", 'letter-spacing="3"') + face
            + text(170, 304, "DIPANSHU BATRA", 19, 900, "middle")
            + text(170, 326, "B.TECH CSE · JMIT RADAUR", 11.5, 700, "middle")
            + box(70, 340, 96, 28, LIME, 14, False) + text(118, 359, "CGPA 7.9", 12, 800, "middle")
            + box(174, 340, 96, 28, PINK, 14, False) + text(222, 359, "2025–29", 12, 800, "middle")
            + text(170, 387, "JAVA · SPRING BOOT", 10, 700, "middle", 'letter-spacing="2"') + bars
            + '<rect class="laser" x="74" y="394" width="192" height="3" rx="1.5" fill="#ff3b6b"/>')
    return f'<g class="swing">{strap}{body}{clip}</g>'


def icons(kind):
    """Small looping icon for each hard part, drawn around 0,0."""
    if kind == 0:
        return f'<circle r="19" fill="{CREAM}" {LINE}/><g class="beat">{text(0, 6, "1×", 17, 900, "middle")}</g>'
    if kind == 1:
        return "".join(f'<path d="M-20 {y} H20" {LINE}/><circle class="run" style="animation-delay:-{i*.5}s" cx="-16" cy="{y}" r="5" fill="{CREAM}" {LINE}/>' for i, y in enumerate((-11, 3, 17)))
    if kind == 2:
        return f'<path class="latch" d="M-10 -3 V-11 C-10 -25 10 -25 10 -11 V-3" fill="none" {LINE}/>{box(-16, -4, 32, 24, CREAM, 6, False)}<circle cy="8" r="4" fill="{INK}"/>'
    if kind == 3:
        return f'<g class="beat"><path d="M5 -23 L-14 4 H-1 L-6 23 L15 -6 H2 Z" fill="{CREAM}" {LINE}/></g>'
    return f'<g class="tilt">{box(-22, -15, 44, 30, CREAM, 6, False)}<path d="M-22 -6 H22" stroke="{INK}" stroke-width="6"/>{box(-15, 3, 13, 7, YEL, 2, False)}</g>'


def build():
    css = ("text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace;fill:#17181c}"
           "@keyframes swing{0%,100%{transform:rotate(2.6deg)}50%{transform:rotate(-2.6deg)}}.swing{transform-origin:170px 0;animation:swing 4.6s ease-in-out infinite}"
           "@keyframes blink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}.blink{transform-box:fill-box;transform-origin:center;animation:blink 3.8s infinite}"
           "@keyframes laser{0%,100%{transform:translateY(0)}50%{transform:translateY(29px)}}.laser{animation:laser 2.2s ease-in-out infinite}"
           "@keyframes float{0%,100%{transform:translateY(2px)}50%{transform:translateY(-5px)}}.float{animation:float 3.6s ease-in-out infinite}"
           "@keyframes beat{0%,70%,100%{transform:scale(1)}80%{transform:scale(1.28)}}.beat{transform-box:fill-box;transform-origin:center;animation:beat 1.9s infinite}"
           "@keyframes run{from{transform:translateX(0)}to{transform:translateX(32px)}}.run{animation:run 1.5s ease-in-out infinite alternate}"
           "@keyframes latch{0%,45%,100%{transform:translateY(0)}60%,85%{transform:translateY(-7px)}}.latch{animation:latch 3.2s ease-in-out infinite}"
           "@keyframes tilt{0%,100%{transform:rotate(-8deg)}50%{transform:rotate(8deg)}}.tilt{animation:tilt 2.4s ease-in-out infinite}"
           "@keyframes mark{0%{stroke-dashoffset:100}22%,88%{stroke-dashoffset:0}100%{stroke-dashoffset:100}}.mark{stroke-dasharray:100;animation:mark 7s ease-in-out infinite}"
           "@keyframes stamp{0%,78%,100%{transform:scale(1) rotate(0)}82%{transform:scale(1.35) rotate(-7deg)}86%{transform:scale(.94) rotate(2deg)}90%{transform:scale(1)}}"
           ".stamp{transform-box:fill-box;transform-origin:center;animation:stamp 4s infinite}"
           "@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    head = (box(352, 28, 626, 150, CREAM, 18)
            + text(378, 62, "// about me", 13, 700, extra='opacity=".6"')
            + f'<path class="mark" pathLength="100" d="M380 111 H770" stroke="{YEL}" stroke-width="22" stroke-linecap="round" fill="none"/>'
            + text(378, 118, "I build secure, scalable", 29, 900, extra='textLength="404" lengthAdjust="spacingAndGlyphs"')
            + f'<path class="mark" style="animation-delay:.5s" pathLength="100" d="M380 152 H800" stroke="{PINK}" stroke-width="22" stroke-linecap="round" fill="none"/>'
            + text(378, 159, "Java / Spring Boot systems.", 29, 900, extra='textLength="426" lengthAdjust="spacingAndGlyphs"'))
    title = (box(352, 204, 266, 34, PUR, 17) + text(485, 226, "THE HARD PARTS I CARE ABOUT", 12, 900, "middle"))
    tiles = ""
    parts = (("exactly-once", "execution", PINK), ("concurrency", "", BLUE), ("auth", "", LIME), ("caching", "", YEL), ("payments", "", PUR))
    for i, (a, b, color) in enumerate(parts):
        x = 352 + i * 128
        tiles += (f'<g class="float" style="animation-delay:-{i*.55}s">' + box(x, 258, 114, 108, color, 16)
                  + f'<g transform="translate({x+57} 296)">{icons(i)}</g>'
                  + text(x + 57, 340 if b else 348, a, 11.5, 800, "middle") + (text(x + 57, 355, b, 11.5, 800, "middle") if b else "") + '</g>')
    proof = (f'<g class="stamp">' + box(352, 394, 626, 54, LIME, 14)
             + text(665, 427, "✓ ALL LOAD-TESTED BEFORE I CALL THEM DONE", 16, 900, "middle") + '</g>')
    alt = ("About me: B.Tech CSE student at JMIT Radaur, CGPA 7.9, 2025 to 2029. I build secure, scalable Java / Spring Boot systems and care about "
           "exactly-once execution, concurrency, auth, caching and payments, all load-tested before I call them done.")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="470" viewBox="0 0 1000 470" role="img" aria-label="{alt}">'
            f'<style>{css}</style><g transform="translate(-165 0)">{head}{title}{tiles}{proof}</g></svg>')


if __name__ == "__main__":
    out = ROOT / "assets" / "ui" / "about-focus.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
