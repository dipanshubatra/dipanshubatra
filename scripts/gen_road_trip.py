#!/usr/bin/env python3
"""The journey as a road trip: a winding road, a card at every stop and a car driving through."""
from gen_ecsoc_quest import UI, INK, CREAM, PINK, YEL, LIME, box, text

BLUE, PUR = "#8fb0ff", "#c4a7ff"
L = f'stroke="{INK}" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"'
STOPS = (("2025–29 · JMIT RADAUR", "b.tech cse", "day one. clueless but curious. cgpa 7.9 tho.", "7.9", "CGPA", BLUE),
         ("2025–26", "hackathon arc", "7 national-level wins. yes, seven.", "7×", "WINS", YEL),
         ("OPEN SOURCE", "open source era", "medtrack, mailgenie + 5 other repos. 118+ commits.", "118+", "COMMITS", LIME),
         ("SUMMER 2026", "ecsoc ’26", "global rank 4. tier 1 dev. master contributor.", "#4", "RANK", PINK),
         ("NEXT STOP", "next up?", "open to backend &amp; sde internships. hmu :)", "HIRE", "ME", PUR))
YS = [170 + i * 150 for i in range(5)]
XS = [380 if i % 2 == 0 else 620 for i in range(5)]


def length(p0, p1, p2, p3, n=200):
    """Arc length of one cubic, so the car halts exactly on each stop line."""
    pt = lambda t: tuple((1-t)**3*a + 3*(1-t)**2*t*b + 3*(1-t)*t*t*c + t**3*d for a, b, c, d in zip(p0, p1, p2, p3))
    pts = [pt(i / n) for i in range(n + 1)]
    return sum(((x2-x1)**2 + (y2-y1)**2) ** .5 for (x1, y1), (x2, y2) in zip(pts, pts[1:]))


