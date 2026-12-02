from sb import *

LUM = "M100 240 L460 240 L760 130 L760 220 L500 300 L760 380 L760 470 L460 360 L100 360 Z"
CAST = "M250 256 L456 256 L736 152 L742 184 L520 286 L520 314 L742 416 L736 448 L456 344 L250 344 C232 326 232 274 250 256 Z"
B1 = "M560 600 C600 540 680 500 744 452"
B2 = "M660 600 C830 520 850 300 754 200"

svg = SVG("40 50 820 730", f"""
  <!-- pump and temperature -->
  <circle id="pump" cx="150" cy="130" r="44" fill="none" stroke="#EEF2F6" stroke-width="6"/>
  <g id="spin"><path d="M150 100 A30 30 0 1 1 120 130" fill="none" stroke="#EF4444" stroke-width="7" stroke-linecap="round"/><path d="M120 130 l-11 -14 l22 0 Z" fill="#EF4444"/></g>
  <text id="t-on" class="mono" x="150" y="204" text-anchor="middle" style="font-size:22px">PUMP ON</text>
  <text id="t-off" class="mono" x="150" y="204" text-anchor="middle" style="font-size:22px;fill:#7DD3FC">PUMP OFF</text>
  <rect class="panel" x="250" y="112" width="180" height="30" rx="15"/>
  <rect id="temp" x="250" y="112" width="180" height="30" rx="15" fill="#EF4444"/>
  <text id="c37" x="340" y="96" text-anchor="middle">37 °C</text><text id="c18" class="sky" x="340" y="96" text-anchor="middle">18 °C</text>
  <!-- the opened pulmonary artery -->
  <path d="{LUM}" fill="#3A1015" stroke="#C98A8A" stroke-width="13" stroke-linejoin="round"/>
  <path id="pool" d="M108 248 L458 248 L500 300 L458 352 L108 352 Z" fill="#B91C1C"/>
  <path id="cast" d="{CAST}" fill="#E8DCC0" stroke="#F7EFDC" stroke-width="3" stroke-linejoin="round"/>
  <path d="M190 240 L420 240" fill="none" stroke="#4ADE80" stroke-width="8" stroke-linecap="round" stroke-dasharray="14 9"/>
  <text class="s" x="110" y="400" style="font-size:24px">opened pulmonary artery</text>
  <!-- aorta and bronchial arteries -->
  <path d="M100 622 L780 622" fill="none" stroke="#C93A3A" stroke-width="44" stroke-linecap="round"/>
  <text class="mono" x="130" y="632" style="fill:rgba(255,255,255,.85)">AORTA</text>
  <path class="br" d="{B1}" fill="none" stroke="#EF4444" stroke-width="6" stroke-linecap="round"/><path class="br" d="{B2}" fill="none" stroke="#EF4444" stroke-width="6" stroke-linecap="round"/>
  <text class="s" x="520" y="560" text-anchor="end" style="font-size:24px">bronchial arteries</text>
  <path id="k1" d="{B1} L500 334 L300 322" fill="none"/><path id="k2" d="{B2} L500 268 L300 282" fill="none"/>
  <!-- the clock -->
  <circle cx="190" cy="500" r="52" fill="none" stroke="#3B4350" stroke-width="12"/>
  <circle id="clock" cx="190" cy="500" r="52" fill="none" stroke="#7DD3FC" stroke-width="12" stroke-linecap="round" transform="rotate(-90 190 500)"/>
  <text x="190" y="510" text-anchor="middle" style="font-size:26px">20 min</text>
  <g id="l-bl"><text class="bad" x="280" y="490">Back-bleeding</text><text class="bad" x="280" y="526">floods the field</text></g>
  <g id="l-dry"><text class="good" x="280" y="490">Circulation stopped:</text><text class="good" x="280" y="526">a dry field</text></g>
""")
SPIN = dict(rotation=360, svgOrigin="150 130", ease="none")

save(225, "Pulmonary endarterectomy", "45.5", [
 Q("The question. Which is the correct technique for pulmonary endarterectomy?",
   "Which of the following is the **correct technique** for pulmonary endarterectomy?"),
 A("The correct answer is {reveal}C: median sternotomy, cardiopulmonary bypass, and periods of deep hypothermic circulatory arrest. {state}Bypass through a sternotomy, with the circulation stopped while the arteries are cleared.",
   ["Median sternotomy, bypass, moderate hypothermia with low flow during endarterectomy",
    "Thoracotomy with femoral bypass if necessary and periods of low flow",
    "Median sternotomy, bypass, and periods of deep hypothermic circulatory arrest",
    "Thoracotomy with femoral bypass and periods of deep hypothermic circulatory arrest",
    "Median sternotomy, bypass, inflow occlusion of pulmonary arteries for a bloodless field"], 2,
   "Median sternotomy, cardiopulmonary bypass, and periods of **deep hypothermic circulatory arrest**."),
 DIV,
 D("Why the circulation is stopped",
   "{bleed}On bypass the lungs still receive blood from the bronchial arteries, and it pours back into the open pulmonary artery. {cool}So the patient is cooled to about 18 degrees, {arrest}and the circulation is stopped. The field is dry, {peel}and the plane can be followed into the segmental branches. {reperf}Each arrest lasts about 20 minutes, with reperfusion before the other side.",
   svg,
   [to("#spin", "bleed", dur=1.2, repeat=30, **SPIN, note="On bypass, bronchial arteries still feed the lungs: blood pours back."),
    flow("#k1", until="arrest", count=4, dur=1.6, r=7), flow("#k2", until="arrest", count=4, dur=1.8, r=7), show("#pool", dur=0.8, opacity=0.75, at=0.8), show("#l-bl", at=0.6),
    to("#temp", "cool", attr={"width": 62}, fill="#7DD3FC", dur=1.8, note="The patient is cooled to about 18 °C."), hide("#c37", dur=0.2, at=0.8), show("#c18", at=1.0),
    hide("#spin, #t-on, #pool, #l-bl", "arrest", dur=0.4), show("#t-off", note="Deep hypothermic circulatory arrest: the field is dry."),
    to(".br", stroke="#4B5563", dur=0.5), show("#l-dry", at=0.4), drw("#clock", dur=6.0, ease="none", at=0.3),
    to("#cast", "peel", x=-420, opacity=0, dur=1.8, ease="power2.in", note="The plane is followed into the segmental branches."),
    hide("#t-off, #l-dry", "reperf", dur=0.3), to("#t-on, #spin", autoAlpha=1, dur=0.4, note="About 20 minutes at a time, with reperfusion before the other side."),
    to(".br", stroke="#EF4444", dur=0.5), flow("#k1", count=3, dur=1.6, r=7, at=0.3), flow("#k2", count=3, dur=1.8, r=7, at=0.3)],
   hidden=["#t-off", "#c18"]),
 WN("{a}Low flow still bleeds back. {b}A thoracotomy reaches only one lung, and the disease is bilateral. {e}Clamping the pulmonary arteries does not stop the bronchial flow.",
   [W("a", 0, "Low flow still bleeds back into the field"), W("b", 1, "One lung only: the disease is bilateral"),
    W("e", 4, "Bronchial flow still reaches the field")]),
 R("Take home. {a}Bronchial back-bleeding is why the circulation must stop. {answer}Sternotomy, bypass, and periods of deep hypothermic circulatory arrest.",
   [("a", "**Bronchial back-bleeding** is why the circulation must stop")],
   "C · Sternotomy, bypass, periods of **circulatory arrest**"),
])
