from sb import *
from atlas import *
from propk import *
import avk

W_ = lambda g: round(352 * g / 60)
calc = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#EFE9DA" stroke="#8F8A80" stroke-width="3"/>' for x, y, r in ((392, 360, 22), (600, 350, 20), (650, 440, 18), (350, 480, 20), (500, 640, 22), (560, 610, 14), (450, 300, 14), (440, 600, 16)))
def valve(ident, tx, extra=""):
    return f'<g id="{ident}g"><g transform="translate({tx} 67) scale(.58)">' + avk.valve_top("closed", "stenosis", ident=ident, cor=False) + extra + '</g></g>'
def bar(i, x0, v0, v1, col1):
    tx = x0 + 4 + W_(40)
    return (f'<g id="bar{i}"><rect x="{x0}" y="620" width="360" height="46" rx="10" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/><rect id="g{i}" x="{x0 + 4}" y="624" width="{W_(v0)}" height="38" rx="7" fill="#5563B8"/>'
            f'<path d="M{tx} 608 L{tx} 678" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' + txt(tx, 598, "40") + '</g>'
            + txt(x0, 722, "gradient", anchor="start") + txt(x0 + 360, 722, f"{v0} mmHg", anchor="end", ident=f"t{i}0") + txt(x0 + 360, 722, f"{v1} mmHg", anchor="end", ident=f"t{i}1", style=f"fill:{col1}"))
pic = SVG("0 0 960 740", valve("va", -50, calc) + valve("vb", 430) + bar("a", 60, 31, 46, BAD) + bar("b", 540, 31, 33, INK)
          + txt(240, 108, "truly severe", ident="t-a") + txt(720, 108, "pseudo-severe", ident="t-b") + txt(480, 54, "dobutamine", "big", ident="t-dob"))
REST = lambda i, **k: avk.beat_steps("slit", "stenosis", ident=i, **k)

save(125, "Low-flow, low-gradient aortic stenosis", "125", [
 Q("The question. A breathless man has a small aortic valve area, but a mean gradient of only thirty-one, and an ejection fraction of thirty-five percent. The best test to prove severe stenosis?",
   "Fatigue and dyspnoea. Valve area **0.71 cm²**, mean gradient **31 mmHg**, ejection fraction **35%**.", ask="The best test to establish severe stenosis?"),
 A("The answer is {reveal}C. {state}A low-dose dobutamine stress echocardiogram.",
   ["Cardiac catheterization with simultaneous LV and aortic pressures", "Cardiac MRI adenosine stress test", "Low-dose dobutamine stress transthoracic echocardiogram", "Transesophageal echocardiogram"], 2,
   "A **low-dose dobutamine stress echo**."),
 DIV,
 D("Small opening, weak push",
   "{a}The valve area looks severe, but the gradient does not. {w}With a weak ventricle there are two explanations: {t}a truly stiff valve that cannot open, {p}or a milder valve that is simply not pushed open: pseudo-severe stenosis.",
   pic,
   [*REST("va", dur=.45), *REST("vb", dur=.45),
    pulse("#bara, #barb", "a", times=1, note="Small area, but a gradient of only 31."),
    note("A weak ventricle: two explanations.", "w"),
    show("#t-a", "t"), pulse("#vag", "t", times=1, note="A truly stiff valve that cannot open,"),
    show("#t-b", "p"), pulse("#vbg", "p", times=1, note="or a milder valve, not pushed open.")],
   hidden=["#t-dob", "#ta1", "#tb1"]),
 D("Dobutamine decides",
   "{d}Dobutamine makes the ventricle push harder. {s}A truly severe valve stays small, and the gradient climbs to forty or more. {o}A pseudo-severe valve opens up, and the gradient stays low.",
   pic,
   [*REST("va", dur=.45, until="d"), *REST("vb", dur=.45, until="d"),
    show("#t-dob", "d", note="Dobutamine: the ventricle pushes harder."),
    *REST("va", cue="d", dur=.34), *REST("vb", cue="d", until="o", dur=.34),
    to("#ga", "s", attr={"width": W_(46)}, fill=BAD, dur=1.6), hide("#ta0", "s"), show("#ta1", "s", at=.8, note="Truly severe: small area, gradient over 40."),
    *avk.beat_steps("half", "stenosis", cue="o", ident="vb", dur=.34), to("#gb", "o", attr={"width": W_(33)}, dur=1.2), hide("#tb0", "o"), show("#tb1", "o", at=.6, note="Pseudo-severe: the valve opens up.")]),
 WN("{a}Catheter pressures, {d}or a transoesophageal echo, measure the same low-flow state again. {b}An adenosine MRI looks for ischaemia, not valve severity.",
    [W("a", 0, "The same **low-flow** state again."), W("d", 3, "Better pictures, the **same flow**."), W("b", 1, "Looks for **ischaemia**, not severity.")]),
 R("Take home. {a}Low flow, low gradient: is the stenosis real? {b}Raise the flow and measure again. {answer}Low-dose dobutamine stress echocardiography.",
   [("a", "Low flow, low gradient: **is it real?**"), ("b", "**Raise the flow**, measure again")],
   "**Low-dose dobutamine stress echo**"),
])
