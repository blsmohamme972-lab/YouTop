from sb import *
from atlas import *
from parts import plaque, badge, SVG_RCA, LIMA

AX = 870
svg = SVG("-130 30 1090 930", ext() + f"""
  <g id="vg">{tube(SVG_RCA, 15, "ven", cap="round")}</g><g id="lima">{tube(LIMA, 12, "art", cap="round")}</g>
  <g id="vp">{plaque("v1", 352, 420, 10)}{plaque("v2", 312, 520, 10)}{plaque("v3", 318, 620, 10)}</g>
  <path id="vx" d="M290 500 L340 548 M340 500 L290 548" stroke="#B4342A" stroke-width="9" stroke-linecap="round" fill="none"/>
  <path d="M-100 {AX + 50} L940 {AX + 50}" stroke="#767D86" stroke-width="5"/>
  {"".join(f'<path d="M{-100 + i * 260} {AX + 38} L{-100 + i * 260} {AX + 62}" stroke="#767D86" stroke-width="5"/><text class="s" x="{-100 + i * 260}" y="{AX - 2 + 100}" text-anchor="middle">{t}</text>' for i, t in enumerate(("first operation", "5 years", "10 years", "15 years", "20 years")))}
  <g id="mk"><circle cx="-100" cy="{AX + 50}" r="16" fill="#C98A1B" stroke="#7A5210" stroke-width="4"/></g>
  {badge("b-m", -112, 110, "male gender", "#B4452F")}{badge("b-y", -112, 180, "younger age", "#B4452F")}{badge("b-n", -112, 250, "no IMA graft", "#B4452F")}
  {lab("l-v", -112, 700, ["vein graft", "fails"], (316, 560), "bad", frm=(0, 690), lh=30)}
  {lab("l-i", 790, 110, ["mammary:", "still open"], (716, 300), "good", frm=(830, 160))}
  {lab("l-r", -112, 820, ["reoperation"], cls="bad big")}
""")

save(142, "Reoperative coronary surgery", "29.2", [
 Q("The question. Which of the following is a predictor of reoperative coronary artery bypass grafting?",
   "Which is a **predictor of reoperative** CABG?"),
 A("The correct answer is {reveal}B. {state}Male gender.",
   ["Older age at initial operation", "Male gender", "Use of internal mammary artery graft", "Single vessel disease", "Preserved functional status"], 1,
   "**Male gender** predicts reoperative CABG."),
 DIV,
 D("Outliving the grafts",
   "{f}After the first operation, time works on the grafts. {v}Vein grafts take up atheroma, year after year, and many close. {i}A mammary artery graft usually stays open. {r}A patient who lives long enough, with failing grafts, comes back for a second operation. {p}So the predictors are male gender, a younger age at the first operation, and no mammary graft.",
   svg,
   [drw("#vg path", "f", dur=1.0, note="The first operation: a vein graft and a mammary graft."), drw("#lima path", at=0.4, dur=1.0),
    to("#mk", "v", x=520, dur=3.0, ease="none", note="Vein grafts develop atheroma with time, and many occlude."), show("#v1, #v2, #v3", at=0.8, pop=True, stagger=0.6), show("#vx", at=2.8, pop=True), to("#vg .body, #vg .hi", at=2.6, stroke="#9AA1B5", dur=0.6), show("#l-v", at=3.0),
    show("#l-i", "i", note="An internal mammary artery graft protects against reoperation."), pulse("#lima", at=0.2, times=2, scale=1.02),
    to("#mk", "r", x=780, dur=1.6, ease="none", note="Long survival with failing grafts leads to reoperation."), show("#l-r", at=1.0, pop=True),
    show("#b-m", "p", pop=True, note="Predictors: male gender, younger age at the first operation, no mammary graft."), show("#b-y", at=1.2, pop=True), show("#b-n", at=2.6, pop=True)],
   hidden=["#v1", "#v2", "#v3", "#vx", "#b-m", "#b-y", "#b-n", "#l-v", "#l-i", "#l-r"]),
 WN("Why not the others? {a}Younger age, not older, predicts reoperation. {c}A mammary artery graft protects. {d}Single vessel disease and preserved function do not predict it.",
    [W("a", "A · older age", "it is **younger** age that predicts"), W("c", "C · IMA graft", "it **protects** against reoperation"), W("d", "D, E · single vessel, good function", "not predictors")]),
 R("Take home. {a}Reoperation needs time for grafts to fail. {answer}Male gender is a predictor of reoperative coronary bypass.",
   [("a", "Young at first operation, no IMA: **more reoperation**")],
   "B · **Male gender**"),
])
