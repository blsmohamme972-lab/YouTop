from sb import *
from atlas import *
from propk import *
import ecgk, parts

EX, EY, EW, EH = 40, 40, 920, 200
E = lambda kind: ecgk.ecg(kind, EX, EY + .62 * EH, EW, 4.0)
HI = "M160 628 C260 618 330 380 480 370 C600 362 700 560 860 606"
LO = "M160 628 C260 624 330 570 480 562 C600 556 700 606 860 620"
X = lambda d: 160 + 140 * d
axis = (f'<path d="M60 640 L900 640" stroke="{GREY}" stroke-width="7" stroke-linecap="round" fill="none"/>'
        + "".join(f'<path d="M{X(d)} 626 L{X(d)} 654" stroke="{GREY}" stroke-width="6" stroke-linecap="round"/>' for d in range(6))
        + txt(X(0), 694, "surgery") + "".join(txt(X(d), 694, str(d)) for d in range(1, 6)) + txt(900, 740, "days after surgery", anchor="end"))
dl = lambda i, x: f'<path id="{i}" d="M{x} 318 L{x} 628" fill="none" stroke="{GREY}" stroke-width="4" stroke-dasharray="8 9"/>'
strk = ('<g id="strk"><g transform="translate(40 290) scale(.26)">' + vol(parts.BRAIN, "atr", "brn", lx=.35, ly=.25) + '<circle cx="560" cy="360" r="62" fill="#4A1C20"/></g>' + txt(174, 500, "stroke") + '</g>')
def pic(kind, curve):
    o = ecgk.strip(kind, "ecg", EX, EY, EW, EH, secs=4.0)
    o += axis + f'<path id="risk" d="{curve}" fill="none" stroke="{BAD}" stroke-width="8" stroke-linecap="round"/>'
    o += '<g id="t-risk">' + txt(640, 352, "risk of atrial", anchor="start") + txt(640, 392, "fibrillation", anchor="start") + '</g>'
    o += f'<circle id="mk" cx="160" cy="640" r="14" fill="{INK}"/>' + strk
    o += dl("dlA", 100) + dl("dlB", 300) + pill("pa", 100, 290, "cap", "ven", "neu", s=1.1) + pill("pb", 300, 290, "cap", "ven", "neu", s=1.1) + txt(378, 302, "oral beta-blocker", anchor="start", ident="t-bb")
    o += '<g id="t-alt">' + txt(900, 452, "alternative:", anchor="end") + txt(900, 492, "amiodarone", anchor="end") + '</g>'
    return SVG("0 20 960 740", o)
d1, d2 = pic("sinus", HI), pic("af", HI)

save(115, "Preventing atrial fibrillation after heart surgery", "115", [
 Q("The question. A woman awaiting bypass grafting fears atrial fibrillation after surgery: her sister had a stroke from it. The best way to prevent postoperative atrial fibrillation?",
   "Planned CABG. Her sister had a **stroke from atrial fibrillation** after cardiac surgery. The best way to **prevent postoperative AF**?", ask="The best prevention?"),
 A("The answer is {reveal}C. {state}Oral beta-blockers, before and after the operation.",
   ["Digoxin", "Left atrial appendage ligation", "Oral beta-blockers", "Pulmonary vein isolation"], 2,
   "**Oral beta-blockers**, before and after."),
 DIV,
 D("The commonest arrhythmia after heart surgery",
   "{c}Atrial fibrillation is the commonest arrhythmia after heart surgery. {p}It peaks on the second and third day, as surgical stress and adrenaline act on the atria, {s}and it raises the risk of stroke.",
   d1,
   [drw("#risk", "c", dur=2.4, note="The commonest arrhythmia after surgery."),
    to("#mk", "p", x=350, dur=1.6), to("#ecg", "p", attr={"d": E("af")}, dur=1.2, at=1.0, note="It peaks on days two and three."),
    show("#strk", "s", note="And it raises the risk of stroke.")],
   hidden=["#dlA", "#dlB", "#pa", "#pb", "#t-bb", "#t-alt"]),
 D("Blunt the adrenaline",
   "{b}A beta-blocker, taken by mouth before the operation {r}and restarted early afterwards, shields the atria from that surge. {l}The peak flattens, and sinus rhythm holds. {m}If it cannot be given, amiodarone is the alternative.",
   d2,
   [show("#pa", "b"), show("#dlA", "b"), show("#t-bb", "b", note="A beta-blocker by mouth, before surgery,"),
    show("#pb", "r"), show("#dlB", "r", note="restarted early afterwards."),
    to("#risk", "l", attr={"d": LO}, dur=1.8), to("#ecg", "l", attr={"d": E("sinus")}, dur=1.4, at=.6, note="The peak flattens; sinus rhythm holds."),
    show("#t-alt", "m", note="If it cannot be given: amiodarone.")],
   hidden=["#mk", "#strk"]),
 WN("{a}Digoxin does not prevent it. {b}Closing the appendage aims at stroke, not at the rhythm. {d}Pulmonary vein isolation treats fibrillation that already exists.",
    [W("a", 0, "Does **not prevent** it."), W("b", 1, "Aims at **stroke**, not the rhythm."), W("d", 3, "Treats fibrillation that **already exists**.")]),
 R("Take home. {a}Atrial fibrillation peaks two to three days after surgery. {b}Blunt the adrenergic surge. {answer}Oral beta-blockers.",
   [("a", "AF peaks on **days 2 to 3**"), ("b", "Blunt the **adrenergic surge**")],
   "**Oral beta-blockers**"),
])
