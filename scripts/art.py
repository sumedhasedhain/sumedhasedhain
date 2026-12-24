"""Draws the fixed pictures in assets/. Run it only to change them: python scripts/art.py <folder with the Cormorant Garamond fonts>
Letters are stored as shapes, so they look the same everywhere. Needs fonttools and the two fonts from
https://github.com/google/fonts/tree/main/ofl/cormorantgaramond (SIL Open Font License)."""
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

from tulip import *

OUT = Path(__file__).parent.parent / "assets"
FONTS = {}


def text(s, x, y, size, colour, face="CormorantGaramond", weight=500, anchor="start"):
    """-> (svg, width)"""
    key = face, weight
    if key not in FONTS: FONTS[key] = instantiateVariableFont(TTFont(Path(sys.argv[1]) / f"{face}.ttf"), {"wght": weight})
    f = FONTS[key]; k = size / f["head"].unitsPerEm; names = [f.getBestCmap()[ord(c)] for c in s]; gs = f.getGlyphSet(); w = sum(gs[n].width for n in names) * k
    x -= {"start": 0, "middle": w / 2, "end": w}[anchor]; pen = SVGPathPen(gs, lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for n in names: gs[n].draw(TransformPen(pen, (k, 0, 0, -k, x, y))); x += gs[n].width * k
    return f'<path d="{pen.getCommands()}" fill="{colour}"/>', w


def banner():
    W, H = 1280, 520
    far = "".join(f'<g opacity=".38">{stem(x, H, x + b, y, b, 4, PALE_SAGE)}{head(x + b, y, s, b / 3, "blush", False)}</g>'
                  for x, y, s, b in ((610, 372, .5, 8), (672, 330, .56, -10), (742, 384, .46, 6), (1232, 300, .6, 12), (560, 420, .4, -8), (500, 440, .36, 6), (30, 440, .4, 6), (92, 462, .34, -6), (156, 470, .3, 4)))
    leaves = (leaf(900, 550, -110, -270, -60, PALE_SAGE, SAGE) + leaf(1150, 550, 100, -300, 60, PALE_SAGE, SAGE) + leaf(985, 550, -92, -250, -58) + leaf(1060, 550, 86, -236, 56)
              + leaf(1016, 550, 40, -200, 48, MOSS, SAGE) + leaf(850, 550, -84, -150, -44) + leaf(1196, 550, 62, -176, 44))
    F = ((1010, 560, 1000, 232, 14, 1.62, -3, "rose"), (872, 560, 852, 306, -14, 1.12, -9, "blush"), (1150, 560, 1176, 262, 18, 1.3, 9, "deep"), (940, 560, 926, 418, -6, .9, -6, "cream"), (1090, 560, 1098, 418, 8, .98, 6, "blush"))
    flowers = "".join(f'<g class="s" style="transform-origin:{x0}px {y0}px;animation-delay:-{i * 1.7:.1f}s">{stem(x0, y0, x1, y1, b, 9 * s ** .5)}{head(x1, y1, s, t, c)}</g>' for i, (x0, y0, x1, y1, b, s, t, c) in enumerate(F))
    name, w = text("hi, i’m sumedha", 76, 262, 108, WINE)
    line = text("a small garden of code and research", 82, 322, 35, "#9C4A62", "CormorantGaramond-Italic")[0]
    extra = (f'<defs><linearGradient id="sky" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{IVORY}"/><stop offset=".55" stop-color="#FDF0EC"/><stop offset="1" stop-color="#F9D9DE"/></linearGradient>'
             f'<clipPath id="card"><rect width="{W}" height="{H}" rx="28"/></clipPath>{defs()}</defs>'
             '<style>@media(prefers-reduced-motion:no-preference){.s{animation:w 9s ease-in-out infinite alternate}@keyframes w{from{transform:rotate(-.7deg)}to{transform:rotate(.9deg)}}}</style>')
    body = (f'<g clip-path="url(#card)"><rect width="{W}" height="{H}" fill="url(#sky)"/><circle cx="1010" cy="212" r="196" fill="#FFF6EF" opacity=".75"/>{far}{leaves}{flowers}</g>'
            f'<rect x="14" y="14" width="{W - 28}" height="{H - 28}" rx="18" fill="none" stroke="{DUSTY}" stroke-opacity=".45"/>{name}{line}'
            f'<path d="M84,354H236" stroke="{DUSTY}" stroke-width="1.6"/>')
    print("name width", round(w)); return svg(W, H, body, "hi, i’m sumedha. Pink tulips on ivory.", extra)


LINE = f'fill="none" stroke="{DEEP}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
OUTLINE = f'<path d="{SIDE}"/><path d="{SIDE}" transform="scale(-1 1)"/><path d="{FRONT}" fill="#FFF6F3"/>'


def divider():
    c = "#CF7F95"; g = "#8FA082"
    body = (f'<g fill="none" stroke-linecap="round" stroke-width="1.6"><path d="M70,34C190,34 260,22 352,34M448,34C540,46 610,34 730,34" stroke="{c}"/>'
            f'<path d="M352,34C366,36 380,38 392,46M448,34C434,36 420,38 408,46" stroke="{g}"/></g>'
            f'<path d="M300,29C312,14 328,14 338,18C328,30 314,32 300,29ZM500,39C488,54 472,54 462,50C472,38 486,36 500,39Z" fill="{g}" opacity=".75"/>'
            f'<path d="M400,58V46" stroke="{g}" stroke-width="2.4" stroke-linecap="round"/>{head(400, 48, .38, 0, "rose", False)}<circle cx="66" cy="34" r="2.6" fill="{c}"/><circle cx="734" cy="34" r="2.6" fill="{c}"/>')
    return svg(800, 64, body, "", f"<defs>{defs(('rose',))}</defs>").replace(' role="img" aria-label=""><title></title>', ' aria-hidden="true">')


def plate(body, label):
    return svg(240, 240, f'<rect x="1" y="1" width="238" height="238" rx="20" fill="{IVORY}" stroke="{ROSE}" stroke-width="1.5"/>{body}', label)


def plates():
    flower = lambda x, y, s, t=0: f'<g transform="translate({x} {y}) rotate({t}) scale({s})" {LINE.replace("2.4", f"{2.4 / s:.2f}")}>{OUTLINE}</g>'
    sage = f'fill="none" stroke="{MOSS}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
    # the stem is the shaft of an instrument, with the frame a tracker draws
    a = (f'<path d="M84,218L108,160M96,222L119,165M106,159L121,166L124,158L109,151ZM111,152C104,140 108,130 118,124M123,157C134,152 138,142 134,130" {sage}/>{flower(127, 134, .82, 9)}'
         f'<path d="M66,52V34H84M186,34H204V52M204,130V148H186M84,148H66V130" {LINE.replace(DEEP, DUSTY)}/><circle cx="115" cy="158" r="3.6" fill="{DEEP}"/>')
    b = f'<path d="M22,166H64L72,156L80,166H92L99,178L112,116L124,194L132,166H150L160,152L171,166H218" {sage}/>{flower(112, 112, .74)}'
    # heat rings on a petal
    c = (f'<path d="M120,216Q114,180 120,146" {sage}/><path d="M119,204C92,196 80,176 78,154C100,160 114,178 119,204Z" {sage}/>{flower(120, 146, 1.02)}'
         + "".join(f'<ellipse cx="120" cy="98" rx="{r}" ry="{r * 1.25:.0f}" fill="{ROSE}" opacity="{o}"/>' for r, o in ((25, .28), (17, .45), (9, .8))))
    # a bulb with roots and the first shoot
    d = (f'<path d="M24,128H76M164,128H216" stroke="{DUSTY}" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="1 9"/>'
         f'<path d="M120,196C84,196 78,162 98,140C108,129 116,120 120,104C124,120 132,129 142,140C162,162 156,196 120,196Z" {LINE} style="fill:#FFF1EE"/><path d="M108,190C98,170 108,144 118,128M132,190C142,170 132,144 122,128" {LINE} opacity=".6"/>'
         f'<path d="M106,197C100,206 98,212 92,218M120,198V222M134,197C140,206 142,212 148,218" {sage}/><path d="M119,104C104,86 104,60 112,40C124,60 128,84 121,104M122,98C130,80 142,70 152,66C152,82 140,98 122,103" {sage}/>')
    return {"surgical": plate(a, "Line drawing: a tulip held by a surgical instrument, inside a tracking frame"), "ecg": plate(b, "Line drawing: a tulip growing from a heartbeat trace"),
            "imaging": plate(c, "Line drawing: a tulip with a heatmap on its petal"), "foundation": plate(d, "Line drawing: a tulip bulb with roots and a first shoot")}


STACK = {"python": "Python", "typescript": "TypeScript", "sql": "SQL", "pytorch": "PyTorch", "opencv": "OpenCV", "numpy": "NumPy", "scipy": "SciPy", "pandas": "pandas", "fastapi": "FastAPI", "flask": "Flask", "react": "React", "nextjs": "Next.js",
         "postgresql": "PostgreSQL", "mysql": "MySQL", "pytest": "pytest", "playwright": "Playwright", "actions": "GitHub Actions"}


def pill(name):
    t, w = text(name, 34, 25.5, 21, WINE, weight=700); W = round(w + 50)
    return svg(W, 38, f'<rect x=".75" y=".75" width="{W - 1.5}" height="36.5" rx="18.25" fill="{BLUSH}" stroke="{ROSE}" stroke-width="1.5"/>{head(20, 28, .17, 0, "rose", False)}{t}', name, f"<defs>{defs(('rose',))}</defs>")


def closing():
    body = leaf(192, 186, -74, -78, -20) + leaf(208, 186, 74, -78, 20) + "".join(stem(x0, 206, x1, y, b, 4.5) + head(x1, y, s, t, c) for x0, x1, y, b, s, t, c in ((214, 144, 104, -6, .62, -16, "blush"), (186, 256, 104, 6, .62, 16, "blush"), (200, 200, 92, 3, .78, 0, "rose")))
    body += (f'<path d="M200,172C180,150 158,154 160,170C162,184 184,184 200,172ZM200,172C220,150 242,154 240,170C238,184 216,184 200,172Z" fill="{BLUSH}" stroke="{DUSTY}" stroke-width="2.2" stroke-linejoin="round"/>'
             f'<path d="M198,174C192,190 182,198 172,204M202,174C208,190 218,198 228,204" fill="none" stroke="{DUSTY}" stroke-width="2.6" stroke-linecap="round"/><ellipse cx="200" cy="172" rx="6.5" ry="7.5" fill="{DUSTY}"/>')
    return svg(400, 214, body, "Three pink tulips tied with a ribbon", f"<defs>{defs(('rose', 'blush'))}</defs>")


save = lambda p, s: (OUT / p).write_text(s, encoding="utf-8", newline="\n")
save("banner.svg", banner()); save("divider.svg", divider()); save("closing.svg", closing())
for k, v in plates().items(): save(f"plates/{k}.svg", v)
for k, v in STACK.items(): save(f"stack/{k}.svg", pill(v))
