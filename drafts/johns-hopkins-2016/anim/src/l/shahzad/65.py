from sb import *
from atlas import *
from parts import badge

PLT = lambda i, x, y: f'<g id="{i}"><ellipse cx="{x}" cy="{y}" rx="46" ry="26" fill="#EBD3DF" stroke="#8E5C80" stroke-width="4"/><circle cx="{x - 12}" cy="{y - 4}" r="7" fill="#B07A9E"/></g>'
CX = lambda i, x, y: f'<g id="{i}"><rect x="{x - 14}" y="{y - 14}" width="28" height="28" rx="6" fill="#5B6EBA"/><path d="M{x + 14} {y} C{x + 30} {y - 16} {x + 44} {y + 16} {x + 60} {y}" stroke="#2F7D5B" stroke-width="6" fill="none"/></g>'
AB = lambda i, x, y: f'<g id="{i}"><path d="M{x} {y} L{x} {y - 34} M{x} {y - 34} L{x - 18} {y - 60} M{x} {y - 34} L{x + 18} {y - 60}" stroke="#C0392B" stroke-width="8" stroke-linecap="round" fill="none"/></g>'
pts = [(150 + i * 120, 520 + (i % 2) * 70) for i in range(6)]
GY, GH = 300, 360
svg = SVG("40 160 960 720", DEFS + "".join(PLT(f"p{i}", x, y) for i, (x, y) in enumerate(pts)) + "".join(CX(f"c{i}", x - 20, y - 90) for i, (x, y) in enumerate(pts[:4])) + "".join(AB(f"b{i}", x, y - 110) for i, (x, y) in enumerate(pts[:4])) + f"""
  {gauge("gp", 860, GY, 80, GH, "#B07A9E", "platelets", 0.85)}
  {badge("b-h", 60, 220, "heparin + PF4", "#5B6EBA")}{badge("b-g", 540, 220, "give platelets", "#2F7D5B")}
  {lab("l-a", 60, 790, ["antibodies: platelets clump and are used up"], cls="bad")}
  {lab("l-s", 60, 840, ["stop all heparin; use another anticoagulant"], cls="")}
""")

save(65, "Heparin-induced thrombocytopenia", "65", [
 Q("The question. What is the treatment for bleeding caused by heparin-induced thrombocytopenia?",
   "The treatment for **HIT-associated bleeding** is"),
 A("The correct answer is {reveal}C. {state}Platelets.",
   ["Cryoprecipitate", "FFP", "Platelets", "Vitamin K", "Warfarin"], 2,
   "Bleeding from HIT: give **platelets**."),
 DIV,
 D("Platelets used up",
   "{h}Heparin binds platelet factor four. {a}Some patients make antibodies against that complex. The antibodies activate platelets, which clump and are used up: the count falls. {s}Heparin must stop, and another anticoagulant is used, because H I T is mainly a clotting disorder. {g}But if the patient bleeds because the platelets are too few, the treatment is to give platelets.",
   svg,
   [show("#b-h", "h", pop=True, note="Antigen: the heparin-platelet factor 4 complex."), show("#c0, #c1, #c2, #c3", at=0.4, pop=True, stagger=0.2),
    show("#b0, #b1, #b2, #b3", "a", pop=True, stagger=0.2, note="IgG antibodies activate platelets: consumption, thrombocytopenia."), to("#p0, #p1, #p2, #p3, #c0, #c1, #c2, #c3, #b0, #b1, #b2, #b3", at=1.4, opacity=0.15, dur=1.0), to("#gpf", at=1.4, attr=gset(GY, GH, 0.25), dur=1.2), show("#l-a", at=0.8),
    show("#l-s", "s", note="Stop heparin; non-heparin anticoagulant (thrombosis risk)."),
    show("#b-g", "g", pop=True, note="Bleeding from thrombocytopenia: platelet transfusion."), to("#gpf", at=0.6, attr=gset(GY, GH, 0.6), dur=1.2)],
   hidden=["#b-h", "#b-g", "#c0", "#c1", "#c2", "#c3", "#b0", "#b1", "#b2", "#b3", "#l-a", "#l-s"]),
 WN("Why not the others? {a}Cryoprecipitate, plasma and vitamin K replace clotting factors, which are not missing. {e}And warfarin is an anticoagulant.",
    [W("a", "A, B, D · cryo, FFP, vitamin K", "factors are **not** missing"), W("e", "E · warfarin", "an **anticoagulant**")]),
 R("Take home. {a}What is missing is platelets. {answer}H I T-associated bleeding is treated with platelets.",
   [("a", "HIT: **stop heparin**; if bleeding, **platelets**")],
   "C · **Platelets**"),
])
