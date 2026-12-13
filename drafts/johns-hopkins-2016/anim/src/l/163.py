from sb import *
from atlas import *

A1 = root_d(450, 640, 78, 150, 106); A2 = root_d(450, 640, 78, 174, 128); A3 = root_d(450, 640, 78, 178, 132)
svg = SVG("-10 80 1030 860", DEFS + root() + f"""
  <path d="M800 300 L800 620" stroke="#8F8A80" stroke-width="10" stroke-linecap="round"/><text class="s" x="812" y="290">cell of the aortic wall</text>
  <path id="rec" d="M840 410 C800 410 800 490 840 490" fill="none" stroke="#8E5C80" stroke-width="14" stroke-linecap="round"/>
  <path id="lig" d="M1000 300 C940 360 880 420 828 450" fill="none" stroke="none"/>
  <path id="sig" d="M790 450 C740 450 700 440 650 420" fill="none" stroke="none"/>
  <g id="arb"><path d="M822 424 L866 450 L822 476 Z" fill="#2D6CB0" stroke="#1B4575" stroke-width="4" stroke-linejoin="round"/></g>
  {lab("l-g", 10, 200, ["Loeys-Dietz:", "the aneurysm", "grows fast"], cls="bad")}
  {lab("l-2", 850, 560, ["angiotensin II", "receptor"], (826, 486), "s", frm=(880, 536), lh=30)}
  {lab("l-t", 660, 700, ["TGF-beta signalling", "weakens the wall"], cls="hl", lh=34)}
  {lab("l-b", 830, 350, ["ARB: receptor", "blocked"], cls="good", lh=34)}
  {lab("l-s", 10, 200, ["Growth", "slows"], cls="good")}
""")

save(163, "Aortic root surgery", "33.3", [
 Q("The question. Which has been shown to reduce aneurysm growth in Loeys-Dietz syndrome?",
   "Which reduces **aneurysm growth** in **Loeys-Dietz** syndrome?"),
 A("The correct answer is {reveal}B. {state}Angiotensin two receptor blockers.",
   ["Doxycycline", "ARB2 inhibitors", "Beta-blockers", "Diuretics", "ACE inhibitors"], 1,
   "**Angiotensin II receptor blockers**, such as losartan."),
 DIV,
 D("Blocking the signal",
   "{g}In Loeys-Dietz syndrome the aorta enlarges quickly, and it can dissect while still small. {a}Angiotensin two lands on its receptor in the aortic wall, {t}and drives the TGF beta signalling that weakens it. {b}A receptor blocker, such as losartan, sits on the receptor. The signal stops there, {s}and the aneurysm grows more slowly.",
   svg,
   [to("#root path", "g", attr={"d": A1}, dur=2.4, ease="none", note="Loeys-Dietz syndrome: fast growth, dissection at small sizes."), to("#rootlc", x=22, dur=2.4), to("#rootrc", x=-22, dur=2.4), show("#l-g", at=0.3),
    flow("#lig", "a", until="b", count=5, dur=1.4, color="#8E5C80", r=9, note="Angiotensin II binds its receptor."), show("#l-2", at=0.4),
    flow("#sig", "t", until="b", count=4, dur=1.2, color="#C98A1B", r=7, note="It drives TGF-beta signalling in the wall."), show("#l-t", at=0.3), to("#root path", attr={"d": A2}, dur=3.0, ease="none"), to("#rootlc", x=46, dur=3.0), to("#rootrc", x=-46, dur=3.0),
    show("#arb", "b", pop=True, note="An angiotensin II receptor blocker (losartan) blocks it at the receptor."), show("#l-b", at=0.3), hide("#l-t", dur=0.3),
    to("#root path", "s", attr={"d": A3}, dur=3.0, ease="none", note="Shown to slow aneurysm growth."), hide("#l-g", dur=0.2), show("#l-s", at=0.3)],
   hidden=["#arb", "#l-g", "#l-2", "#l-t", "#l-b", "#l-s"]),
 P("The other drugs",
   "{a}Beta blockers are widely used, but they are not the book's answer. {b}Doxycycline, diuretics and ACE inhibitors are not either.",
   [I("a", "Beta-blockers: widely used, **not** the answer"), I("b", "Doxycycline, diuretics, ACE inhibitors: **no**", icon="cross")]),
 R("Take home. {a}Block the receptor, and the signal that weakens the wall. {answer}Angiotensin two receptor blockers slow aneurysm growth in Loeys-Dietz syndrome.",
   [("a", "Losartan: blocks the **receptor**")],
   "B · **Angiotensin II receptor blockers**"),
])
