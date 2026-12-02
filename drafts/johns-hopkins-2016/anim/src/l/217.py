from sb import *

def bar(bid, x, y, ang=0):
    return f'<g id="{bid}" transform="rotate({ang} {x} {y})"><rect x="{x-22}" y="{y-7}" width="44" height="14" rx="5" fill="#F87171" stroke="#0C0B0A" stroke-width="2"/></g>'
CS = 'fill="none" stroke="#FFD166" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"'
P_AV = "M210 190 C270 230 330 300 380 360"
P_HIS = "M380 360 L396 424"
P_R = "M396 424 C380 520 330 590 290 640"
P_LA = "M396 424 L430 462 C470 474 510 496 540 520"
P_LP = "M396 424 L430 462 C456 540 480 620 500 690"

svg = SVG("60 80 800 730", f"""
  <path d="M170 140 C100 220 96 420 190 590 C262 706 372 770 398 780 C470 762 590 690 630 530 C664 380 610 210 520 158 C430 110 260 104 170 140 Z" fill="#1B1315" stroke="rgba(255,255,255,.25)" stroke-width="4"/>
  <path d="M120 372 C240 330 480 330 646 400" fill="none" stroke="rgba(255,255,255,.14)" stroke-width="4"/>
  <path d="M388 380 L400 776" fill="none" stroke="rgba(255,255,255,.14)" stroke-width="4"/>
  <text class="mono" x="270" y="300" text-anchor="middle" style="font-size:22px">ATRIA</text>
  <text class="mono" x="300" y="560" text-anchor="middle" style="font-size:22px">RV</text><text class="mono" x="510" y="610" text-anchor="middle" style="font-size:22px">LV</text>
  <path d="{P_AV}" {CS} stroke-dasharray="3 12"/><path d="{P_HIS}" {CS}/><path d="{P_R}" {CS}/><path id="laf" d="{P_LA}" {CS}/><path d="{P_LP}" {CS}/>
  <circle cx="210" cy="190" r="20" fill="#FFD166" stroke="#0C0B0A" stroke-width="3"/>
  <circle id="avn" cx="380" cy="360" r="18" fill="#FFD166" stroke="#0C0B0A" stroke-width="3"/>
  <text x="242" y="184" style="font-size:27px">SA node</text>
  <text x="408" y="350" style="font-size:27px">AV node</text>
  <text class="s" x="282" y="676" text-anchor="middle" style="font-size:23px">right bundle</text>
  <text class="s" x="560" y="560" style="font-size:23px">anterior</text>
  <text class="s" x="516" y="726" style="font-size:23px">posterior</text>
  <path id="f-av" d="{P_AV} L396 424" fill="none"/><path id="f-r" d="{P_R}" fill="none"/><path id="f-la" d="{P_LA}" fill="none"/><path id="f-lp" d="{P_LP}" fill="none"/>
  {bar("x-la", 486, 482, 25)}{bar("x-r", 350, 560, -55)}{bar("x-l", 414, 444, 45)}{bar("x-his", 388, 392, -14)}
  <g id="l-1"><text class="sky" x="668" y="300">First-degree:</text><text class="sky" x="668" y="336">a slow node</text></g>
  <g id="l-2"><text class="bad" x="668" y="430">One fascicle</text><text class="bad" x="668" y="466">blocked</text></g>
  <g id="v-no"><text class="big good" x="668" y="570">No pacing</text><text class="s" x="668" y="604">every beat arrives</text></g>
  <g id="l-3"><text class="bad" x="668" y="300">Alternating</text><text class="bad" x="668" y="336">bundle block</text></g>
  <g id="l-4"><text class="bad" x="668" y="430">Complete</text><text class="bad" x="668" y="466">block</text></g>
  <g id="v-yes"><text class="big bad" x="668" y="570">Pace</text><text class="s" x="668" y="604">class I</text></g>
""")

save(217, "Permanent pacing", "44.2", [
 Q("The question. Which of these is not a class 1 indication for a permanent pacemaker?",
   "Which of the following is **not** a **class I** indication for a permanent pacemaker?"),
 A("The correct answer is {reveal}C: asymptomatic left anterior fascicular block with first-degree AV block. {state}No symptoms, and every beat conducts: no pacemaker.",
   ["Sinus node dysfunction with symptomatic bradycardia", "AVB in symptom-free patients in AF with pauses >5 seconds",
    "Asymptomatic LAFB and first degree AVB", "Third degree AVB that results from required drug therapy for medical conditions",
    "Alternating RBBB and LBBB"], 2,
   "Asymptomatic **left anterior fascicular block with first-degree AV block** needs no pacemaker."),
 DIV,
 D("Does every beat get through?",
   "{normal}Every impulse runs from the sinus node through the AV node, the bundle of His, and three fascicles. {first}A first-degree block only slows the AV node. {lafb}A blocked anterior fascicle still leaves two ways down. Every beat arrives: no pacemaker. {alt}But when right and left bundle branch block alternate, {third}complete block is near, and pacing is class 1.",
   svg,
   [flow("#f-av", "normal", until="third", count=3, dur=1.5, color="#FFF3C4", r=7, note="Sinus node, AV node, His bundle, then three fascicles."),
    flow("#f-r", until="alt", count=2, dur=1.3, color="#FFF3C4", r=7, at=0.6), flow("#f-la", until="lafb", count=2, dur=1.3, color="#FFF3C4", r=7, at=0.6),
    flow("#f-lp", until="alt", count=2, dur=1.3, color="#FFF3C4", r=7, at=0.6),
    to("#avn", "first", fill="#7DD3FC", dur=0.4, note="First-degree block: the AV node is only slow. Every impulse passes."), show("#l-1"),
    show("#x-la", "lafb", pop=True, note="A blocked anterior fascicle leaves two ways down: every beat arrives."), to("#laf", stroke="#6B7280", dur=0.4),
    show("#l-2", at=0.2), show("#v-no", at=1.6, pop=True),
    hide("#l-1, #l-2, #v-no, #x-la", "alt", dur=0.3), to("#laf", stroke="#FFD166", dur=0.3), to("#avn", fill="#FFD166", dur=0.3),
    show("#x-r", at=0.2, note="Alternating right and left bundle branch block: both bundles are failing."), show("#x-l", at=0.2), show("#l-3", at=0.2),
    to("#x-r", opacity=0.15, dur=0.45, repeat=7, yoyo=True, at=0.5), to("#x-l", opacity=0.15, dur=0.45, repeat=7, yoyo=True, at=0.95),
    show("#x-his", "third", pop=True, note="Complete block is near: a class I indication for pacing."), show("#l-4"), show("#v-yes", at=0.5, pop=True)]),
 P("Class I indications",
   "Class 1 also includes {a}sinus node dysfunction with symptomatic bradycardia, {b}atrial fibrillation with pauses over 5 seconds, {c}third-degree block, even when caused by a drug the patient needs, {d}and alternating bundle branch block.",
   [I("a", "Sinus node dysfunction", "With symptomatic bradycardia", "good", "check"),
    I("b", "AV block in AF with pauses over 5 s", "Even without symptoms", "good", "check"),
    I("c", "Third-degree AV block", "Even when caused by a drug that must be continued", "good", "check"),
    I("d", "Alternating bundle branch block", None, "good", "check")]),
 R("Take home. {a}Pace for symptoms, or when complete block threatens. {answer}An asymptomatic fascicular block with a long PR interval is not class 1.",
   [("a", "Pace for **symptoms**, or when **complete block** threatens")],
   "C · Asymptomatic **LAFB + first-degree AV block:** no pacemaker"),
])
