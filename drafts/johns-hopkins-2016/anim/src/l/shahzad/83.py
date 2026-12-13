from sb import *
from atlas import *
from parts import clamp, flows

REV = "M352 712 C332 682 324 642 330 602 C352 524 402 484 456 482 C452 450 440 400 428 352"
svg = SVG("-130 30 1090 900", ext() + clamp() + flows() + f"""
  <g id="retro">{tube("M-90 700 C40 700 150 640 262 566", 12, "neu", cap="round")}<path d="M262 566 C310 540 360 560 420 600" fill="none" stroke="#6A665E" stroke-width="7" stroke-dasharray="6 12" stroke-linecap="round"/></g>
  <path id="rev" d="{REV}" fill="none" stroke="none"/>
  <g id="osr">{tube("M80 300 C200 330 330 380 440 470", 11, "gold", cap="round")}</g>
  <g id="osl">{tube("M150 180 C300 220 400 300 470 410", 11, "gold", cap="round")}</g>
  {lab("l-r", -112, 110, ["retrograde, through", "the coronary sinus"], (262, 566), "", frm=(60, 160))}
  {lab("l-e", -112, 110, ["dark blood returns", "from the right", "coronary ostium"], cls="bad")}
  {lab("l-a", -112, 110, ["antegrade, straight", "into each ostium"], cls="good")}
  {lab("l-n", -112, 880, ["about 30% of retrograde flow is non-nutritive"], cls="s", lh=30)}
""")

save(83, "Retrograde cardioplegia", "83", [
 Q("The question. During aortic valve replacement for severe aortic regurgitation, retrograde cardioplegia is given. The blood coming out of the right coronary ostium is dark. What is the next step?",
   "AVR for **severe AR**, retrograde cardioplegia: **dark effluent** from the right coronary ostium. Next step?"),
 A("The correct answer is {reveal}A. {state}Give antegrade cardioplegia through the coronary ostia.",
   ["Antegrade cardioplegia via the coronary ostia", "More oxygen in the cardioplegia", "More volume", "More pressure in the retrograde catheter", "Move the retrograde cannula into the right atrium"], 0,
   "Give it **antegrade, into the ostia**."),
 DIV,
 D("The right ventricle is missed",
   "{r}Retrograde cardioplegia runs backwards, from the coronary sinus into the heart muscle. {e}Dark, desaturated blood coming out of the right coronary ostium means poor perfusion there; about 30% of retrograde flow is non-nutritive. {a}So give cardioplegia antegrade, straight into the coronary ostia. With severe aortic regurgitation it cannot go into the root, because it would leak into the ventricle.",
   svg,
   [show("#clamp", pop=True), show("#retro", "r", dur=0.8, note="Retrograde cardioplegia via the coronary sinus."), show("#l-r", at=0.3),
    flow("#rev", "e", count=5, dur=2.0, color="#4A2B3A", r=8, note="Desaturated effluent from the RCA ostium: poor retrograde perfusion."), hide("#l-r", dur=0.2), show("#l-e", at=0.3), show("#l-n", at=1.0),
    drw("#osr path", "a", dur=0.9, note="Antegrade cardioplegia directly into the coronary ostia (handheld cannulas)."), drw("#osl path", at=0.3, dur=0.9), hide("#l-e", dur=0.2), show("#l-a", at=0.3),
    flow("#fr", at=1.0, count=5, dur=2.2, color="#2E6FB5", r=7), flow("#fl", at=1.0, count=6, dur=2.4, color="#2E6FB5", r=7)],
   hidden=["#clamp", "#retro", "#l-r", "#l-e", "#l-a", "#l-n"]),
 WN("Why not the others? {b}More oxygen, {c}more volume, {d}or more pressure do not change where the retrograde flow goes. {e}And a cannula in the right atrium gives no cardioplegia to the heart at all.",
    [W("b", "B · more oxygen", "the **distribution** is the problem"), W("c", "C · more volume", "does not reach the **right side**"), W("d", "D · more pressure", "risks injuring the **sinus**"), W("e", "E · into the right atrium", "**no** myocardial delivery")]),
 R("Take home. {a}Dark effluent means that territory is not perfused. {answer}Give antegrade cardioplegia through the ostia.",
   [("a", "Severe AR: **ostial** cardioplegia, not the root")],
   "A · **Antegrade via the coronary ostia**"),
])
