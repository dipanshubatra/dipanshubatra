#!/usr/bin/env python3
"""Achievements as a wall of tour tickets, each one stamped."""
from gen_ecsoc_quest import UI, INK, CREAM, PINK, YEL, LIME, text

BLUE, PUR, ORG = "#8fb0ff", "#c4a7ff", "#ffb266"
L = f'stroke="{INK}" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"'
WINS = (("TechFrontier 2025", "IIIT Delhi · 500+ teams", "WINNER", YEL), ("Hackastra", "NIT Durgapur", "WINNER", PINK),
        ("Mukand Utsav 2K26", "National-level", "WINNER", BLUE), ("HackOrbit 2K26", "National-level", "WINNER", LIME),
        ("Ideathon 2K26", "JMIT Radaur", "WINNER", PUR), ("Shark Tank", "Pitch competition", "WINNER", ORG),
        ("ByteVerse", "Hackathon", "FINALIST", "#8fe3f0"), ("ECSoC 2026", "Tier 1 developer", "RANK #4", "#ff7373"))
W, H, CUT, T = 470, 116, 92, 8.0


def outline(x, y):
    """Ticket shape with punched notches where the stub tears off."""
    return (f"M{x+14} {y}H{x+CUT-11}a11 11 0 0 0 22 0H{x+W-14}q14 0 14 14V{y+H-14}q0 14-14 14H{x+CUT+11}"
            f"a11 11 0 0 0-22 0H{x+14}q-14 0-14-14V{y+14}q0-14 14-14Z")


def build():
    css = ["text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace;fill:#17181c}",
           "@keyframes inl{from{opacity:0;transform:translateX(-70px) rotate(-6deg)}to{opacity:1;transform:none}}",
           "@keyframes inr{from{opacity:0;transform:translateX(70px) rotate(6deg)}to{opacity:1;transform:none}}",
           "@keyframes float{0%,100%{transform:translateY(0) rotate(-.5deg)}50%{transform:translateY(-4px) rotate(.5deg)}}.float{transform-box:fill-box;transform-origin:center;animation:float 4s ease-in-out infinite}",
           "@keyframes shine{0%,70%{transform:translateX(0)}95%,100%{transform:translateX(640px)}}.shine{animation:shine 5s ease-in-out infinite}",
           "@keyframes fly{from{transform:translateX(-60px)}to{transform:translateX(1060px)}}.fly{animation:fly 9s linear infinite}",
           "@keyframes tw{0%,100%{opacity:.15;transform:scale(.5)}50%{opacity:1;transform:scale(1)}}.tw{transform-box:fill-box;transform-origin:center;animation:tw 2s ease-in-out infinite}"]
    out = [f'<g transform="translate(0 40)"><g class="fly"><path d="M-70 0h40" stroke="{PINK}" stroke-width="4" stroke-dasharray="2 9" stroke-linecap="round"/><path d="M-22-13 26 0-22 15-9 1Z" fill="{CREAM}" {L}/></g></g>',
           f'<rect x="310" y="14" width="380" height="54" rx="27" fill="{INK}" stroke="#fff" stroke-width="8" paint-order="stroke"/>',
           text(500, 48, "★ THE WINNING TOUR ★", 19, extra='style="fill:#ffe14d" letter-spacing="2"')]
    for i, (name, place, stamp, color) in enumerate(WINS):
        x, y = 20 + (i % 2) * 490, 90 + (i // 2) * 136
        shape = outline(x, y)
        start = (.9 + i * .45) / T * 100
        css.append(f"@keyframes st{i}{{0%,{start:.2f}%{{transform:none}}{start+2:.2f}%{{transform:scale(1.55) rotate(-9deg)}}{start+4:.2f}%{{transform:scale(.9) rotate(3deg)}}{start+6:.2f}%,100%{{transform:none}}}}"
                   f".st{i}{{transform-box:fill-box;transform-origin:center;animation:st{i} {T}s ease-out infinite}}")
        bars, bx = "", x + 116
        for k, w in enumerate((3, 1, 2, 1, 3, 2, 1, 1, 3, 1, 2, 3, 1, 2, 1, 3, 1, 2)):
            bars += f'<rect x="{bx:.1f}" y="{y+84}" width="{w*1.5:.1f}" height="17" fill="{INK}"/>'
            bx += w * 1.5 + 2.6
        size = 22 if len(name) < 15 else 19
        out.append(f'<g style="animation:{"inl" if i % 2 == 0 else "inr"} .6s {i*.11:.2f}s cubic-bezier(.2,.9,.3,1.2) backwards"><g class="float" style="animation-delay:-{i*.5}s">'
                   f'<path d="{shape}" fill="{CREAM}" stroke="#fff" stroke-width="10"/><path d="{shape}" fill="{CREAM}" {L}/>'
                   f'<clipPath id="k{i}"><path d="{shape}"/></clipPath><g clip-path="url(#k{i})"><rect x="{x}" y="{y}" width="{CUT}" height="{H}" fill="{color}"/>'
                   f'<rect x="{x+CUT}" y="{y}" width="{W-CUT}" height="9" fill="{color}"/></g><path d="{shape}" fill="none" {L}/>'
                   f'<path d="M{x+CUT} {y+16}V{y+H-16}" stroke="{INK}" stroke-width="2.4" stroke-dasharray="4 7" stroke-linecap="round"/>'
                   + text(x + 46, y + 44, "NO.", 11, 800) + text(x + 46, y + 82, f"{i+1:02d}", 34)
                   + text(x + 116, y + 46, name, size, 900, "start") + text(x + 116, y + 70, place, 12.5, 700, "start") + bars
                   + f'<g transform="translate({x+W-72} {y+86}) rotate(-7)"><g class="st{i}"><rect x="-54" y="-18" width="108" height="34" rx="8" fill="{color}" {L}/>'
                   + text(0, 5, stamp, 14, 900) + '</g></g>'
                   + f'<g clip-path="url(#k{i})"><path class="shine" style="animation-delay:{i*.3}s" d="M{x-90} {y}h34l-40 {H}h-34Z" fill="#fff" opacity=".55"/></g></g></g>')
    for i, (x, y) in enumerate(((150, 40), (260, 60), (740, 58), (860, 30), (500, 80), (500, 352))):
        out.append(f'<g transform="translate({x} {y})"><path class="tw" style="animation-delay:-{i*.37:.2f}s" d="M0-9Q2-2 9 0Q2 2 0 9Q-2 2-9 0Q-2-2 0-9Z" fill="{(YEL, PINK, LIME)[i%3]}" stroke="{INK}" stroke-width="1.4"/></g>')
    css.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    alt = "Achievements. " + " ".join(f"{s.title()}: {n}, {p}." for n, p, s, _ in WINS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="636" viewBox="0 0 1000 636" fill="none" role="img" aria-label="{alt}">'
            f'<style>{"".join(css)}</style>{"".join(out)}</svg>')


if __name__ == "__main__":
    out = UI / "win-tickets.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