def build():
    segs = [((500, 80), (500, 125), (XS[0], 115), (XS[0], YS[0]))]
    segs += [((XS[i], YS[i]), (XS[i], YS[i]+75), (XS[i+1], YS[i+1]-75), (XS[i+1], YS[i+1])) for i in range(4)]
    FY = YS[4] + 150
    segs.append(((XS[4], YS[4]), (XS[4], YS[4]+75), (500, FY-75), (500, FY)))
    road = "M500 80" + "".join(f"C{b[0]} {b[1]} {c[0]} {c[1]} {d[0]} {d[1]}" for _, b, c, d in segs)
    lens = [length(*g) for g in segs]
    marks = [sum(lens[:i+1]) / sum(lens) for i in range(6)]          # five stops + finish
    # timeline: drive, brake, wait at every stop, then park at the finish
    t, pts, times, splines, arrive = 0.4, [0, 0], [0, 0.4], ["0 0 1 1"], []
    for i, m in enumerate(marks):
        t += 1.5; pts.append(m); times.append(t); splines.append(".45 0 .25 1"); arrive.append(t)
        t += 1.7 if i < 5 else 3.2; pts.append(m); times.append(t); splines.append("0 0 1 1")
    total = t + .5
    pts.append(1); times.append(total); splines.append("0 0 1 1")
    f = lambda v: f"{v / total:.4f}"
    every = f'dur="{total:.2f}s" repeatCount="indefinite"'

    def between(a, b, inner):
        return f'<g opacity="0">{inner}<animate attributeName="opacity" {every} calcMode="discrete" values="0;1;0" keyTimes="0;{f(a)};{f(b)}"/></g>'

    css = ["text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace;fill:#17181c}",
           "@keyframes inl{from{opacity:0;transform:translateX(-60px)}to{opacity:1;transform:none}}@keyframes inr{from{opacity:0;transform:translateX(60px)}to{opacity:1;transform:none}}",
           "@keyframes dash{to{stroke-dashoffset:-44}}.lane{animation:dash 1.1s linear infinite}",
           "@keyframes sway{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}.sway{transform-box:fill-box;transform-origin:center bottom;animation:sway 2.6s ease-in-out infinite}",
           "@keyframes wave{0%,100%{transform:skewY(-6deg)}50%{transform:skewY(6deg)}}.wave{transform-box:fill-box;transform-origin:left center;animation:wave 1.2s ease-in-out infinite}"]
    out = [box(340, 18, 320, 50, INK, 25) + text(500, 50, "★ THE ROAD SO FAR ★", 18, extra='style="fill:#ffe14d"')]
    out.append(f'<path d="{road}" stroke="#fff" stroke-width="54" stroke-linecap="round"/><path d="{road}" stroke="#3a3d47" stroke-width="44" stroke-linecap="round"/>'
               f'<path class="lane" d="{road}" stroke="{YEL}" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="14 30"/>')
    for i, (tag, title, caption, big, small, color) in enumerate(STOPS):
        x, y = XS[i], YS[i]
        left = x == 380
        cx = 450 if left else 30
        on, off = arrive[i], arrive[i] + 1.7
        # stop line painted across the road
        out.append(f'<path d="M{x-22} {y}H{x+22}" stroke="#fff" stroke-width="7" stroke-dasharray="8 4"/>')
        out.append(f'<path d="M{x+25 if left else x-25} {y}H{cx if left else cx+520}" stroke="{color}" stroke-width="5" stroke-linecap="round"/>')
        card = (box(cx, y - 54, 520, 108, CREAM, 18) + f'<rect x="{cx+14}" y="{y-40}" width="9" height="80" rx="4.5" fill="{color}" {L}/>'
                + text(cx + 40, y - 24, tag, 11.5, 800, "start", 'letter-spacing="2" opacity=".6"') + text(cx + 40, y + 6, title, 23, 900, "start")
                + text(cx + 40, y + 34, caption, 12, 700, "start")
                + f'<g transform="translate({cx+474} {y-16})"><g class="sway" style="animation-delay:-{i*.4}s">{box(-36, -27, 72, 46, color, 10, False)}{text(0, -2, big, 19)}{text(0, 13, small, 8.5, 800)}</g></g>'
                + between(on, off, f'<rect x="{cx}" y="{y-54}" width="520" height="108" rx="18" stroke="{color}" stroke-width="8"/>'))
        out.append(f'<g style="animation:{"inr" if left else "inl"} .6s {i*.18:.2f}s cubic-bezier(.2,.9,.3,1.2) backwards">{card}</g>')
        # stop sign on the outer side of the road; turns into a tick once visited
        sx = x - 58 if left else x + 58
        out.append(f'<path d="M{sx} {y+8}V{y+46}" {L}/><circle cx="{sx}" cy="{y-8}" r="23" fill="{color}" stroke="#fff" stroke-width="8" paint-order="stroke"/><circle cx="{sx}" cy="{y-8}" r="23" fill="{color}" {L}/>'
                   + text(sx, y - 12, "STOP", 9, 900) + text(sx, y + 4, f"0{i+1}", 15)
                   + between(on, total - .3, f'<circle cx="{sx+18}" cy="{y-26}" r="10" fill="{LIME}" {L}/><path d="M{sx+13} {y-26}l4 4 6-7" {L}/>'))
    # finish line and banner
    checks = "".join(f'<rect x="{464+a*9}" y="{FY-9+b*9}" width="9" height="9" fill="{"#fff" if (a+b) % 2 else INK}"/>' for a in range(8) for b in range(2))
    out.append(checks)
    flags = "".join(f'<path d="M{x} {FY+6}V{FY-58}" {L}/><g class="wave"><path d="M{x} {FY-58}h36v26h-36Z" fill="{CREAM}" {L}/>'
                    + "".join(f'<rect x="{x+a*9}" y="{FY-58+b*8.7:.1f}" width="9" height="8.7" fill="{INK}"/>' for a in range(4) for b in range(3) if (a+b) % 2 == 0) + '</g>' for x in (430, 550))
    out.append(flags + box(320, FY + 46, 360, 54, LIME, 27) + text(500, FY + 80, "FINISH · LET’S BUILD NEXT", 16))
    car = (f'<g>' + "".join(f'<rect x="{x}" y="{y}" width="12" height="7" rx="3" fill="{INK}"/>' for x in (-28, 14) for y in (-18, 11))
           + f'<rect x="-33" y="-14" width="66" height="28" rx="11" fill="#ff5d73" stroke="#fff" stroke-width="6" paint-order="stroke"/><rect x="-33" y="-14" width="66" height="28" rx="11" fill="#ff5d73" {L}/>'
           f'<rect x="-14" y="-10" width="28" height="20" rx="6" fill="#cfe8ff" {L}/><circle cx="28" cy="-7" r="3" fill="#fff7b0"/><circle cx="28" cy="7" r="3" fill="#fff7b0"/>'
           f'<animateMotion path="{road}" rotate="auto" {every} calcMode="spline" keyPoints="{";".join(f"{v:.4f}" for v in pts)}" keyTimes="{";".join(f(v) for v in times)}" keySplines="{";".join(splines)}"/>'
           f'<animate attributeName="opacity" {every} values="0;1;1;0" keyTimes="0;{f(.4)};{f(total-.5)};1"/></g>')
    out.append(car)
    # confetti when the car parks
    end = arrive[5]
    bits = ""
    for k in range(20):
        dx, dy = (k % 10 - 4.5) * 34, -40 - (k * 41 % 80)
        bits += (f'<circle r="{4 + k % 3}" fill="{(YEL, PINK, LIME, BLUE, PUR)[k % 5]}" {L}><animateTransform attributeName="transform" type="translate" {every} '
                 f'values="0 0;0 0;{dx:.0f} {dy};{dx*1.3:.0f} {dy+110};0 0" keyTimes="0;{f(end)};{f(end+.6)};{f(end+1.8)};1"/></circle>')
    out.append(between(end, end + 1.8, f'<g transform="translate(500 {FY-20})">{bits}</g>'))
    for i, (x, y, c) in enumerate(((130, 170, LIME), (870, 310, YEL), (230, 470, PINK), (880, 610, BLUE), (150, 760, PUR), (840, 900, LIME))):
        out.append(f'<g transform="translate({x} {y})"><g class="sway" style="animation-delay:-{i*.5}s"><path d="M0 34V8" {L}/><circle cy="-6" r="19" fill="{c}" stroke="#fff" stroke-width="8" paint-order="stroke"/><circle cy="-6" r="19" fill="{c}" {L}/></g></g>')
    css.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    alt = "Journey. " + " ".join(f"{tag}: {title}. {cap.replace('&amp;', 'and')}" for tag, title, cap, *_ in STOPS)
    H = FY + 116
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{H}" viewBox="0 0 1000 {H}" fill="none" role="img" aria-label="{alt}">'
            f'<style>{"".join(css)}</style>{"".join(out)}</svg>')


if __name__ == "__main__":
    out = UI / "road-trip2.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
