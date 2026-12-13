"""Shared drawing for coronary spasm films (186, 187): the outside of the heart with a spasm on the right coronary artery."""
from atlas import *
def ste(x0, y, w, n):
    """ECG with marked ST elevation: each ST segment leaves the S wave high and runs into the T wave (a tombstone)."""
    b = w / n; d = f"M{x0} {y}"
    for i in range(n):
        x = x0 + i * b; X = lambda f: f"{x + f * b:.0f}"
        d += (f" L{X(.14)} {y} Q{X(.18)} {y - 12} {X(.22)} {y} L{X(.28)} {y} L{X(.30)} {y + 10} L{X(.34)} {y - 90} L{X(.38)} {y - 34}"
              f" C{X(.48)} {y - 40} {X(.56)} {y - 62} {X(.64)} {y - 50} C{X(.70)} {y - 40} {X(.74)} {y - 6} {X(.80)} {y} L{X(1)} {y}")
    return d
RINGS = '<g id="sp">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="9" fill="none" stroke="#25282D" stroke-width="7" transform="rotate({a} {x} {y})"/>' for x, y, a in ((372, 556, 40), (360, 574, 45), (350, 594, 55))) + '</g>'
