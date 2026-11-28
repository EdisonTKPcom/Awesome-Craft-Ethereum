#!/usr/bin/env python3
"""Evening workshop pixel banner for Awesome Craft Ethereum. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"],
    "H": ["101", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"],
    "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["101", "111", "101", "101", "101"],
    "O": ["111", "101", "101", "101", "111"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    "Y": ["101", "101", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
</style>
"""

def glyph(ch, x, y, col="#e8f0e8"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)

# Cool evening workshop, stone floor, two generic cabinets and a work table. No diamond logo.
sky = ["#10141c", "#141820", "#1a2030", "#222838", "#2a3040", "#323848", "#3a404c"]
for i, c in enumerate(sky):
    r(0, i * 3, W, 3, c)
r(0, 20, W, 2, "#4a6a78")
r(0, 22, W, 2, "#2a404c")
r(0, 24, W, 10, "#1a1c22")
r(0, 24, W, 1, "#3a4048")
for x in range(0, W, 8):
    r(x, 25, 1, 9, "#12141a")

title = "CRAFT ETHEREUM"
tx, ty = 22, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#e8eef4")

# Window
r(5, 8, 16, 12, "#161820")
r(6, 9, 14, 10, "#7ea8c8", "glow")
r(12, 9, 1, 10, "#161820")
r(6, 13, 14, 1, "#161820")

# Two generic cabinets (execution / consensus, unlabelled)
r(26, 10, 14, 14, "#1a1c24")
r(26, 10, 14, 1, "#8aa0b8")
r(28, 12, 10, 2, "#2a3040")
r(29, 13, 2, 1, "#8fbf90", "led")
r(28, 15, 10, 2, "#2a3040")
r(29, 16, 2, 1, "#7ec8c0", "led2")
r(28, 18, 10, 2, "#2a3040")
r(29, 19, 2, 1, "#d4a574", "led3")

r(42, 10, 14, 14, "#1a1c24")
r(42, 10, 14, 1, "#b8c4a0")
r(44, 12, 10, 2, "#2a3040")
r(45, 13, 2, 1, "#c4b070", "led2")
r(44, 15, 10, 2, "#2a3040")
r(45, 16, 2, 1, "#8fbf90", "led")
r(44, 18, 10, 2, "#2a3040")
r(45, 19, 2, 1, "#7ec8c0", "led3")

# Work table with a generic page and a grid
r(60, 13, 36, 11, "#1a1c24")
r(60, 13, 36, 1, "#c4b8a0")
r(62, 15, 14, 8, "#efe6d2")
r(63, 16, 12, 1, "#2a2018")
r(63, 18, 10, 1, "#5a4a38")
r(63, 20, 8, 1, "#5a4a38")
r(78, 15, 16, 8, "#10141c")
for gy in range(16, 23, 2):
    r(79, gy, 14, 1, "#2a3440")
for gx in range(79, 93, 4):
    r(gx, 16, 1, 7, "#2a3440")
r(80, 18, 3, 1, "#8fbf90", "led")
r(84, 20, 3, 1, "#7ec8c0", "led2")

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#c8d4dc">workshop clients</text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "\n".join(out)
    + "</svg>\n"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-ethereum.svg"
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(svg)
print("wrote", dest, "bytes", dest.stat().st_size)
