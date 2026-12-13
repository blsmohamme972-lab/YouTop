from sb import *
from atlas import *
from parts import ecg

svg = SVG("60 100 1180 800", f"""
  <g id="thy"><path d="M220 280 C180 220 200 160 260 170 C300 176 310 220 300 260 L340 260 C330 220 340 176 380 170 C440 160 460 220 420 280 C390 330 330 330 320 300 C310 330 250 330 220 280 Z" fill="#E7B7A3" stroke="#A9574A" stroke-width="4"/></g>
  <path id="e1" d="{ecg(520, 260, 600, 4)}" fill="none" stroke="#2F7D5B" stroke-width="4"/>
  <path id="e2" d="{ecg(520, 420, 600, 9)}" fill="none" stroke="#C0392B" stroke-width="4"/>
  {lab("l-t", 120, 460, ["an overactive thyroid", "speeds the heart and", "raises oxygen demand:", "it can cause or mimic angina"], (320, 280), "bad")}
""")

save(143, "Working up suspected coronary disease", "143", [
 Q("The question. In the workup of a forty-five-year-old with suspected coronary disease, which statement is true?", "**Workup** of suspected CAD: which is true?"),
 A("The answer is {reveal}A. {state}Thyroid tests are done to rule out hyperthyroidism.",
   ["Thyroid tests rule out hyperthyroidism", "Positive stress ECG: ST elevation", "Dipyridamole raises perfusion pressure", "Persistent thallium defect: reversible ischaemia"], 0, "**Thyroid tests**."),
 DIV,
 D("A hidden driver",
   "{t}Hyperthyroidism speeds the heart and raises the muscle's oxygen demand. It can cause angina, or mimic it. {e}So thyroid tests are part of the workup, to rule it out.",
   svg,
   [show("#thy", "t", dur=0.6, note="Hyperthyroidism."), drw("#e1", at=0.4, dur=1.0), drw("#e2", at=1.4, dur=1.2, note="Tachycardia: more oxygen demand."), show("#l-t", at=1.6)],
   hidden=["#thy", "#e1", "#e2", "#l-t"]),
 TB("Reading the other tests",
   "{s}A positive stress ECG shows ST depression, not elevation. {d}Dipyridamole dilates normal coronaries; it does not raise perfusion pressure. {f}A thallium defect that persists means scar; one that fills in means reversible ischaemia.",
   ["Test", "What it means"],
   [ROW(["Positive stress ECG", "ST depression"], "s"), ROW(["Dipyridamole", "Vasodilator, not pressure"], "d"), ROW(["Persistent thallium defect", "Scar"], "f"), ROW(["Filling-in defect", "Reversible ischaemia"])]),
 R("Take home. {a}Check the thyroid; read the tests right. {answer}A.",
   [("a", "CAD workup: **thyroid** tests")],
   "A · **Thyroid**"),
])
