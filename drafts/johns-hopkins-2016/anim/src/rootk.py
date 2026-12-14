"""rootk: the aortic root cut lengthwise (blood runs upwards, the left ventricle is below), in states that morph into one another, and
the grafts of root surgery: valve-sparing reimplantation and remodelling, a supracoronary graft (plate look, built on atlas.py)."""
from atlas import *
from lax import plume_d

CX, Y1, TOP = 450, 640, 120
# half the annulus, half the sinuses, half the sinotubular junction
RS = {"normal": (78, 128, 84), "aneurysm": (100, 196, 126), "sinus": (80, 190, 92), "tube": (78, 94, 90), "remodel": (78, 120, 92), "supra": (100, 196, 92)}
VB_RK = "60 80 780 860"
RKP = dict(annulus=(CX - 78, Y1), sinus=(CX + 124, Y1 - 120), stj=(CX - 84, Y1 - 232), cusp=(CX + 34, Y1 - 86), lca=(CX + 216, Y1 - 118), rca=(CX - 216, Y1 - 118),
           lvot=(CX, Y1 + 150), asc=(CX, TOP + 90), septum=(CX - 170, Y1 + 150))
_PAPER, _CRIMP, _INK = "#F3F0EA", "#A39C8E", "#25282D"


def cusps_d(state="closed", a=78):
    """The two cusps in the section: "closed", "open", "leak", "prolapse" (as atlas.cusp_d), or "apart": normal cusps that a wide annulus
    (half-width a) has pulled away from each other, so that they no longer meet."""
    if state == "apart": return cusp_d(CX - (a - 78), Y1, 78, "closed")[0], cusp_d(CX + (a - 78), Y1, 78, "closed")[1]
    return cusp_d(CX, Y1, a, state)


def rk_d(state="normal", cusps=None):
    """Path data of every part of aroot() in one state (RS): {selector: d}. cusps: see cusps_d(); by default "apart" in the aneurysm."""
    a, s, j = RS[state]; cx, y1 = CX, Y1
    L, R = cusps_d(cusps or ("apart" if state in ("aneurysm", "supra") else "closed"), a)
    return {"#rk path": root_d(cx, y1, a, s, j, TOP),
            "#rk-s path": f"M{cx - a - 150} {y1 + 250} L{cx - a - 150} {y1 + 60} C{cx - a - 150} {y1 + 20} {cx - a - 60} {y1 + 4} {cx - a} {y1 - 4} L{cx - a + 6} {y1 + 250} Z",
            "#rk-o": f"M{cx - a + 4} {y1 - 6} L{cx + a - 4} {y1 - 6} L{cx + a + 20} {y1 + 250} L{cx - a + 6} {y1 + 250} Z",
            "#rk-m path": f"M{cx + a} {y1} C{cx + a + 6} {y1 + 80} {cx + a + 14} {y1 + 160} {cx + a + 22} {y1 + 240}",
            "#rk-gap": f"M{cx - a + 14} {y1 + 1} L{cx + a - 14} {y1 + 1}",
            "#rk-lc path": f"M{cx + s - 6} {y1 - 130} C{cx + s + 50} {y1 - 140} {cx + s + 90} {y1 - 110} {cx + s + 120} {y1 - 60}",
            "#rk-rc path": f"M{cx - s + 6} {y1 - 130} C{cx - s - 50} {y1 - 140} {cx - s - 90} {y1 - 110} {cx - s - 120} {y1 - 60}",
            "#rk-L path": L, "#rk-R path": R}


