from sb import *
from atlas import *

GY, GH = 480, 340
svg = SVG("-130 30 1090 900", f"""
  <g id="hrt">{ext()}</g>
  {gauge("gc", -100, GY, 96, GH, "#C97868", "cardiac index", 0.78)}
  {lab("l-e", -112, 110, ["Elective,", "stable"], cls="good")}
  {lab("l-l", 780, 780, ["heart lifted:", "output dips"], cls="s", lh=30)}
  {lab("l-u", -112, 110, ["Unstable:", "infarction,", "pulmonary", "oedema"], cls="bad")}
  {lab("l-c", -112, 330, ["collapse"], cls="bad big")}
  {lab("l-p", -112, 330, ["safer on", "the pump"], cls="good")}
""")
T = dict(svgOrigin="520 420", ease="power1.inOut")
save(137, "Off-pump coronary bypass", "28.2", [
 Q("The question. Which of the following settings is most appropriate for off-pump coronary bypass?",
   "Which setting is **most appropriate** for OPCAB?"),
 A("The correct answer is {reveal}A. {state}The elective setting.",
   ["Elective", "Acute MI with cardiac index less than 1 L/min/m2", "Pulmonary edema with cardiac index between 1 and 2 L/min/m2", "None of the above", "All of the above"], 0,
   "OPCAB suits the **elective**, stable patient."),
 DIV,
 D("Lifting a beating heart",
   "{e}To reach the vessels at the back, the off-pump surgeon lifts and turns the beating heart. {l}Each time, the cardiac output dips. A stable, elective patient tolerates that. {u}A patient who is already failing, after an acute infarction or in pulmonary oedema, has no reserve. {c}The same manoeuvre makes the circulation collapse, and an emergency conversion to bypass carries a high risk. {p}Such patients are safer on the pump from the start.",
   svg,
   [show("#l-e", "e", note="Elective patient: a good cardiac index, with reserve."),
    to("#hrt", "l", rotation=16, **T, dur=1.2, note="Displacing the heart lowers the output for a while: tolerated when stable."), to("#gcf", attr=gset(GY, GH, 0.55), dur=1.2), show("#l-l", at=0.4),
    to("#hrt", at=2.2, rotation=0, **T, dur=1.0), to("#gcf", at=2.2, attr=gset(GY, GH, 0.78), dur=1.0),
    hide("#l-e", "u", dur=0.2), hide("#l-l", dur=0.2), show("#l-u"), to("#gcf", attr=gset(GY, GH, 0.3), dur=1.0, note="Acute infarction or pulmonary oedema with a low cardiac index: no reserve."),
    to("#hrt", "c", rotation=16, **T, dur=1.2, note="Displacement now causes collapse; emergency conversion carries a high risk."), to("#gcf", attr=gset(GY, GH, 0.06), dur=1.2), to("#gcf", at=0.6, fill="#E8472A", dur=0.4), show("#l-c", at=0.8),
    to("#hrt", "p", rotation=0, **T, dur=1.0, note="Unstable patients are safer with the circulation supported by bypass."), hide("#l-c", dur=0.2), show("#l-p", at=0.3)],
   hidden=["#l-e", "#l-l", "#l-u", "#l-c", "#l-p"]),
 CMP("Choosing the setting",
     "{a}Elective and stable: off-pump surgery is appropriate. {b}A low cardiac index, with infarction or pulmonary oedema: use the pump, which carries the circulation while the grafts are sewn.",
     SIDE("a", "Off pump", "good", ["Elective", "Stable haemodynamics"]),
     SIDE("b", "On pump", "hl", ["Acute MI, index below 1", "Pulmonary oedema, index 1 to 2"])),
 R("Take home. {a}Off-pump grafting needs a patient who can tolerate displacement of the heart. {answer}The elective setting.",
   [("a", "No reserve: **use the pump**")],
   "A · **Elective**"),
])
