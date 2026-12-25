#!/usr/bin/env python3
"""Tech stack as a sticker factory: moving belts, gears and a scanner, on a transparent background."""
from pathlib import Path
import html, math
from gen_stack_sheet import ROWS, INK

ROOT = Path(__file__).resolve().parents[1]
X0, X1, GAP, STEP, SPEED = 172, 968, 26, 92, 30


def shape(kind, w, attrs):
    """Sticker outline per category: burst, hexagon, pill, cylinder, ticket."""
    if kind == 0:
        n, pts = 36, []
        for k in range(n):
            a, r = k * math.tau / n, 1.0 if k % 2 == 0 else .88
            pts.append(f"{w/2 + math.cos(a)*(w/2+9)*r:.1f},{math.sin(a)*27*r:.1f}")
        return f'<polygon points="{" ".join(pts)}" {attrs}/>'
    if kind == 1:
        return f'<path d="M14 -20 H{w-14} L{w+4} 0 L{w-14} 20 H14 L-4 0 Z" {attrs}/>'
    if kind == 2:
        return f'<rect x="0" y="-19" width="{w}" height="38" rx="19" {attrs}/>'
    if kind == 3:
        return f'<path d="M0 -16 C0 -28 {w} -28 {w} -16 V16 C{w} 28 0 28 0 16 Z" {attrs}/>'
    return f'<path d="M0 -20 H{w} V-7 A7 7 0 0 0 {w} 7 V20 H0 V7 A7 7 0 0 0 0 -7 Z" {attrs}/>'


def gear(x, y, color, turn):
    teeth = "".join(f'<rect x="-3.5" y="-17" width="7" height="8" rx="2" transform="rotate({k*45})" fill="{color}" stroke="{INK}" stroke-width="1.8"/>' for k in range(8))
    return (f'<g transform="translate({x} {y})"><g class="{turn}">{teeth}<circle r="11" fill="{color}" stroke="{INK}" stroke-width="2"/>'
            f'<circle r="3.5" fill="#fff" stroke="{INK}" stroke-width="1.8"/></g></g>')


TOP = 118


