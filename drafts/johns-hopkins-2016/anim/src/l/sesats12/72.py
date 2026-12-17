from sb import *
from atlas import *
from cabgk import *
from propk import *

extra = (glow(458, 418, 66, 48, "#AEB83C", .6, ident="abs") + beyond("rca", .06)
         + '<g id="cut"><path d="M410.5 429 L431.3 463.2" stroke="#1D2433" stroke-width="7" stroke-linecap="round"/><circle cx="421" cy="446" r="30" fill="none" stroke="#C7392B" stroke-width="5" stroke-dasharray="9 7"/></g>'
         + ischemia("rca", .08))
TIE = '<g id="tie"><path d="M422.7 431.3 L434.1 452.3" stroke="#111" stroke-width="8" stroke-linecap="round"/></g>'
cut = SVG("0 0 1000 950", heart_front() + extra)
tie = SVG("0 0 1000 950", heart_front() + extra + TIE + graft("ao-rca"))

save(72, "Coronary artery cut at a redo root", "72", [
 Q("The question. During a redo root replacement for prosthetic valve endocarditis with a root abscess, a co-dominant right coronary artery is cut two millimetres from its ostium. The best next management?",
   "Redo root replacement for **prosthetic valve endocarditis with a root abscess**. A co-dominant **right coronary artery is transected 2 mm from its ostium**.", ask="The best next management?"),
 A("The answer is {reveal}C. {state}Ligation of the right coronary artery, with a distal bypass using saphenous vein.",
   ["Primary repair of the injured coronary artery", "Interposition grafting using the modified Cabrol technique for coronary reimplantation",
    "Ligation of right coronary artery with distal bypass using saphenous vein", "Ligation of right coronary artery without further intervention"], 2,
   "**Ligate the artery and bypass it** distally with saphenous vein."),
 DIV,
 D("No button left to sew",
   "{c}The artery is cut two millimetres from its origin, {i}in tissue inflamed by the abscess: {b}no healthy button is left to sew. {r}Yet it feeds the right ventricle and part of the inferior wall.",
   cut,
   [cam("#cut", "c", pad=170, dur=1.2), show("#cut", "c", note="Cut 2 mm from its ostium."), show("#by-rca", "c"),
    pulse("#abs", "i", times=2, note="Inflamed, friable tissue round the abscess."), note("No healthy button is left to sew.", "b"),
    cam(None, "r", dur=1.0), show("#isc-rca", "r", note="It feeds the right ventricle and the inferior wall.")]),
 D("Tie it, and graft beyond",
   "{t}So the stump is tied off, {g}and a vein graft is sewn to healthy artery beyond the injury, {a}away from the infection. {f}The right ventricle keeps its flow.",
   tie,
   [show("#tie", "t", note="The stump is tied off."), *sew("ao-rca", "g", note="A vein graft to healthy artery, beyond the injury."),
    pulse("#abs", "a", times=1, note="Away from the infected root."), to("#isc-rca", "f", opacity=0, dur=1.2, note="The right ventricle keeps its flow."), hide("#by-rca", "f")]),
 WN("{a}A primary repair does not hold in friable tissue. {b}A Cabrol interposition graft puts prosthetic material into an infected field. {d}Ligation alone causes infarction.",
    [W("a", 0, "Does **not hold** in friable tissue."), W("b", 1, "**Prosthetic material** in an infected field."), W("d", 3, "**Infarction** of the right ventricle.")]),
 R("Take home. {a}A coronary artery lost at its origin in an infected root is not rebuilt. {b}Tie it, and bypass it with vein. {answer}Ligation with a distal vein bypass.",
   [("a", "Lost at its origin, infected root: **do not rebuild**"), ("b", "**Tie it**, bypass it with vein")],
   "**Ligation and distal vein bypass**"),
])
