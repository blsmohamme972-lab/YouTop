from sb import *

ADV0 = "M60 470 L330 470 C400 470 500 470 570 470 L840 470 L840 494 L570 494 C500 494 400 494 330 494 L60 494 Z"
ADV1 = "M60 470 L330 470 C400 566 500 566 570 470 L840 470 L840 494 L570 494 C500 596 400 596 330 494 L60 494 Z"
PO0, PO1 = "M330 470 C400 470 500 470 570 470 Z", "M330 470 C400 566 500 566 570 470 Z"
CR0, CR1, CR2 = "M424 262 L476 262 L470 300 L430 300 Z", "M412 262 L488 262 L476 424 L424 424 Z", "M412 262 L488 262 L480 474 L420 474 Z"
lam = "".join(f'<path d="M60 {y} L840 {y}" stroke="#B5655A" stroke-width="2" opacity=".6"/>' for y in (350, 384, 418, 452))

wall = SVG("40 130 820 540", f"""
  <rect x="60" y="150" width="780" height="150" fill="#5E1418"/>
  <text class="mono" x="84" y="192">LUMEN</text>
  <path id="stream" d="M60 222 L840 222" fill="none"/>
  <rect x="60" y="316" width="780" height="154" fill="#9B3D3A"/>{lam}
  <ellipse id="imh" cx="450" cy="408" rx="30" ry="38" fill="#6B1016"/>
  <path id="pouch" d="{PO0}" fill="#B91C1C"/>
  <path id="adv" d="{ADV0}" fill="#B79B62"/>
  <rect x="60" y="300" width="780" height="16" fill="#F1DFC0"/>
  <path id="plq" d="M330 301 C370 248 530 248 570 301 Z" fill="#E8C36A" stroke="#F5DE9C" stroke-width="3"/>
  <path id="crater" d="{CR0}" fill="#B91C1C"/>
  <text class="mono" x="826" y="290" text-anchor="end" style="fill:rgba(255,255,255,.8)">INTIMA</text>
  <text class="mono" x="826" y="346" text-anchor="end" style="fill:rgba(255,255,255,.8)">MEDIA</text>
  <text class="mono" x="826" y="530" text-anchor="end">ADVENTITIA</text>
  <g id="l-pl"><text class="hl" x="300" y="268" text-anchor="end">Plaque</text></g>
  <g id="l-ul"><text class="bad" x="600" y="268">Ulcer</text></g>
  <g id="l-imh"><text class="bad" x="84" y="560">Intramural haematoma</text></g>
  <g id="l-ps"><text class="bad" x="84" y="612">Pseudoaneurysm,</text><text class="bad" x="84" y="648">rupture</text></g>
""")

rule = SVG("40 80 820 680", """
  <g fill="none" stroke-linecap="butt" stroke-linejoin="round">
    <path d="M455 214 L448 140 M510 222 L514 146 M562 250 L580 180" stroke="#C93A3A" stroke-width="20" stroke-linecap="round"/>
    <path id="asc" d="M330 640 L330 380 C330 300 360 250 422 236" stroke="#C93A3A" stroke-width="72"/>
    <path d="M420 236 C480 222.8 532.8 241.3 566 280.5" stroke="#C93A3A" stroke-width="72"/>
    <path id="desc" d="M565.4 279.8 C587.2 305.4 600 340 600 380 L600 740" stroke="#C93A3A" stroke-width="72"/>
  </g>
  <path d="M270 640 L390 640 L404 730 L256 730 Z" fill="#9B3D3A" stroke="#D98272" stroke-width="4"/><text class="mono" x="330" y="700" text-anchor="middle" style="fill:rgba(255,255,255,.85)">HEART</text>
  <path id="pau" d="M296 500 L318 484 L318 516 Z" fill="#FFD166"/>
  <g id="l-a"><text class="big bad" x="262" y="420" text-anchor="end">Type A</text><text class="s" x="262" y="456" text-anchor="end">ascending aorta</text><text class="bad" x="262" y="540" text-anchor="end">Surgery</text></g>
  <g id="l-b"><text class="big sky" x="660" y="420">Type B</text><text class="s" x="660" y="456">descending</text><text class="sky" x="660" y="540">Medicine</text><text class="sky" x="660" y="576">first</text></g>
""")

