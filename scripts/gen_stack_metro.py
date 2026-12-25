#!/usr/bin/env python3
"""Tech stack as a metro map: one line per category, one station per tool, trains running live."""
from pathlib import Path
import html, math
from gen_stack_sheet import ROWS, INK

ROOT = Path(__file__).resolve().parents[1]
W, H = 1000, 672
HUB_X, HUB_Y = 62, 350
YS = [150, 250, 350, 450, 550]


def timeline(fracs, offset):
    """Ride, brake, stop at every station, depart; returns keyPoints, keyTimes, splines, dwell windows."""
    ride, dwell, hold = 1.0, .55, 1.6
    t, pts, times, splines, stops = 0.0, [0.0], [0.0], [], []
    for f in fracs:
        t += ride; pts.append(max(f - offset, 0)); times.append(t); splines.append(".45 0 .35 1")
        stops.append((t, t + dwell))
        t += dwell; pts.append(max(f - offset, 0)); times.append(t); splines.append("0 0 1 1")
    t += hold; pts.append(pts[-1]); times.append(t); splines.append("0 0 1 1")
    return pts, [x / t for x in times], splines, [(a / t, b / t) for a, b in stops], t


def coach(color, lead):
    """One metro coach seen from the side, with roof, windows, doors and wheels."""
    nose = (f'<path d="M-16 -11 H9 Q18 -10 19 1 V7 H-16 Z" fill="{color}" stroke="{INK}" stroke-width="1.8"/>'
            f'<path d="M7 -8 Q14 -7 15 -1 H7 Z" fill="#cfe8ff" stroke="{INK}" stroke-width="1.2"/>'
            f'<circle cx="16" cy="3.5" r="1.8" fill="#fff7b0" stroke="{INK}" stroke-width=".8"/>') if lead else (
            f'<rect x="-16" y="-11" width="33" height="18" rx="3.5" fill="{color}" stroke="{INK}" stroke-width="1.8"/>'
            f'<rect x="7" y="-8" width="7" height="6" rx="1.2" fill="#cfe8ff" stroke="{INK}" stroke-width="1.1"/>')
    return (nose + f'<path d="M-13 -13 H9" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>'
            + "".join(f'<rect x="{x}" y="-8" width="7" height="6" rx="1.2" fill="#cfe8ff" stroke="{INK}" stroke-width="1.1"/>' for x in (-13, -3))
            + f'<path d="M-16 2 H{18 if lead else 17}" stroke="#fff" stroke-width="2"/>'
            + "".join(f'<circle cx="{x}" cy="8.5" r="3" fill="#4a4d57" stroke="{INK}" stroke-width="1.2"/>' for x in (-10, -3, 6, 12)))


