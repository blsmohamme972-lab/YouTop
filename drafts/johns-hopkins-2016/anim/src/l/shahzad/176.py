from sb import *
from atlas import *
from parts import LIMA, SVG_RCA

ST = lambda i, x, y, a: f'<g id="{i}" transform="translate({x} {y}) rotate({a})"><rect x="-13" y="-42" width="26" height="84" rx="6" fill="#B8C2CC" stroke="#4E545B" stroke-width="3"/>{"".join(f"<path d=\"M-13 {k} L13 {k + 14}\" stroke=\"#4E545B\" stroke-width=\"2.5\"/>" for k in range(-38, 30, 14))}</g>'
svg = SVG("-60 0 1400 960", ext() + ST("s1", 652, 610, -3) + ST("s2", 352, 600, 28) + f"""
  <g id="g1">{tube(LIMA, 12, "art", cap="round")}</g>
  <g id="g2">{tube(SVG_RCA, 14, "ven", cap="round")}</g>
  {lab("l-p", 960, 300, ["PCI: paclitaxel-", "eluting stents", "(first generation)"], (652, 610), "hl", frm=(954, 294))}
  {lab("l-c", 960, 300, ["or CABG:", "arterial and", "vein grafts"], (720, 300), "good", frm=(954, 294))}
  {lab("l-n", 960, 120, ["452 diabetics,", "left main or", "three-vessel disease"], cls="")}
""")

save(176, "SYNTAX: diabetics at 5 years", "176", [
 Q("The question. At five years in SYNTAX, what did the diabetic subgroup with left main or three-vessel disease show for PCI against bypass grafting?",
   "SYNTAX, **diabetics**, **5 years**: PCI vs CABG?"),
 A("The correct answer is {reveal}C. {state}A similar composite safety end point of death, stroke and myocardial infarction.",
   ["Similar MACCE", "Similar repeat revascularisation", "Similar death, stroke and MI combined", "Less stroke after PCI", "More MI after PCI"], 2,
   "**Death/stroke/MI**: similar."),
 DIV,
 D("Stents or grafts",
   "{n}This subgroup held four hundred and fifty-two diabetics with left main or three-vessel disease. {p}Some received paclitaxel-eluting stents, a first-generation drug-eluting stent. {c}The others received bypass grafts.",
   svg,
   [show("#l-n", "n", note="452 diabetic patients, left main and/or 3-vessel disease."),
    show("#s1", "p", pop=True, note="PCI with paclitaxel-eluting stents."), show("#s2", at=0.3, pop=True), show("#l-p", at=0.4),
    hide("#s1, #s2", "c", dur=0.4), drw("#g1 path", at=0.4, dur=1.4, note="CABG."), drw("#g2 path", at=0.6, dur=1.4), hide("#l-p", dur=0.2), show("#l-c", at=0.4)],
   hidden=["#s1", "#s2", "#l-p", "#l-c", "#l-n"]),
 TB("At five years", "{a}Major adverse cardiac and cerebrovascular events were clearly higher after PCI, {b}and so were repeat procedures. {c}But death, stroke and infarction together were similar. {d}And stroke or infarction alone did not differ.",
    ["End point", "PCI vs CABG"],
    [ROW(["MACCE", "**higher** after PCI"], "a"), ROW(["Repeat revascularisation", "**higher** after PCI"], "b"),
     ROW(["Death / stroke / MI", "**similar**"], "c", hi=True), ROW(["Stroke alone · MI alone", "no significant difference"], "d")]),
 P("Read it with care",
   "{a}Four hundred and fifty-two patients were probably too few to show a difference in death, stroke and infarction. {b}Later, the FREEDOM trial in diabetics found fewer deaths and infarctions after bypass grafting.",
   [I("a", "A **small** subgroup: 452 patients", tone="hl"), I("b", "**FREEDOM**: fewer deaths and MIs after **CABG**", tone="good")]),
 R("Take home. {a}PCI meant more events and more repeat procedures. {answer}Death, stroke and infarction together were similar.",
   [("a", "PCI: **more MACCE**, more repeats")],
   "C · **Death/stroke/MI similar**"),
])
