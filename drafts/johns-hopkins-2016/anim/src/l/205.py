from sb import *

AN0, AN1 = "M538 400 C538 480 538 560 538 640 Z", "M538 400 C650 450 650 590 538 640 Z"
svg = SVG("20 70 860 700", f"""
  <g fill="none" stroke-linejoin="round">
    <path d="M338 232 L330 156 M398 226 L400 148 M456 252 L474 180" stroke="#C93A3A" stroke-width="20" stroke-linecap="round"/>
    <!-- beyond the graft: false lumen (outer) and true lumen (inner) -->
    <path d="M290 256 C380 196 500 250 500 380 L500 750" stroke="#6B2F6E" stroke-width="78"/>
    <path id="an" d="{AN0}" fill="#6B2F6E" stroke="none"/>
    <path d="M300 270 C376 224 478 262 478 380 L478 750" stroke="#C93A3A" stroke-width="34"/>
    <!-- the graft -->
    <path d="M240 632 L240 380 C240 320 256 280 292 255" stroke="#F1E7CF" stroke-width="72"/>
    <path d="M240 632 L240 380 C240 320 256 280 292 255" stroke="#CDBE9A" stroke-width="72" stroke-dasharray="3 17"/>
  </g>
  <g id="heart"><path class="muscle" d="M166 632 L314 632 L330 736 L150 736 Z"/><text class="mono" x="240" y="696" text-anchor="middle" style="fill:rgba(255,255,255,.85)">HEART</text></g>
  <path id="pw" d="M240 620 L240 380 C240 320 256 280 300 266 C376 224 478 262 478 380 L478 750" fill="none"/>
  <!-- the pressure pulse -->
  <rect class="panel" x="604" y="112" width="250" height="196" rx="18"/>
  <text class="mono" x="729" y="100" text-anchor="middle">PRESSURE PULSE</text>
  <path id="steep" d="M620 284 L664 284 L686 146 C712 170 744 244 800 264 L838 268" fill="none" stroke="#F87171" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
  <path id="gentle" d="M620 284 L664 284 L720 200 C744 212 772 252 810 266 L838 270" fill="none" stroke="#4ADE80" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
  <g id="l-steep"><text class="bad" x="729" y="348" text-anchor="middle">Steep upstroke</text></g>
  <g id="l-bb"><text class="good" x="729" y="348" text-anchor="middle">Beta-blocker:</text><text class="good" x="729" y="384" text-anchor="middle">gentler pulse</text></g>
  <g id="l-graft"><text x="186" y="440" text-anchor="end">Graft</text><path class="lead" d="M192 432 L206 432"/></g>
  <g id="l-res"><text x="368" y="452" text-anchor="middle" style="font-size:27px">Residual</text><text x="368" y="484" text-anchor="middle" style="font-size:27px">dissection</text></g>
  <g id="l-re"><text class="bad" x="640" y="516">Aneurysm:</text><text class="bad" x="640" y="552">reoperation</text></g>
  <g id="l-ok"><text class="good" x="600" y="516">Slow growth</text></g>
""")

save(205, "After dissection repair", "41.5", [
 Q("The question. Which of these reduces the risk of reoperation after surgical repair of aortic dissection?",
   "Which of the following **reduces the risk of reoperation** after surgical repair of aortic dissection?"),
 A("The correct answer is {reveal}D: beta-blocker therapy after the operation. {state}Beta-blockers protect the aorta that is left behind.",
   ["Full root replacement", "Open distal anastomosis", "Total arch replacement", "Beta-blocker therapy after operation",
    "Biologic glue reinforcement of proximal suture line"], 3,
   "**Beta-blocker therapy** after the repair reduces the need for reoperation."),
 DIV,
 D("The aorta left behind",
   "{rep}The operation replaces the ascending aorta, but beyond the graft, the dissection remains. {beat}Every heartbeat sends a steep pressure pulse into the false lumen. {grow}Over the years it enlarges, and that is the commonest reason to operate again. {bb}A beta-blocker makes the pulse gentler, and the residual aorta grows slowly.",
   svg,
   [show("#l-graft", "rep", note="The repair replaces the ascending aorta. Beyond the graft, the dissection remains."), show("#l-res", at=0.9),
    to("#heart", "beat", scale=1.07, transformOrigin="50% 50%", dur=0.3, repeat=21, yoyo=True, ease="sine.inOut", note="Every heartbeat sends a steep pressure pulse into the false lumen."),
    flow("#pw", until="bb", count=6, dur=1.1, color="#FFD9D9", r=9), drw("#steep", dur=0.9, at=0.3), show("#l-steep", at=0.8),
    to("#an", "grow", attr={"d": AN1}, dur=2.4, note="Over the years the false lumen enlarges: the commonest reason to reoperate."),
    show("#l-re", at=1.4),
    hide("#steep, #l-steep, #l-re", "bb", dur=0.3),
    drw("#gentle", dur=0.9, note="A beta-blocker lowers the force of each beat: the residual aorta grows slowly."), show("#l-bb", at=0.5),
    to("#heart", scale=1.03, transformOrigin="50% 50%", dur=0.55, repeat=13, yoyo=True, ease="sine.inOut"),
    flow("#pw", count=3, dur=2.4, color="#FFD9D9", r=7),
    to("#an", attr={"d": "M538 400 C568 470 568 570 538 640 Z"}, dur=1.6, at=0.4), show("#l-ok", at=1.6)]),
 WN("Of the other options, {a}a root replacement {c}or a total arch replacement has not been shown to reduce reoperation, {e}and glue can damage the aortic wall.",
   [W("a", 0, "Not shown to reduce reoperation"), W("c", 2, "A bigger operation, without that benefit"), W("e", 4, "Glue can damage the aortic tissue")]),
 P("After the repair",
   "After the repair: {a}a beta-blocker for life, {b}strict control of blood pressure, {c}and regular imaging of the whole aorta.",
   [I("a", "Beta-blocker for life", "Lowers the force and the rate of each beat", "good", "check"),
    I("b", "Strict blood pressure control", None, "good", "check"),
    I("c", "Imaging of the whole aorta", "CT or MRI at regular intervals, to catch enlargement", "good", "check")]),
 R("Take home. {a}Most repairs leave a dissected aorta beyond the graft. {answer}A beta-blocker after the operation reduces reoperation.",
   [("a", "Beyond the graft, the dissection **remains**")],
   "D · **Beta-blocker** therapy after the operation"),
])
