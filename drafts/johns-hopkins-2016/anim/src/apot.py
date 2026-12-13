"""A ventricular action potential in four drawable parts, on axes; ions crossing a strip of membrane below."""
from atlas import lab
from parts import axes
P4 = "M140 600 L300 600"
P0 = "M300 600 L318 250"
P2 = "M318 250 L350 290 C420 300 500 310 560 340"
P3 = "M560 340 C610 420 640 560 690 600 L860 600"
P2L = "M318 250 L350 290 C460 300 600 312 700 350"   # class 3: a longer plateau
P3L = "M700 350 C750 430 780 560 830 600 L860 600"
P0S = "M300 600 L350 250"                            # class 1: a slower upstroke
def ap(long=False):
    s = axes(120, 640, 900, 200, "time", "mV", "ax")
    s += f'<path id="p4" d="{P4}" fill="none" stroke="#565A61" stroke-width="6"/>'
    s += f'<path id="p0" d="{P0}" fill="none" stroke="#C0392B" stroke-width="6"/>'
    s += f'<path id="p2" d="{P2}" fill="none" stroke="#2D6CB0" stroke-width="6"/>'
    s += f'<path id="p3" d="{P3}" fill="none" stroke="#2F7D5B" stroke-width="6"/>'
    return s
def ion(ident, x, y, text, color, down=True):
    a = f"M{x} {y} L{x} {y + 130}" if down else f"M{x} {y + 130} L{x} {y}"
    tip = (x, y + 130) if down else (x, y)
    s = -1 if down else 1
    head = f"M{tip[0] - 14} {tip[1] + 18 * s} L{tip[0]} {tip[1]} L{tip[0] + 14} {tip[1] + 18 * s}"
    return (f'<g id="{ident}"><path d="{a}" stroke="{color}" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="{head}" fill="none" stroke="{color}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="{x + 24}" y="{y + 56}" style="fill:{color};font-size:30px;font-weight:700">{text}</text></g>')
MEMB = '<g id="memb"><rect x="140" y="790" width="760" height="40" rx="8" fill="#F2D7C4" stroke="#C99A7C" stroke-width="3"/><text class="s" x="920" y="776">outside</text><text class="s" x="920" y="870">inside</text></g>'
