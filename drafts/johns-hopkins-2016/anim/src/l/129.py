from sb import *
from atlas import *

GY, GH = 520, 300
rvt = '<clipPath id="rc"><path d="' + VENT_X + '"/></clipPath><g clip-path="url(#rc)"><path id="rvt" d="M330 440 C420 450 520 470 636 490 C650 600 640 740 600 900 L300 800 Z" fill="#6C7186"/></g>'
LIMA = "M700 110 C770 300 730 520 668 640"
s1 = SVG("-130 30 1090 900", ext() + rvt + f"""
  <g id="lima">{tube(LIMA, 12, "art", cap="round")}</g>
  <g id="pl"><ellipse cx="418" cy="489" rx="15" ry="11" fill="#F2D97E" stroke="#7A6520" stroke-width="3.5"/></g>
  {gauge("gc", -100, GY, 96, GH, "#7F92D6", "CVP", 0.3)}
  {lab("l-g", 800, 130, ["LAD is grafted"], (730, 420), "good s", frm=(840, 150))}
  {lab("l-r", -112, 130, ["Right coronary:", "90%, not grafted"], (410, 484), "bad", frm=(100, 180))}
  {lab("l-i", -112, 330, ["right ventricle", "ischaemic, failing"], cls="bad")}
""")
RETRO = "M738 480 C745 420 750 400 710 340 C660 250 520 230 420 300 C300 400 290 640 300 880"
arch = DEFS + tube("M430 262 L410 110 M540 236 L540 90 M650 262 L676 116", 40, "art", "neck") + cut(410, 110, 40, 82) + cut(540, 90, 40, 90) + cut(676, 116, 40, 100) + tube(AO_ARCH, 92, "art", "ao")
s2 = SVG("-60 40 1080 880", arch + f"""
  {artery("M262 800 C220 810 190 840 170 890", 16, "art", "rc")}{artery("M338 800 C380 810 410 840 430 890", 16, "art", "lc")}
  <path d="M741 900 L741 860" stroke="#4E545B" stroke-width="7"/><ellipse id="bal" cx="741" cy="690" rx="9" ry="170" fill="#FBF9F4" stroke="#4E545B" stroke-width="4" opacity=".95"/>
  <path id="fr" d="{RETRO}" fill="none" stroke="none"/><path id="ff" d="{AO_ARCH}" fill="none" stroke="none"/>
  <path id="fc1" d="M300 760 C270 790 220 810 190 840 L170 890" fill="none" stroke="none"/><path id="fc2" d="M300 760 C330 790 380 810 410 840 L430 890" fill="none" stroke="none"/>
  <text class="mono" x="300" y="950" text-anchor="middle"> </text>
  {lab("l-d", 370, 540, ["Diastole: inflate.", "Coronary flow rises"], cls="good s", lh=30)}
  {lab("l-s", 370, 540, ["Systole: deflate.", "Afterload falls"], cls="hl s", lh=30)}
  {lab("l-b", 800, 420, ["balloon"], (752, 600), "s", frm=(860, 430))}
  {lab("l-c", -40, 760, ["coronary", "arteries"], (176, 870), "s", frm=(60, 800))}
""")

save(129, "Low output after CABG", "26.4", [
 Q("The question. Two hours after a bypass that left a tight right coronary stenosis ungrafted, there is inferior ST elevation, a rising central venous pressure, and a low cardiac index despite epinephrine. What is the next step?",
   "Two hours after CABG: **inferior ST elevation**, bradycardia, rising CVP, PAD unchanged.",
   ask="What is the next appropriate step?",
   facts=["RCA 90%: not grafted", "Mean BP 55", "Cardiac index 1.8", "SvO2 48%", "On epinephrine, AV paced"]),
 A("The correct answer is {reveal}A. {state}Immediately place an intra-aortic balloon pump.",
   ["Immediately place an intra-aortic balloon pump (IABP)", "Urgent cardiac catheterization with an attempt to stent the RCA", "Add dobutamine to improve cardiac output",
    "Stop pacing and allow his own AV sequential rhythm", "Start amiodarone to prevent ischemia-induced arrhythmias"], 0,
   "Right ventricular ischaemia with low output: **place an IABP now**."),
 DIV,
 D("An ungrafted right coronary",
   "{g}The left side was grafted. {r}The right coronary artery, with its 90 percent stenosis, was not. {i}Now the right ventricle is ischaemic and failing: the central venous pressure rises, while the left sided filling pressure does not.",
   s1,
   [drw("#lima path", "g", dur=1.0, note="LIMA to LAD, and a vein graft to the obtuse marginal."), show("#l-g", at=0.4),
    show("#pl", "r", pop=True, note="The right coronary artery could not be revascularized."), show("#l-r", at=0.2), hide("#l-g", dur=0.2),
    show("#rvt", "i", opacity=0.42, dur=1.0, note="Right ventricular ischaemia: inferior ST elevation, rising CVP, unchanged PAD."), to("#gcf", at=0.4, attr=gset(GY, GH, 0.85), dur=1.4), show("#l-i", at=0.5)],
   hidden=["#pl", "#rvt", "#l-g", "#l-r", "#l-i"]),
 D("What the balloon does",
   "{d}A balloon in the descending aorta inflates in diastole, and pushes blood back towards the coronary arteries. {s}It deflates just before systole, and the afterload falls. {e}More supply, less work, and no rise in oxygen demand.",
   s2,
   [to("#bal", "d", attr={"rx": 38}, dur=0.5, note="Diastole: inflation raises coronary perfusion pressure."), show("#l-d"), show("#l-b"), show("#l-c"), flow("#fr", at=0.3, until="s", count=5, dur=1.6, color="#FBD9D0", r=9), flow("#fc1", at=0.8, until="s", count=3, dur=0.9, color="#E8472A", r=7), flow("#fc2", at=0.8, until="s", count=3, dur=0.9, color="#E8472A", r=7),
    to("#bal", "s", attr={"rx": 9}, dur=0.4, note="Systole: deflation lowers the afterload."), hide("#l-d", dur=0.2), show("#l-s"), flow("#ff", at=0.2, until="e", count=5, dur=1.4, color="#FBD9D0", r=9),
    to("#bal", "e", attr={"rx": 38}, dur=0.5, repeat=9, yoyo=True, ease="sine.inOut", note="More oxygen supply, less demand: the right support for an ischaemic heart."), hide("#l-s", dur=0.2)],
   hidden=["#l-d", "#l-s", "#l-b", "#l-c"]),
 WN("{b}The distal right coronary was too poor to stent. {c}Dobutamine raises oxygen demand. {d}Stopping the pacing loses rate. {e}Amiodarone does not treat low output.",
    [W("b", 1, "Distal vessel **too poor**"), W("c", 2, "Raises **oxygen demand**"), W("d", 3, "Loses **rate** and AV timing"), W("e", 4, "Does not treat **low output**")]),
 R("Take home. {a}Ischaemia with low output needs more supply and less demand. {answer}Place an intra-aortic balloon pump immediately.",
   [("a", "Inflate in **diastole**, deflate before **systole**")],
   "A · **IABP** immediately"),
])
