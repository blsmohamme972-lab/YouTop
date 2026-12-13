from sb import *
from atlas import *
from parts import LIMA, SVG_RCA

RAD = "M452 300 C560 330 660 470 704 650"
GY, GH, SC = 330, 360, 0.22
B = lambda i, x, c, l: gauge(i, x, GY, 90, GH, c, l, 0.02)
svg = SVG("-60 0 1560 960", ext() + f"""
  <g id="gl">{tube(LIMA, 12, "art", cap="round")}</g>
  <g id="gr">{tube(RAD, 12, "art", cap="round")}</g>
  <g id="gv">{tube(SVG_RCA, 16, "ven", cap="round")}</g>
  {B("r1", 960, "#C0392B", "radial")}{B("v1", 1070, "#5B6EBA", "vein")}{B("r2", 1240, "#C0392B", "radial")}{B("v2", 1350, "#5B6EBA", "vein")}
  <text class="s" x="1060" y="{GY + GH + 90}" text-anchor="middle">1 year</text><text class="s" x="1340" y="{GY + GH + 90}" text-anchor="middle">7.7 years</text>
  <text class="s" x="1200" y="250" text-anchor="middle">grafts occluded</text>
  <text id="t1" x="1005" y="{GY - 14}" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#C0392B">8.2%</text><text id="t2" x="1115" y="{GY - 14}" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#5B6EBA">13.6%</text>
  <text id="t3" x="1285" y="{GY - 14}" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#C0392B">12.0%</text><text id="t4" x="1395" y="{GY - 14}" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#5B6EBA">19.7%</text>
  {lab("l-d", 960, 90, ["same patient: radial to", "one territory, vein to", "the other; LITA to the LAD"], cls="hl")}
""")

save(193, "RAPS: radial or vein", "193", [
 Q("The question. The Radial Artery Patency Study compared radial artery and saphenous vein grafts in a randomised trial. Which statement is correct?",
   "**RAPS**: radial artery vs saphenous vein grafts. Which is correct?"),
 A("The correct answer is {reveal}E. {state}Late functional occlusion was lower in radial artery grafts than in vein grafts.",
   ["Primary end point: all-cause death", "Angiography only for symptoms", "String sign in 30% of radial grafts", "Similar occlusion at one year", "Late occlusion lower in radial grafts"], 4,
   "Radial grafts **occlude less** late."),
 DIV,
 D("Two grafts, one patient",
   "{d}In each patient, a radial artery went to one coronary territory and a vein graft to the other, while the left internal thoracic artery went to the anterior wall. {o}At one year, fewer radial grafts were occluded: 8.2 against 13.6 percent. {l}At late angiography, a mean of 7.7 years, functional occlusion was 12.0 against 19.7 percent.",
   svg,
   [drw("#gl path", "d", dur=1.0), drw("#gr path", at=0.6, dur=1.0), drw("#gv path", at=1.2, dur=1.0, note="Within-patient randomisation: radial vs vein; LITA to LAD."), show("#l-d", at=0.4),
    to("#r1f", "o", attr=gset(GY, GH, 0.082 / SC), dur=1.2, note="1 year: complete occlusion 8.2% radial vs 13.6% vein."), show("#t1", at=1.0), to("#v1f", at=1.2, attr=gset(GY, GH, 0.136 / SC), dur=1.2), show("#t2", at=2.2),
    to("#r2f", "l", attr=gset(GY, GH, 0.12 / SC), dur=1.2, note="Late (mean 7.7 years): functional occlusion 12.0% vs 19.7%."), show("#t3", at=1.0), to("#v2f", at=1.2, attr=gset(GY, GH, 0.197 / SC), dur=1.2), show("#t4", at=2.2)],
   hidden=["#t1", "#t2", "#t3", "#t4", "#l-d"]),
 TB("How it was done", "{a}The primary end point was graft occlusion, not death. {b}Angiography was done by protocol, not only for symptoms. {c}The string sign, a diffuse narrowing, affected seven percent of radial grafts, not thirty.",
    ["Feature", "RAPS"],
    [ROW(["Primary end point", "**graft occlusion**"], "a"), ROW(["Angiography", "by **protocol**"], "b"), ROW(["String sign", "**7%** of radial grafts"], "c")]),
 R("Take home. {a}Radial grafts did better already at one year. {answer}Late occlusion was lower in radial grafts than in vein grafts.",
   [("a", "1 yr: **8.2%** vs 13.6% · late: **12.0%** vs 19.7%")],
   "E · Radial grafts: **fewer late occlusions**"),
])
