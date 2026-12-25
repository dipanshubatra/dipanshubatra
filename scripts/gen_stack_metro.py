#!/usr/bin/env python3
"""Tech stack as a metro map: one line per category, one station per tool, trains running live."""
from pathlib import Path
import html, math
from gen_stack_sheet import ROWS, INK

ROOT = Path(__file__).resolve().parents[1]
W, H = 1000, 672
HUB_X, HUB_Y = 62, 350
YS = [150, 250, 350, 450, 550]


def build():
    css = ["text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace;fill:#17181c}",
           "@keyframes ping{0%{opacity:.9;transform:scale(.6)}14%,100%{opacity:0;transform:scale(2.3)}}",
           "@keyframes pop{0%,100%{transform:scale(1)}4%{transform:scale(1.12) translateY(-2px)}10%{transform:scale(1)}}",
           "@keyframes float{0%,100%{transform:translateY(2px)}50%{transform:translateY(-4px)}}.float{animation:float 4s ease-in-out infinite}",
           ".ping,.pop{transform-box:fill-box;transform-origin:center}"]
    lines, stations, trains = [], [], []
    for r, ((label, color, items), y) in enumerate(zip(ROWS, YS)):
        start_y = HUB_Y + (r - 2) * 22
        rise = abs(y - start_y)
        bend = 118 + rise
        d = f"M{HUB_X} {start_y}H118L{bend} {y}H962"
        total = (118 - HUB_X) + math.hypot(rise, rise) + (962 - bend)
        lead = total - (962 - bend)
        lines.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="17" stroke-linejoin="round" stroke-linecap="round"/>'
                     f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/>'
                     f'<path d="{d}" fill="none" stroke="{color}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>'
                     f'<g transform="translate(286 {y})"><rect x="-50" y="-15" width="100" height="30" rx="6" fill="{color}" stroke="#fff" stroke-width="7" paint-order="stroke"/>'
                     f'<rect x="-50" y="-15" width="100" height="30" rx="6" fill="{color}" stroke="{INK}" stroke-width="2.2"/>'
                     f'<text y="4" text-anchor="middle" font-size="11.5" font-weight="900" letter-spacing="1.2">{label}</text></g>')
        dur = 9 + r * .8
        x0, x1 = 392, 928
        step = (x1 - x0) / (len(items) - 1)
        for i, item in enumerate(items):
            x = x0 + i * step
            up = -1 if i % 2 == 0 else 1
            w = round(len(item) * 6.9 + 16)
            tx = min(x, W - 6 - w / 2)
            frac = (lead + x - bend) / total
            delay = frac * dur - dur
            stations.append(f'<path d="M{x} {y}V{y+up*20}" stroke="{INK}" stroke-width="2"/>'
                            f'<circle class="ping" cx="{x}" cy="{y}" r="11" fill="none" stroke="{color}" stroke-width="3" style="animation:ping {dur}s ease-out {delay:.2f}s infinite"/>'
                            f'<circle cx="{x}" cy="{y}" r="8" fill="#fff" stroke="{INK}" stroke-width="3"/>'
                            f'<g class="pop" style="animation:pop {dur}s ease-out {delay:.2f}s infinite"><rect x="{tx-w/2:.1f}" y="{y+up*31-12}" width="{w}" height="24" rx="12" fill="#fffdf8" stroke="{color}" stroke-width="7"/>'
                            f'<rect x="{tx-w/2:.1f}" y="{y+up*31-12}" width="{w}" height="24" rx="12" fill="#fffdf8" stroke="{INK}" stroke-width="1.8"/>'
                            f'<text x="{tx:.1f}" y="{y+up*31+4}" text-anchor="middle" font-size="11.5" font-weight="800">{html.escape(item)}</text></g>')
        car = (f'<rect x="-21" y="-10" width="42" height="20" rx="8" fill="{color}" stroke="{INK}" stroke-width="2.4"/>'
               + "".join(f'<rect x="{wx}" y="-5" width="8" height="8" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.4"/>' for wx in (-15, -4, 7))
               + '<circle cx="18" cy="5" r="2" fill="#fff"/>')
        trains.append(f'<g class="train">{car}<animateMotion dur="{dur}s" repeatCount="indefinite" rotate="auto" path="{d}"/></g>')
    hub = (f'<g transform="translate({HUB_X} {HUB_Y})"><rect x="-26" y="-70" width="52" height="140" rx="26" fill="#fff" stroke="#fff" stroke-width="10"/>'
           f'<rect x="-26" y="-70" width="52" height="140" rx="26" fill="#fffdf8" stroke="{INK}" stroke-width="3.5"/>'
           f'<text transform="rotate(-90)" y="-2" text-anchor="middle" font-size="12.5" font-weight="900" letter-spacing="1.5">DIPANSHU</text>'
           f'<text transform="rotate(-90)" y="13" text-anchor="middle" font-size="9.5" font-weight="700" letter-spacing="2">CENTRAL</text></g>')
    def sign(x, y, w, text, color, size):
        return (f'<g class="float"><rect x="{x-w/2}" y="{y-24}" width="{w}" height="48" rx="10" fill="{color}" stroke="#fff" stroke-width="9" paint-order="stroke"/>'
                f'<rect x="{x-w/2}" y="{y-24}" width="{w}" height="48" rx="10" fill="{color}" stroke="{INK}" stroke-width="2.4"/>'
                f'<text x="{x}" y="{y+size*.36}" text-anchor="middle" font-size="{size}" font-weight="900" letter-spacing="2">{text}</text></g>')
    css.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}.train{display:none}}")
    alt = "Tech stack metro map. " + " ".join(f"{l.title()} line: {', '.join(i)}." for l, _, i in ROWS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(alt)}">'
            f'<style>{"".join(css)}</style>{"".join(lines)}{"".join(stations)}{"".join(trains)}{hub}'
            f'{sign(500, 48, 330, "THE TECH METRO", "#ffe14d", 22)}{sign(850, 640, 220, "NEXT STOP: CHAI", "#ff7eb6", 14)}</svg>')


if __name__ == "__main__":
    out = ROOT / "assets" / "ui" / "stack-metro.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
