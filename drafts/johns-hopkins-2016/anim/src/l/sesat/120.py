from sb import *
from atlas import *
from propk import *
import avk, math

CX, CY = 700, 390
u = lambda a: (math.cos(math.radians(a)), math.sin(math.radians(a)))
def arc(c, R, a0, a1, n):
    out = ""; th = (a1 - a0) / n; k = 4 / 3 * math.tan(math.radians(th) / 4) * R
    for i in range(n):
        b0, b1 = a0 + th * i, a0 + th * (i + 1); c0, c1 = u(b0), u(b1)
        p0 = (c[0] + R * c0[0], c[1] + R * c0[1]); p1 = (c[0] + R * c1[0], c[1] + R * c1[1])
        out += f" C{p0[0] - k * c0[1]:.1f} {p0[1] + k * c0[0]:.1f} {p1[0] + k * c1[1]:.1f} {p1[1] - k * c1[0]:.1f} {p1[0]:.1f} {p1[1]:.1f}"
    return out
def leaflet(R, g, rho, a0):
    c0, c1 = u(a0), u(a0 + 120); p0 = (CX + R * c0[0], CY + R * c0[1]); tip = (CX + g * u(a0 + 60)[0], CY + g * u(a0 + 60)[1])
    q0 = (CX + rho * c0[0], CY + rho * c0[1]); q1 = (CX + rho * c1[0], CY + rho * c1[1])
    return f"M{p0[0]:.1f} {p0[1]:.1f}" + arc((CX, CY), R, a0, a0 + 120, 2) + f" Q{q1[0]:.1f} {q1[1]:.1f} {tip[0]:.1f} {tip[1]:.1f} Q{q0[0]:.1f} {q0[1]:.1f} {p0[0]:.1f} {p0[1]:.1f} Z"
def tv_d(R, g, rho): return {"#tvl": ring(CX, CY, R - 3), "#tl0": leaflet(R, g, rho, 100), "#tl1": leaflet(R, g, rho, 220), "#tl2": leaflet(R, g, rho, 340), "#tva": ring(CX, CY, R)}
def tv(R, g, rho):
    T = tv_d(R, g, rho)
    return (f'<path id="tvl" d="{T["#tvl"]}" fill="#4A1C20"/>' + "".join(f'<path id="tl{i}" d="{T[f"#tl{i}"]}" fill="#F3D9CF" stroke="#A9574A" stroke-width="4" stroke-linejoin="round"/>' for i in range(3))
            + f'<path id="tva" d="{T["#tva"]}" fill="none" stroke="#C97F73" stroke-width="16"/>')
RB = f"M{CX + 166 * u(115)[0]:.1f} {CY + 166 * u(115)[1]:.1f}" + arc((CX, CY), 166, 115, 385, 4)
ringb = (f'<g id="ringb"><path d="{RB}" fill="none" stroke="#7A7362" stroke-width="26" stroke-linecap="round"/><path d="{RB}" fill="none" stroke="#F3EFE2" stroke-width="18" stroke-linecap="round"/>'
         f'<path d="{RB}" fill="none" stroke="#3A3D42" stroke-width="3" stroke-dasharray="4 12"/></g>')
dim = (f'<g id="dim"><path d="M510 160 L890 160 M510 142 L510 178 M890 142 L890 178" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' + txt(700, 138, "42 mm", "big") + '</g>')
calc = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#EFE9DA" stroke="#8F8A80" stroke-width="3"/>' for x, y, r in ((392, 360, 22), (600, 350, 20), (650, 440, 18), (350, 480, 20), (500, 640, 22), (560, 610, 14), (450, 300, 14), (440, 600, 16)))
avg = '<g id="avg"><g transform="translate(-10 155) scale(.52)">' + avk.valve_top("closed", "stenosis", cor=False) + calc + '</g></g>'
bio = ('<g id="bio"><circle cx="250" cy="399" r="150" fill="#FBF9F4" stroke="#8F8A80" stroke-width="16"/><circle cx="250" cy="399" r="126" fill="#F3DDC8" stroke="#B08A64" stroke-width="4"/>'
       '<path id="bioo" d="M250 329 C292 374 306 414 311 434 C276 446 224 446 189 434 C194 414 208 374 250 329 Z" fill="#4A1C20"/>'
       + "".join(f'<path d="M250 399 L{250 + 126 * c:.0f} {399 + 126 * s:.0f}" stroke="#8C6A48" stroke-width="5"/><circle cx="{250 + 132 * c:.0f}" cy="{399 + 132 * s:.0f}" r="13" fill="#FBF9F4" stroke="#8F8A80" stroke-width="4"/>'
                 for c, s in ((0, -1), (.866, .5), (-.866, .5))) + '</g>')
