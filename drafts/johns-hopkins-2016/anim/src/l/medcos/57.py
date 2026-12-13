from sb import *
from atlas import *
from parts import badge, LIMA

svg = SVG("-60 30 1420 900", ext() + f"""
  <g id="lima">{tube(LIMA, 14, "art", cap="round")}</g>
  <path id="fl" d="{LIMA}" fill="none" stroke="none"/>
  <g id="clp"><path d="M690 200 L760 180" stroke="#4E545B" stroke-width="16" stroke-linecap="round"/><path d="M690 200 L760 180" stroke="#CBD0D5" stroke-width="8" stroke-linecap="round"/></g>
  {lab("l-l", 910, 160, ["a patent mammary graft", "to the LAD protects the", "left ventricle"], (720, 360), "good")}
  {lab("l-c", 910, 420, ["a light clamp on it", "during cardioplegia:", "no warm washout"], (725, 190), "good")}
  {lab("b-e", 910, 680, ["first: a functional", "study showing much", "muscle at risk"], cls="hl")}
""")

save(57, "Reoperation after a mammary graft", "57", [
 Q("The question. For patients who had an internal mammary graft at their first bypass, which statements are correct?", "Reoperation after an **IMA graft**: which are correct?"),
 A("The answers are {reveal}B, D and E. {state}Ventricular function is better preserved, a light clamp goes on the mammary during cardioplegia, and a functional study comes first.",
   ["Reoperative risk is increased", "LV function better preserved", "Contralateral IMA greatly raises sternal risk", "Light clamp on the IMA during cardioplegia", "A functional study first"], [1, 3, 4],
   "**B, D, E**."),
 DIV,
 D("Protect the graft, protect the heart",
   "{l}A patent mammary graft to the anterior descending protects the left ventricle, so its function is better preserved. {c}At reoperation, a light clamp on the mammary during cardioplegic arrest stops its flow from washing out the cardioplegia and warming the heart. {e}And before reoperating, a functional study should show a large area of muscle at risk.",
   svg,
   [show("#lima", "l", dur=0.6), flow("#fl", at=0.4, count=6, dur=1.6, color="#C0392B", r=7, note="A patent LIMA preserves LV function."), show("#l-l", at=0.6),
    show("#clp", "c", pop=True, note="Light clamp on the IMA pedicle during cardioplegia."), show("#l-c", at=0.4),
    show("#b-e", "e", pop=True, note="A functional study shows the myocardium at risk.")],
   hidden=["#lima", "#clp", "#l-l", "#l-c", "#b-e"]),
 WN("{a}In the book's view, a mammary graft does not itself raise the risk of reoperation. {c}Taking the other mammary at reoperation does not greatly raise sternal complications.",
    [W("a", "Reoperative risk increased", "**Not** by the graft itself."), W("c", "Contralateral IMA: sternal risk", "**Not greatly** increased.")]),
 R("Take home. {a}A living mammary graft: a better ventricle, but clamp it during cardioplegia. {answer}B, D and E.",
   [("a", "Better LV, **clamp the IMA**, study first")],
   "B, D, E"),
])
