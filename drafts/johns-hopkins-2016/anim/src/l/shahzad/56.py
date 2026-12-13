from sb import *
from atlas import *

svg = SVG("-60 40 1080 880", coarct() + f"""
  <ellipse id="pse" cx="790" cy="470" rx="56" ry="74" fill="#C0392B" stroke="#8C2B21" stroke-width="5"/>
  <path id="tear" d="M700 452 L780 446" stroke="#25282D" stroke-width="8" stroke-linecap="round"/>
  <g id="mv"><path d="M240 640 L100 640 M120 620 L100 640 L120 660" stroke="#25282D" stroke-width="7" fill="none" stroke-linecap="round"/><text class="s" x="-40" y="570">heart and arch</text><text class="s" x="-40" y="602">swing on</text></g>
  <g id="fix"><path d="M770 640 L830 640 M770 720 L830 720 M770 800 L830 800" stroke="#25282D" stroke-width="6"/><text class="s" x="850" y="730">held fast</text></g>
  {lab("l-t", 820, 300, ["the isthmus,", "just past the left", "subclavian"], (760, 450), "bad", frm=(816, 310))}
  {lab("l-p", 820, 300, ["contained", "rupture"], (790, 470), "hl", frm=(816, 310))}
  {lab("l-n", -40, 120, ["isthmus: 54-64%", "ascending: ~10%"], cls="", lh=34)}
""")

save(56, "Traumatic aortic injury", "56", [
 Q("The question. A builder falls ten metres. C T shows a pseudoaneurysm of the thoracic aorta, a mediastinal haematoma, and free fluid in the abdomen. Which statement about traumatic aortic transection is correct?",
   "A fall from 10 m, an aortic pseudoaneurysm, free abdominal fluid. Which is correct?", facts=["Fall from 10 m", "Pseudoaneurysm, mediastinal haematoma", "Free fluid in the abdomen"]),
 A("The correct answer is {reveal}B. {state}Most deceleration injuries of the aorta occur just distal to the left subclavian artery.",
   ["Emergency aortic repair must come before any other surgery", "Most deceleration injuries occur just distal to the left subclavian artery", "Stent grafts have no place",
    "Graft interposition is the only recommended approach", "Distal perfusion does not change the paraplegia rate"], 1,
   "Deceleration tears the aorta at the **isthmus**."),
 DIV,
 D("Where it tears",
   "{m}In a sudden stop, the heart and the arch swing on, while the descending aorta is held fast. {t}The aorta tears where the two meet: the isthmus, just past the left subclavian artery. {p}Those who reach hospital alive have a contained tear: a pseudoaneurysm. {n}This site accounts for over half of these injuries; the ascending aorta, about ten percent.",
   svg,
   [show("#mv", "m", dur=0.6, note="Deceleration: the mobile arch moves on the fixed descending aorta."), show("#fix", at=0.6, dur=0.6), hide("#co", at=0.0, dur=0.1),
    drw("#tear", "t", dur=0.6, note="The isthmus, distal to the left subclavian artery."), show("#l-t", at=0.4),
    show("#pse", "p", pop=True, note="Survivors to hospital: a contained rupture, pseudoaneurysm."), hide("#tear", at=0.6, dur=0.3), hide("#l-t", dur=0.2), show("#l-p", at=0.4),
    show("#l-n", "n", note="Proximal descending aorta 54-64%; ascending about 10%.")],
   hidden=["#pse", "#tear", "#mv", "#fix", "#l-t", "#l-p", "#l-n"]),
 WN("Why not the others? {a}A contained tear can wait while the abdomen bleeds. {c}Stent grafts are now widely used. {d}Interposition is not the only way. {e}And distal perfusion lowers the risk of paraplegia.",
    [W("a", "A · aorta first, always", "abdominal **bleeding** first"), W("c", "C · no place for stents", "stents **have** a place"), W("d", "D · only interposition", "**not** the only way"), W("e", "E · perfusion no help", "it **lowers** paraplegia")]),
 R("Take home. {a}The mobile arch pulls on the fixed descending aorta. {answer}Most deceleration injuries occur just distal to the left subclavian artery.",
   [("a", "Deceleration: **isthmus** tear")],
   "B · **Just distal to the left subclavian**"),
])
