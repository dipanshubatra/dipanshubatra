#!/usr/bin/env python3
"""Tech stack on a desk: everything on screen from the first frame, keyboard typing below."""
from pathlib import Path
import html
import math
from gen_stack_sheet import ROWS, INK

ROOT = Path(__file__).resolve().parents[1]
W = 1000


def box(x, y, w, h, fill, rx=10, sw=2.4, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'


def label(x, y, text, size=13, weight=800, anchor="middle", fill=INK):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{fill}">{html.escape(text)}</text>'


def extras(top, cursor_y):
    """Desk life around the screen and keyboard. Nothing here ever covers the stack."""
    css, out = [], []
    ink = f'stroke="{INK}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"'
    css.append("@keyframes sway{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}.sway{animation:sway 4s ease-in-out infinite}"
               "@keyframes bobby{0%,100%{transform:translateY(0) rotate(-3deg)}50%{transform:translateY(-6px) rotate(4deg)}}.bobby{animation:bobby 2.6s ease-in-out infinite}"
               "@keyframes glide{0%,100%{transform:translate(0,0)}25%{transform:translate(9px,-6px)}50%{transform:translate(-6px,4px)}75%{transform:translate(4px,8px)}}.glide{animation:glide 5s ease-in-out infinite}"
               "@keyframes swing{0%,100%{transform:rotate(-1.5deg)}50%{transform:rotate(1deg)}}.swing{transform-box:fill-box;transform-origin:top center;animation:swing 4.5s ease-in-out infinite}"
               "@keyframes rise{0%{opacity:0;transform:translateY(0)}30%{opacity:1}100%{opacity:0;transform:translateY(-34px)}}.rise{animation:rise 3.6s ease-out infinite}")
    desk = top + 164
    # table top
    out.append(box(10, desk, 980, 14, "#ffe14d", 7, 2.6))
    # potted plant
    leaves = "".join(f'<g transform="rotate({a})"><path d="M0 0 C-16 -22 -14 -52 0 -68 C14 -52 16 -22 0 0Z" fill="#b8f35b" {ink}/><path d="M0 -6V-52" fill="none" {ink}/></g>' for a in (-48, 0, 48))
    out.append(f'<g transform="translate(70 {desk-44})"><g class="sway">{leaves}</g><path d="M-30 -4 H30 L22 44 H-22 Z" fill="#ff7eb6" {ink}/>{box(-34, -10, 68, 12, "#ff7eb6", 4, 2.6)}</g>')
    # rubber duck debugger
    out.append(f'<g transform="translate(138 {desk-26})"><g class="bobby"><ellipse cx="0" cy="8" rx="28" ry="18" fill="#ffe14d" {ink}/><circle cx="12" cy="-16" r="15" fill="#ffe14d" {ink}/>'
               f'<path d="M25 -17 L41 -12 L25 -8 Z" fill="#ff9f1c" {ink}/><circle cx="17" cy="-20" r="2.6" fill="{INK}"/><path d="M-14 6 Q-4 18 10 8" fill="none" {ink}/></g></g>')
    # mouse on a pad
    out.append(box(830, desk - 60, 56, 60, "#c4a7ff", 10, 2.6) + f'<g transform="translate(858 {desk-32})"><g class="glide">{box(-13, -19, 26, 38, "#fffdf8", 13, 2.6)}<path d="M0 -19V-2 M-13 -2H13" fill="none" {ink}/>{box(-3, -14, 6, 9, "#ff7eb6", 3, 1.6)}</g></g>')
    # sticky notes pinned in the empty part of the screen
    for i, (x, y, color, lines, tilt) in enumerate(((640, 266, "#ffe14d", ("git push", "origin main"), -4), (796, 265, "#ff7eb6", ("ship it,", "then sleep"), 4))):
        out.append(f'<g transform="rotate({tilt} {x+65} {y})"><g class="swing" style="animation-delay:-{i*1.7}s">{box(x, y, 130, 50, color, 4, 2.2)}<circle cx="{x+65}" cy="{y}" r="6" fill="#8fb0ff" {ink}/>'
                   + label(x + 65, y + 24, lines[0], 12) + label(x + 65, y + 41, lines[1], 12) + '</g></g>')
    # terminal line that keeps typing next to the prompt
    cmds = ("mvn clean verify", "docker compose up -d", "git push origin main")
    total = len(cmds) * 3.6
    for i, c in enumerate(cmds):
        a, w = i / len(cmds), len(c) * 8.4 + 4
        keys = [0, a, a + .5 / len(cmds), a + .95 / len(cmds), 1]
        vals = [0, 0, w, w, 0]
        if i == 0:
            keys, vals = keys[1:], vals[1:]
        out.append(f'<clipPath id="cmd{i}"><rect x="94" y="{cursor_y-4}" width="0" height="28"><animate attributeName="width" dur="{total}s" repeatCount="indefinite" '
                   f'values="{";".join(f"{v:.0f}" for v in vals)}" keyTimes="{";".join(f"{k:.4f}" for k in keys)}" calcMode="discrete" id="d{i}"/></rect></clipPath>')
        css.append(f"@keyframes show{i}{{0%{{opacity:0}}{a*100+.1:.2f}%,{(a+.96/len(cmds))*100:.2f}%{{opacity:1}}{(a+.97/len(cmds))*100:.2f}%,100%{{opacity:0}}}}.show{i}{{opacity:0;animation:show{i} {total}s linear infinite}}")
        typed = "".join(f'<tspan opacity="0">{html.escape(ch)}<animate attributeName="opacity" dur="{total}s" repeatCount="indefinite" calcMode="discrete" values="0;1;0" keyTimes="0;{a + (j+1)*.027/len(cmds)*(20/len(c)):.4f};{a + .96/len(cmds):.4f}"/></tspan>' for j, ch in enumerate(c))
        out.append(f'<text x="96" y="{cursor_y+13}" font-size="13" font-weight="700" fill="#6b6e78">{typed}</text>')
    # little symbols rising from the keyboard
    for i, (x, sym) in enumerate(((235, "{ }"), (385, "</>"), (615, "( )"), (765, "=>"))):
        out.append(f'<g class="rise" opacity="0" style="animation-delay:{i*.9}s"><text x="{x}" y="{top-4}" text-anchor="middle" font-size="16" font-weight="900" fill="{ROWS[i][1]}" stroke="{INK}" stroke-width="3.5" paint-order="stroke">{html.escape(sym)}</text></g>')
    return "".join(css), "".join(out)


def keystrokes():
    """When each key goes down, matching the letters appearing in the terminal."""
    cmds = ("mvn clean verify", "docker compose up -d", "git push origin main")
    total, hits = len(cmds) * 3.6, {}
    rows = ("qwertyuiop-", "asdfghjkl", "zxcvbnm")
    for i, c in enumerate(cmds):
        for j, ch in enumerate(c):
            at = (i / len(cmds) + (j + 1) * .027 / len(cmds) * (20 / len(c))) * total
            key = "space" if ch == " " else next((r, k.index(ch)) for r, k in enumerate(rows) if ch in k)
            hits.setdefault(key, []).append(at)
    return hits, total


def press(times, total):
    """A crisp key press at each time, synced to the same clock as the text."""
    keys, vals = [0.0], ["0 0"]
    for t in times:
        for dt, v in ((-.04, "0 0"), (.02, "0 4"), (.13, "0 0")):
            keys.append(max(keys[-1] + .0001, (t + dt) / total)); vals.append(v)
    keys.append(1.0); vals.append("0 0")
    return (f'<animateTransform attributeName="transform" type="translate" dur="{total}s" repeatCount="indefinite" '
            f'values="{";".join(vals)}" keyTimes="{";".join(f"{k:.4f}" for k in keys)}"/>')


def polish(screen_bottom, cursor_y):
    """Screen glint, success ticks, status light."""
    css, out = [], []
    css.append("@keyframes glint{0%,62%{transform:translateX(0)}88%,100%{transform:translateX(1300px)}}.glint{animation:glint 6s cubic-bezier(.45,0,.55,1) infinite}"
               "@keyframes led{0%,100%{opacity:1}50%{opacity:.25}}.led{animation:led 1.8s ease-in-out infinite}")
    out.append(f'<clipPath id="scr"><rect x="38" y="32" width="924" height="{screen_bottom-36}" rx="14"/></clipPath>'
               f'<g clip-path="url(#scr)" style="pointer-events:none"><g class="glint"><path d="M-170 32 h60 l-90 {screen_bottom} h-60 Z M-90 32 h18 l-90 {screen_bottom} h-18 Z" fill="#fff" opacity=".24"/></g></g>')
    total = 10.8
    for i, text in enumerate(("BUILD SUCCESS", "containers up", "pushed to main")):
        a, b = (i + .68) / 3, (i + .96) / 3
        out.append(f'<g opacity="0"><animate attributeName="opacity" dur="{total}s" repeatCount="indefinite" calcMode="discrete" values="0;1;0" keyTimes="0;{a:.4f};{b:.4f}"/>'
                   + box(310, cursor_y - 3, 190, 24, "#b8f35b", 12, 2) + label(405, cursor_y + 14, "\u2713 " + text, 12) + '</g>')
    out.append(f'<circle class="led" cx="936" cy="56" r="6" fill="#3ddc84" stroke="{INK}" stroke-width="2"/>')
    return "".join(css), "".join(out)


SKY = 96


def story(top):
    """Each terminal command causes something to happen on the desk (same 10.8 s clock)."""
    total, out = 10.8, []
    ink = f'stroke="{INK}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"'
    css = ("@keyframes tail{0%,100%{transform:rotate(-14deg)}50%{transform:rotate(16deg)}}.tail{animation:tail 2.8s ease-in-out infinite}"
           "@keyframes purr{0%,100%{transform:scale(1,1)}50%{transform:scale(1.02,1.07)}}.purr{animation:purr 3s ease-in-out infinite}"
           "@keyframes zz{0%{opacity:0;transform:translate(0,0) scale(.6)}30%{opacity:1}100%{opacity:0;transform:translate(26px,-40px) scale(1.2)}}.zz{animation:zz 3s ease-out infinite}")

    def smil(attr, values, times, kind=None):
        tag = "animateTransform" if kind else "animate"
        extra = f'type="{kind}" ' if kind else ""
        return f'<{tag} attributeName="{attr}" {extra}dur="{total}s" repeatCount="indefinite" values="{values}" keyTimes="{times}"/>'

    def shown(a, b, inner):
        return f'<g opacity="0">{smil("opacity", "0;0;1;1;0;0", f"0;{a-.005:.3f};{a:.3f};{b:.3f};{b+.008:.3f};1")}{inner}</g>'

    # sleeping cat on top of the monitor
    out.append(f'<g transform="translate(170 14)"><g transform="translate(-42 -8)"><g class="tail"><path d="M0 0 C-22 2 -26 20 -14 38" fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M0 0 C-22 2 -26 20 -14 38" fill="none" stroke="#ff9f1c" stroke-width="8" stroke-linecap="round"/></g></g>'
               f'<g class="purr" style="transform-origin:0px 0px"><path d="M-46 0 C-46 -44 30 -46 36 0 Z" fill="#ff9f1c" {ink}/><path d="M-22 -30 q6 10 2 18 M-6 -33 q7 11 3 20" fill="none" {ink}/></g>'
               f'<path d="M18 -26 L20 -48 L34 -36 L46 -36 L60 -48 L62 -26 C70 -8 58 2 40 2 C22 2 10 -8 18 -26Z" fill="#ff9f1c" {ink}/>'
               f'<path d="M26 -20 q5 5 10 0 M46 -20 q5 5 10 0 M37 -10 q4 4 8 0" fill="none" {ink}/></g>')
    for i in range(3):
        out.append(f'<g transform="translate(236 -34)"><text class="zz" opacity="0" style="animation-delay:{i}s" font-size="17" font-weight="900" fill="#8fb0ff" stroke="{INK}" stroke-width="3.5" paint-order="stroke">z</text></g>')
    # build success: confetti burst
    bits = ""
    for i in range(22):
        a = math.pi * (1.05 + .9 * i / 21)
        d = 70 + (i % 4) * 22
        dx, dy = math.cos(a) * d * 2.1, math.sin(a) * d * .75
        bits += (f'<g>{smil("transform", f"0 0;0 0;{dx:.0f} {dy:.0f};{dx*1.1:.0f} {dy+36:.0f};0 0", "0;0.227;0.275;0.33;1", "translate")}'
                 + (box(-5, -4, 11, 8, ROWS[i % 5][1], 2, 1.6) if i % 2 else f'<circle r="5.5" fill="{ROWS[i%5][1]}" stroke="{INK}" stroke-width="1.6"/>') + '</g>')
    out.append(shown(.227, .32, f'<g transform="translate(500 8)">{bits}</g>'))
    # docker up: containers drop and stack on the monitor
    for i, (x, y, color) in enumerate(((760, -18, "#8fb0ff"), (824, -18, "#b8f35b"), (792, -50, "#ff7eb6"))):
        a = .56 + i * .022
        ribs = "".join(f'<path d="M{8+k*11} 6V26" stroke="{INK}" stroke-width="2"/>' for k in range(5))
        move = smil("transform", "0 -90;0 -90;0 5;0 0;0 0", f"0;{a:.3f};{a+.03:.3f};{a+.045:.3f};1", "translate")
        out.append(shown(a, .69, f'<g transform="translate({x} {y})"><g>{move}{box(0, 0, 60, 32, color, 4, 2.4)}{ribs}</g></g>'))
    # git push: a rocket lifts off the monitor
    lift = smil("transform", "0 0;0 0;-3 0;3 -2;0 -8;0 -190;0 -190", "0;0.893;0.903;0.913;0.925;0.99;1", "translate")
    puffs = "".join(f'<circle cx="{x}" cy="6" r="{r}" fill="#fffdf8" {ink}/>' for x, r in ((-30, 9), (-14, 13), (14, 13), (30, 9)))
    rocket = (puffs + f'<g transform="translate(0 -30)"><g>{lift}<path d="M-8 22 Q0 52 8 22Z" fill="#ff9f1c" {ink}/>'
              f'<path d="M0 -40 C20 -20 18 8 11 24 H-11 C-18 8 -20 -20 0 -40Z" fill="#fffdf8" {ink}/><path d="M-12 6 L-25 28 L-11 24 M12 6 L25 28 L11 24" fill="#ff7eb6" {ink}/>'
              f'<circle cy="-12" r="8" fill="#8fb0ff" {ink}/></g></g>')
    out.append(shown(.893, .985, f'<g transform="translate(640 8)">{rocket}</g>'))
    # the rubber duck comments on each step
    for a, b, text in ((.04, .21, "read the logs!"), (.37, .54, "works here?"), (.71, .88, "push it!")):
        out.append(shown(a, b, f'<path d="M126 {top+30} L134 {top+48} L146 {top+30}" fill="#fffdf8" {ink}/>{box(40, top, 134, 32, "#fffdf8", 14, 2.4)}{label(107, top+21, text, 12)}'))
    return css, "".join(out)


def build():
    css = ["text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace}",
           "@keyframes lift{0%,16%,100%{transform:none}8%{transform:translateY(-6px)}}",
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
            body.append(f'<g style="animation:lift 6s cubic-bezier(.37,0,.63,1) {(n)*.13+ROWS.index((tag,color,items))*.35:.2f}s infinite">' + box(x + 3, y + 3, w, 34, color, 9, 0)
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
    hits, total = keystrokes()
    for row, (count, offset) in enumerate(((13, 0), (12, 20), (11, 40))):
        for i in range(count):
            x, ky = 200 + offset + i * 46, top + 14 + row * 33
            k = row * 13 + i
            cap = colors[(i + row) % 5] if (k % 7 == 0) else "#fffdf8"
            move = press(hits[(row, i)], total) if (row, i) in hits else ""
            deck.append(box(x, ky + 4, 40, 25, INK, 6, 0) + '<g>' + move + box(x, ky, 40, 25, cap, 6, 2) + '</g>')
    deck.append(box(350, top + 117, 300, 20, INK, 6, 0) + '<g>' + press(hits["space"], total) + box(350, top + 113, 300, 20, "#ff7eb6", 6, 2) + '</g>')

    my = top + 92
    glass = f"M868 {my-46} H928 L919 {my+44} Q918 {my+52} 908 {my+52} H888 Q878 {my+52} 877 {my+44} Z"
    milk = (f'<path d="{glass}" fill="#dff1ff" stroke="#fff" stroke-width="9" paint-order="stroke"/><path d="{glass}" fill="#dff1ff" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<path d="M872 {my-26} Q885 {my-33} 898 {my-26} T924 {my-26} L917 {my+42} Q916 {my+48} 908 {my+48} H888 Q880 {my+48} 879 {my+42} Z" fill="#fffef6"/>')

    H = top + 190 + SKY
    story_css, scenes = story(top)
    css.append(story_css)
    more_css, more = extras(top, y)
    css.append(more_css)
    fx_css, fx = polish(screen_bottom, y)
    css.append(fx_css)
    css.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    alt = "Tech stack. " + " ".join(f"{t.title()}: {', '.join(i)}." for t, _, i in ROWS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(alt)}">'
            f'<style>{"".join(css)}</style><g transform="translate(0 {SKY})">{stand}{monitor}{"".join(body)}{"".join(deck)}<g transform="translate(42 {top+164-my-52})">{milk}</g>{more}{fx}{scenes}</g></svg>')


if __name__ == "__main__":
    out = ROOT / "assets" / "ui" / "stack-desk4.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
