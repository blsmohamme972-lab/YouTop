"""rightk: what is laid over atlas.heart() (the heart in frontal section) for the right side: a tricuspid jet, a tricuspid prosthesis,
an echo sector. viewBox of heart(): "100 40 820 920"."""
import math
from atlas import *
from lax import plume_d

TV_L, TV_S = (286, 528), (394, 500)          # the tricuspid annulus in heart(): its lateral and its septal end
RP = dict(tv=(338, 548), ann=(340, 512), rv=(390, 660), ra=(270, 400), pa=(530, 300), mv=(640, 480), lv=(610, 640), la=(670, 370), jet=(300, 440))

def tr_jet(ident="tr", w=28, on=True):
    """A jet of tricuspid regurgitation into the right atrium of heart(): #tr (loop its opacity down to .12 with the beat)."""
    return '<path id="%s" d="%s" fill="#4C5FB8" opacity="%s"/>' % (ident, plume_d((338, 562), (324, 500), (282, 404), w), .8 if on else 0)

def _G(u, v):
    L = math.hypot(TV_S[0] - TV_L[0], TV_S[1] - TV_L[1]); ux, uy = (TV_S[0] - TV_L[0]) / L, (TV_S[1] - TV_L[1]) / L
    return (TV_L[0] + ux * u * L - uy * v, TV_L[1] + uy * u * L + ux * v)

def tvp_d(state="open", kind="bio", ident="tvp"):
    """Path data of the two cusps (or discs) of tv_prosthesis(): {selector: d}; states "open" (diastole) and "closed"."""
    f2 = lambda p: f"{p[0]:.0f} {p[1]:.0f}"
    if kind == "mech": K = [(.30, 4), (.36, 32)] if state == "open" else [(.09, 13), (.49, 4)]; f = lambda m: "M" + " L".join(f2(_G(m(u), v)) for u, v in K)
    else: K = [(.12, 4), (.16, 13), (.20, 25), (.215, 36)] if state == "open" else [(.12, 4), (.24, 5), (.42, 12), (.492, 24)]; f = lambda m: "M{} C{} {} {}".format(*[f2(_G(m(u), v)) for u, v in K])
    return {f"#{ident}-a path": f(lambda u: u), f"#{ident}-p path": f(lambda u: 1 - u)}

def tv_prosthesis(kind="bio", on=False, ident="tvp"):
    """A prosthesis in the tricuspid position of heart(), hidden until show("#tvp") (on=True: there from the start); hide the native
    leaflets #tv with it. kind "bio": a sewing ring, two posts, two cusps; "mech": a ring and two discs. Drawn open; close it in each
    systole with loop(selector, attr={"d": tvp_d("closed", kind)[selector]}) for both selectors of tvp_d()."""
    D = tvp_d("open", kind, ident); ti = PAL["tis"]; S = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'; CLOTH, EDGE = "#F3EFE2", "#7A7362"
    o = f'<g id="{ident}" opacity="{1 if on else 0}">'
    if kind == "bio":
        for u0, u1 in ((.12, .17), (.88, .83)):
            a, b = _G(u0, 3), _G(u1, 40); o += "".join(f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" {S} stroke="{c}" stroke-width="{w}"/>' for c, w in ((EDGE, 8), (CLOTH, 4.5)))
    for k in ("a", "p"):
        d = D[f"#{ident}-{k} path"]
        o += f'<g id="{ident}-{k}">' + (f'<path d="{d}" {S} stroke="#2E3138" stroke-width="6"/>' if kind == "mech" else f'<path d="{d}" {S} stroke="{ti[3]}" stroke-width="7"/><path d="{d}" {S} stroke="{ti[0]}" stroke-width="3.6"/>') + '</g>'
    for u in (.03, .97): x, y = _G(u, -1); o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="{CLOTH}" stroke="{EDGE}" stroke-width="3"/>'
    return o + '</g>'

def echo_fan(apex=(572, 912), r=700, half=34, tilt=-14, ident="fan", on=False):
    """The sector of a transthoracic echo from a probe at the apex, laid over heart(): #fan (the sector and its probe; hidden until shown),
    #fan-ray (one scan line inside it: swing it with to("#fan-ray", rotation=..., svgOrigin="<apex>"))."""
    ax, ay = apex; a0, a1 = math.radians(tilt - half), math.radians(tilt + half)
    p0 = (ax + r * math.sin(a0), ay - r * math.cos(a0)); p1 = (ax + r * math.sin(a1), ay - r * math.cos(a1)); m = math.radians(tilt)
    return (f'<g id="{ident}" opacity="{1 if on else 0}"><path d="M{ax} {ay} L{p0[0]:.0f} {p0[1]:.0f} A{r} {r} 0 0 1 {p1[0]:.0f} {p1[1]:.0f} Z" fill="#9CC3E6" fill-opacity=".22" stroke="#2F6FA8" stroke-width="3.5" stroke-dasharray="12 9" stroke-linejoin="round"/>'
            f'<path id="{ident}-ray" d="M{ax} {ay} L{ax + r * math.sin(m):.0f} {ay - r * math.cos(m):.0f}" stroke="#2F6FA8" stroke-width="3" opacity=".7"/>'
            f'<rect x="{ax - 34}" y="{ay - 8}" width="68" height="40" rx="12" fill="#F3EFE2" stroke="#7A7362" stroke-width="3.5" transform="rotate({tilt} {ax} {ay})"/></g>')

VB_R = "100 40 820 920"
SHEET = [("tricuspid jet", lambda: heart() + tr_jet(), VB_R), ("tricuspid bioprosthesis", lambda: heart().replace('<g id="tv">', '<g id="tv" opacity="0">') + tv_prosthesis(on=True), VB_R),
         ("mechanical", lambda: heart().replace('<g id="tv">', '<g id="tv" opacity="0">') + tv_prosthesis("mech", on=True), "200 380 330 370"),
         ("echo sector", lambda: heart() + tr_jet() + echo_fan(on=True), "100 40 820 960")]


PAC = "M252 44 C252 200 258 330 282 430 C300 500 330 560 372 640 C410 700 462 650 486 548 C504 450 514 360 538 300 C552 262 600 244 664 240"
def pa_cath(on=False, d=PAC, ident="pac"):
    """A pulmonary artery (Swan-Ganz) catheter laid over heart(): down the superior vena cava, through the right atrium and the tricuspid valve,
    round the right ventricle and up into the pulmonary artery, its balloon #pac-bal at the tip. #pac (hidden unless on=True);
    with on=True and the balloon hidden, drw("#pac-line, #pac-core") floats it in."""
    return (f'<g id="{ident}" opacity="{1 if on else 0}"><path id="{ident}-line" d="{d}" fill="none" stroke="#7A6520" stroke-width="10" stroke-linecap="round"/><path id="{ident}-core" d="{d}" fill="none" stroke="#F2D97E" stroke-width="6" stroke-linecap="round"/>'
            f'<ellipse id="{ident}-bal" cx="664" cy="240" rx="17" ry="13" fill="#FBEDB5" stroke="#7A6520" stroke-width="3"/></g>')
SHEET += [("heart() + pa_cath", lambda: heart() + pa_cath(True), VB_R)]
