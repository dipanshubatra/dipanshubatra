#!/usr/bin/env python3
"""ECSoC '26 as a summit climb: six rising steps, an astronaut climbing them, a flag at the top."""
import re
from gen_ecsoc_quest import UI, INK, CREAM, PINK, YEL, LIME, LEVELS, box, text

GROUND, W0, DX, R, T = 540, 148, 158, 54, 9.0


def sky(line):
    """Ringed planet, shooting stars and drifting clouds, all behind the climb."""
    css = ("@keyframes drift{0%,100%{transform:translateX(-14px)}50%{transform:translateX(18px)}}.drift{animation:drift 9s ease-in-out infinite}"
           "@keyframes shoot{0%{opacity:0;transform:translate(0,0)}4%{opacity:1}18%,100%{opacity:0;transform:translate(-230px,120px)}}.shoot{opacity:0;animation:shoot 5s ease-in infinite}")
    cloud = f'<path d="M0 26a18 18 0 0 1 18-18 26 26 0 0 1 48-4 18 18 0 0 1 24 22Z" fill="#fffdf8" {line}/>'
    out = "".join(f'<g transform="translate({x} {y}) scale({k})"><g class="drift" style="animation-delay:-{d}s">{cloud}</g></g>' for x, y, k, d in ((70, 222, .9, 0), (492, 138, .7, 4)))
    out += (f'<g transform="translate(590 66)"><g class="bob"><circle r="27" fill="#c4a7ff" {line}/><path d="M-20-9Q0 0 22-12M-23 9Q0 18 20 7" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".7"/>'
            f'<ellipse rx="44" ry="10" fill="none" stroke="#17181c" stroke-width="7" transform="rotate(-18)"/><ellipse rx="44" ry="10" fill="none" stroke="#ffe14d" stroke-width="3" transform="rotate(-18)"/></g></g>')
    for i, (x, y) in enumerate(((760, 0), (540, 20))):
        out += (f'<g transform="translate({x} {y})"><g class="shoot" style="animation-delay:{i*2.4+.8}s"><path d="M0 0l46-24" stroke="#ffb703" stroke-width="4" stroke-linecap="round"/>'
                f'<circle r="5" fill="#ffe14d" stroke="#17181c" stroke-width="1.6"/></g></g>')
    return css, out


def medal(line):
    return (f'<g transform="translate(70 100)"><g class="swingm"><path d="M-18-42L-4-6H8L-4-42Z" fill="#8fb0ff" {line}/><path d="M18-42L4-6H-8L4-42Z" fill="#ff7eb6" {line}/>'
            f'<circle cy="14" r="23" fill="#ffb703" {line}/><circle cy="14" r="15" fill="#ffe14d" {line}/><path d="M0 4l3 7 8 1-6 5 2 8-7-4-7 4 2-8-6-5 8-1Z" fill="#fffdf8" stroke="#17181c" stroke-width="1.6"/></g></g>')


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
    sky_css, sky_art = sky(line)
    css.append(sky_css)
    css.append("@keyframes swingm{0%,100%{transform:rotate(-8deg)}50%{transform:rotate(8deg)}}.swingm{transform-origin:0 -42px;animation:swingm 2.8s ease-in-out infinite}"
               "@keyframes halo{0%,100%{transform:scale(.92);opacity:.55}50%{transform:scale(1.12);opacity:1}}.halo{animation:halo 3s ease-in-out infinite}"
               "@keyframes orbit{to{transform:rotate(360deg)}}.orbit{animation:orbit 7s linear infinite}")
    out.append('<defs><linearGradient id="gl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".4" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient>'
               + "".join(f'<radialGradient id="h{i}"><stop offset=".55" stop-color="{c}" stop-opacity=".75"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' for i, (_, c) in enumerate(LEVELS))
               + '</defs>' + sky_art)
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
                   + f'<path d="M{x+W0-6} {top+4}l10-10V{GROUND-10}l-10 10Z" fill="{color}" {line}/><path d="M{x+W0-6} {top+4}l10-10V{GROUND-10}l-10 10Z" fill="#000" opacity=".28"/>'
                   + f'<path d="M{x+6} {top+4}l10-10H{x+W0+4}l-10 10Z" fill="{color}" {line}/><path d="M{x+6} {top+4}l10-10H{x+W0+4}l-10 10Z" fill="#fff" opacity=".45"/>'
                   + box(x, top, W0, GROUND - top, color, 12) + f'<rect x="{x}" y="{top}" width="{W0}" height="{GROUND-top}" rx="12" fill="url(#gl)"/>' + f'<path d="M{x+10} {top+11}H{x+W0-10}" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
                   + text(cx, top + 40, label, 12.5) + text(cx, GROUND - 18, f"0{i+1}", 26, 900, extra='opacity=".35"') + '</g>')
        a = i * 1.15 / T * 100
        css.append(f"@keyframes glow{i}{{0%,{a:.2f}%{{opacity:0;transform:scale(1)}}{a+1.5:.2f}%{{opacity:1}}{a+10:.2f}%,100%{{opacity:0;transform:scale(1.3)}}}}.glow{i}{{opacity:0;animation:glow{i} {T}s ease-out infinite}}")
        out.append(f'<g transform="translate({cx} {cy})"><g style="animation:drop .5s {.35+i*.14:.2f}s backwards"><g class="bob" style="animation-delay:-{i*.45:.2f}s">'
                   f'<circle class="halo" style="animation-delay:-{i*.5}s" r="{R+22}" fill="url(#h{i})"/><circle class="glow{i}" r="{R}" fill="none" stroke="{color}" stroke-width="8"/><circle r="{R+4}" fill="#fff"/><circle r="{R}" fill="{color}" {line}/>'
                   f'<clipPath id="c{i}"><circle r="{R-5}"/></clipPath><image href="{uri}" x="{5-R}" y="{5-R}" width="{2*R-10}" height="{2*R-10}" preserveAspectRatio="xMidYMid slice" clip-path="url(#c{i})"/></g></g></g>')
    stars = "".join(f'<path transform="rotate({k*120}) translate(0 -{R+16})" d="M0-8Q2-2 8 0Q2 2 0 8Q-2 2-8 0Q-2-2 0-8Z" fill="#ffe14d" stroke="{INK}" stroke-width="1.5"/>' for k in range(3))
    out.append(f'<g transform="translate({28+5*DX+W0/2} {458-5*56-R-8})"><g class="orbit">{stars}</g></g>')
    out.append(medal(line))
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
    out = UI / "ecsoc-climb2.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
