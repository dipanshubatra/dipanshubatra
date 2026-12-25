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

    H = top + 164
    css.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    alt = "Tech stack. " + " ".join(f"{t.title()}: {', '.join(i)}." for t, _, i in ROWS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(alt)}">'
            f'<style>{"".join(css)}</style>{stand}{monitor}{"".join(body)}{"".join(deck)}{milk}</svg>')


if __name__ == "__main__":
    out = ROOT / "assets" / "ui" / "stack-desk.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