def factory(H):
    """Factory dressing around the belts: sign, robot, linking pipes, paper plane, chai and sparkles."""
    css, pipes, out = [], [], []
    ink = f'stroke="{INK}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"'
    ease = "cubic-bezier(.37,0,.63,1) infinite"
    css.append("@keyframes flow{to{stroke-dashoffset:-36}}.flow{animation:flow 1.2s linear infinite}"
               "@keyframes float{0%,100%{transform:translateY(2px)}50%{transform:translateY(-5px)}}.float{animation:float 4s " + ease + "}"
               "@keyframes blink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}.blink{transform-box:fill-box;transform-origin:center;animation:blink 4s infinite}"
               "@keyframes wave{0%,100%{transform:rotate(-12deg)}50%{transform:rotate(28deg)}}.wave{animation:wave 1.6s " + ease + "}"
               "@keyframes steam{0%{opacity:0;transform:translateY(8px)}40%{opacity:.8}100%{opacity:0;transform:translateY(-18px)}}.steam{animation:steam 2.6s ease-out infinite}"
               "@keyframes twinkle{0%,100%{opacity:.1;transform:scale(.4) rotate(0deg)}50%{opacity:1;transform:scale(1) rotate(90deg)}}"
               ".twinkle{transform-box:fill-box;transform-origin:center;animation:twinkle 2.8s " + ease + "}"
               "@keyframes fly{0%{transform:translate(-60px,20px)}25%{transform:translate(260px,-14px)}50%{transform:translate(520px,14px)}75%{transform:translate(780px,-16px)}100%{transform:translate(1070px,8px)}}"
               ".fly{animation:fly 11s linear infinite}")
    # serpentine pipes: each belt feeds the next one
    for r in range(len(ROWS) - 1):
        y = TOP + 52 + r * STEP + 34
        x, bend, color = (X0, X0 - 46, ROWS[r + 1][1]) if r % 2 == 0 else (X1, X1 + 38, ROWS[r + 1][1])
        d = f"M{x} {y} C{bend} {y} {bend} {y+STEP} {x} {y+STEP}"
        pipes.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="11"/><path d="{d}" fill="none" stroke="{color}" stroke-width="7"/>'
                     f'<path class="flow" d="{d}" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-dasharray="2 16"/>')
    # title sign
    out.append(f'<g class="float"><g transform="rotate(-2 500 52)"><rect x="330" y="22" width="340" height="60" rx="12" fill="#ffe14d" stroke="#fff" stroke-width="9"/>'
               f'<rect x="330" y="22" width="340" height="60" rx="12" fill="#ffe14d" {ink}/><text x="500" y="59" text-anchor="middle" font-size="22" font-weight="900" letter-spacing="2">THE STACK FACTORY</text></g></g>')
    # robot operator
    out.append(f'<g transform="translate(78 62)"><g class="float"><path d="M0 -34 V-46" {ink} fill="none"/><circle cy="-49" r="5" fill="#ff7eb6" {ink}/>'
               f'<rect x="-30" y="-34" width="60" height="44" rx="12" fill="#8fb0ff" stroke="#fff" stroke-width="9"/><rect x="-30" y="-34" width="60" height="44" rx="12" fill="#8fb0ff" {ink}/>'
               f'<rect x="-22" y="-26" width="44" height="26" rx="8" fill="#fffdf8" {ink}/><g class="blink"><circle cx="-9" cy="-15" r="4" fill="{INK}"/><circle cx="9" cy="-15" r="4" fill="{INK}"/></g>'
               f'<path d="M-7 -6 q7 5 14 0" fill="none" {ink}/><rect x="-18" y="13" width="36" height="24" rx="6" fill="#c4a7ff" {ink}/>'
               f'<g transform="translate(19 20)"><g class="wave"><path d="M0 0 L22 -12" fill="none" {ink}/><circle cx="25" cy="-14" r="6" fill="#ffe14d" {ink}/></g></g></g></g>')
    # paper plane crossing the header
    out.append(f'<g transform="translate(0 100)"><g class="fly"><path d="M-46 4 h-18 M-42 -4 h-12" stroke="#ff7eb6" stroke-width="3" stroke-linecap="round"/>'
               f'<path d="M-22 -12 L24 0 L-22 14 L-10 1 Z" fill="#fffdf8" {ink}/></g></g>')
    # chai cup with steam
    steam = "".join(f'<path class="steam" style="animation-delay:-{i*.85:.2f}s" d="M{-12+i*12} -20 q-6 -7 0 -13 t0 -13" fill="none" stroke="#c4a7ff" stroke-width="3" stroke-linecap="round"/>' for i in range(3))
    out.append(f'<g transform="translate(940 62)">{steam}<path d="M20 -6 c18 -2 18 22 -2 20" fill="none" {ink}/>'
               f'<path d="M-22 -14 H22 L17 20 Q16 28 7 28 H-7 Q-16 28 -17 20 Z" fill="#ff7eb6" stroke="#fff" stroke-width="8" paint-order="stroke"/>'
               f'<path d="M-22 -14 H22 L17 20 Q16 28 7 28 H-7 Q-16 28 -17 20 Z" fill="#ff7eb6" {ink}/><text y="9" text-anchor="middle" font-size="10" font-weight="900">CHAI</text></g>')
    for i, (x, y) in enumerate(((160, 30), (290, 66), (710, 26), (840, 70), (232, 24), (770, 92))):
        out.append(f'<g transform="translate({x} {y})"><path class="twinkle" style="animation-delay:-{i*.47:.2f}s" d="M0 -10 Q2 -2 10 0 Q2 2 0 10 Q-2 2 -10 0 Q-2 -2 0 -10 Z" fill="{ROWS[i%5][1]}" stroke="{INK}" stroke-width="1.4"/></g>')
    return "".join(css), "".join(pipes), "".join(out)