def aroot(state="normal", cor=True, p="", cusps=None):
    """The aortic root cut lengthwise: the outflow of the left ventricle below (septum on the left, the anterior mitral leaflet on the
    right), the annulus, the sinuses with both coronary arteries, the sinotubular junction, the ascending aorta. viewBox VB_RK.
    state (RS): "normal"; "aneurysm" (annulus, sinuses and junction wide: the normal cusps are pulled apart); "sinus" (the sinuses alone);
    "tube" (as it lies inside a reimplantation graft); "remodel", "supra" (under those grafts).
    Ids: #rk (wall and lumen) #rk-L #rk-R (cusps) #rk-s (septum) #rk-o (outflow) #rk-m (mitral leaflet) #rk-lc #rk-rc (coronary
    arteries) #rk-jet (a jet of regurgitation into the outflow, hidden). p: drawn over the wall and under the cusps (rk_graft()).
    rk_to() morphs it to another state, rk_beat() opens and closes the cusps. Points: RKP."""
    D = rk_d(state, cusps)
    o = cel(D["#rk-s path"], "muscle", "rk-s", hatch=True) + f'<path id="rk-o" d="{D["#rk-o"]}" fill="{RED}"/>' + leaf("rk-m", D["#rk-m path"], 10)
    if cor: o += artery(D["#rk-lc path"], 16, "art", "rk-lc") + artery(D["#rk-rc path"], 16, "art", "rk-rc")
    o += wall3(D["#rk path"], "art", RED, "rk") + f'<rect class="cap" x="{CX - 210}" y="{TOP - 24}" width="420" height="26" fill="{_PAPER}"/>'
    o += f'<path id="rk-gap" d="{D["#rk-gap"]}" stroke="{RED}" stroke-width="30"/>' + p
    o += f'<path id="rk-jet" d="{plume_d((CX, Y1 - 44), (CX - 6, Y1 + 70), (CX + 10, Y1 + 226), 30)}" fill="#D9584A" opacity="0"/>'
    return o + leaf("rk-L", D["#rk-L path"]) + leaf("rk-R", D["#rk-R path"])


def rk_to(state, cue=None, dur=1.2, cusps=None, note=None, **kw):
    """The steps that take aroot() to another state: rk_to("aneurysm", "d")."""
    from sb import to
    out = [to(sel, cue, attr={"d": d}, dur=dur, **kw) for sel, d in rk_d(state, cusps).items()]
    if note: out[0]["note"] = note
    return out


def rk_beat(state="normal", cue=None, until=None, dur=.42, jet=False, note=None, **kw):
    """The steps that open the cusps in each systole and close them again (to where they stand in `state`). jet=True: #rk-jet shows in
    every diastole (a root that leaks)."""
    from sb import loop, to
    k = dict(kw)
    if until: k["until"] = until
    L, R = cusps_d("open", RS[state][0]); out = [loop("#rk-L path", cue, attr={"d": L}, dur=dur, **k), loop("#rk-R path", cue, attr={"d": R}, dur=dur, **k)]
    if jet: out += [to("#rk-jet", cue, opacity=.8, dur=.01), loop("#rk-jet", cue, opacity=0, dur=dur, **k)]
    if note: out[0]["note"] = note
    return out


def _band(d, kind="graft", w=19):
    li, ba, dk, ol, _ = PAL[kind]
    return (f'<path d="{d}" fill="none" stroke="{ol}" stroke-width="{w + 7}" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{ba}" stroke-width="{w}" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{li}" stroke-width="{w * .28:.1f}" stroke-linejoin="round" transform="translate({-w * .16:.1f} {-w * .1:.1f})"/>')
def _crimp(x, y0, y1, w=19, step=22): return "".join(f'<path d="M{x - w / 2 + 2:.0f} {y} L{x + w / 2 - 2:.0f} {y}" stroke="{_CRIMP}" stroke-width="2.4" opacity=".85"/>' for y in range(int(y0), int(y1), step))
def _sut(x, y, r=17): return f'<path d="M{x - r} {y} L{x + r} {y}" stroke="{_INK}" stroke-width="4.5" stroke-dasharray="5 6" fill="none"/>'