pic = SVG("0 80 960 650", avg + bio + tv(190, 42, 74) + ringb + dim + txt(250, 690, "aortic valve", "big") + txt(700, 690, "tricuspid valve", "big"))

save(120, "Aortic stenosis with a stretched tricuspid annulus", "120", [
 Q("The question. A woman with severe symptomatic aortic stenosis at low surgical risk also has moderate tricuspid regurgitation, with an annulus of forty-two millimetres. The best treatment?",
   "Severe aortic stenosis, mean gradient 57 mmHg, surgical risk 3%. **Moderate tricuspid regurgitation**, enlarged right ventricle, **annulus 42 mm**. Normal pulmonary pressures.", ask="The best treatment?"),
 A("The answer is {reveal}B. {state}Aortic valve replacement, with tricuspid annuloplasty.",
   ["Surgical aortic valve replacement alone", "Surgical aortic valve replacement with tricuspid annuloplasty", "Surgical aortic valve replacement with tricuspid valve replacement", "Transcatheter aortic valve replacement"], 1,
   "**AVR** with **tricuspid annuloplasty**."),
 DIV,
 D("Two valves, one operation",
   "{a}The aortic valve is stiff and narrow: at low risk, it is replaced surgically. {t}The tricuspid leaflets are normal, but their annulus has stretched to forty-two millimetres, {g}so they no longer meet. {p}Left alone it keeps widening, and a later operation is dangerous.",
   pic,
   [*avk.beat_steps("slit", "stenosis", dur=.42),
    pulse("#avg", "a", times=1, note="Aortic valve: stiff and narrow. Replace it."),
    pulse("#tva", "t", times=2), show("#dim", "t", note="Tricuspid: normal leaflets, annulus 42 mm."),
    note("The leaflets no longer meet.", "g"),
    to("#dim", "p", opacity=0, dur=.4), *[to(sel, "p", attr={"d": d}, dur=2.2) for sel, d in tv_d(204, 58, 90).items()], note("Left alone, the annulus keeps widening.", "p")],
   hidden=["#bio", "#ringb"]),
 D("Replace one, repair the other",
   "{v}So the aortic valve is replaced, {r}and a ring draws the tricuspid annulus back to size. {c}The leaflets meet again.",
   pic,
   [*avk.beat_steps("slit", "stenosis", dur=.42, until="v"),
    to("#avg", "v", opacity=0, dur=.6), show("#bio", "v", at=.4, note="The aortic valve is replaced,"), loop("#bioo", "v", scale=.2, svgOrigin="250 399", dur=.42, at=1.0),
    drw("#ringb path", "r", dur=1.6), *[to(sel, "r", attr={"d": d}, dur=1.8, at=.9) for sel, d in tv_d(150, 3, 14).items()], note("and a ring draws the annulus back to size.", "r"),
    pulse("#tva", "c", times=1, note="The leaflets meet again.")],
   hidden=["#dim"]),
 WN("{a}Replacing the aortic valve alone leaves the annulus to dilate. {c}A tricuspid replacement is not needed for normal leaflets. {d}A transcatheter valve leaves the tricuspid untreated.",
    [W("a", 0, "The annulus goes on **dilating**."), W("c", 2, "Not needed: the leaflets are **normal**."), W("d", 3, "Leaves the tricuspid **untreated**.")]),
 R("Take home. {a}A tricuspid annulus over forty millimetres is repaired during left-sided valve surgery. {answer}Aortic valve replacement with tricuspid annuloplasty.",
   [("a", "Tricuspid annulus **over 40 mm**: repair it now")],
   "**AVR** with **tricuspid annuloplasty**"),
])