save(204, "Acute aortic syndromes", "41.4", [
 Q("The question. For which of the following is surgical intervention indicated?",
   "**Surgical intervention** is indicated for which of the following?"),
 A("The correct answer is {reveal}D: an acute type A penetrating ulcer. {state}An acute penetrating ulcer of the ascending aorta is treated with surgery.",
   ["Acute type B IMH", "Acute type B dissection with diameter greater than 5 cm", "Chronic type B dissection with diameter less than 5 cm",
    "Acute type A penetrating ulcer", "Infrarenal dissection with extension into right iliac artery"], 3,
   "An acute **penetrating ulcer of the ascending aorta** (type A) needs surgery."),
 DIV,
 D("What a penetrating ulcer does",
   "{plaque}A penetrating ulcer starts in an atherosclerotic plaque. {ulcer}It burrows through the intima into the media. {imh}Blood can spread within the wall as a haematoma, {rupt}or break outwards: a pseudoaneurysm, or rupture.",
   wall,
   [flow("#stream", count=5, dur=3.0),
    pulse("#plq", "plaque", times=1, scale=1.08, note="It starts in an atherosclerotic plaque."), show("#l-pl"),
    show("#crater", "ulcer", dur=0.3, note="The ulcer burrows through the intima into the media."),
    to("#crater", attr={"d": CR1}, dur=1.3, at=0.2), show("#l-ul", at=0.5),
    show("#imh", "imh", dur=0.3, note="Blood can spread inside the wall: an intramural haematoma."),
    to("#imh", attr={"rx": 250}, dur=1.5, at=0.1), show("#l-imh", at=0.6),
    hide("#l-imh", "rupt", dur=0.3),
    to("#crater", attr={"d": CR2}, dur=0.7, note="Or it breaks outwards: a pseudoaneurysm, or rupture."),
    show("#pouch", dur=0.2, at=0.5), to("#pouch", attr={"d": PO1}, dur=1.2, at=0.6), to("#adv", attr={"d": ADV1}, dur=1.2, at=0.6), show("#l-ps", at=1.0)],
   hidden=["#pouch"]),
 D("The site decides",
   "What decides is the site. {a}In the ascending aorta, type A, any acute lesion, dissection, haematoma or ulcer, means surgery. {b}In the descending aorta, type B, treatment is medical unless complications appear.",
   rule,
   [to("#asc", "a", stroke="#F87171", dur=0.6, note="Type A: dissection, haematoma or ulcer of the ascending aorta. Operate."),
    show("#pau", pop=True, at=0.2), show("#l-a", at=0.3),
    to("#desc", "b", stroke="#7DD3FC", dur=0.6, note="Type B: medicine first. Intervene for rupture, malperfusion or rapid growth."),
    show("#l-b", at=0.3)]),
 WN("{a}A type B haematoma {b}and an uncomplicated type B dissection are treated medically. {c}A small chronic dissection is watched. {e}An infrarenal dissection is no indication by itself.",
   [W("a", 0, "Type B haematoma: medical treatment"), W("b", 1, "Type B dissection: medical unless complicated"),
    W("c", 2, "Chronic and under 5 cm: watched"), W("e", 4, "Infrarenal dissection: no indication by itself")]),
 R("Take home. {a}Type A means surgery; type B, medicine first. {answer}An acute penetrating ulcer of the ascending aorta needs an operation.",
   [("a", "**Type A:** surgery. **Type B:** medicine first")],
   "D · Acute **type A** penetrating ulcer: surgery"),
])