def build():
    css = ["text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace;fill:#17181c}",
           "@keyframes cw{to{transform:rotate(360deg)}}@keyframes ccw{to{transform:rotate(-360deg)}}"
           ".cw{animation:cw 3.2s linear infinite}.ccw{animation:ccw 3.2s linear infinite}",
           "@keyframes hop{0%,100%{transform:translateY(1px)}50%{transform:translateY(-3px)}}"
           ".hop{transform-box:fill-box;transform-origin:center;animation:hop 4.2s cubic-bezier(.37,0,.63,1) infinite}",
           f"@keyframes scan{{0%{{transform:translateX({X0-140}px);opacity:0}}12%,88%{{opacity:1}}100%{{transform:translateX({X1+40}px);opacity:0}}}}.scan{{animation:scan 7s cubic-bezier(.45,.05,.55,.95) infinite}}",
           "@keyframes wag{0%,100%{transform:rotate(-1.6deg)}50%{transform:rotate(1.2deg)}}.wag{transform-box:fill-box;transform-origin:center;animation:wag 5s cubic-bezier(.37,0,.63,1) infinite}",
           "@keyframes roll{to{stroke-dashoffset:-32}}.belt{animation:roll 1.0667s linear infinite}.back{animation-direction:reverse}"]
    body = []
    for r, (label, color, items) in enumerate(ROWS):
        y = 52 + r * STEP
        widths = [round(len(t) * 7.9 + 40) for t in items]
        span = sum(widths) + GAP * len(items)
        right = r % 2 == 1
        a, b = (-span, 0) if right else (0, -span)
        css.append(f"@keyframes m{r}{{from{{transform:translateX({a}px)}}to{{transform:translateX({b}px)}}}}.m{r}{{animation:m{r} {span/SPEED:.1f}s linear infinite}}")
        chips, x, n = [], X0 + 12, 0
        while x < X1 + span:
            i = n % len(items)
            w = widths[i]
            chips.append(f'<g transform="translate({x} {y})"><g class="hop" style="animation-delay:-{(n%8)*.525:.3f}s">'
                         + shape(r, w, 'fill="none" stroke="#fff" stroke-width="9" stroke-linejoin="round"')
                         + shape(r, w, f'fill="{color}" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"')
                         + (f'<ellipse cx="{w/2}" cy="-16" rx="{w/2}" ry="8.5" fill="none" stroke="{INK}" stroke-width="2"/>' if r == 3 else "")
                         + f'<text x="{w/2}" y="{7 if r == 3 else 5}" text-anchor="middle" font-size="13" font-weight="800">{html.escape(items[i])}</text></g></g>')
            x += w + GAP
            n += 1
        belt = f"M{X0} {y+34}H{X1}"
        body.append(f'<path d="{belt}" stroke="{color}" stroke-width="8" stroke-linecap="round" opacity=".35"/>'
                    f'<path class="belt{" back" if right else ""}" d="{belt}" stroke="{color}" stroke-width="3" stroke-dasharray="10 6"/>'
                    f'<g mask="url(#win)"><g class="m{r}">{"".join(chips)}</g></g>'
                    + gear(X0, y + 34, color, "cw" if right else "ccw") + gear(X1, y + 34, color, "cw" if right else "ccw")
                    + f'<g class="wag" style="animation-delay:-{r*.4}s"><path d="M8 {y-17} H140 L132 {y-8} L140 {y+1} L132 {y+10} L140 {y+19} H8 L16 {y+10} L8 {y+1} L16 {y-8} Z" fill="{color}" stroke="#fff" stroke-width="7" paint-order="stroke"/>'
                    f'<text x="74" y="{y+6}" text-anchor="middle" font-size="12.5" font-weight="800" letter-spacing="1.6">{label}</text></g>')
    H = 52 + len(ROWS) * STEP + 8 + TOP
    deco_css, pipes, deco = factory(H)
    css.append(deco_css)
    css.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    scan = f'<g class="scan"><rect x="0" y="14" width="96" height="{H-66}" rx="48" fill="url(#beam)"/></g>'
    chai = (f'<g transform="translate(905 {H-22})"><g class="wag"><rect x="-84" y="-14" width="168" height="28" rx="5" fill="#ffe14d" stroke="#fff" stroke-width="6" paint-order="stroke"/>'
            f'<text y="4" text-anchor="middle" font-size="11.5" font-weight="800">+ chai, obviously</text></g></g>')
    alt = "Tech stack. " + " ".join(f"{l.title()}: {', '.join(i)}." for l, _, i in ROWS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{H}" viewBox="0 0 1000 {H}" role="img" aria-label="{html.escape(alt)}">'
            f'<style>{"".join(css)}</style><defs><linearGradient id="fade" gradientUnits="userSpaceOnUse" x1="{X0-10}" x2="{X1+10}" y1="0" y2="0"><stop offset="0" stop-color="#000"/><stop offset=".09" stop-color="#fff"/><stop offset=".91" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="win" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="{H}"><rect x="{X0-10}" y="0" width="{X1-X0+20}" height="{H}" fill="url(#fade)"/></mask><linearGradient id="beam" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#ff7eb6" stop-opacity="0"/><stop offset=".5" stop-color="#ff7eb6" stop-opacity=".22"/><stop offset="1" stop-color="#ff7eb6" stop-opacity="0"/></linearGradient></defs>'
            f'{pipes}<g transform="translate(0 {TOP})">{"".join(body)}</g><g transform="translate(0 {TOP})">{scan.replace(str(H-66), str(H-TOP-66))}{chai.replace(str(H-22), str(H-TOP-22))}</g>{deco}</svg>')


if __name__ == "__main__":
    out = ROOT / "assets" / "ui" / "stack-belts3.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