def rk_graft(kind="reimplant", on=False):
    """A Dacron graft over aroot() (pass it as p=), hidden until shown: #rk-g-<kind>. Hide the native wall #rk with it and take the
    root to the state under it with rk_to().
    "reimplant" (David): a straight tube that reaches BELOW the annulus, the valve sewn inside it (state "tube");
    "remodel" (Yacoub): tongues sewn to the remnants of the sinuses, ABOVE the annulus, which stays free: #rk-arrows (hidden) show it
    widening (state "remodel");
    "supra": a tube from the sinotubular junction up; the native root stays (state "supra" or "normal")."""
    cx, y1 = CX, Y1; W = 92; cap = f'<rect x="{cx - 210}" y="{TOP - 24}" width="420" height="26" fill="{_PAPER}"/>'
    if kind == "reimplant":
        d = f"M{cx - W} {y1 + 34} L{cx - W} {TOP} L{cx + W} {TOP} L{cx + W} {y1 + 34}"
        body = (f'<path d="M{cx - W} {y1 - 4} L{cx - W} {TOP} L{cx + W} {TOP} L{cx + W} {y1 - 4} Z" fill="{RED}"/>' + _band(d) + _crimp(cx - W, TOP + 22, y1 + 22) + _crimp(cx + W, TOP + 22, y1 + 22)
                + _sut(cx - W, y1 + 30) + _sut(cx + W, y1 + 30))
    elif kind == "remodel":
        b = y1 - 46
        d = f"M{cx - 98} {b} C{cx - 126} {y1 - 96} {cx - 120} {y1 - 184} {cx - W} {y1 - 234} L{cx - W} {TOP} L{cx + W} {TOP} L{cx + W} {y1 - 234} C{cx + 120} {y1 - 184} {cx + 126} {y1 - 96} {cx + 98} {b}"
        st = lambda g: f"M{cx + g * 78} {y1} C{cx + g * 92} {y1 - 14} {cx + g * 99} {y1 - 30} {cx + g * 98} {b}"
        body = (f'<path d="{d} L{cx + 78} {y1} L{cx - 78} {y1} Z" fill="{RED}"/>' + _band(st(-1), "art") + _band(st(1), "art") + _band(d) + _crimp(cx - W, TOP + 22, y1 - 240) + _crimp(cx + W, TOP + 22, y1 - 240)
                + _sut(cx - 98, b) + _sut(cx + 98, b))
        body += (f'<g id="rk-arrows" opacity="0" fill="none" stroke="#D63C20" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">'
                 f'<path d="M{cx - 112} {y1 - 12} L{cx - 160} {y1 - 12} M{cx - 144} {y1 - 28} L{cx - 160} {y1 - 12} L{cx - 144} {y1 + 4}"/><path d="M{cx + 112} {y1 - 12} L{cx + 160} {y1 - 12} M{cx + 144} {y1 - 28} L{cx + 160} {y1 - 12} L{cx + 144} {y1 + 4}"/></g>')
    else:
        b = y1 - 238
        d = f"M{cx - W} {b} L{cx - W} {TOP} L{cx + W} {TOP} L{cx + W} {b}"
        body = f'<path d="{d} Z" fill="{RED}"/>' + _band(d) + _crimp(cx - W, TOP + 22, b - 8) + _crimp(cx + W, TOP + 22, b - 8) + _sut(cx - W, b) + _sut(cx + W, b)
    return f'<g id="rk-g-{kind}" opacity="{1 if on else 0}">' + body + cap + '</g>'


def bare(svg):
    """aroot() with its native wall hidden from the start (when a graft stands in its place)."""
    return svg.replace('<g id="rk">', '<g id="rk" opacity="0">')
_hide = bare
SHEET = [("aroot()", lambda: aroot(), VB_RK), ("aneurysm", lambda: aroot("aneurysm").replace('id="rk-jet" ', 'id="rk-jet" style="opacity:.8" '), VB_RK),
         ("reimplantation", lambda: _hide(aroot("tube", p=rk_graft("reimplant", on=True))), VB_RK), ("remodelling", lambda: _hide(aroot("remodel", p=rk_graft("remodel", on=True))).replace('id="rk-arrows" opacity="0"', 'id="rk-arrows"'), VB_RK),
         ("supracoronary graft", lambda: aroot("supra", p=rk_graft("supra", on=True)), VB_RK)]
