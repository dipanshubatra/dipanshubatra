#!/usr/bin/env python3
"""Tech stack on a desk: everything on screen from the first frame, keyboard typing below."""
from pathlib import Path
import html
from gen_stack_sheet import ROWS, INK

ROOT = Path(__file__).resolve().parents[1]
W = 1000


def box(x, y, w, h, fill, rx=10, sw=2.4, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'


def label(x, y, text, size=13, weight=800, anchor="middle", fill=INK):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{fill}">{html.escape(text)}</text>'


def extras(top, cursor_y):
    """Desk life around the screen and keyboard. Nothing here ever covers the stack."""
    css, out = [], []
    ink = f'stroke="{INK}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"'
    css.append("@keyframes sway{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}.sway{animation:sway 4s ease-in-out infinite}"
               "@keyframes bobby{0%,100%{transform:translateY(0) rotate(-3deg)}50%{transform:translateY(-6px) rotate(4deg)}}.bobby{animation:bobby 2.6s ease-in-out infinite}"
               "@keyframes glide{0%,100%{transform:translate(0,0)}25%{transform:translate(9px,-6px)}50%{transform:translate(-6px,4px)}75%{transform:translate(4px,8px)}}.glide{animation:glide 5s ease-in-out infinite}"
               "@keyframes swing{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(2deg)}}.swing{transform-box:fill-box;transform-origin:top center;animation:swing 4.5s ease-in-out infinite}"
               "@keyframes rise{0%{opacity:0;transform:translateY(0)}30%{opacity:1}100%{opacity:0;transform:translateY(-34px)}}.rise{animation:rise 3.6s ease-out infinite}")
    desk = top + 164
    # table top
    out.append(box(10, desk, 980, 14, "#ffe14d", 7, 2.6))
    # potted plant
    leaves = "".join(f'<g transform="rotate({a})"><path d="M0 0 C-16 -22 -14 -52 0 -68 C14 -52 16 -22 0 0Z" fill="#b8f35b" {ink}/><path d="M0 -6V-52" fill="none" {ink}/></g>' for a in (-48, 0, 48))
    out.append(f'<g transform="translate(70 {desk-44})"><g class="sway">{leaves}</g><path d="M-30 -4 H30 L22 44 H-22 Z" fill="#ff7eb6" {ink}/>{box(-34, -10, 68, 12, "#ff7eb6", 4, 2.6)}</g>')
    # rubber duck debugger
    out.append(f'<g transform="translate(138 {desk-26})"><g class="bobby"><ellipse cx="0" cy="8" rx="28" ry="18" fill="#ffe14d" {ink}/><circle cx="12" cy="-16" r="15" fill="#ffe14d" {ink}/>'
               f'<path d="M25 -17 L41 -12 L25 -8 Z" fill="#ff9f1c" {ink}/><circle cx="17" cy="-20" r="2.6" fill="{INK}"/><path d="M-14 6 Q-4 18 10 8" fill="none" {ink}/></g></g>')
    # mouse on a pad
    out.append(box(830, desk - 60, 56, 60, "#c4a7ff", 10, 2.6) + f'<g transform="translate(858 {desk-32})"><g class="glide">{box(-13, -19, 26, 38, "#fffdf8", 13, 2.6)}<path d="M0 -19V-2 M-13 -2H13" fill="none" {ink}/>{box(-3, -14, 6, 9, "#ff7eb6", 3, 1.6)}</g></g>')
    # sticky notes pinned in the empty part of the screen
    for i, (x, y, color, lines, tilt) in enumerate(((640, 274, "#ffe14d", ("git push", "origin main"), -4), (796, 272, "#ff7eb6", ("ship it,", "then sleep"), 4))):
        out.append(f'<g transform="rotate({tilt} {x+65} {y})"><g class="swing" style="animation-delay:-{i*1.7}s">{box(x, y, 130, 52, color, 4, 2.2)}<circle cx="{x+65}" cy="{y}" r="6" fill="#8fb0ff" {ink}/>'
                   + label(x + 65, y + 24, lines[0], 12) + label(x + 65, y + 41, lines[1], 12) + '</g></g>')
    # terminal line that keeps typing next to the prompt
    cmds = ("mvn clean verify", "docker compose up -d", "git push origin main")
    total = len(cmds) * 3.6
    for i, c in enumerate(cmds):
        a, w = i / len(cmds), len(c) * 8.4 + 4
        keys = [0, a, a + .5 / len(cmds), a + .95 / len(cmds), 1]
        vals = [0, 0, w, w, 0]
        if i == 0:
            keys, vals = keys[1:], vals[1:]
        out.append(f'<clipPath id="cmd{i}"><rect x="94" y="{cursor_y-4}" width="0" height="28"><animate attributeName="width" dur="{total}s" repeatCount="indefinite" '
                   f'values="{";".join(f"{v:.0f}" for v in vals)}" keyTimes="{";".join(f"{k:.4f}" for k in keys)}" calcMode="discrete" id="d{i}"/></rect></clipPath>')
        css.append(f"@keyframes show{i}{{0%{{opacity:0}}{a*100+.1:.2f}%,{(a+.96/len(cmds))*100:.2f}%{{opacity:1}}{(a+.97/len(cmds))*100:.2f}%,100%{{opacity:0}}}}.show{i}{{opacity:0;animation:show{i} {total}s linear infinite}}")
        typed = "".join(f'<tspan opacity="0">{html.escape(ch)}<animate attributeName="opacity" dur="{total}s" repeatCount="indefinite" calcMode="discrete" values="0;1;0" keyTimes="0;{a + (j+1)*.055/len(cmds)*(20/len(c)):.4f};{a + .96/len(cmds):.4f}"/></tspan>' for j, ch in enumerate(c))
        out.append(f'<text x="96" y="{cursor_y+13}" font-size="13" font-weight="700" fill="#6b6e78">{typed}</text>')
    # little symbols rising from the keyboard
    for i, (x, sym) in enumerate(((235, "{ }"), (385, "</>"), (615, "( )"), (765, "=>"))):
        out.append(f'<g class="rise" opacity="0" style="animation-delay:{i*.9}s"><text x="{x}" y="{top-4}" text-anchor="middle" font-size="16" font-weight="900" fill="{ROWS[i][1]}" stroke="{INK}" stroke-width="3.5" paint-order="stroke">{html.escape(sym)}</text></g>')
    return "".join(css), "".join(out)


def build():
    css = ["text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace}",
           "@keyframes lift{0%,7%,100%{transform:none}3%{transform:translateY(-5px)}}",
           "@keyframes tap{0%,8%,100%{transform:none}3%{transform:translateY(4px)}}",
           "@keyframes blink{50%{opacity:0}}.cursor{animation:blink .9s steps(1) infinite}"]
    body, y, n = [], 108, 0
    for tag, color, items in ROWS:
        body.append(box(58, y, 120, 34, color, 8) + label(118, y + 22, tag, 12))
        x = 196
        for item in items:
            w = round(len(item) * 7.8 + 22)
            if x + w > 948:
                x, y = 196, y + 44
            body.append(f'<g style="animation:lift 7s ease-in-out {n*.22:.2f}s infinite">' + box(x + 3, y + 3, w, 34, color, 9, 0)
                        + box(x, y, w, 34, "#fffdf8", 9, 2) + label(x + w / 2, y + 22, item, 13, 700) + '</g>')
            x += w + 11
            n += 1
        y += 56
    screen_bottom = y + 42
    body.append(label(58, y + 16, "$", 14, 800, "start", "#8a5cf6") + f'<rect class="cursor" x="76" y="{y+3}" width="10" height="17" fill="{INK}"/>')

    monitor = (box(20, 14, 960, screen_bottom, "#c4a7ff", 24, 3) + box(38, 32, 924, screen_bottom - 36, "#f7f3e9", 14, 2.4)
               + "".join(f'<circle cx="{x}" cy="56" r="7" fill="{c}" stroke="{INK}" stroke-width="2"/>' for x, c in ((60, "#ff7eb6"), (82, "#ffe14d"), (104, "#b8f35b")))
               + label(500, 61, "dipanshu@backend : ~/stack", 13, 700)
               + f'<path d="M38 78H962" stroke="{INK}" stroke-width="2"/>'
               + label(58, 98, "$ cat stack.yml", 12, 700, "start", "#6b6e78"))

    base = 14 + screen_bottom
    stand = f'<path d="M462 {base} H538 L552 {base+26} H448 Z" fill="#c4a7ff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>' + box(410, base + 24, 180, 12, "#c4a7ff", 6, 3)

    top = base + 54
    deck = [box(180, top, 640, 148, "#8fb0ff", 18, 3)]
    colors = [r[1] for r in ROWS]
    for row, (count, offset) in enumerate(((13, 0), (12, 20), (11, 40))):
        for i in range(count):
            x, ky = 200 + offset + i * 46, top + 14 + row * 33
            k = row * 13 + i
            delay = (k * 17 % 37) * .12
            cap = colors[(i + row) % 5] if (k % 7 == 0) else "#fffdf8"
            deck.append(box(x, ky + 4, 40, 25, INK, 6, 0) + f'<g style="animation:tap 4.4s linear {delay:.2f}s infinite">' + box(x, ky, 40, 25, cap, 6, 2) + '</g>')
    deck.append(box(350, top + 117, 300, 20, INK, 6, 0) + '<g style="animation:tap 1.9s linear infinite">' + box(350, top + 113, 300, 20, "#ff7eb6", 6, 2) + '</g>')

    my = top + 92
    glass = f"M868 {my-46} H928 L919 {my+44} Q918 {my+52} 908 {my+52} H888 Q878 {my+52} 877 {my+44} Z"
    milk = (f'<path d="{glass}" fill="#dff1ff" stroke="#fff" stroke-width="9" paint-order="stroke"/><path d="{glass}" fill="#dff1ff" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<path d="M872 {my-26} Q885 {my-33} 898 {my-26} T924 {my-26} L917 {my+42} Q916 {my+48} 908 {my+48} H888 Q880 {my+48} 879 {my+42} Z" fill="#fffef6"/>')

    H = top + 190
    more_css, more = extras(top, y)
    css.append(more_css)
    css.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    alt = "Tech stack. " + " ".join(f"{t.title()}: {', '.join(i)}." for t, _, i in ROWS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(alt)}">'
            f'<style>{"".join(css)}</style>{stand}{monitor}{"".join(body)}{"".join(deck)}<g transform="translate(42 {top+164-my-52})">{milk}</g>{more}</svg>')


if __name__ == "__main__":
    out = ROOT / "assets" / "ui" / "stack-desk2.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
