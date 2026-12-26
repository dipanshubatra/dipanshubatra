#!/usr/bin/env python3
"""ECSoC '26 as a summit climb: six rising steps, an astronaut climbing them, a flag at the top."""
import re
from gen_ecsoc_quest import UI, INK, CREAM, PINK, YEL, LIME, LEVELS, box, text

GROUND, W0, DX, R, T = 540, 148, 158, 54, 9.0


def build():
    art = list(dict.fromkeys(re.findall(r'data:image/webp;base64,[A-Za-z0-9+/=]+', (UI / "ecsoc-map.svg").read_text(encoding="utf-8"))))
    assert len(art) == 6, len(art)
    line = f'stroke="{INK}" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"'
    css = ["text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace;fill:#17181c}",
           "@keyframes rise{from{transform:scaleY(0)}to{transform:none}}@keyframes drop{from{opacity:0;transform:translateY(-40px)}to{opacity:1;transform:none}}",
           "@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}.bob{animation:bob 3s ease-in-out infinite}",
           "@keyframes wave{0%,100%{transform:skewY(-5deg)}50%{transform:skewY(6deg)}}.wave{transform-box:fill-box;transform-origin:left center;animation:wave 1.4s ease-in-out infinite}",
           "@keyframes shine{0%,55%{transform:translateX(0)}85%,100%{transform:translateX(560px)}}.shine{animation:shine 4.5s ease-in-out infinite}",
           "@keyframes twinkle{0%,100%{opacity:.1;transform:scale(.4)}50%{opacity:1;transform:scale(1)}}.tw{transform-box:fill-box;transform-origin:center;animation:twinkle 2.2s ease-in-out infinite}"]
    out = []
    # rank plaque in the open sky above the low steps
    out.append(box(24, 24, 420, 150, YEL, 24) + text(234, 58, "ECSoC ’26 · SUMMER OF CODE", 13, 800, extra='letter-spacing="1"')
               + text(234, 116, "RANK #4", 58) + box(114, 134, 240, 28, CREAM, 14, False) + text(234, 153, "GLOBAL · TIER 1 DEVELOPER", 12.5, 800)
               + f'<clipPath id="pl"><rect x="24" y="24" width="420" height="150" rx="24"/></clipPath><g clip-path="url(#pl)"><path class="shine" d="M-60 24h40l-60 150h-40Z" fill="#fff" opacity=".45"/></g>')
    tops = []
    for i, ((label, color), uri) in enumerate(zip(LEVELS, art)):
        x, top = 28 + i * DX, 458 - i * 56
        cx, cy = x + W0 / 2, top - R - 8
        tops.append((cx, cy - R - 4))
        out.append(f'<g style="transform-origin:0 {GROUND}px;animation:rise .6s {i*.12:.2f}s cubic-bezier(.2,.9,.3,1.2) backwards">'
                   + box(x, top, W0, GROUND - top, color, 12) + f'<path d="M{x+10} {top+11}H{x+W0-10}" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
                   + text(cx, top + 40, label, 12.5) + text(cx, GROUND - 18, f"0{i+1}", 26, 900, extra='opacity=".35"') + '</g>')
        a = i * 1.15 / T * 100
        css.append(f"@keyframes glow{i}{{0%,{a:.2f}%{{opacity:0;transform:scale(1)}}{a+1.5:.2f}%{{opacity:1}}{a+10:.2f}%,100%{{opacity:0;transform:scale(1.3)}}}}.glow{i}{{opacity:0;animation:glow{i} {T}s ease-out infinite}}")
        out.append(f'<g transform="translate({cx} {cy})"><g style="animation:drop .5s {.35+i*.14:.2f}s backwards"><g class="bob" style="animation-delay:-{i*.45:.2f}s">'
                   f'<circle class="glow{i}" r="{R}" fill="none" stroke="{color}" stroke-width="8"/><circle r="{R+4}" fill="#fff"/><circle r="{R}" fill="{color}" {line}/>'
                   f'<clipPath id="c{i}"><circle r="{R-5}"/></clipPath><image href="{uri}" x="{5-R}" y="{5-R}" width="{2*R-10}" height="{2*R-10}" preserveAspectRatio="xMidYMid slice" clip-path="url(#c{i})"/></g></g></g>')
    # astronaut hops up the badges
    pts, times = [f"{tops[0][0]} {tops[0][1]}"], [0.0]
    for i in range(1, 6):
        (px, py), (x, y), land = tops[i - 1], tops[i], i * 1.15
        for dt, v in ((-.5, f"{px} {py}"), (-.25, f"{(px+x)/2:.0f} {y-34:.0f}"), (0, f"{x} {y}")):
            pts.append(v); times.append((land + dt) / T)
    pts += [f"{tops[5][0]} {tops[5][1]}", f"{tops[0][0]} {tops[0][1]}"]; times += [8.4 / T, 1.0]
    astro = (f'<g transform="translate(0 -20)">{box(-17, -2, 9, 20, "#c4a7ff", 4, False)}<path d="M-9 4h18l3 18h-7l-2-7-3 0-2 7h-10Z" fill="{CREAM}" {line}/>'
             f'<circle cy="-8" r="14" fill="{CREAM}" {line}/><rect x="-8" y="-14" width="18" height="12" rx="6" fill="#8fb0ff" {line}/><path d="M9 8l11-7" fill="none" {line}/></g>')
    move = f'<animateTransform attributeName="transform" type="translate" dur="{T}s" repeatCount="indefinite" values="{";".join(pts)}" keyTimes="{";".join(f"{t:.4f}" for t in times)}"/>'
    out.append(f'<g>{astro}{move}</g>')
    # flag raised when the summit is reached, confetti with it
    fx, fy = tops[5][0] + 34, tops[5][1] + 6
    reach = 5 * 1.15 / T
    flag = (f'<path d="M{fx} {fy}V{fy-62}" {line}/><g class="wave"><path d="M{fx} {fy-62}h50l-11 12 11 12h-50Z" fill="{PINK}" {line}/>'
            + text(fx + 20, fy - 46, "#4", 13) + '</g>')
    out.append(f'<g opacity="0">{flag}<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;{reach:.3f};{reach+.02:.3f};.96;1"/></g>')
    bits = ""
    for k in range(14):
        dx, dy = (k % 7 - 3) * 27 - 14, -18 - (k * 37 % 46)
        bits += (f'<circle r="{4 + k % 3}" fill="{(YEL, PINK, LIME, "#8fb0ff")[k % 4]}" {line}><animateTransform attributeName="transform" type="translate" dur="{T}s" repeatCount="indefinite" '
                 f'values="0 0;0 0;{dx} {dy};{dx*1.4:.0f} {dy+80};0 0" keyTimes="0;{reach:.3f};{reach+.05:.3f};{reach+.14:.3f};1"/></circle>')
    out.append(f'<g opacity="0" transform="translate({tops[5][0]} {tops[5][1]})">{bits}<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" calcMode="discrete" values="0;1;0" keyTimes="0;{reach:.3f};{reach+.14:.3f}"/></g>')
    out.append(box(20, GROUND, 960, 16, CREAM, 8) + box(276, 564, 448, 34, LIME, 17) + text(500, 586, "✓ 6/6 BADGES · every level, no skips", 13.5))
    for i, (x, y) in enumerate(((490, 40), (560, 110), (40, 232), (240, 262), (975, 250), (660, 34))):
        out.append(f'<g transform="translate({x} {y})"><path class="tw" style="animation-delay:-{i*.4:.1f}s" d="M0-10Q2-2 10 0Q2 2 0 10Q-2 2-10 0Q-2-2 0-10Z" fill="{(YEL, PINK, LIME)[i%3]}" stroke="{INK}" stroke-width="1.5"/></g>')
    css.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    alt = "ECSoC ’26: Global Rank 4, Tier 1 Developer. All 6 badges climbed, Contributor to Master."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="610" viewBox="0 -8 1000 610" fill="none" role="img" aria-label="{alt}">'
            f'<style>{"".join(css)}</style>{"".join(out)}</svg>')


if __name__ == "__main__":
    out = UI / "ecsoc-climb.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
