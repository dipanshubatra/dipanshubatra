#!/usr/bin/env python3
"""Tech stack as a mechanical keyboard: keys type themselves while the screen spells out each row."""
from pathlib import Path
import html
from gen_stack_sheet import ROWS, INK

ROOT = Path(__file__).resolve().parents[1]
W, H = 1000, 640
LEFT, RIGHT, GAP, KH, TOP, STEP = 48, 952, 10, 64, 152, 82
SLOT = 3.2                      # seconds per row
CYCLE = SLOT * len(ROWS)


def pct(seconds):
    return f"{seconds / CYCLE * 100:.3f}%"


def key(x, y, w, h, color, lines, cls, size=12.5):
    """A keycap: fixed skirt underneath, moving top with the legend."""
    mid = y + (h - 8) / 2 + size * .36
    text = "".join(f'<text x="{x+w/2:.1f}" y="{mid+(i-(len(lines)-1)/2)*15:.1f}" text-anchor="middle" font-size="{size}" font-weight="800">{html.escape(t)}</text>' for i, t in enumerate(lines))
    rim = f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="12" fill="none" stroke="#fff" stroke-width="7"/>'
    return (rim + f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="12" fill="{color}" stroke="{INK}" stroke-width="2.4"/>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="12" fill="{INK}" opacity=".24"/>'
            f'<g class="{cls}"><rect x="{x+3:.1f}" y="{y+2}" width="{w-6:.1f}" height="{h-10}" rx="10" fill="{color}" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{x+8:.1f}" y="{y+6}" width="{w-16:.1f}" height="{h-20}" rx="7" fill="#fff" opacity=".34"/>{text}</g>')


def wrap(t):
    words = t.split()
    if len(t) <= 11 or len(words) == 1:
        return [t]
    cuts = [(" ".join(words[:i]), " ".join(words[i:])) for i in range(1, len(words))]
    return list(min(cuts, key=lambda c: max(map(len, c))))


def build():
    css = ["text{font-family:'Fira Code','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace;fill:#17181c}",
           "@keyframes blink{50%{opacity:0}}.cursor{animation:blink .9s steps(1) infinite}"]

    def press(cls, at):
        css.append(f"@keyframes {cls}{{0%,{pct(at)}{{transform:none}}{pct(at+.1)}{{transform:translateY(6px)}}{pct(at+.34)},100%{{transform:none}}}}"
                   f".{cls}{{animation:{cls} {CYCLE}s ease-out infinite}}")

    keys, screen = [], []
    for r, (label, color, items) in enumerate(ROWS):
        y = TOP + r * STEP
        start = r * SLOT
        legends = [wrap(t) for t in items]
        need = [max(map(len, l)) * 7.6 + 18 for l in legends]
        label_w = 132
        spare = (RIGHT - LEFT) - label_w - GAP * len(items) - sum(need)
        press(f"l{r}", start)
        keys.append(key(LEFT, y, label_w, KH, color, [label], f"l{r}", 13))
        x = LEFT + label_w + GAP
        for i, (lines, n) in enumerate(zip(legends, need)):
            w = n + spare / len(items)
            press(f"k{r}_{i}", start + .25 + i * (1.6 / len(items)))
            keys.append(key(x, y, w, KH, "#fffdf8", lines, f"k{r}_{i}"))
            keys.append(f'<rect x="{x+16:.1f}" y="{y+KH-6}" width="{w-32:.1f}" height="3" rx="1.5" fill="{color}"/>')
            x += w + GAP
        # the screen types this row's tools
        line = f"> {label.lower()}: " + "  ·  ".join(items)
        size = min(14.0, 860 / (len(line) * .61))
        width = len(line) * size * .61 + 6
        a, b, c = start, start + 2.0, start + SLOT
        css.append(f"@keyframes s{r}{{0%{{opacity:0}}{pct(a)}{{opacity:1}}{pct(c-.05)}{{opacity:1}}{pct(c)},100%{{opacity:0}}}}.s{r}{{opacity:0;animation:s{r} {CYCLE}s linear infinite}}")
        screen.append(f'<g class="s{r}"><clipPath id="t{r}"><rect x="68" y="72" width="0" height="44">'
                      f'<animate attributeName="width" dur="{CYCLE}s" repeatCount="indefinite" values="0;0;{width:.0f};{width:.0f}" keyTimes="0;{a/CYCLE:.4f};{b/CYCLE:.4f};1"/></rect></clipPath>'
                      f'<rect x="56" y="81" width="6" height="26" rx="3" fill="{color}"/>'
                      f'<text x="72" y="99" font-size="{size:.1f}" font-weight="700" style="fill:#fffdf8" clip-path="url(#t{r})" textLength="{width-6:.0f}" lengthAdjust="spacingAndGlyphs">{html.escape(line)}</text></g>')

    press("space", CYCLE - .5)
    y = TOP + len(ROWS) * STEP
    keys.append(key(280, y, 440, 56, "#ff7eb6", ["POWERED BY COLD MILK"], "space", 13))
    css.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}.s0{opacity:1}}")
    alt = "Tech stack keyboard. " + " ".join(f"{l.title()}: {', '.join(i)}." for l, _, i in ROWS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(alt)}">'
            f'<style>{"".join(css)}</style>'
            f'<rect x="350" y="18" width="300" height="38" rx="10" fill="#ffe14d" stroke="#fff" stroke-width="7" paint-order="stroke"/>'
            f'<rect x="350" y="18" width="300" height="38" rx="10" fill="#ffe14d" stroke="{INK}" stroke-width="2.4"/>'
            f'<text x="500" y="43" text-anchor="middle" font-size="15" font-weight="900" letter-spacing="3">DIPANSHU / DEV BOARD</text>'
            f'<rect x="44" y="66" width="908" height="62" rx="14" fill="{INK}" stroke="#fff" stroke-width="7" paint-order="stroke"/>{"".join(screen)}'
            f'<rect class="cursor" x="926" y="86" width="9" height="20" fill="#b8f35b"/>'
            f'{"".join(keys)}</svg>')


if __name__ == "__main__":
    out = ROOT / "assets" / "ui" / "stack-keys.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size)
