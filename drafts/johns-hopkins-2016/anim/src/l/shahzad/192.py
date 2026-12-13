from sb import *
from atlas import *
from parts import LIMA, SVG_RCA, badge

PL = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#E6B94F" stroke="#7A6520" stroke-width="2.5"/>' for x, y in ((356, 420), (338, 452), (322, 486), (312, 520), (330, 438), (316, 470), (306, 506), (310, 560), (318, 600)))
GY, GH, SC = 300, 380, 0.12
svg = SVG("-60 0 1500 960", ext() + f"""
  <g id="vg">{tube(SVG_RCA, 16, "ven", cap="round")}</g>
  <g id="ag">{tube(LIMA, 12, "art", cap="round")}</g>
  <g id="pl">{PL}</g>
  {gauge("a1", 1000, GY, 110, GH, "#C0392B", "aspirin", 0.02)}{gauge("a2", 1170, GY, 110, GH, "#2F7D5B", "+ clopidogrel", 0.02)}
  <text class="s" x="1140" y="250" text-anchor="middle">vein graft occlusion</text>
  <text id="v1" x="1055" y="{GY - 14}" text-anchor="middle" style="font-size:32px;font-weight:700;fill:#C0392B">10.8%</text>
  <text id="v2" x="1225" y="{GY - 14}" text-anchor="middle" style="font-size:32px;font-weight:700;fill:#2F7D5B">6.6%</text>
  {lab("l-v", 1000, 100, ["platelets clump in", "vein grafts early"], (330, 470), "bad", frm=(994, 94))}
  {lab("l-a", 1000, 100, ["arterial grafts:", "no difference"], (720, 300), "good", frm=(994, 94))}
""")

save(192, "Dual antiplatelets after CABG", "192", [
 Q("The question. After bypass grafting, aspirin is standard, and adding clopidogrel is debated. Which statement about dual antiplatelet therapy is correct?",
   "Aspirin **+ clopidogrel** after **CABG**: which is correct?"),
 A("The correct answer is {reveal}C. {state}In-hospital or thirty-day mortality is lower with dual antiplatelet therapy.",
   ["Early occlusion is similar", "Single therapy loses more arterial grafts", "Lower in-hospital or 30-day mortality with dual therapy",
    "Less angina or perioperative MI with dual therapy", "Significantly more major bleeding with dual therapy"], 2,
   "**Lower 30-day mortality** with dual therapy."),
 DIV,
 D("Platelets in the vein",
   "{v}Early occlusion of vein grafts is the main concern after bypass. Platelets clump in them. {b}With aspirin alone, 10.8 percent were lost; with clopidogrel added, 6.6. {a}Arterial grafts showed no difference.",
   svg,
   [show("#pl", "v", dur=0.4, note="Early saphenous vein graft occlusion: platelet aggregation."), pulse("#pl", at=0.5, times=2, scale=1.2), show("#l-v", at=0.3),
    to("#a1f", "b", attr=gset(GY, GH, 0.108 / SC), dur=1.4, note="Vein graft loss 10.8% aspirin vs 6.6% dual."), show("#v1", at=1.2), to("#a2f", at=1.4, attr=gset(GY, GH, 0.066 / SC), dur=1.2), show("#v2", at=2.4), to("#pl", at=1.6, opacity=0.35, dur=0.8),
    pulse("#ag", "a", times=2, scale=1.02, note="No effect on arterial graft patency."), hide("#l-v", dur=0.2), show("#l-a", at=0.3)],
   hidden=["#pl", "#v1", "#v2", "#l-v", "#l-a"]),
 TB("The rest of the results", "{m}In-hospital or thirty-day mortality was lower with dual therapy: 0.8 against 1.9 percent. {b}Major bleeding only trended up. {c}Angina and infarction did not differ. {e}Most of the twenty-five thousand patients came from observational studies, so this is weaker evidence.",
    ["Outcome", "Dual vs aspirin alone"],
    [ROW(["30-day mortality", "**0.8%** vs 1.9%"], "m", hi=True), ROW(["Major bleeding", "a trend only, **not significant**"], "b"),
     ROW(["Angina · perioperative MI", "**no difference**"], "c"), ROW(["Evidence", "mostly **observational**"], "e")]),
 R("Take home. {a}Clopidogrel kept more vein grafts open, but did not help arterial ones. {answer}Thirty-day mortality was lower with dual therapy.",
   [("a", "Vein grafts lost **10.8%** vs 6.6%")],
   "C · **Lower 30-day mortality**"),
])
