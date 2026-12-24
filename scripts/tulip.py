"""The tulip that every picture here is drawn with. Standard library only."""

IVORY, CREAM, BLUSH, ROSE, DUSTY, DEEP, WINE = "#FFFAF5", "#FBF1E6", "#FBE3E6", "#EFA9B8", "#D9849A", "#B8536F", "#6E2740"
SAGE, MOSS, PALE_SAGE = "#A3B394", "#74886A", "#D3DBC8"

# each flower: back petal, outer petals (top, bottom), front petal (top, bottom)
TONES = {
    "rose": ("#C9657F", "#F0A6B6", "#D06F89", "#FBD0D8", "#E68FA4"),
    "blush": ("#E59AAA", "#FBD3D9", "#EBA3B2", "#FFEDEE", "#F6BFC9"),
    "deep": ("#8E3550", "#D06C88", "#A3405E", "#E791A5", "#BF5A77"),
    "cream": ("#EBC7BE", "#FFF3EA", "#F2CFC8", "#FFFDFA", "#F9E2DB"),
}
BACK = "M-17,-22C-25,-70 -13,-97 0,-112C13,-97 25,-70 17,-22Z"
SIDE = "M0,0C-35,0 -49,-30 -45,-62C-43,-82 -37,-95 -30,-105C-13,-88 -1,-62 5,-30C7,-14 4,-3 0,0Z"
FRONT = "M0,2C-23,-3 -30,-34 -21,-60C-15,-76 -7,-86 0,-93C7,-86 15,-76 21,-60C30,-34 23,-3 0,2Z"
VEINS = "M0,-6C-1,-34 -1,-58 0,-80M-7,-8C-14,-28 -14,-46 -9,-62M7,-8C14,-28 14,-46 9,-62"


def defs(tones=TONES):
    g = lambda i, a, b: f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
    return "".join(g(f"{t}S", TONES[t][1], TONES[t][2]) + g(f"{t}F", TONES[t][3], TONES[t][4]) for t in tones)


def head(x, y, size=1.0, tilt=0, tone="rose", veins=True):
    v = f'<path d="{VEINS}" fill="none" stroke="{TONES[tone][0]}" stroke-width="1" stroke-linecap="round" opacity=".45"/>' if veins else ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({tilt}) scale({size:.3f})"><path d="{BACK}" fill="{TONES[tone][0]}"/>'
            f'<path d="{SIDE}" fill="url(#{tone}S)"/><path d="{SIDE}" transform="scale(-1 1)" fill="url(#{tone}S)"/><path d="{FRONT}" fill="url(#{tone}F)"/>{v}</g>')


def leaf(x, y, dx, dy, width, colour=SAGE, rib=MOSS):
    """A curved blade from its foot (x, y) to its tip (x+dx, y+dy); the sign of width decides the side it bends to."""
    n = (dx * dx + dy * dy) ** .5; nx, ny = -dy / n * width, dx / n * width
    p = lambda t, k: f"{x + dx * t + nx * k:.0f},{y + dy * t + ny * k:.0f}"
    return (f'<path d="M{p(0, 0)}C{p(.25, 1.1)} {p(.7, 1.05)} {p(1, 0)}C{p(.72, .3)} {p(.3, -.1)} {p(0, 0)}Z" fill="{colour}"/>'
            f'<path d="M{p(0, 0)}C{p(.28, .55)} {p(.7, .7)} {p(1, 0)}" fill="none" stroke="{rib}" stroke-width="1.3" opacity=".45"/>')


def stem(x0, y0, x1, y1, bend, width=7, colour=MOSS):
    return f'<path d="M{x0:.1f},{y0:.1f}Q{(x0 + x1) / 2 + bend:.1f},{(y0 + y1) / 2:.1f} {x1:.1f},{y1:.1f}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round"/>'


def svg(w, h, body, label, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><title>{label}</title>{extra}{body}</svg>\n'
