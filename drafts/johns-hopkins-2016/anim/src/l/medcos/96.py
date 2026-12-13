from sb import *
from atlas import *
from parts import ecg

svg = SVG("60 100 1180 820", f"""
  <text class="s" x="100" y="200">heart rate after hydralazine</text>
  <path id="e1" d="{ecg(100, 300, 500, 4)}" fill="none" stroke="#2F7D5B" stroke-width="4"/>
  <path id="e2" d="{ecg(600, 300, 500, 9)}" fill="none" stroke="#C0392B" stroke-width="4"/>
  <text id="t2" class="bad" x="700" y="220">reflex tachycardia: ischaemia</text>
  <text class="s" x="100" y="520">blood pressure under anaesthesia, after reserpine</text>
  <path id="bp" d="M100 640 L500 640 C600 640 650 760 1100 790" fill="none" stroke="#C0392B" stroke-width="7" stroke-linecap="round"/>
  <text id="t3" class="bad" x="700" y="700">catecholamines depleted</text>
""")

save(96, "Blood pressure drugs around surgery", "96", [
 Q("The question. Which drugs are safe during abdominal surgery in a seventy-five-year-old with hypertension and mild coronary disease?", "Elderly, **hypertension** + mild **CAD**: which drugs are safe?"),
 A("The answers are {reveal}A, B and D. {state}Nifedipine, atenolol and captopril.", ["Nifedipine", "Atenolol", "Hydralazine", "Captopril", "Reserpine"], [0, 1, 3], "**Nifedipine, atenolol, captopril**."),
 DIV,
 D("Two to avoid",
   "{h}Hydralazine dilates arteries, and the heart races in reflex. In coronary disease, that tachycardia can provoke ischaemia. {r}Reserpine depletes the body's catecholamines, and blood pressure can fall badly under anaesthesia.",
   svg,
   [drw("#e1", "h", dur=1.0), drw("#e2", at=1.0, dur=1.2, note="Hydralazine: reflex tachycardia."), show("#t2", at=1.6),
    drw("#bp", "r", dur=1.8, note="Reserpine: hypotension under anaesthesia."), show("#t3", at=1.2)],
   hidden=["#e1", "#e2", "#t2", "#bp", "#t3"]),
 CMP("Safe and unsafe",
   "{s}A beta-blocker such as atenolol, a calcium channel blocker such as nifedipine, and an ACE inhibitor such as captopril are safe. A beta-blocker should never be stopped suddenly before an operation. {u}Hydralazine and reserpine are best avoided.",
   SIDE("s", "Safe", "good", ["Atenolol", "Nifedipine", "Captopril"]),
   SIDE("u", "Avoid", "bad", ["Hydralazine: reflex tachycardia", "Reserpine: hypotension"])),
 R("Take home. {a}Keep the beta-blocker; avoid reflex tachycardia and depleted catecholamines. {answer}A, B and D.",
   [("a", "Safe: **atenolol, nifedipine, captopril**")],
   "A, B, D"),
])
