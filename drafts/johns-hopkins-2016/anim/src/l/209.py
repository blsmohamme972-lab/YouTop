from sb import *

zig = ""
for y in range(268, 530, 44):
    pts = " ".join(f"{414 + 12 * k},{y + (0 if k % 2 == 0 else 30)}" for k in range(7))
    zig += f'<polyline points="{pts}" fill="none" stroke="#E5EAF0" stroke-width="3.5" stroke-linejoin="round"/>'
SL0, SL1 = "M412 300 C330 340 330 460 412 500 Z", "M412 300 C352 344 352 456 412 500 Z"
SR0, SR1 = "M488 300 C570 340 570 460 488 500 Z", "M488 300 C548 344 548 456 488 500 Z"

tevar = SVG("40 80 820 740", f"""
  <path d="M410 120 L410 640 L340 780 L392 780 L450 690 L508 780 L560 780 L490 640 L490 120 Z" fill="#C93A3A"/>
  <path id="sl" d="{SL0}" fill="#C93A3A"/><path id="sr" d="{SR0}" fill="#C93A3A"/>
  <text class="mono" x="450" y="106" text-anchor="middle">DESCENDING AORTA</text>
  <path id="swirl" d="M450 150 L450 290 C370 340 370 460 450 510 L450 640" fill="none"/>
  <path id="thru" d="M450 150 L450 650" fill="none"/>
  <path id="wire" d="M366 778 L430 672 C450 640 450 600 450 560 L450 150" fill="none" stroke="#E5EAF0" stroke-width="3.5" stroke-linecap="round"/>
  <g id="dev"><rect id="devr" x="441" y="258" width="18" height="284" rx="8" fill="rgba(220,228,238,.3)" stroke="#E5EAF0" stroke-width="4"/></g>
  <g id="zig">{zig}</g>
  <g id="l-an"><text class="bad" x="312" y="394" text-anchor="end">Aneurysm</text><path class="lead bad" d="M320 386 L352 392"/></g>
  <g id="l-ex"><text class="good" x="322" y="394" text-anchor="end">Sac shut out</text></g>
  <g id="l-sg"><text x="590" y="394">Stent-graft</text><path class="lead" d="M584 386 L496 392"/></g>
  <g id="l-fem"><text class="s" x="326" y="770" text-anchor="end">femoral access</text></g>
""")

scale = SVG("40 110 820 560", """
  <path d="M450 250 L450 590 M370 590 L530 590" fill="none" stroke="#B8C2CC" stroke-width="10" stroke-linecap="round"/>
  <g id="beam">
    <path d="M230 250 L670 250" fill="none" stroke="#EEF2F6" stroke-width="10" stroke-linecap="round"/>
    <path d="M230 250 L150 410 M230 250 L310 410 M670 250 L590 410 M670 250 L750 410" fill="none" stroke="rgba(255,255,255,.5)" stroke-width="3"/>
    <path d="M140 410 L320 410 M580 410 L760 410" fill="none" stroke="#EEF2F6" stroke-width="8" stroke-linecap="round"/>
    <g id="w-dev"><rect x="168" y="330" width="124" height="76" rx="10" fill="#FFD166"/><text x="230" y="380" text-anchor="middle" style="fill:#0C0B0A;font-size:30px">Device</text></g>
    <g id="w-icu"><rect x="592" y="342" width="76" height="64" rx="10" fill="#F87171"/><text x="630" y="384" text-anchor="middle" style="fill:#0C0B0A;font-size:28px">ICU</text></g>
    <g id="w-ward"><rect x="674" y="354" width="78" height="52" rx="10" fill="#FCA5A5"/><text x="713" y="390" text-anchor="middle" style="fill:#0C0B0A;font-size:26px">Ward</text></g>
  </g>
  <circle cx="450" cy="250" r="14" fill="#EEF2F6"/>
  <text x="230" y="520" text-anchor="middle" class="hl">Endovascular</text>
  <text x="670" y="520" text-anchor="middle" class="hl">Open repair</text>
  <g id="eq"><text class="big good" x="450" y="656" text-anchor="middle">Total cost: about equal</text></g>
""")

save(209, "Thoracic endografting", "42.4", [
 Q("The question. Which statement is true of endovascular repair of a descending thoracic aortic aneurysm?",
   "Which is **true** regarding **endovascular repair** of descending thoracic aortic aneurysm?"),
 A("The correct answer is {reveal}A: the cost is equivalent to open repair. {state}An expensive device, but a shorter stay: the costs come out even.",
   ["The cost is equivalent to open repair", "Mortality is higher than open repair", "There has not been evaluation for the treatment of ruptured aneurysm",
    "Only one device is FDA-approved for treatment of aortic aneurysm", "Technical success is variable"], 0,
   "The overall cost of endovascular repair is about **equal** to that of open repair."),
 DIV,
 D("The endovascular repair",
   "{wire}Through a femoral artery, a wire is passed up the aorta. {dev}The stent-graft follows, {deploy}and opens across the aneurysm. Blood now runs through the graft, and the sac is shut out.",
   tevar,
   [flow("#swirl", until="deploy", count=5, dur=2.0),
    drw("#wire", "wire", dur=1.4, note="A wire is passed up from the femoral artery."), show("#l-fem"), show("#l-an"),
    show("#dev", "dev", dur=0.2, note="The stent-graft, folded in its sheath, follows the wire."),
    to("#dev", y=420, dur=0.01), to("#dev", y=0, dur=1.3, ease="power2.out", at=0.05),
    to("#devr", "deploy", attr={"x": 412, "width": 76}, dur=0.9, ease="back.out(1.4)", note="It opens across the aneurysm: blood runs through the graft, the sac is shut out."),
    show("#zig", at=0.6), hide("#wire, #l-fem, #l-an", dur=0.4, at=0.4), show("#l-sg", at=0.8),
    flow("#thru", count=5, dur=1.5, at=0.9),
    to("#sl", attr={"d": SL1}, fill="#4A1216", dur=1.6, at=1.2), to("#sr", attr={"d": SR1}, fill="#4A1216", dur=1.6, at=1.2), show("#l-ex", at=1.8)],
   hidden=["#dev"]),
 D("And the cost?",
   "And the cost? {device}The stent-graft itself is expensive. {stay}But open repair costs more days in intensive care and in hospital. {equal}Overall, the two cost about the same.",
   scale,
   [show("#w-dev", "device", pop=True, note="The device is expensive..."), to("#beam", rotation=-7, svgOrigin="450 250", dur=0.9, ease="back.out(1.6)", at=0.2),
    show("#w-icu", "stay", pop=True, note="...but open repair means more days in intensive care and in hospital."), show("#w-ward", pop=True, at=0.5),
    to("#beam", rotation=0, svgOrigin="450 250", dur=1.2, ease="elastic.out(1, 0.5)", at=0.7),
    show("#eq", "equal", pop=True)]),
 WN("{b}Early mortality is lower after endovascular repair, not higher. {c}It has been used for ruptured aneurysms. {d}Several devices are approved, {e}and technical success is consistently high.",
   [W("b", 1, "Early mortality is lower, not higher"), W("c", 2, "It is used for ruptured aneurysms too"),
    W("d", 3, "Several devices are approved"), W("e", 4, "Technical success is consistently high")]),
 R("Take home. {a}Endovascular repair is safer early on, {answer}but its overall cost is about equal to open repair.",
   [("a", "Lower early mortality, shorter stay, **expensive device**")],
   "A · The cost is **equivalent** to open repair"),
])
