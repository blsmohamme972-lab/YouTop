from sb import *
from atlas import *

GL = "M640 360 L660 640 C662 660 676 670 700 670 L780 670 C804 670 818 660 820 640 L840 360 Z"
svg = SVG("60 120 1160 860", kidney() + f"""
  <path id="ur" d="M402 442 C440 470 450 560 446 780 L446 900" fill="none" stroke="none"/>
  <path id="glass" d="{GL}" fill="#E8F1F8" stroke="#7F92D6" stroke-width="5"/>
  <rect id="wat" x="652" y="440" width="176" height="226" rx="10" fill="#AEC8EC" opacity=".9"/>
  <path id="sip" d="M740 430 C760 360 860 330 960 360 C1000 372 1020 400 1030 440" fill="none" stroke="none"/>
  {gauge("bv", 980, 360, 100, 400, "#C0392B", "blood volume", 0.8)}
  <text id="tna" x="1030" y="320" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#C0392B">Na⁺ rises</text>
  {lab("l-a", 600, 170, ["little ADH: the kidney", "cannot concentrate;", "large volumes of", "dilute urine"], (444, 640), "bad", frm=(594, 164))}
  {lab("l-t", 600, 170, ["thirst: he drinks", "as much as he loses"], cls="good")}
  {lab("l-u", 600, 170, ["no water (unconscious):", "the volume falls"], cls="bad")}
""")

save(168, "Diabetes insipidus", "168", [
 Q("The question. After an embolic stroke, a fifty-six year old has diabetes insipidus. His blood volume stays near normal. Why?",
   "**Diabetes insipidus**: why does blood volume stay near normal?", facts=["56 years old", "After an embolic stroke"]),
 A("The correct answer is {reveal}B. {state}Water intake is appropriately adjusted.",
   ["Renin-angiotensin is stimulated", "Water intake is appropriately adjusted", "Plasma oncotic pressure rises",
    "Sympathetic reflexes cut filtration", "Renal blood flow falls"], 1,
   "**Thirst**: water intake matches the loss."),
 DIV,
 D("Thirst fills the gap",
   "{a}Too little vasopressin reaches the kidneys. They cannot concentrate the urine, and large volumes of dilute urine are lost. {t}But thirst makes him drink as much as he loses, so the blood volume stays near normal. {u}Only when water is denied, as in an unconscious patient, does the volume fall and the sodium rise.",
   svg,
   [show("#l-a", "a", note="Little ADH: large volumes of dilute urine."), flow("#ur", at=0.3, until="u", count=8, dur=1.0, color="#D9C55A", r=10),
    hide("#l-a", "t", dur=0.2), show("#l-t", at=0.3, note="Thirst: intake matches loss; blood volume near normal."), flow("#sip", at=0.5, until="u", count=6, dur=1.0, color="#7F92D6", r=10), pulse("#bvf", at=1.0, times=2, scale=1.03),
    hide("#l-t", "u", dur=0.2), show("#l-u", at=0.3, note="Water denied: volume falls, sodium rises."), to("#wat", at=0.2, attr={"y": 640, "height": 26}, dur=1.2), to("#bvf", at=0.8, attr=gset(360, 400, 0.35), dur=1.6), show("#tna", at=2.0)],
   hidden=["#tna", "#l-a", "#l-t", "#l-u"]),
 WN("{a}The renin-angiotensin system does help, but only for a short time. {c}A rise in oncotic pressure is short-lived too. {d}And sympathetic reflexes that cut filtration need extreme stimuli, such as haemorrhage.",
    [W("a", "Renin-angiotensin", "Helps, but only **short term**."), W("c", "Oncotic pressure rises", "Also a **short-term** effect."), W("d", "Sympathetic reflexes", "Only under **extreme** stimuli, such as bleeding.")]),
 R("Take home. {a}Without vasopressin, the kidney loses water. {answer}Thirst makes him drink it back, so the volume holds.",
   [("a", "No ADH: dilute urine, **lost water**")],
   "B · **Water intake** is adjusted"),
])
