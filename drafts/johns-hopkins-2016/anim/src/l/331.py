from sb import *
from atlas import *

LAB = """
  <path id="f1" fill="none" stroke="none" d="M390 880 C392 700 396 400 396 90"/><path id="f2" fill="none" stroke="none" d="M450 880 L450 90"/><path id="f3" fill="none" stroke="none" d="M510 880 C508 700 504 400 504 90"/>
  <path id="jet" fill="none" stroke="none" d="M450 880 L450 90"/>
  <g id="l-d"><path class="lead" d="M356 440 L110 300"/><circle class="dot" cx="110" cy="300" r="5"/><text class="s" x="98" y="276" text-anchor="end">a dome,</text><text class="s" x="98" y="308" text-anchor="end">fused commissures</text></g>
  <g id="l-a"><path d="M324 560 L576 560 M324 546 L324 574 M576 546 L576 574" fill="none" stroke="#25282D" stroke-width="3.5"/><path class="lead" d="M310 520 L110 470"/><circle class="dot" cx="110" cy="470" r="5"/><text class="good" x="98" y="446" text-anchor="end">annulus:</text><text class="good" x="98" y="480" text-anchor="end">normal or small</text></g>
  <g id="l-p"><path class="lead" d="M644 290 L740 200"/><circle class="dot" cx="740" cy="200" r="5"/><text class="s" x="720" y="150">trunk widens</text><text class="s" x="720" y="182">beyond the jet</text></g>
  <g id="l-h"><path class="lead" d="M200 760 L110 760"/><circle class="dot" cx="110" cy="760" r="5"/><text class="s" x="98" y="736" text-anchor="end">right ventricle:</text><text class="s" x="98" y="768" text-anchor="end">normal size,</text><text class="s" x="98" y="800" text-anchor="end">thick wall</text></g>
"""
svg1 = SVG("-180 40 1140 880", ps_outflow() + LAB)
svg2 = SVG("-180 40 1140 880", ps_outflow(ps=True) + f"""
  <path id="cath" d="M450 900 L450 150" fill="none" stroke="#25282D" stroke-width="5" stroke-linecap="round"/>
  <ellipse id="bal" cx="450" cy="440" rx="16" ry="150" fill="#FBF9F4" fill-opacity=".8" stroke="#6F6A60" stroke-width="3.5"/>
  <g id="l-g"><text class="bad big" x="-170" y="170">Peak gradient</text><text class="bad big" x="-170" y="218">40 to 50 mm Hg</text><text class="s" x="-170" y="258">or a critical newborn</text></g>
  <g id="l-b"><text class="good big" x="-170" y="170">Balloon</text><text class="good big" x="-170" y="218">valvuloplasty</text><text class="s" x="-170" y="258">splits the commissures</text></g>
""")

save(331, "Pulmonary stenosis", "70.1", [
 Q("The question. Which is correct regarding pulmonary stenosis?",
   "Which is correct regarding **pulmonary stenosis**?"),
 A("The correct answer is {reveal}C. {state}The pulmonary annulus is either normal, or smaller than expected.",
   ["The valve is typically flat with central leaflet fusion", "The RV is usually smaller than normal", "The pulmonary annulus is either normal or smaller than expected",
    "If the RV is enlarged, this portends a better prognosis", "Intervention is indicated with a mean gradient above 30 mm Hg"], 2,
   "The **annulus** is normal or smaller than expected."),
 DIV,
 D("A dome with a hole",
   "{n}A normal pulmonary valve opens wide. {d}In pulmonary stenosis the commissures are fused, and the valve becomes a dome with a small opening at its top. {j}Blood squeezes through as a jet, and the trunk beyond it widens. {a}The annulus itself stays normal, or small. {h}The ventricle keeps its size, and thickens.",
   svg1,
   [flow("#f1", "n", until="d", count=4, dur=1.8, color="#FBF9F4", r=9, note="Normal valve: the leaflets open fully."), flow("#f2", at=0.2, until="d", count=4, dur=1.8, color="#FBF9F4", r=9), flow("#f3", at=0.4, until="d", count=4, dur=1.8, color="#FBF9F4", r=9),
    to("#lfL path", "d", attr={"d": PSV["domeL"]}, dur=1.4, note="Stenosis: a dome with fused commissures and a small central opening."), to("#lfR path", attr={"d": PSV["domeR"]}, dur=1.4), show("#l-d", at=1.0),
    flow("#jet", "j", until="h", count=7, dur=1.0, color="#FBF9F4", r=7, note="A jet, and post-stenotic dilation of the trunk."), to("#pal path", at=0.6, attr={"d": PSV["paD"]}, dur=1.8), show("#l-p", at=1.4),
    pulse("#l-a", "a", note="The annulus is normal or smaller than expected."), show("#l-a"),
    to("#rvc", "h", attr={"d": PSV["rvH"]}, dur=1.6, note="The right ventricle: normal in size, hypertrophied."), show("#l-h", at=0.6)],
   hidden=["#l-d", "#l-a", "#l-p", "#l-h"]),
 D("Opening the dome",
   "{g}Treatment is due at a peak gradient of about forty to fifty millimetres of mercury, or for any critical stenosis in a newborn. {b}A balloon is inflated across the valve, and splits the fused commissures.",
   svg2,
   [show("#l-g", "g", note="Indication: peak gradient about 40 to 50 mm Hg, or critical neonatal stenosis."),
    hide("#l-g", "b", dur=0.3), show("#cath", note="Balloon valvuloplasty."), show("#bal", at=0.5), to("#bal", at=1.0, attr={"rx": 104}, dur=1.2, ease="power2.out"),
    to("#lfL path", at=1.0, attr={"d": PSV["splitL"]}, dur=1.2), to("#lfR path", at=1.0, attr={"d": PSV["splitR"]}, dur=1.2), show("#l-b", at=0.6),
    to("#bal", at=3.0, attr={"rx": 16}, opacity=0, dur=0.8), hide("#cath", at=3.4, dur=0.5)],
   hidden=["#cath", "#bal", "#l-g", "#l-b"]),
 WN("{a}The typical valve is a dome, not a flat plate. {b}The ventricle is usually normal in size. {d}An enlarged, failing ventricle means a worse outlook. {e}And the threshold is a peak gradient, of forty to fifty.",
    [W("a", 0, "**Dome-shaped**, commissures fused"), W("b", 1, "RV: **normal size**, hypertrophied"), W("d", 3, "Enlarged RV: **worse** prognosis"), W("e", 4, "**Peak** gradient 40 to 50 mm Hg")]),
 R("Take home. {a}A fused dome on a ring that is not enlarged. {answer}The pulmonary annulus is normal or smaller than expected.",
   [("a", "Dome valve, jet, wide trunk, **thick ventricle**")],
   "C · **Annulus normal or small**"),
])
