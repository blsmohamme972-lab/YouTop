from sb import *

svg = SVG("20 20 860 800", """
  <!-- brain -->
  <ellipse cx="575" cy="78" rx="96" ry="44" fill="#C99A92" stroke="#E9C3BC" stroke-width="4"/>
  <text class="mono" x="575" y="88" text-anchor="middle" style="fill:#5A2A33;font-size:22px">HINDBRAIN</text>
  <!-- heart, inside the loop of the arch -->
  <path class="muscle" d="M246 600 C300 560 420 566 474 620 C510 664 490 740 420 772 C350 790 262 760 240 700 C228 664 230 624 246 600 Z"/>
  <path id="lad" d="M392 590 C410 650 416 710 404 768" fill="none" stroke="#EF4444" stroke-width="7" stroke-linecap="round"/>
  <text class="mono" x="320" y="700" text-anchor="middle" style="fill:rgba(255,255,255,.85)">HEART</text>
  <!-- arch and its branches -->
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path d="M300 334 L282 190" stroke="#C93A3A" stroke-width="26"/>
    <path d="M400 318 L400 120" stroke="#C93A3A" stroke-width="22"/>
    <path id="lsa" class="ls" d="M500 334 C506 290 530 250 575 240 L800 240" stroke="#EF4444" stroke-width="22"/>
    <path id="vert" class="ls" d="M575 240 L575 122" stroke="#EF4444" stroke-width="10"/>
    <path d="M250 640 L250 430 C250 310 580 310 580 430 L580 800" stroke="#C93A3A" stroke-width="76" stroke-linecap="butt"/>
    <path id="graft" d="M470 322 C540 330 580 370 580 430 L580 780" stroke="#E5EAF0" stroke-width="60" stroke-linecap="butt" opacity=".4"/>
    <path id="graft2" d="M470 322 C540 330 580 370 580 430 L580 780" stroke="#E5EAF0" stroke-width="60" stroke-linecap="butt" stroke-dasharray="4 18" opacity=".9"/>
    <path d="M556 250 C548 330 500 480 398 592" stroke="#5E1418" stroke-width="14"/>
    <path id="lima" class="ls" d="M556 250 C548 330 500 480 398 592" stroke="#EF4444" stroke-width="9"/>
    <path id="byp" d="M406 196 C450 160 520 180 560 232" stroke="#F5C16C" stroke-width="15"/>
  </g>
  <g id="fist"><circle cx="800" cy="262" r="24" fill="none" stroke="#5B8DEF" stroke-width="9"/></g>
  <path id="f-v" d="M575 240 L575 122" fill="none"/><path id="f-l" d="M556 250 C548 330 500 480 398 592" fill="none"/><path id="f-a" d="M520 290 C530 256 560 240 600 240 L800 240" fill="none"/>
  <g id="l-v"><text x="606" y="176">Vertebral</text></g>
  <g id="l-l"><text x="462" y="462" text-anchor="end">Mammary</text><text x="462" y="498" text-anchor="end">graft to LAD</text></g>
  <g id="l-a"><text x="800" y="326" text-anchor="middle">Dialysis</text><text x="800" y="362" text-anchor="middle">fistula</text></g>
  <g id="l-ls"><text class="s" x="690" y="220" text-anchor="middle">left subclavian</text></g>
  <g id="l-g"><text x="636" y="560">Endograft</text><text class="bad" x="636" y="596">covers</text><text class="bad" x="636" y="632">the origin</text></g>
  <g id="l-b"><text class="good" x="486" y="150" text-anchor="middle">Bypass</text></g>
""")

save(210, "Thoracic endografting", "42.5", [
 Q("The question. Before covering the left subclavian artery with a thoracic endograft, which of these is not an indication to revascularise it?",
   "Which is **not** an indication for prophylactic **left subclavian revascularization** before covering it with a thoracic endograft?"),
 A("The correct answer is {reveal}D: a heavily calcified or stenotic left subclavian origin. {state}A diseased origin is no reason to revascularise.",
   ["Patent left internal mammary artery to left anterior descending artery graft", "Absent or atretic right vertebral artery",
    "Patent left arm arteriovenous dialysis shunt", "Heavily calcified or stenotic left subclavian artery origin",
    "History of prior abdominal aortic procedures"], 3,
   "A **calcified or stenotic origin** is not a reason to revascularise the left subclavian artery."),
 DIV,
 D("What the left subclavian feeds",
   "{v}The left subclavian feeds the vertebral artery to the hindbrain, {l}a mammary graft to the heart, {arm}and the arm, with its dialysis fistula. {cover}An endograft over its origin cuts all three. {bypass}So when one is vital, a carotid-subclavian bypass comes first.",
   svg,
   [flow("#f-v", "v", until="cover", count=3, dur=1.2, r=6, note="The vertebral artery: the hindbrain."), show("#l-v"), show("#l-ls"),
    flow("#f-l", "l", until="cover", count=3, dur=1.6, r=6, note="The internal mammary artery: a graft to the LAD."), show("#l-l"),
    flow("#f-a", "arm", until="cover", count=3, dur=1.6, r=7, note="The arm: a dialysis fistula."), show("#l-a"), show("#fist", pop=True),
    show("#graft", "cover", dur=0.8, opacity=0.4, note="An endograft over the origin cuts all three."), show("#graft2", dur=0.8, opacity=0.9),
    to(".ls", stroke="#4B5563", dur=0.7, at=0.7), to("#lad", stroke="#4B5563", dur=0.7, at=0.7), show("#l-g", at=0.6),
    drw("#byp", "bypass", dur=1.0, note="A carotid-subclavian bypass, done first, keeps them supplied."), show("#l-b", at=0.6),
    to(".ls", stroke="#EF4444", dur=0.7, at=0.9), to("#lad", stroke="#EF4444", dur=0.7, at=0.9),
    flow("#f-v", count=3, dur=1.2, r=6, at=1.2), flow("#f-l", count=3, dur=1.6, r=6, at=1.2), flow("#f-a", count=3, dur=1.6, r=7, at=1.2)]),
 P("When to revascularise first",
   "Revascularise for: {a}a mammary graft to the LAD, {b}an absent right vertebral, {c}a dialysis fistula, {d}or a spinal cord at risk after abdominal aortic surgery. {e}Not for a diseased origin.",
   [I("a", "Patent LIMA graft to the LAD", None, "good", "check"),
    I("b", "Absent or atretic right vertebral", "The left vertebral then feeds the hindbrain alone", "good", "check"),
    I("c", "Left arm dialysis fistula", None, "good", "check"),
    I("d", "Prior abdominal aortic surgery", "Cord collaterals already lost: keep the subclavian route", "good", "check"),
    I("e", "Calcified or stenotic origin", "Not an indication", "bad", "cross")]),
 R("Take home. {a}Revascularise when the subclavian feeds something vital. {answer}A calcified or stenotic origin is not an indication.",
   [("a", "Revascularise when it feeds something **vital**: brain, heart, arm, cord")],
   "D · A **calcified or stenotic origin** is not an indication"),
])
