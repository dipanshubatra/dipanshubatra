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


def build():
    road = f"M{XS[0]} {YS[0]}" + "".join(f"C{XS[i]} {YS[i]+75} {XS[i+1]} {YS[i+1]-75} {XS[i+1]} {YS[i+1]}" for i in range(4))
    lead = f"M500 80C500 125 {XS[0]} 115 {XS[0]} {YS[0]}"
    css = ["text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace;fill:#17181c}",
           "@keyframes inl{from{opacity:0;transform:translateX(-60px)}to{opacity:1;transform:none}}@keyframes inr{from{opacity:0;transform:translateX(60px)}to{opacity:1;transform:none}}",
           "@keyframes dash{to{stroke-dashoffset:-44}}.lane{animation:dash 1.1s linear infinite}",
           "@keyframes sway{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}.sway{transform-box:fill-box;transform-origin:center bottom;animation:sway 2.6s ease-in-out infinite}",
           "@keyframes wave{0%,100%{transform:skewY(-6deg)}50%{transform:skewY(6deg)}}.wave{transform-box:fill-box;transform-origin:left center;animation:wave 1.2s ease-in-out infinite}"]
    out = [box(340, 18, 320, 50, INK, 25) + text(500, 50, "★ THE ROAD SO FAR ★", 18, extra='style="fill:#ffe14d"')]
    for d in (lead, road):
        out.append(f'<path d="{d}" stroke="#fff" stroke-width="50" stroke-linecap="round"/><path d="{d}" stroke="#3a3d47" stroke-width="40" stroke-linecap="round"/>'
                   f'<path class="lane" d="{d}" stroke="{YEL}" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="14 30"/>')
    total, t, stops = 0.0, 0.0, []
    for i in range(5):
        stops.append(t); t += 1.0
        if i < 4:
            t += 1.3
    total = t + .5
    pts, times = [], []
    for i, at in enumerate(stops):
        pts += [i / 4, i / 4]; times += [at / total, (at + 1.0) / total]
    pts.append(1.0); times.append(1.0)
    for i, (tag, title, caption, big, small, color) in enumerate(STOPS):
        x, y = XS[i], YS[i]
        cx = 450 if x == 380 else 30
        on = max(stops[i] / total, .001)
        off = (stops[i] + 1.0) / total
        key = f'dur="{total:.2f}s" repeatCount="indefinite" calcMode="discrete" keyTimes="0;{on:.4f};{off:.4f}"'
        lead_x = cx if x == 380 else cx + 520
        out.append(f'<path d="M{x} {y}H{lead_x}" stroke="{INK}" stroke-width="3" stroke-dasharray="3 7" stroke-linecap="round"/>')
        card = (box(cx, y - 54, 520, 108, CREAM, 18) + f'<rect x="{cx+14}" y="{y-40}" width="9" height="80" rx="4.5" fill="{color}" {L}/>'
                + text(cx + 40, y - 24, tag, 11.5, 800, "start", 'letter-spacing="2" opacity=".6"') + text(cx + 40, y + 6, title, 23, 900, "start")
                + text(cx + 40, y + 34, caption, 12, 700, "start")
                + f'<g transform="translate({cx+474} {y-16})"><g class="sway" style="animation-delay:-{i*.4}s">{box(-36, -27, 72, 46, color, 10, False)}{text(0, -2, big, 19)}{text(0, 13, small, 8.5, 800)}</g></g>')
        out.append(f'<g style="animation:{"inr" if x == 380 else "inl"} .6s {i*.18:.2f}s cubic-bezier(.2,.9,.3,1.2) backwards">{card}</g>')
        out.append(f'<circle cx="{x}" cy="{y}" r="26" stroke="{color}" stroke-width="6" opacity="0"><animate attributeName="opacity" values="0;1;0" {key}/></circle>'
                   f'<circle cx="{x}" cy="{y}" r="15" fill="{color}" {L}/>' + text(x, y + 5, str(i + 1), 13))
    car = (f'<g><rect x="-30" y="-18" width="12" height="7" rx="3" fill="{INK}"/><rect x="-30" y="11" width="12" height="7" rx="3" fill="{INK}"/><rect x="14" y="-18" width="12" height="7" rx="3" fill="{INK}"/><rect x="14" y="11" width="12" height="7" rx="3" fill="{INK}"/>'
           f'<rect x="-34" y="-14" width="68" height="28" rx="11" fill="#ff5d73" stroke="#fff" stroke-width="7" paint-order="stroke"/><rect x="-34" y="-14" width="68" height="28" rx="11" fill="#ff5d73" {L}/>'
           f'<rect x="-14" y="-10" width="28" height="20" rx="6" fill="#cfe8ff" {L}/><circle cx="29" cy="-7" r="3" fill="#fff7b0"/><circle cx="29" cy="7" r="3" fill="#fff7b0"/>'
           f'<animateMotion path="{road}" rotate="auto" dur="{total:.2f}s" repeatCount="indefinite" calcMode="linear" keyPoints="{";".join(f"{p:.3f}" for p in pts)}" keyTimes="{";".join(f"{k:.4f}" for k in times)}"/></g>')
    out.append(car)
    fx, fy = XS[4] - 52, YS[4] + 66
    out.append(f'<path d="M{fx} {fy}V{fy-56}" {L}/><g class="wave"><path d="M{fx} {fy-56}h44v28h-44Z" fill="{CREAM}" {L}/>'
               + "".join(f'<rect x="{fx+a*11}" y="{fy-56+b*9.3:.1f}" width="11" height="9.3" fill="{INK}"/>' for a in range(4) for b in range(3) if (a + b) % 2 == 0) + '</g>')
    for i, (x, y, c) in enumerate(((130, 170, LIME), (870, 310, YEL), (230, 470, PINK), (880, 610, BLUE), (150, 760, PUR), (260, 150, YEL))):
        out.append(f'<g transform="translate({x} {y})"><g class="sway" style="animation-delay:-{i*.5}s"><path d="M0 34V8" {L}/><circle cy="-6" r="19" fill="{c}" stroke="#fff" stroke-width="8" paint-order="stroke"/><circle cy="-6" r="19" fill="{c}" {L}/></g></g>')
    css.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    alt = "Journey. " + " ".join(f"{tag}: {title}. {cap.replace('&amp;', 'and')}" for tag, title, cap, *_ in STOPS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="856" viewBox="0 0 1000 856" fill="none" role="img" aria-label="{alt}">'
            f'<style>{"".join(css)}</style>{"".join(out)}</svg>')


if __name__ == "__main__":
    out = UI / "road-trip.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
