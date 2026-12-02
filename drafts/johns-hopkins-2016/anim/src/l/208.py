from sb import *

SY = [250, 330, 410, 490, 570, 650]
segs = "".join(f'<path id="s{i+1}" class="{"seg cov" if i < 5 else "seg"}" d="M262 {y} L608 {y}" fill="none" stroke="#EF4444" stroke-width="7" stroke-linecap="round"/>' for i, y in enumerate(SY))
zig = ""
for y in range(206, 596, 44):
    pts = " ".join(f"{188 + 11 * k},{y + (0 if k % 2 == 0 else 30)}" for k in range(7))
    zig += f'<polyline points="{pts}" fill="none" stroke="#E5EAF0" stroke-width="3.5" stroke-linejoin="round"/>'

svg = SVG("20 30 860 810", f"""
  <!-- arch, left subclavian and vertebral route -->
  <path id="top" d="M190 104 C262 40 540 36 640 122" fill="none" stroke="#EF4444" stroke-width="9" stroke-linecap="round"/>
  <path d="M92 250 L92 200 C92 92 220 92 220 200 L220 770" fill="none" stroke="#C93A3A" stroke-width="80" stroke-linecap="butt"/>
  <text class="mono" x="220" y="806" text-anchor="middle">AORTA</text>
  <text class="s" x="430" y="100" text-anchor="middle" style="font-size:25px">left subclavian, vertebral</text>
  <!-- the cord in its sleeve of spinal fluid -->
  <rect id="csf" x="588" y="112" width="104" height="660" rx="22" fill="rgba(125,211,252,.2)" stroke="#7DD3FC" stroke-width="3"/>
  <rect x="612" y="124" width="56" height="636" rx="18" fill="#F1DFC0"/>
  <rect id="isch" x="612" y="226" width="56" height="372" fill="#7F93BD"/>
  <text class="mono" x="640" y="806" text-anchor="middle">CORD</text>
  {segs}
  <text class="s" x="435" y="232" text-anchor="middle" style="font-size:25px">intercostal arteries</text>
  <path id="bot" d="M262 728 L608 728" fill="none" stroke="#EF4444" stroke-width="9" stroke-linecap="round"/>
  <text class="s" x="435" y="766" text-anchor="middle" style="font-size:25px">lumbar and pelvic</text>
  <!-- the stent-graft -->
  <g id="stent"><rect x="184" y="198" width="72" height="404" rx="10" fill="rgba(220,228,238,.28)" stroke="#E5EAF0" stroke-width="4"/>{zig}</g>
  <!-- the drain -->
  <g id="drain"><path id="tube" d="M690 690 C740 690 760 640 800 640" fill="none" stroke="#7DD3FC" stroke-width="7" stroke-linecap="round"/><rect x="792" y="640" width="56" height="74" rx="10" fill="rgba(125,211,252,.25)" stroke="#7DD3FC" stroke-width="3"/></g>
  <g id="l-st"><text x="156" y="392" text-anchor="end">Stent</text><text x="156" y="428" text-anchor="end">graft</text></g>
  <g id="l-is"><text class="bad" x="712" y="420">Ischaemia</text></g>
  <g id="l-dr"><text class="sky" x="712" y="586">CSF drain</text></g>
  <g id="l-ok"><text class="good" x="712" y="420">Perfused</text></g>
""")
steps = [flow("#top", "feed", count=3, dur=2.2, r=7, note="The cord is fed by segmental arteries from the aorta.")]
steps += [flow(f"#s{i}", until="cover", count=2, dur=1.4, r=6) for i in range(1, 6)]
steps += [flow("#s6", count=2, dur=1.4, r=6), flow("#bot", count=2, dur=1.4, r=7),
          show("#stent", "cover", note="A stent-graft covers them: the longer the coverage, the greater the risk."),
          to("#stent", y=-420, dur=0.01), to("#stent", y=0, dur=1.3, ease="power2.out", at=0.05), show("#l-st", at=1.0),
          to(".cov", stroke="#4B5563", dur=0.6, at=1.1), show("#isch", dur=1.0, at=1.3), show("#l-is", at=1.6),
          pulse("#top", "coll", times=2, scale=1.03, note="The cord now depends on collaterals, from above and from below."), pulse("#bot", times=2, scale=1.03),
          show("#drain", "drain", note="Draining spinal fluid lowers the pressure around the cord: more blood gets in."),
          flow("#tube", count=3, dur=1.2, color="#7DD3FC", r=6), show("#l-dr", at=0.3),
          to("#csf", attr={"x": 600, "width": 80}, dur=1.4, at=0.4), hide("#isch, #l-is", dur=1.2, at=1.0), show("#l-ok", at=2.0)]

save(208, "Thoracic endografting", "42.3", [
 Q("The question. Which of these is not associated with an increased risk of spinal cord ischaemia during endovascular thoracic interventions?",
   "Which is **not** associated with increased risk of **spinal cord ischemia** during endovascular thoracic interventions?"),
 A("The correct answer is {reveal}D: cerebrospinal fluid drainage. {state}Draining spinal fluid protects the cord; it does not endanger it.",
   ["Prior aortic surgery", "Hemodynamic instability", "Length of aortic coverage", "Cerebrospinal fluid drainage", "Left subclavian coverage"], 3,
   "**CSF drainage** protects the spinal cord: it lowers the risk of ischemia."),
 DIV,
 D("How the cord loses its blood",
   "{feed}The spinal cord is fed by segmental arteries from the aorta. {cover}A stent-graft covers them, and the cord becomes ischaemic. {coll}It now depends on collaterals: the left subclavian above, lumbar and pelvic arteries below. {drain}Draining spinal fluid lowers the pressure around the cord, so more blood gets in.",
   svg, steps, hidden=["#stent"]),
 P("What raises the risk",
   "So the risk rises with {a}a long coverage, {b}a covered left subclavian, {c}previous aortic surgery, which has already removed collaterals, {d}and hypotension.",
   [I("a", "Long aortic coverage", "More intercostal arteries lost", "bad", "alert"),
    I("b", "Left subclavian covered", "The vertebral route from above is lost", "bad", "alert"),
    I("c", "Prior aortic surgery", "Lumbar and pelvic collaterals already gone", "bad", "alert"),
    I("d", "Hypotension", "Cord perfusion = arterial pressure minus CSF pressure", "bad", "alert")]),
 R("Take home. {a}Cord perfusion is arterial pressure minus spinal fluid pressure: {b}keep the pressure up, and drain the fluid. {answer}Cerebrospinal fluid drainage protects the cord.",
   [("a", "Cord perfusion = **arterial pressure − CSF pressure**"), ("b", "Keep the blood pressure up, drain the CSF")],
   "D · **CSF drainage** is protective, not a risk"),
])
