"""cpbk: the heart-lung machine's physiology for the plate look: the oxygen dissociation curve, a capillary in the heart muscle."""
from atlas import *
from propk import txt, GREY

OC = dict(x=150, y=620, w=720, h=460)

def oc_pt(p, p50=27, x=150, y=620, w=720, h=460):
    """Where the curve of haemoglobin with half-saturation at p50 mmHg passes at an oxygen tension of p mmHg."""
    s = p ** 2.7 / (p50 ** 2.7 + p ** 2.7) if p > 0 else 0.0
    return (x + w * p / 100.0, y - h * s)

def oc_d(p50=27): return "M" + " L".join("%.1f %.1f" % oc_pt(p, p50) for p in range(0, 101, 2))

def o2curve(ident="oc", p50=27, tissue=30):
    """The oxygen dissociation curve on its axes (tension 0 to 100 mmHg across, saturation 0 to 100% up). viewBox about "40 60 920 700".
    Ids: #oc-curve (one path: to("#oc-curve", attr={"d": oc_d(9)}) moves it to the left, as cold does), #oc-tis (a dashed line at the
    tension of the tissue), #oc-dot (a ring on the curve there: to(attr={"cy": oc_pt(30, 9)[1]})), #oc-rel (a green bar from full
    saturation down to the ring: what haemoglobin gives up; to(attr={"d": oc_rel(9)}))."""
    x, y, w, h = OC["x"], OC["y"], OC["w"], OC["h"]; tx, ty = oc_pt(tissue, p50)
    o = f'<path d="M{x} {y - h - 30} L{x} {y} L{x + w + 20} {y}" fill="none" stroke="{GREY}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    for p in (0, 20, 40, 60, 80, 100): o += f'<path d="M{x + w * p / 100:.0f} {y} l0 14" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>' + txt(x + w * p / 100, y + 52, str(p), cls="s")
    for sat in (50, 100): o += f'<path d="M{x} {y - h * sat / 100:.0f} l-14 0" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>' + txt(x - 24, y - h * sat / 100 + 11, f"{sat}%", cls="s", anchor="end")
    o += f'<path d="M{x} {y - h} L{x + w} {y - h}" stroke="{GREY}" stroke-width="2" stroke-dasharray="4 10" opacity=".5"/>'
    o += f'<path id="{ident}-tis" d="M{tx:.0f} {y} L{tx:.0f} {y - h}" stroke="#5563B8" stroke-width="5" stroke-dasharray="10 10" fill="none"/>'
    o += f'<path id="{ident}-rel" d="{oc_rel(p50, tissue)}" stroke="#2E7D66" stroke-width="18" stroke-linecap="butt" fill="none"/>'
    o += f'<path id="{ident}-curve" d="{oc_d(p50)}" fill="none" stroke="#D63C20" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
    return o + f'<circle id="{ident}-dot" cx="{tx:.0f}" cy="{ty:.0f}" r="17" fill="#FBF9F4" stroke="#25282D" stroke-width="7"/>'

def oc_rel(p50=27, tissue=30):
    tx, ty = oc_pt(tissue, p50); return f"M{tx:.0f} {OC['y'] - OC['h']} L{tx:.0f} {ty:.0f}"

VB_OC = "40 60 920 700"


def capillary(ident="cap"):
    """A capillary running through heart muscle, cut lengthwise: plasma, red cells that carry oxygen on their haemoglobin (white dots on
    each cell), oxygen dissolved in the plasma (blue dots). viewBox VB_CAP; the band above y 120 is left empty for a legend.
    Ids: #cap-cells (the row of red cells: to("#cap-cells", x=220, dur=5, ease="none", repeat=8) runs them past: 220 is one spacing),
    #cap-dis (the dissolved oxygen standing in the plasma), #cap-mus (the muscle below); flow paths #f-cap-1 ... #f-cap-4 from the
    plasma down into the muscle."""
    c = "cap-clip"
    o = cel("M40 128 L960 128 L960 176 L40 176 Z", "muscle", ident + "-mus0", hatch=True) + cel("M40 424 L960 424 L960 800 L40 800 Z", "muscle", ident + "-mus", hatch=True)
    o += f'<defs><clipPath id="{c}"><rect x="40" y="184" width="920" height="232"/></clipPath></defs><rect x="40" y="180" width="920" height="240" fill="#F6E3BC"/>'
    o += '<path d="M40 180 L960 180 M40 420 L960 420" stroke="#B03D31" stroke-width="9" fill="none"/>'
    cells = ""
    for k in range(-1, 6):
        x, y = 70 + 220 * k, (280 if k % 2 else 322)
        cells += (f'<ellipse cx="{x}" cy="{y}" rx="66" ry="42" fill="#D9584A" stroke="#8C2B21" stroke-width="4"/><ellipse cx="{x}" cy="{y}" rx="32" ry="17" fill="#C2463A"/>'
                  + "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="10" fill="#FFFFFF" stroke="#2D6CB0" stroke-width="3.5"/>' for dx, dy in ((-40, -14), (38, -18), (-34, 18), (42, 14))))
    o += f'<g clip-path="url(#{c})"><g id="{ident}-cells">{cells}</g></g>'
    o += f'<g id="{ident}-dis">' + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#BFE0FF" stroke="#2D6CB0" stroke-width="3"/>' for x, y in ((150, 214), (300, 396), (372, 222), (520, 390), (600, 212), (746, 392), (838, 218), (916, 384), (86, 388))) + '</g>'
    for i, d in enumerate(("M210 330 C216 430 232 540 256 690", "M420 250 C430 410 446 540 470 716", "M640 340 C640 450 660 560 678 680", "M830 270 C836 410 846 560 862 730"), 1): o += f'<path id="f-{ident}-{i}" d="{d}" fill="none" stroke="none"/>'
    return o

VB_CAP = "40 40 920 760"
SHEET = [("o2curve()", lambda: o2curve(), VB_OC), ("capillary()", lambda: capillary(), VB_CAP)]
