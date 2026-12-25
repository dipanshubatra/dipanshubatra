#!/usr/bin/env python3
"""Tech stack as a clean metro map: straight lines, aligned stations, one calm train per line."""
from pathlib import Path
import html
from gen_stack_sheet import ROWS, INK

ROOT = Path(__file__).resolve().parents[1]
W, H = 1000, 668
TOP, GAP = 128, 104          # first line, line spacing
X0, X1 = 232, 932            # first and last station
HUB = 40


def wrap(text):
    """Split long names into at most two balanced lines."""
    words = text.split()
    if len(text) <= 11 or len(words) == 1:
        return [text]
    cuts = [(" ".join(words[:i]), " ".join(words[i:])) for i in range(1, len(words))]
    return list(min(cuts, key=lambda c: max(map(len, c))))


def timeline(fracs, offset):
    """Ride, ease into each station, wait, depart."""
    t, pts, times, splines, stops = 0.0, [0.0], [0.0], [], []
    for f in fracs:
        t += 1.1; pts.append(max(f - offset, 0)); times.append(t); splines.append(".45 0 .35 1")
        stops.append(t)
        t += .7; pts.append(max(f - offset, 0)); times.append(t); splines.append("0 0 1 1")
    t += 1.6; pts.append(pts[-1]); times.append(t); splines.append("0 0 1 1")
    return pts, [x / t for x in times], splines, [(a / t, (a + .7) / t) for a in stops], t


def coach(color, lead):
    body = ('M-17 -10 H8 Q19 -9 19 3 V6 Q19 9 16 9 H-17 Q-19 9 -19 6 V-7 Q-19 -10 -17 -10Z' if lead
            else 'M-16 -10 H16 Q19 -10 19 -7 V6 Q19 9 16 9 H-16 Q-19 9 -19 6 V-7 Q-19 -10 -16 -10Z')
    glass = "".join(f'<rect x="{x}" y="-5.5" width="8" height="7" rx="2" fill="#fff"/>' for x in (-14, -3))
    front = '<path d="M8 -5.5 Q14 -5 15 1.5 H8Z" fill="#fff"/>' if lead else '<rect x="8" y="-5.5" width="7" height="7" rx="2" fill="#fff"/>'
    return f'<path d="{body}" fill="{color}" stroke="{INK}" stroke-width="2.2"/>{glass}{front}'


def card(x, y, w, h, fill, rx=10):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="#fff" stroke-width="7" paint-order="stroke"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="2"/>')


def milk(x, y):
    glass = "M-15 -24 H15 L11 21 Q10 25 5 25 H-5 Q-10 25 -11 21Z"
    return (f'<g transform="translate({x} {y})"><path d="{glass}" fill="#dff1ff" stroke="#fff" stroke-width="8" paint-order="stroke"/>'
            f'<path d="{glass}" fill="#dff1ff" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M-13 -13 Q-6 -17 0 -13 T13 -13 L10 20 Q9 22.5 5 22.5 H-5 Q-9 22.5 -10 20Z" fill="#fffef6"/></g>')


def build():
    lines, stations, trains = [], [], []
    for r, (label, color, items) in enumerate(ROWS):
        y = TOP + r * GAP
        end = X1 + 34
        d = f"M{HUB} {y}H{end}"
        lines.append(f'<path d="{d}" stroke="#fff" stroke-width="13" stroke-linecap="round"/><path d="{d}" stroke="{color}" stroke-width="7" stroke-linecap="round"/>')
        lines.append(card(72, y - 15, 112, 30, color, 15) + f'<text x="128" y="{y+4}" text-anchor="middle" font-size="11.5" font-weight="800" letter-spacing="1.3">{label}</text>')
        step = (X1 - X0) / (len(items) - 1)
        xs = [X0 + i * step for i in range(len(items))]
        fracs = [(x - HUB) / (end - HUB) for x in xs]
        _, _, _, stops, dur = timeline(fracs, 0)
        clock = f'dur="{dur:.2f}s" repeatCount="indefinite"'
        for x, item, (on, off) in zip(xs, items, stops):
            parts = wrap(item)
            w = round(max(map(len, parts)) * 6.7 + 14)
            h = 14 * len(parts) + 10
            key = f'keyTimes="0;{on:.4f};{off:.4f};1" calcMode="discrete" {clock}'
            text = "".join(f'<text x="{x:.1f}" y="{y+37+i*14}" text-anchor="middle" font-size="11" font-weight="700">{html.escape(p)}</text>' for i, p in enumerate(parts))
            stations.append(f'<circle cx="{x:.1f}" cy="{y}" r="7" fill="#fff" stroke="{INK}" stroke-width="2.6"><animate attributeName="r" values="7;10;7;7" {key}/></circle>'
                            + card(f"{x-w/2:.1f}", y + 22, w, h, "#fffdf8", 8) + text)
        for k in (1, 0):
            kp, kt, ks, _, _ = timeline(fracs, k * 40 / (end - HUB))
            trains.append(f'<g class="train"><g transform="translate(0 -15)">{coach(color, k == 0)}</g><animateMotion path="{d}" {clock} calcMode="spline" '
                          f'keyPoints="{";".join(f"{v:.4f}" for v in kp)}" keyTimes="{";".join(f"{v:.4f}" for v in kt)}" keySplines="{";".join(ks)}"/></g>')
    last = TOP + (len(ROWS) - 1) * GAP
    hub = (card(HUB - 14, TOP - 24, 28, last - TOP + 48, "#fffdf8", 14)
           + f'<text transform="translate({HUB+4} {(TOP+last)/2}) rotate(-90)" text-anchor="middle" font-size="11.5" font-weight="800" letter-spacing="3">DIPANSHU CENTRAL</text>')
    title = card(350, 24, 300, 46, "#ffe14d", 12) + '<text x="500" y="54" text-anchor="middle" font-size="20" font-weight="900" letter-spacing="2">THE TECH METRO</text>'
    stop = card(690, H - 52, 236, 34, "#ff7eb6", 17) + f'<text x="808" y="{H-30}" text-anchor="middle" font-size="12" font-weight="800" letter-spacing="1.2">NEXT STOP: COLD MILK</text>' + milk(958, H - 36)
    css = ("text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace;fill:#17181c}"
           "@media(prefers-reduced-motion:reduce){.train{display:none}}")
    alt = "Tech stack metro map. " + " ".join(f"{l.title()} line: {', '.join(i)}." for l, _, i in ROWS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" role="img" aria-label="{html.escape(alt)}">'
            f'<style>{css}</style>{"".join(lines)}{"".join(stations)}{"".join(trains)}{hub}{title}{stop}</svg>')


if __name__ == "__main__":
    out = ROOT / "assets" / "ui" / "stack-metro3.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