def milk(x, y):
    """A glass of cold milk."""
    return (f'<g transform="translate({x} {y})"><g class="float"><path d="M-17 -26 H17 L12 24 Q11 28 6 28 H-6 Q-11 28 -12 24 Z" fill="#dff1ff" stroke="#fff" stroke-width="9" paint-order="stroke"/>'
            f'<path d="M-17 -26 H17 L12 24 Q11 28 6 28 H-6 Q-11 28 -12 24 Z" fill="#dff1ff" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<path d="M-14.6 -15 Q-7 -19 0 -15 T14.6 -15 L11 23 Q10 25.5 6 25.5 H-6 Q-10 25.5 -11 23 Z" fill="#fffef6" stroke="#b9c7d8" stroke-width="1.2"/>'
            f'<path d="M-10 -8 L-7 19" stroke="#c9dcef" stroke-width="3" stroke-linecap="round"/></g></g>')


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
                     f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="7" stroke-dasharray="2 9" opacity=".55"/>'
                     f'<path d="{d}" fill="none" stroke="#fff" stroke-width="1.6" stroke-linejoin="round" opacity=".9"/>'
                     f'<g transform="translate(286 {y})"><rect x="-50" y="-15" width="100" height="30" rx="6" fill="{color}" stroke="#fff" stroke-width="7" paint-order="stroke"/>'
                     f'<rect x="-50" y="-15" width="100" height="30" rx="6" fill="{color}" stroke="{INK}" stroke-width="2.2"/>'
                     f'<text y="4" text-anchor="middle" font-size="11.5" font-weight="900" letter-spacing="1.2">{label}</text></g>')
        x0, x1 = 392, 928
        step = (x1 - x0) / (len(items) - 1)
        fracs = [(lead + x0 + i * step - bend) / total for i in range(len(items))]
        pts, times, splines, stops, dur = timeline(fracs, 0)
        clock = f'dur="{dur:.2f}s" repeatCount="indefinite"'
        for i, item in enumerate(items):
            x = x0 + i * step
            up = -1 if i % 2 == 0 else 1
            w = round(len(item) * 6.9 + 16)
            tx = min(x, W - 6 - w / 2)
            on, off = stops[i]
            key = f'keyTimes="0;{on:.4f};{off:.4f};1" calcMode="discrete" {clock}'
            stations.append(f'<rect x="{x-17}" y="{y-up*17-3.5}" width="34" height="7" rx="2" fill="#c9cdd6" stroke="{INK}" stroke-width="1.6"/>'
                            f'<path d="M{x-13} {y-up*17}H{x+13}" stroke="#ffd60a" stroke-width="1.8" stroke-dasharray="4 3"/>'
                            f'<path d="M{x+14} {y+up*5}V{y+up*19}" stroke="{INK}" stroke-width="2.2"/>'
                            f'<circle cx="{x+14}" cy="{y+up*19}" r="4" fill="#ff4d4d" stroke="{INK}" stroke-width="1.4"><animate attributeName="fill" values="#ff4d4d;#3ddc84;#ff4d4d;#ff4d4d" {key}/></circle>')
            stations.append(f'<path d="M{x} {y}V{y+up*20}" stroke="{INK}" stroke-width="2"/>'
                            f'<circle cx="{x}" cy="{y}" r="13" fill="none" stroke="{color}" stroke-width="3.5" opacity="0"><animate attributeName="opacity" values="0;1;0;0" {key}/></circle>'
                            f'<circle cx="{x}" cy="{y}" r="8" fill="#fff" stroke="{INK}" stroke-width="3"/>'
                            f'<g><rect x="{tx-w/2:.1f}" y="{y+up*31-12}" width="{w}" height="24" rx="12" fill="#fffdf8" stroke="{color}" stroke-width="7"/>'
                            f'<rect x="{tx-w/2:.1f}" y="{y+up*31-12}" width="{w}" height="24" rx="12" fill="#fffdf8" stroke="{INK}" stroke-width="1.8"/>'
                            f'<text x="{tx:.1f}" y="{y+up*31+4}" text-anchor="middle" font-size="11.5" font-weight="800">{html.escape(item)}</text><animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0;0 0" {key}/></g>')
        for k in (2, 1, 0):
            kp, kt, ks, _, _ = timeline(fracs, k * 36 / total)
            trains.append(f'<g class="train">{coach(color, k == 0)}<animateMotion path="{d}" rotate="auto" {clock} calcMode="spline" '
                          f'keyPoints="{";".join(f"{v:.4f}" for v in kp)}" keyTimes="{";".join(f"{v:.4f}" for v in kt)}" keySplines="{";".join(ks)}"/></g>')
    hub = (f'<g transform="translate({HUB_X} {HUB_Y})"><rect x="-26" y="-70" width="52" height="140" rx="26" fill="#fff" stroke="#fff" stroke-width="10"/>'
           f'<rect x="-26" y="-70" width="52" height="140" rx="26" fill="#fffdf8" stroke="{INK}" stroke-width="3.5"/>'
           f'<text transform="rotate(-90)" y="-2" text-anchor="middle" font-size="12.5" font-weight="900" letter-spacing="1.5">DIPANSHU</text>'
           f'<text transform="rotate(-90)" y="13" text-anchor="middle" font-size="9.5" font-weight="700" letter-spacing="2">CENTRAL</text></g>')
    hub += (f'<g transform="translate({HUB_X} {HUB_Y-92})"><path d="M-34 26 L0 -30 L34 26 Z" fill="#ff7eb6" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<circle cy="6" r="14" fill="#fffdf8" stroke="{INK}" stroke-width="2.4"/><path d="M0 6V-3" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"><animateTransform attributeName="transform" type="rotate" from="0 0 6" to="360 0 6" dur="6s" repeatCount="indefinite"/></path>'
            f'<path d="M0 6H6" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"><animateTransform attributeName="transform" type="rotate" from="0 0 6" to="360 0 6" dur="72s" repeatCount="indefinite"/></path></g>')

    def sign(x, y, w, text, color, size):
        return (f'<g class="float"><rect x="{x-w/2}" y="{y-24}" width="{w}" height="48" rx="10" fill="{color}" stroke="#fff" stroke-width="9" paint-order="stroke"/>'
                f'<rect x="{x-w/2}" y="{y-24}" width="{w}" height="48" rx="10" fill="{color}" stroke="{INK}" stroke-width="2.4"/>'
                f'<text x="{x}" y="{y+size*.36}" text-anchor="middle" font-size="{size}" font-weight="900" letter-spacing="2">{text}</text></g>')
    css.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}.train{display:none}}")
    alt = "Tech stack metro map. " + " ".join(f"{l.title()} line: {', '.join(i)}." for l, _, i in ROWS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(alt)}">'
            f'<style>{"".join(css)}</style>{"".join(lines)}{"".join(stations)}{"".join(trains)}{hub}'
            f'{sign(500, 48, 330, "THE TECH METRO", "#ffe14d", 22)}{sign(790, 640, 300, "NEXT STOP: COLD MILK", "#ff7eb6", 14)}{milk(972, 634)}</svg>')


if __name__ == "__main__":
    out = ROOT / "assets" / "ui" / "stack-metro2.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
