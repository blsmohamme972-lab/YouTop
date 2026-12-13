from sb import *
from atlas import *
from parts import plaque

VLAD = "M480 330 C600 360 690 480 672 640"
NEW = "M700 110 C800 320 770 620 660 760"
svg = SVG("-130 30 1090 900", ext() + f"""
  <clipPath id="tc"><path d="{VENT_X}"/></clipPath><g clip-path="url(#tc)"><path id="tl" d="M600 660 C680 670 740 640 790 600 L820 900 L540 900 C580 820 596 740 600 660 Z" fill="#6C7186"/></g>
  <g id="vg">{tube(VLAD, 17, "ven", cap="round")}</g>
  <g id="vp">{plaque("v1", 560, 372, 9)}{plaque("v2", 640, 450, 9)}{plaque("v3", 676, 550, 9)}</g>
  <g id="new">{tube(NEW, 12, "art", cap="round")}</g>
  <path id="fd" d="M676 560 C676 620 672 700 650 790 C644 820 636 850 628 872" fill="none" stroke="none"/>
  <g id="sc"><path d="M560 440 L660 400 M560 400 L660 440" stroke="#4E545B" stroke-width="9" stroke-linecap="round" fill="none"/><circle cx="548" cy="446" r="13" fill="none" stroke="#4E545B" stroke-width="7"/><circle cx="548" cy="394" r="13" fill="none" stroke="#4E545B" stroke-width="7"/></g>
  {lab("l-o", -112, 110, ["old vein graft", "to the LAD:", "crumbly atheroma"], (560, 372), "", frm=(110, 150))}
  {lab("l-n", 800, 130, ["new arterial", "graft"], (756, 330), "good", frm=(840, 180))}
  {lab("l-x", -112, 720, ["cut or handled:", "debris goes", "downstream"], (660, 780), "bad", frm=(90, 760))}
  {lab("l-k", -112, 720, ["Left in place,", "untouched"], cls="good")}
""")

save(144, "Reoperative coronary surgery", "29.4", [
 Q("The question. When a new arterial graft is placed on a vessel that was previously bypassed with a vein graft, the old vein graft should be which of the following?",
   "New arterial graft on a vessel with an **old vein graft**. The old graft should be:"),
 A("The correct answer is {reveal}C. {state}Left in place.",
   ["Ligated", "Ligated and divided", "Left in place", "Opened for endarterectomy", "Completely excised"], 2,
   "The old vein graft is **left in place**."),
 DIV,
 D("Let the old graft be",
   "{o}The old vein graft still reaches the artery, but it is filled with soft, crumbly atheroma. {n}The new arterial graft is sewn beyond it. {x}Tie the old graft, cut it, open it or remove it, and it is squeezed: debris runs down into the coronary artery, and the muscle is injured. {k}So it is left in place, untouched. The new graft takes over as the old one slowly fails.",
   svg,
   [show("#v1, #v2, #v3", "o", pop=True, stagger=0.2, note="An old vein graft: friable atheroma inside."), show("#l-o", at=0.3),
    drw("#new path", "n", dur=1.4, note="The new arterial graft is placed on the same vessel."), show("#l-n", at=0.5),
    show("#sc", "x", pop=True, note="Ligating, dividing, opening or excising it risks atheroembolism."), hide("#l-o", dur=0.2), flow("#fd", at=0.9, until="k", count=5, dur=1.6, color="#7A6520", r=7), show("#tl", at=1.6, opacity=0.45, dur=0.8), show("#l-x", at=1.0),
    hide("#sc, #l-x", "k", dur=0.3, note="Left in place: no handling, no debris."), hide("#tl", dur=0.6), show("#l-k", at=0.4), to("#vg .body, #vg .hi", at=3.0, stroke="#9AA1B5", dur=1.5), pulse("#new", at=3.2, times=2, scale=1.02)],
   hidden=["#tl", "#v1", "#v2", "#v3", "#sc", "#l-o", "#l-n", "#l-x", "#l-k"]),
 P("The rule",
   "{a}Do not ligate, divide, open or excise an old vein graft that you are replacing with an arterial graft. {b}Handle it as little as possible.",
   [I("a", "No ligation, division, endarterectomy or excision", icon="cross"), I("b", "**Minimal handling** of old vein grafts", icon="check")]),
 R("Take home. {a}An old vein graft is a bag of debris. {answer}Leave it in place.",
   [("a", "Handling it: **atheroembolism**")],
   "C · **Left in place**"),
])
