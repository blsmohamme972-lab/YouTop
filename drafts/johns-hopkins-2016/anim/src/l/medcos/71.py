from sb import *
from atlas import *
from parts import lv_long, lv_morph, LVN, LVD

svg = SVG("100 40 1200 960", lv_long(LVN) + f"""
  <path id="jet" d="M450 300 C440 420 436 560 450 700" fill="none" stroke="none"/>
  <g id="rN"><path d="M322 520 L578 520" stroke="#2F7D5B" stroke-width="6" stroke-linecap="round"/><path d="M322 500 L322 540 M578 500 L578 540" stroke="#2F7D5B" stroke-width="6"/></g>
  <g id="rD"><path d="M214 520 L686 520" stroke="#C0392B" stroke-width="6" stroke-linecap="round"/><path d="M214 500 L214 540 M686 500 L686 540" stroke="#C0392B" stroke-width="6"/></g>
  {lab("l-j", 800, 200, ["moderate aortic leak", "back into the ventricle"], (450, 360), "")}
  {lab("l-n", 800, 440, ["end-systolic size normal:", "medicines, and echo", "follow-up"], (578, 520), "good")}
  {lab("l-d", 800, 680, ["end-systolic size above", "about 50 to 55 mm: the", "ventricle starts to fail"], (686, 520), "bad")}
""")

save(71, "Aortic regurgitation: when to wait", "71", [
 Q("The question. In which situation is medical management of aortic insufficiency logical?", "**Aortic insufficiency**: when is medical management logical?"),
 A("The answer is {reveal}A. {state}Moderate insufficiency with a normal end-systolic dimension.",
   ["Moderate AI, normal end-systolic dimension", "Moderate-severe AI with cardiomegaly", "Moderate AI with heart failure", "Moderate AI, end-systolic 70 mm"], 0,
   "**Normal end-systolic dimension**."),
 DIV,
 D("Watch the ventricle",
   "{j}In chronic aortic insufficiency, blood leaks back into the ventricle with every beat. {n}While its end-systolic size is normal, medicines and follow-up with echocardiography are enough. {d}When the end-systolic dimension grows past about fifty to fifty-five millimetres, the ventricle is starting to fail, and the valve should be replaced before the damage is permanent.",
   svg,
   [flow("#jet", "j", count=7, dur=1.6, color="#C0392B", r=8, note="Chronic aortic regurgitation."), show("#l-j", at=0.4),
    show("#rN", "n", dur=0.5, note="Normal end-systolic dimension: medical follow-up."), show("#l-n", at=0.4),
    hide("#rN", "d", dur=0.3)] + lv_morph(to, LVD, 1.6, at=0.0) + [show("#rD", "d", at=1.2, dur=0.5, note="ESD > 50-55 mm: operate."), show("#l-d", "d", at=1.4)],
   hidden=["#rN", "#rD", "#l-j", "#l-n", "#l-d"]),
 CMP("Wait, or operate",
   "{m}Moderate insufficiency with a normal end-systolic size: wait and watch. {o}Cardiomegaly on the chest film, heart failure, or an end-systolic dimension of seventy millimetres: operate.",
   SIDE("m", "Medical", "good", ["Moderate AI", "Normal end-systolic size", "Echo follow-up"]),
   SIDE("o", "Operate", "bad", ["Cardiomegaly", "Heart failure", "End-systolic 70 mm"])),
 R("Take home. {a}Watch the end-systolic size. {answer}Moderate insufficiency with a normal ventricle.",
   [("a", "Normal **ESD**: medical management")],
   "A · **Normal ESD**"),
])
