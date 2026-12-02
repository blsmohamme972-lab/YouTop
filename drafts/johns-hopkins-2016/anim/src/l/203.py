from sb import *

svg = SVG("20 80 860 700", """
  <!-- the aorta, as contrast CT shows it: bright true lumen, grey false lumen -->
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path d="M215 228 L205 150 M262 206 L262 128 M308 228 L318 150" stroke="#EEF3F8" stroke-width="18"/>
    <path d="M170 640 L170 330 C170 190 350 190 350 330 L350 750" stroke="#7E8896" stroke-width="80" stroke-linecap="butt"/>
    <path d="M183 640 L183 330 C183 216 337 216 337 330 L337 750" stroke="#EEF3F8" stroke-width="40" stroke-linecap="butt"/>
  </g>
  <rect x="132" y="412" width="34" height="18" fill="#EEF3F8"/>
  <path d="M120 640 L228 640 L240 704 L108 704 Z" fill="#4A515C"/>
  <text class="mono" x="174" y="684" text-anchor="middle">HEART</text>
  <text x="262" y="486" text-anchor="middle" style="font-size:28px">Entry</text><text x="262" y="518" text-anchor="middle" style="font-size:28px">tear</text>
  <path class="lead" d="M236 462 L168 426"/>
  <g id="plane"><path d="M70 150 L450 150" fill="none" stroke="#FFD166" stroke-width="6" stroke-linecap="round"/><path d="M450 150 l-16 -10 l0 20 Z" fill="#FFD166"/></g>
  <!-- the slice -->
  <text class="mono" x="676" y="216" text-anchor="middle">AXIAL SLICE</text>
  <rect x="486" y="236" width="380" height="380" rx="24" fill="#0B0D10" stroke="rgba(255,255,255,.28)" stroke-width="3"/>
  <g id="slice">
    <ellipse cx="676" cy="426" rx="166" ry="150" fill="#1A1E24" stroke="#59606B" stroke-width="10"/>
    <ellipse cx="588" cy="420" rx="56" ry="92" fill="#050607"/><ellipse cx="764" cy="420" rx="56" ry="92" fill="#050607"/>
    <circle cx="664" cy="546" r="26" fill="#DDE3EA"/>
    <g id="sa"><circle cx="648" cy="366" r="46" fill="#7E8896"/><circle cx="660" cy="374" r="28" fill="#EEF3F8" stroke="#14171C" stroke-width="5"/></g>
    <g id="sd"><circle cx="742" cy="508" r="34" fill="#7E8896"/><circle cx="734" cy="502" r="20" fill="#EEF3F8" stroke="#14171C" stroke-width="5"/></g>
    <text class="mono" x="506" y="434">R</text>
  </g>
  <g id="l-flap"><text class="hl" x="508" y="282" style="font-size:30px">Flap</text><path class="lead hl" d="M572 284 L634 350"/></g>
  <g id="l-a"><text x="676" y="668" text-anchor="middle">Ascending involved:</text><text class="big bad" x="676" y="716" text-anchor="middle">type A</text></g>
  <g id="l-b"><text x="676" y="668" text-anchor="middle">Lower down:</text><text class="s" x="676" y="704" text-anchor="middle">extent and branches</text></g>
""")

save(203, "Aortic dissection", "41.3", [
 Q("The question. What is the diagnostic imaging modality of choice for aortic dissection?",
   "The diagnostic **imaging modality of choice** for **aortic dissection** is:"),
 A("The correct answer is {reveal}D: CT. {state}CT angiography is the first test for a suspected aortic dissection.",
   ["Aortography", "Echocardiography", "MRI", "CT", "Physical exam"], 3,
   "**CT angiography** is the imaging of choice for suspected aortic dissection."),
 DIV,
 D("What CT shows",
   "{scan}CT takes minutes, and covers the whole aorta. {slice}Each slice shows the intimal flap, dividing a true and a false lumen. {typea}A flap in the ascending aorta means type A: surgery. {down}Lower slices show how far it runs, and which branches it takes.",
   svg,
   [to("#plane", "scan", y=270, dur=2.2, ease="power1.inOut", note="CT takes minutes and covers the whole aorta."),
    show("#slice", "slice", note="Each slice shows the flap between a true and a false lumen."), show("#l-flap", at=0.5),
    pulse("#sa", "typea", times=2, scale=1.12, note="A flap in the ascending aorta: type A, an emergency operation."), show("#l-a", pop=True),
    to("#plane", "down", y=578, dur=1.6, ease="power1.inOut", note="Lower slices show the extent and the branch vessels."),
    hide("#sa, #l-flap, #l-a", dur=0.5, at=0.6), show("#l-b", at=1.0)]),
 F("The real scan", "On the real scan, {asc}the flap crosses the ascending aorta, {desc}and the descending aorta too.",
   "lib:images/kirklin-5e/fig-22.8.jpg", "Kirklin/Barratt-Boyes Cardiac Surgery, 5th ed., Fig. 22.8",
   [M("ring", "asc", x=0.535, y=0.385, r=0.085, label="Flap in the ascending aorta", tone="bad", side="top"),
    M("ring", "desc", x=0.637, y=0.715, r=0.055, label="And in the descending aorta", tone="hl", side="bottom")]),
 TB("The other tests",
    "{c}CT comes first. {t}Transoesophageal echo is for the unstable patient and the operating room. {m}MRI is accurate, but too slow for an emergency. {a}And aortography is invasive, kept for endovascular treatment.",
    ["Test", "Role"],
    [ROW(["CT angiography", "First choice: fast, everywhere, the whole aorta"], "c", True), ROW(["TEE", "Unstable patient, operating room"], "t"),
     ROW(["MRI", "Accurate, but slow in an emergency"], "m"), ROW(["Aortography", "Invasive: for endovascular treatment"], "a")]),
 R("Take home. {a}CT is fast, available everywhere, and shows the whole aorta. {answer}For aortic dissection, the imaging of choice is CT.",
   [("a", "Fast, available everywhere, and the **whole aorta** in one scan")],
   "D · **CT** is the imaging of choice for aortic dissection"),
])
