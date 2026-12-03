"""Drawing parts shared by several storyboards of the plate look."""
import math, random

def myocardium(x0=22, y0=120, cols=5, rows=5, w=140, h=72, gap=16):
    """A field of heart muscle cells (brick pattern). Returns (svg, centre(r, c))."""
    def centre(r, c):
        return (x0 + c * (w + gap) + (r % 2) * (w + gap) / 2 + w / 2, y0 + r * (h + gap) + h / 2)
    out = ""
    for r in range(rows):
        for c in range(cols):
            cx, cy = centre(r, c)
            out += (f'<g id="m{r}{c}" class="myo"><rect class="muscle" x="{cx - w / 2:.0f}" y="{cy - h / 2:.0f}" width="{w}" height="{h}" rx="{h / 2:.0f}"/>'
                    f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="17" ry="10" fill="#A9574A"/></g>')
    return out, centre

def cells(cx, cy, n, cls, rx=110, ry=62, r=12, seed=1, kind="sysC"):
    """n small round cells (lymphocytes) scattered on an ellipse round (cx, cy)."""
    rnd = random.Random(seed)
    out = ""
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-0.2, 0.2); k = rnd.uniform(0.86, 1.12)
        out += f'<circle class="{kind} {cls}" style="stroke-width:2" cx="{cx + rx * k * math.cos(a):.0f}" cy="{cy + ry * k * math.sin(a):.0f}" r="{r}"/>'
    return out

def antibody(x, y, cls="", rot=0, kind="ln-sysC", s=1.0, ident="", down=False):
    """A Y-shaped antibody whose stem ends at (x, y); down=True draws it with its arms downwards.
    (Move it with absolute x and y; do not give it a rotation and then move it.)"""
    k = -1 if down else 1
    i = f' id="{ident}"' if ident else ""
    return (f'<g{i} class="{cls}" transform="translate({x} {y})"><path class="{kind}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" '
            f'd="M0 0 L0 {-34 * k} M0 {-34 * k} L-20 {-62 * k} M0 {-34 * k} L20 {-62 * k}"/></g>')
