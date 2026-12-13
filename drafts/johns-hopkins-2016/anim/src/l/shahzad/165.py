from sb import *
from atlas import *
from parts import lv_long, lv_morph, LVN, LVD, SCAR

svg = SVG("100 40 1160 940", DEFS + lv_long(LVD) + f"""
  <path id="scar" class="neutral" d="{SCAR}"/>
  <g id="pt"><ellipse cx="450" cy="744" rx="54" ry="18" fill="#FBF9F4" stroke="#6F6A60" stroke-width="4"/><ellipse cx="450" cy="744" rx="44" ry="11" {STITCH}/></g>
  <rect x="860" y="250" width="300" height="470" rx="18" fill="#FBF9F4" stroke="#DDD8CF" stroke-width="3"/>
  <text class="s" x="1010" y="292" text-anchor="middle">fall in end-systolic</text><text class="s" x="1010" y="324" text-anchor="middle">volume index</text>
  {gauge("gs", 900, 380, 90, 260, "#2F7D5B", "CABG+SVR", 0.0)}{gauge("gc", 1030, 380, 90, 260, "#7F92D6", "CABG", 0.0)}
  <text id="ts" x="945" y="370" text-anchor="middle" style="font-size:32px;font-weight:700;fill:#2F7D5B">−19%</text>
  <text id="tc" x="1075" y="370" text-anchor="middle" style="font-size:32px;font-weight:700;fill:#5B6EBA">−6%</text>
  {lab("l-d", 860, 120, ["ischaemic failure:", "EF 35% or less,", "anterior scar"], (450, 760), "bad", frm=(854, 114))}
  {lab("l-r", 860, 120, ["reconstruction", "excludes the scar:", "a smaller ventricle"], cls="good")}
""")

save(165, "STICH: ventricular reconstruction", "165", [
 Q("The question. In ischaemic heart failure, STICH asked whether surgical ventricular reconstruction added to bypass grafting does better than bypass alone. Which is correct?",
   "**STICH**: CABG plus ventricular reconstruction vs CABG alone. Which is correct?"),
 A("The correct answer is {reveal}B. {state}Surgical ventricular reconstruction brought no greater improvement in symptoms.",
   ["Randomised CABG alone vs SVR alone", "No greater improvement in symptoms", "Greater improvement in exercise tolerance",
    "A greater fall in deaths", "A greater fall in cardiac admissions"], 1,
   "**No greater improvement** in symptoms."),
 DIV,
 D("Smaller, but not better",
   "{d}The patients had ischaemic heart failure, an ejection fraction of thirty-five percent or less, and a large anterior scar. {r}Reconstruction excludes the scar and makes the ventricle smaller. {v}It cut the end-systolic volume index by nineteen percent, against six percent with bypass alone.",
   svg,
   [show("#scar", "d", note="EF ≤ 35%, dominant anterior dysfunction."), show("#l-d", at=0.3)]
   + lv_morph(to, LVN, 1.8, cue="r", note="SVR: the scar excluded, the LV made smaller.") + [hide("#scar", "r", at=0.6, dur=0.6), show("#pt", at=1.0, pop=True), hide("#l-d", dur=0.2), show("#l-r", at=0.4),
    to("#gsf", "v", attr=gset(380, 260, 0.95), dur=1.2, note="ESVI −19% with SVR vs −6% with CABG alone."), show("#ts", at=1.0), to("#gcf", at=1.4, attr=gset(380, 260, 0.30), dur=1.0), show("#tc", at=2.2)],
   hidden=["#scar", "#pt", "#ts", "#tc", "#l-d", "#l-r"]),
 TB("What the patients felt", "{a}Yet symptoms and exercise tolerance improved to the same degree in both groups. {b}And death or admission for cardiac causes was the same.",
    ["Outcome", "CABG + SVR vs CABG"],
    [ROW(["Symptoms", "**same** improvement"], "a", hi=True), ROW(["Exercise tolerance", "**same** improvement"], "a"), ROW(["Death or cardiac admission", "**same** rate"], "b")]),
 WN("{a}The randomisation was bypass alone against bypass plus reconstruction, never reconstruction alone. {c}And exercise tolerance was not better: that is the tempting wrong option.",
    [W("a", "SVR alone as an arm", "Both arms had **CABG**."), W("c", "Better exercise tolerance", "**Not found**: the same in both.")]),
 R("Take home. {a}Reconstruction made the ventricle smaller. {answer}It did not make patients feel better than bypass alone.",
   [("a", "ESVI **−19%** vs −6%")],
   "B · **No greater** symptom improvement"),
])
