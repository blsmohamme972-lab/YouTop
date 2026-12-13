from sb import *
from atlas import *

svg = SVG("60 100 1220 800", f"""
  <g id="pump"><rect x="100" y="320" width="200" height="200" rx="30" fill="#CBD0D5" stroke="#767D86" stroke-width="4"/><text class="s" x="200" y="430" text-anchor="middle">pump</text></g>
  {tube("M300 380 C420 300 560 300 640 360", 30, "art", "art")}
  <g id="tis"><ellipse cx="760" cy="420" rx="140" ry="110" fill="#F0C9B0" stroke="#B0805E" stroke-width="4"/><text class="s" x="760" y="430" text-anchor="middle">tissues</text></g>
  {tube("M640 480 C560 560 420 560 300 470", 30, "ven", "ven")}
  <path id="fo" d="M300 380 C420 300 560 300 640 360" fill="none" stroke="none"/><path id="fv" d="M640 480 C560 560 420 560 300 470" fill="none" stroke="none"/>
  <g id="g1">{gauge("sv", 1000, 260, 100, 420, "#2D6CB0", "SvO2", 0.78)}</g>
  <text id="t78" x="1050" y="240" text-anchor="middle" style="font-size:36px;font-weight:700;fill:#2D6CB0">78%</text>
  {lab("l-s", 380, 680, ["venous blood still 75-80% saturated:", "the tissues got all they needed"], cls="good")}
""")

save(102, "Is the bypass flow enough", "102", [
 Q("The question. What best indicates adequate flow during cardiopulmonary bypass?", "Best sign of **adequate bypass flow**?"),
 A("The answer is {reveal}C. {state}A mixed venous haemoglobin saturation of seventy-eight percent.", ["BP 90/50", "Arterial PO2 230", "Mixed venous saturation 78%", "CVP 1 mm Hg", "Lactate 6 mg/dl"], 2,
   "**SvO2 78%**."),
 DIV,
 D("What comes back",
   "{o}The pump sends oxygenated blood to the tissues. {t}They take what they need. {v}If the blood returning to the pump is still about seventy-five to eighty percent saturated, the tissues received enough: the flow is adequate.",
   svg,
   [show("#pump", "o", dur=0.4), flow("#fo", at=0.3, count=5, dur=1.4, color="#C0392B", r=9, note="Arterial flow from the pump."),
    pulse("#tis", "t", times=2, scale=1.03, note="Tissues extract oxygen."),
    flow("#fv", "v", count=5, dur=1.4, color="#2D6CB0", r=9), show("#g1", at=0.4, dur=0.4), show("#t78", at=0.8, pop=True, note="SvO2 75-80%: adequate perfusion."), show("#l-s", at=1.0)],
   hidden=["#g1", "#t78", "#l-s"]),
 WN("{a}Blood pressure depends on resistance as much as on flow. {b}A high arterial oxygen says nothing about delivery to the tissues. {d}A low venous pressure only shows good drainage, {e}and lactate rises late.",
    [W("a", "Blood pressure", "Depends on **resistance**."), W("b", "Arterial PO2", "Not **delivery**."), W("d", "CVP 1", "Only **drainage**."), W("e", "Lactate", "Rises **late**.")]),
 R("Take home. {a}Read what returns from the tissues. {answer}Mixed venous saturation of seventy-eight percent.",
   [("a", "**SvO2** shows adequate flow")],
   "C · **SvO2 78%**"),
])
