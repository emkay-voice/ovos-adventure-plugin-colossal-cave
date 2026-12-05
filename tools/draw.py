"""Colossal Cave's pictures, drawn from code so they stay alike.

    python tools/draw.py            writes pictures/<name>.svg

Rooms are 800 x 500, things 100 x 100 (adventure.json "at" is the top left
corner and the size; a thing with a room's name has its picture as
<name>_thing). The dwarf is a voice's picture: it shows while it speaks.
Plain SVG: shapes and gradients, no scripts, no animation, no images inside -
so they show on every screen.
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "pictures"


def svg(w, h, *parts):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            + "".join(parts) + "</svg>\n")


def gradient(id_, top, bottom):
    return (f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs>')


def blob(cx, cy, rx, ry, colour, n=14, wobble=0.18, opacity=1.0):
    """A rough rock shape."""
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        r = 1 + random.uniform(-wobble, wobble)
        pts.append(f"{cx + math.cos(a) * rx * r:.0f},{cy + math.sin(a) * ry * r:.0f}")
    return f'<polygon points="{" ".join(pts)}" fill="{colour}" fill-opacity="{opacity}"/>'


def cave(top, bottom, rock, *parts, seed=1, floor="#2a241f"):
    """A cave room: dark rock all round, the lamp-lit middle."""
    random.seed(seed)
    walls = "".join(blob(random.uniform(0, 800), random.choice((random.uniform(-40, 90), random.uniform(400, 540))),
                         random.uniform(60, 160), random.uniform(40, 90), rock, opacity=0.9) for _ in range(16))
    sides = blob(-20, 250, 140, 300, rock) + blob(820, 250, 140, 300, rock)
    return svg(800, 500, gradient("cave", top, bottom), '<rect width="800" height="500" fill="url(#cave)"/>',
               f'<path d="M0 420 Q400 380 800 420 V500 H0 Z" fill="{floor}"/>', walls, sides, *parts)


def sky(*parts, seed=1):
    random.seed(seed)
    trees = "".join(f'<path d="M{x:.0f} {y:.0f} l-26 70 h52 z" fill="#2f5a34"/><rect x="{x - 4:.0f}" y="{y + 70:.0f}" width="8" height="18" fill="#4a3424"/>'
                    for x, y in ((random.uniform(0, 800), random.uniform(170, 260)) for _ in range(22)))
    return svg(800, 500, gradient("sky", "#8fc6ea", "#d9eef8"), '<rect width="800" height="500" fill="url(#sky)"/>',
               '<rect y="300" width="800" height="200" fill="#5c8a3e"/>', trees, *parts)


def stream(d, width=26):
    return f'<path d="{d}" fill="none" stroke="#4a90c8" stroke-width="{width}" stroke-linecap="round"/>'


def text(x, y, s, size=34, colour="#d8c8a8"):
    return (f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-weight="bold" font-size="{size}" '
            f'fill="{colour}" text-anchor="middle">{s}</text>')


# ---- rooms ------------------------------------------------------------------

def road():
    house = ('<rect x="430" y="210" width="220" height="150" fill="#a24b32"/><path d="M415 215 L540 140 L665 215 Z" fill="#6b2f20"/>'
             '<rect x="515" y="280" width="50" height="80" fill="#3a2418"/>'
             + "".join(f'<line x1="430" y1="{y}" x2="650" y2="{y}" stroke="#7d3a26" stroke-width="2"/>' for y in range(225, 360, 15)))
    return sky('<path d="M0 420 L330 330 L360 330 L40 500 H0 Z" fill="#b7a07a"/>', house, stream("M540 360 Q500 420 420 440 T260 500"), seed=2)


def building():
    return svg(800, 500, gradient("in", "#8a6b4f", "#4a3626"), '<rect width="800" height="500" fill="url(#in)"/>',
               '<rect y="400" width="800" height="100" fill="#5a4636"/>',
               '<ellipse cx="400" cy="420" rx="150" ry="40" fill="#2e6fa3"/><ellipse cx="400" cy="420" rx="150" ry="40" fill="none" stroke="#8a8a8a" stroke-width="14"/>',
               '<rect x="80" y="150" width="70" height="90" fill="#cfe6f5"/><rect x="650" y="150" width="70" height="90" fill="#cfe6f5"/>')


def valley():
    random.seed(3)
    rocks = "".join(blob(random.uniform(300, 500), random.uniform(330, 490), 22, 14, "#8a8a80") for _ in range(10))
    return sky('<path d="M0 300 Q200 240 400 300 T800 290 V500 H0 Z" fill="#4e7a34"/>', stream("M380 300 Q420 360 360 420 T420 500", 34), rocks, seed=3)


def slit():
    return sky('<rect y="330" width="800" height="170" fill="#7a7468"/>', stream("M400 300 L400 395", 30),
               '<rect x="388" y="395" width="24" height="10" fill="#1a1a1a"/>', seed=4)


def grate():
    bars = "".join(f'<rect x="{x}" y="380" width="8" height="70" fill="#5a5f66"/>' for x in range(330, 470, 18))
    return svg(800, 500, gradient("pit", "#8fc6ea", "#a08a64"), '<rect width="800" height="500" fill="url(#pit)"/>',
               '<path d="M0 230 Q400 160 800 230 V500 H0 Z" fill="#7a6446"/>', '<path d="M100 300 Q400 260 700 300 V500 H100 Z" fill="#5e4c36"/>',
               '<rect x="310" y="370" width="180" height="90" fill="#8a8a8a"/><rect x="320" y="380" width="160" height="70" fill="#111"/>', bars)


def belowgrate():
    shaft = '<path d="M330 0 H470 L440 200 H360 Z" fill="#cfe6f5" fill-opacity="0.25"/>' + "".join(
        f'<rect x="{x}" y="0" width="8" height="40" fill="#5a5f66"/>' for x in range(340, 470, 18))
    return cave("#3a332d", "#14110f", "#4a4038", shaft, seed=5)


def cobble():
    random.seed(60)
    stones = "".join(blob(random.uniform(0, 800), random.uniform(410, 495), random.uniform(12, 24), random.uniform(8, 14), "#6a5f54") for _ in range(70))
    return cave("#2a2420", "#0e0c0b", "#3a332d", '<path d="M0 160 Q400 120 800 160 V200 Q400 170 0 200 Z" fill="#000" fill-opacity="0.3"/>', stones,
                '<circle cx="780" cy="300" r="60" fill="#e8d8a0" fill-opacity="0.15"/>', seed=6)


def debris():
    random.seed(70)
    junk = "".join(blob(random.uniform(60, 740), random.uniform(380, 480), random.uniform(20, 50), random.uniform(10, 20), c)
                   for c in ("#5a4a3a", "#4a5a3a", "#6a5040") * 6)
    return cave("#3a2f24", "#120e0a", "#4a3d30", '<path d="M0 400 Q400 350 800 400 V500 H0 Z" fill="#4a3a28"/>', junk,
                text(400, 300, "XYZZY", 44, "#c8b890"), seed=7)


def bird():
    flows = "".join(f'<path d="M{x} 0 Q{x + 40} 200 {x - 20} 420" fill="none" stroke="#d07a2a" stroke-width="{w}" stroke-opacity="0.7"/>'
                    for x, w in ((120, 30), (210, 18), (600, 26), (690, 34), (330, 12), (480, 16)))
    return cave("#5a3218", "#1a0e06", "#7a4a22", flows, seed=8, floor="#3a2412")


def pittop():
    random.seed(90)
    mist = "".join(f'<ellipse cx="{400 + random.uniform(-80, 80):.0f}" cy="{random.uniform(200, 380):.0f}" rx="{random.uniform(40, 90):.0f}" ry="16" fill="#fff" fill-opacity="0.18"/>'
                   for _ in range(8))
    return cave("#2b2622", "#0e0c0b", "#3a332d", '<ellipse cx="400" cy="440" rx="110" ry="34" fill="#000"/>', mist, seed=9)


def mist():
    random.seed(100)
    stairs = "".join(f'<rect x="{560 + i * 12}" y="{340 + i * 18}" width="{180 - i * 24}" height="18" fill="#6a6058"/>' for i in range(6))
    wisps = "".join(f'<path d="M{random.uniform(0, 800):.0f} {random.uniform(80, 380):.0f} q60 -30 120 0 t120 0" fill="none" stroke="#fff" '
                    f'stroke-width="{random.uniform(6, 16):.0f}" stroke-opacity="0.16" stroke-linecap="round"/>' for _ in range(16))
    return cave("#3a3a44", "#101016", "#44444e", stairs, wisps, seed=10)


def nugget():
    return cave("#2b2622", "#0e0c0b", "#3a332d", '<rect x="300" y="170" width="200" height="90" fill="#d8ccb0" transform="rotate(-3 400 215)"/>',
                '<path d="M320 200 h150 M320 222 h120 M320 244 h140" stroke="#5a4a3a" stroke-width="5"/>', seed=11)


def fissure():
    random.seed(120)
    mists = "".join(f'<ellipse cx="{410 + random.uniform(-60, 60):.0f}" cy="{random.uniform(150, 450):.0f}" rx="70" ry="14" fill="#fff" fill-opacity="0.14"/>' for _ in range(7))
    return cave("#3a3a44", "#101016", "#44444e", '<path d="M360 500 L380 380 L350 300 L390 220 L370 140 H440 L460 220 L420 300 L450 380 L430 500 Z" fill="#000"/>',
                mists, seed=12)


def westfissure():
    return cave("#3a3a44", "#101016", "#44444e", '<path d="M0 500 L40 380 L10 300 L50 220 L30 140 H90 L110 220 L70 300 L100 380 L80 500 Z" fill="#000"/>', seed=13)


def kinghall():
    pillars = "".join(f'<path d="M{x} 0 Q{x + 20} 220 {x - 10} 420 H{x + 50} Q{x + 30} 220 {x + 60} 0 Z" fill="#4a3f36"/>' for x in (90, 300, 520, 700))
    return cave("#33291f", "#0e0a07", "#4a3d30", pillars, seed=14)


def silver():
    return cave("#2b2622", "#0e0c0b", "#3a332d", '<ellipse cx="420" cy="450" rx="80" ry="22" fill="#000"/>',
                '<path d="M0 180 Q400 140 800 180" fill="none" stroke="#000" stroke-opacity="0.3" stroke-width="40"/>', seed=15)


def jewelry():
    random.seed(160)
    sparkle = "".join(f'<circle cx="{random.uniform(80, 720):.0f}" cy="{random.uniform(60, 360):.0f}" r="2" fill="#fff" fill-opacity="0.5"/>' for _ in range(30))
    return cave("#2f2633", "#0e0a10", "#3d3242", sparkle, seed=16)


def y2():
    random.seed(170)
    rock = blob(400, 330, 110, 70, "#6a6058", wobble=0.1)
    return cave("#2b2622", "#0e0c0b", "#3a332d", rock, text(400, 352, "Y2", 64, "#e8e0c8"),
                '<path d="M650 120 L760 100 L800 400 L640 420 Z" fill="#4a4038"/>', seed=17)


def home():
    random.seed(18)
    house = ('<rect x="300" y="250" width="200" height="130" fill="#a24b32"/><path d="M285 255 L400 185 L515 255 Z" fill="#6b2f20"/>'
             '<rect x="375" y="310" width="50" height="70" fill="#ffd27a"/>')
    stars = "".join(f'<circle cx="{random.uniform(0, 800):.0f}" cy="{random.uniform(0, 140):.0f}" r="1.5" fill="#fff"/>' for _ in range(30))
    return svg(800, 500, gradient("dusk", "#f2a65a", "#5a3a6a"), '<rect width="800" height="500" fill="url(#dusk)"/>',
               '<circle cx="620" cy="200" r="60" fill="#ffd27a"/>', '<rect y="380" width="800" height="120" fill="#3a4a2a"/>', house, stars)


# ---- things -----------------------------------------------------------------

def lamp():
    return svg(100, 100, '<path d="M40 12 Q50 2 60 12" fill="none" stroke="#b8862e" stroke-width="5"/>',
               '<rect x="30" y="18" width="40" height="12" rx="4" fill="#c99a3a"/>', '<rect x="34" y="30" width="32" height="40" rx="6" fill="#ffe9a0"/>',
               '<rect x="34" y="30" width="32" height="40" rx="6" fill="none" stroke="#c99a3a" stroke-width="5"/>', '<rect x="26" y="70" width="48" height="16" rx="5" fill="#b8862e"/>')


def keys():
    return svg(100, 100, '<circle cx="34" cy="40" r="16" fill="none" stroke="#c9b25a" stroke-width="7"/>',
               '<path d="M46 50 L82 80 M70 70 l8 -8 M78 76 l6 -6" stroke="#c9b25a" stroke-width="7" stroke-linecap="round"/>',
               '<path d="M30 52 L22 88 M22 88 l8 2" stroke="#9aa0a6" stroke-width="6" stroke-linecap="round"/>')


def grate_thing():
    bars = "".join(f'<rect x="{x}" y="10" width="6" height="80" fill="#2a2e33"/>' for x in range(16, 90, 12))
    return svg(100, 100, '<rect x="6" y="6" width="88" height="88" fill="#6a6f76"/>', '<rect x="12" y="12" width="76" height="76" fill="#111"/>', bars)


def cage():
    sticks = "".join(f'<line x1="{x}" y1="30" x2="{x}" y2="86" stroke="#c8a060" stroke-width="4"/>' for x in range(22, 82, 10))
    return svg(100, 100, '<path d="M18 30 Q50 0 82 30" fill="none" stroke="#c8a060" stroke-width="5"/>', sticks,
               '<rect x="16" y="84" width="68" height="8" rx="3" fill="#a07840"/>')


def rod():
    return svg(100, 100, '<line x1="12" y1="88" x2="72" y2="28" stroke="#111" stroke-width="8" stroke-linecap="round"/>',
               '<path d="M80 6 L85 20 L99 20 L88 29 L92 43 L80 34 L68 43 L72 29 L61 20 L75 20 Z" fill="#a0522d"/>')


def bird_thing():
    return svg(100, 100, '<ellipse cx="50" cy="56" rx="26" ry="20" fill="#f2c94c"/><circle cx="70" cy="40" r="13" fill="#f2c94c"/>',
               '<path d="M82 40 L94 44 L82 47 Z" fill="#e07a2a"/><circle cx="73" cy="37" r="2.5" fill="#111"/>',
               '<path d="M30 50 Q14 40 10 56 Q24 58 32 62 Z" fill="#d9a830"/><path d="M44 74 v14 M56 74 v14" stroke="#e07a2a" stroke-width="3"/>')


def snake():
    return svg(100, 100, '<path d="M10 80 Q30 60 50 80 T90 76" fill="none" stroke="#3c9a3c" stroke-width="16" stroke-linecap="round"/>',
               '<path d="M86 76 Q92 50 76 36" fill="none" stroke="#3c9a3c" stroke-width="14" stroke-linecap="round"/>',
               '<ellipse cx="72" cy="30" rx="14" ry="10" fill="#2e7d2e"/><circle cx="68" cy="27" r="2.5" fill="#ff0"/>',
               '<path d="M60 34 l-10 4 m10 -4 l-9 -2" stroke="#e33" stroke-width="2"/>')


def fissure_thing():
    return svg(100, 100, '<path d="M40 0 L52 30 L38 55 L54 80 L46 100 H60 L70 80 L56 55 L68 30 L58 0 Z" fill="#000"/>')


def nugget_thing():
    random.seed(19)
    return svg(100, 100, blob(50, 58, 36, 26, "#d4af37", wobble=0.22), blob(44, 52, 16, 10, "#f5d76e", wobble=0.2),
               '<circle cx="62" cy="46" r="4" fill="#fff" fill-opacity="0.8"/>')


def diamonds():
    gem = lambda x, y, s: (f'<path d="M{x} {y} l{s} {-s} h{2 * s} l{s} {s} l{-2 * s} {2.4 * s} Z" fill="#bfe9ff" stroke="#fff" stroke-width="2"/>'
                           f'<path d="M{x} {y} h{4 * s}" stroke="#7fc8f0" stroke-width="2"/>')
    return svg(100, 100, gem(10, 60, 9), gem(46, 52, 11), gem(34, 82, 7))


def silver_thing():
    bar = lambda x, y: (f'<path d="M{x} {y} h46 l-8 -16 h-30 Z" fill="#c0c6cc"/><path d="M{x} {y} h46 v8 h-46 Z" fill="#8f979e"/>')
    return svg(100, 100, bar(6, 84), bar(48, 84), bar(26, 62))


def jewelry_thing():
    beads = "".join(f'<circle cx="{50 + 34 * math.cos(a):.0f}" cy="{40 + 26 * math.sin(a):.0f}" r="5" fill="#fff6d8"/>'
                    for a in [i * math.pi / 10 for i in range(11)])
    return svg(100, 100, beads, '<path d="M50 66 l10 12 l-10 14 l-10 -14 Z" fill="#e0245e"/>', '<circle cx="50" cy="78" r="4" fill="#fff" fill-opacity="0.6"/>')


def dwarf():
    return svg(100, 100, '<path d="M30 40 L50 4 L70 40 Z" fill="#c0392b"/>', '<circle cx="50" cy="46" r="14" fill="#f2c6a0"/>',
               '<path d="M36 50 Q50 92 64 50 Z" fill="#eeeeee"/>', '<circle cx="45" cy="44" r="2" fill="#111"/><circle cx="55" cy="44" r="2" fill="#111"/>',
               '<rect x="34" y="62" width="32" height="30" rx="6" fill="#5a6b3a"/>',
               '<path d="M70 66 L92 44" stroke="#6b4a2a" stroke-width="5"/><path d="M86 38 l12 4 l-6 12 z" fill="#b0b6bc"/>')


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    drawings = {"road": road, "building": building, "valley": valley, "slit": slit, "grate": grate, "belowgrate": belowgrate,
                "cobble": cobble, "debris": debris, "bird": bird, "pittop": pittop, "mist": mist, "nugget": nugget,
                "fissure": fissure, "westfissure": westfissure, "kinghall": kinghall, "silver": silver, "jewelry": jewelry,
                "y2": y2, "home": home, "lamp": lamp, "keys": keys, "cage": cage, "rod": rod, "snake": snake,
                "diamonds": diamonds, "dwarf": dwarf, "grate_thing": grate_thing, "bird_thing": bird_thing,
                "fissure_thing": fissure_thing, "nugget_thing": nugget_thing, "silver_thing": silver_thing,
                "jewelry_thing": jewelry_thing}
    for name, draw in drawings.items():
        (OUT / f"{name}.svg").write_text(draw(), encoding="utf-8")
    print(len(drawings), "pictures")
