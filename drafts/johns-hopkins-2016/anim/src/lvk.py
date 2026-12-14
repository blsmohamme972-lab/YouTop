"""lvk: the left ventricle cut across (the short axis that echo shows), beating, with walls that can be stunned, starved or scarred."""
import math
from atlas import *

SA = dict(c=(500, 470), R=(300, 280), T=(92, 142))      # centre; outer radius and wall thickness in diastole and in systole
SEG = ["ant", "antlat", "inflat", "inf", "infsep", "antsep"]
KIND = {  # fill, added thickness, share of the normal movement
    "normal": (PAL["mus"][1], 0, 1.0), "stunned": ("#F3D3CB", 30, .12), "hibernating": ("#B58E96", 0, .12), "ischemic": ("#A58DA8", 0, .1), "scar": ("#DDD6C6", -46, -.4)}
def _p(rad, deg): return SA["c"][0] + rad * math.cos(math.radians(deg)), SA["c"][1] + rad * math.sin(math.radians(deg))

def seg_d(i, f=0.0, kind="normal"):
    """Path data of segment i (0 the anterior wall at the top, then clockwise on the screen) at fraction f of systole (0 relaxed, 1 squeezed)."""
    col, ex, amp = KIND[kind]; R = SA["R"][0] + (SA["R"][1] - SA["R"][0]) * f * amp; T = SA["T"][0] + ex + (SA["T"][1] - SA["T"][0]) * f * max(amp, 0); r = R - T
    a0, a1 = 240 + 60 * i, 300 + 60 * i; P = lambda rad, a: "%.1f %.1f" % _p(rad, a)
    return f"M{P(R, a0)} A{R:.1f} {R:.1f} 0 0 1 {P(R, a1)} L{P(r, a1)} A{r:.1f} {r:.1f} 0 0 0 {P(r, a0)} Z"

def short_axis(states=None, rv=True):
    """The left ventricle cut across at mid level, as echo shows it: the anterior wall at the top, the septum and the right ventricle on the
    picture's left, the lateral wall on the right, the inferior wall at the bottom. It lies in x 40-800, y 170-770 (centre 500, 470).
    states: {segment: kind}. Segments (SEG): "ant", "antlat", "inflat", "inf", "infsep", "antsep". Kinds (KIND): "normal"; "stunned" (pale,
    swollen, hardly moving); "hibernating", "ischemic" (dusky, hardly moving); "scar" (thin, pale, bulging out in systole).
    Ids: #sa-<segment> (one path each) #sa-cav (the blood) #sa-rv #sa-pap. sa_beat(states) makes it beat; sa_pt(segment) is a point in
    its wall, for a label; sa_art(segment) lays an artery on its surface; sa_fix() takes a wall back to normal."""
    states = states or {}; cx, cy = SA["c"]; o = ""; mu = PAL["mus"]
    if rv:
        (x0, y0), (x1, y1) = _p(290, 232), _p(290, 128)
        d = f"M{x0:.0f} {y0:.0f} C{cx - 330} {cy - 330} {cx - 480} {cy - 130} {cx - 452} {cy + 40} C{cx - 436} {cy + 210} {cx - 300} {cy + 310} {x1:.0f} {y1:.0f} Z"
        o += f'<g id="sa-rv"><path d="{d}" fill="{PAL["ven"][0]}" stroke="{mu[3]}" stroke-width="42" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{mu[1]}" stroke-width="34" stroke-linejoin="round"/></g>'
    o += f'<circle id="sa-cav" cx="{cx}" cy="{cy}" r="{SA["R"][0] - 30}" fill="#F7D9D2"/>'
    o += '<g id="sa-pap">' + "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="38" fill="{mu[2]}" stroke="{mu[3]}" stroke-width="3"/>' for x, y in (_p(176, 20), _p(176, 118))) + '</g>'
    for i, n in enumerate(SEG):
        k = states.get(n, "normal"); o += f'<path id="sa-{n}" d="{seg_d(i, 0, k)}" fill="{KIND[k][0]}" stroke="{mu[3]}" stroke-width="4" stroke-linejoin="round"/>'
    return o

def sa_pt(name, rad=None):
    """A point in the wall of a segment (rad: its distance from the centre)."""
    x, y = _p(rad or SA["R"][0] - SA["T"][0] / 2, 270 + 60 * SEG.index(name)); return round(x), round(y)

def sa_art(name, graft=False):
    """A coronary artery on the surface of a segment (#sa-art-<segment>) with its flow path #f-sa-<segment>; graft=True: a vein graft
    reaches it from the upper right (#sa-graft-<segment>) and the flow runs through the graft first."""
    i = SEG.index(name); a0, a1 = 248 + 60 * i, 292 + 60 * i; R = SA["R"][0] + 24; (x0, y0), (x1, y1) = _p(R, a0), _p(R, a1)
    d = f"M{x0:.0f} {y0:.0f} A{R} {R} 0 0 1 {x1:.0f} {y1:.0f}"; g = f"M{x0 + 150:.0f} {y0 - 130:.0f} C{x0 + 130:.0f} {y0 - 60:.0f} {x0 + 60:.0f} {y0 - 40:.0f} {x0:.0f} {y0:.0f}"
    o = (f'<g id="sa-graft-{name}">' + tube(g, 18, "ven") + '</g>' if graft else "") + f'<g id="sa-art-{name}">' + artery(d, 9) + '</g>'
    return o + f'<path id="f-sa-{name}" d="{(g + " " + d[d.index("A"):]) if graft else d}" fill="none" stroke="none"/>'

def sa_beat(states=None, cue=None, until=None, dur=.42, only=None, kind=None, **kw):
    """The steps that make short_axis(states) beat, from a cue (or the start) until another (or the end). only: these segments;
    kind: move them as this kind (after sa_fix)."""
    from sb import loop
    states = states or {}; k = dict(kw)
    if until: k["until"] = until
    note = k.pop("note", None)      # a note belongs to one step only
    out = [loop(f"#sa-{n}", cue, attr={"d": seg_d(i, 1, kind or states.get(n, "normal"))}, dur=dur, **k) for i, n in enumerate(SEG) if not only or n in only]
    if note and out: out[0]["note"] = note
    return out

def sa_fix(names, cue=None, dur=1.8, kind="normal", **kw):
    """The steps that turn the walls named into another kind (a stunned wall that recovers: its swelling and its colour go)."""
    from sb import to
    return [to(f"#sa-{n}", cue, attr={"d": seg_d(SEG.index(n), 0, kind)}, fill=KIND[kind][0], dur=dur, **kw) for n in names]

SHEET = [("short_axis()", lambda: short_axis(), "20 110 960 720"),
         ("stunned lateral wall, with its graft", lambda: short_axis({"antlat": "stunned", "inflat": "stunned"}) + sa_art("antlat", True), "20 60 960 770"),
         ("inferior scar, ischaemic anterior wall", lambda: short_axis({"inf": "scar", "ant": "ischemic", "antsep": "hibernating"}), "20 110 960 720")]
