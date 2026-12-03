from sb import *

def hp(cx, cy):
    return (f"M{cx-70} {cy-90} C{cx-30} {cy-125} {cx+50} {cy-125} {cx+100} {cy-90} C{cx+150} {cy-50} {cx+170} {cy+30} {cx+150} {cy+100} "
            f"C{cx+135} {cy+160} {cx+90} {cy+195} {cx+50} {cy+200} C{cx-20} {cy+195} {cx-95} {cy+150} {cx-120} {cy+80} C{cx-140} {cy+20} {cx-125} {cy-50} {cx-70} {cy-90} Z")
SH = 'fill="none" stroke="#E8DCC0" stroke-width="26" stroke-linecap="butt" pathLength="100" stroke-dasharray="50 50"'
def heart(tag, cx, cy, fib=""):
    d = hp(cx, cy)
    return f'''<g fill="none" stroke-linecap="round"><path d="M{cx+10} {cy-100} L{cx} {cy-166}" stroke="#C93A3A" stroke-width="36"/><path d="M{cx+62} {cy-96} L{cx+86} {cy-158}" stroke="#5B8DEF" stroke-width="30"/></g>
  <g id="o-{tag}"><g id="i-{tag}"><path class="muscle" d="{d}"/><path d="M{cx+40} {cy-104} C{cx+62} {cy} {cx+64} {cy+110} {cx+52} {cy+196}" fill="none" stroke="#D98272" stroke-width="3" opacity=".6"/>{fib}</g></g>
  <path id="sa-{tag}" class="shell" d="{d}" {SH}/><path id="sb-{tag}" class="shell" d="{d}" {SH} stroke-dashoffset="50"/>'''
fib = '<g id="fib">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="7" fill="#C9CED6" opacity=".85" transform="rotate({a} {x} {y})"/>'
                              for x, y, a in [(590, 370, 20), (660, 340, -30), (740, 400, 40), (630, 440, -15), (720, 480, 25), (620, 520, 60), (680, 400, 70), (730, 340, 10), (670, 540, -40)]) + '</g>'

svg = SVG("40 150 820 560", f"""
  <text class="hl" x="240" y="196" text-anchor="middle">Constriction</text>
  <text class="hl" x="660" y="196" text-anchor="middle">After radiation</text>
  {heart("l", 220, 400)}
  {heart("r", 640, 400, fib)}
  <g id="t-l"><text class="good" x="240" y="660" text-anchor="middle">Fills again</text></g>
  <g id="t-r"><text class="bad" x="660" y="660" text-anchor="middle">Muscle scarred too:</text><text class="bad" x="660" y="696" text-anchor="middle">still stiff</text></g>
""")
WEAK = dict(scale=1.025, transformOrigin="50% 50%", dur=0.4, repeat=60, yoyo=True, ease="sine.inOut")

save(234, "Pericardiectomy", "47.4", [
 Q("The question. Predictors of poor outcome after pericardiectomy include all but which of the following?",
   "Predictors of **poor outcome after pericardiectomy** include all **but** which of the following:"),
 A("The correct answer is {reveal}E: hypernatremia. {state}A high sodium does not predict a poor result; a low sodium does.",
   ["Prior radiation", "Renal insufficiency", "Poor ventricular function", "NYHA class IV symptoms", "Hypernatremia"], 4,
   "**Hypernatremia** does not predict a poor outcome. Hyponatremia does."),
 DIV,
 D("Why radiation is the worst",
   "{shell}In constriction a rigid shell stops the heart from filling. {peel}Pericardiectomy peels it away, {free}and the heart fills again. {rad}But radiation scars the muscle as well as the pericardium: with the shell gone, the heart is still stiff. That is why radiation carries the worst outcome.",
   svg,
   [to("#i-l, #i-r", "shell", **WEAK, note="A thick, rigid pericardium: the heart cannot fill."),
    to("#sa-l, #sa-r", "peel", x=70, y=-14, opacity=0, dur=1.4, ease="power2.in", note="Pericardiectomy peels the shell away."),
    to("#sb-l, #sb-r", x=-70, y=14, opacity=0, dur=1.4, ease="power2.in"),
    to("#o-l", "free", scale=1.09, transformOrigin="50% 50%", dur=0.45, repeat=40, yoyo=True, ease="sine.inOut", note="Freed, the heart fills and empties fully again."),
    show("#t-l", at=0.4),
    show("#fib", "rad", dur=0.8, note="After radiation the muscle is scarred as well: the worst long-term outcome."), show("#t-r", at=0.6)],
   hidden=["#fib"]),
 P("What predicts a poor result",
   "{a}Prior radiation, {b}renal insufficiency, {c}poor ventricular function, {d}and class 4 symptoms all predict a poor result. {e}So does a low sodium, not a high one.",
   [I("a", "Prior radiation", "The myocardium is damaged too", "bad", "alert"), I("b", "Renal insufficiency", None, "bad", "alert"),
    I("c", "Poor ventricular function", None, "bad", "alert"), I("d", "NYHA class IV symptoms", "Operate before this stage", "bad", "alert"),
    I("e", "Hyponatremia", "A low sodium, not a high one", "bad", "alert")]),
 R("Take home. {a}Operate before the patient reaches class 4, and expect least from the irradiated heart. {answer}Hypernatremia is not a predictor of poor outcome.",
   [("a", "Operate **before class IV**; the irradiated heart does worst")],
   "E · **Hypernatremia** is not a predictor"),
])
