from sb import *
from atlas import lab, DEFS
from parts import *

def lf(cue, ant, post, ca, cp, dur=1.0, **kw):
    e = dict(dur=dur, ease="power2.inOut")
    return [to("#ant", cue, attr={"d": ant}, **e, **kw), to("#post", attr={"d": post}, **e), to("#ca", attr={"d": ca}, **e), to("#cp", attr={"d": cp}, **e)]
OPEN = ("M300 300 L356 430", "M600 300 L544 430", "M356 430 L372 600", "M544 430 L528 600")
MS = ("M300 300 L420 480", "M600 300 L480 480", "M420 480 L372 600", "M480 480 L528 600")
svg = SVG("40 30 920 880", f"""
  {DEFS}<g transform="translate(180 0)">{lv_long(LVN)}
  
  <g id="bal"><ellipse cx="450" cy="470" rx="46" ry="84" fill="#7FB4E6" fill-opacity=".75" stroke="#2D6CB0" stroke-width="5"/><path d="M450 386 L450 120" stroke="#2D6CB0" stroke-width="5"/></g>
  <g id="pro"><rect x="290" y="286" width="64" height="30" rx="12" fill="#DADFE6" stroke="#4E545B" stroke-width="4"/><rect x="546" y="286" width="64" height="30" rx="12" fill="#DADFE6" stroke="#4E545B" stroke-width="4"/>
    <path d="M372 312 L398 400 M528 312 L502 400" stroke="#2C2F34" stroke-width="13" stroke-linecap="round"/></g></g><path id="in" d="M630 110 C630 250 630 420 630 720" fill="none" stroke="none"/>
  {lab("l-o", 60, 200, ["Diastole:", "the valve", "opens wide"], cls="good")}
  {lab("l-s", 60, 200, ["Rheumatic stenosis:", "thick leaflets,", "short fibrosed", "chords"], cls="bad")}
  {lab("l-b", 60, 560, ["a balloon", "cannot open it"], cls="hl")}
  {lab("l-r", 60, 200, ["The valve", "is replaced"], cls="good")}
""")

save(171, "Mitral valve surgery", "35.1", [
 Q("The question. Mitral valve replacement is indicated for which of these patients?",
   "**Mitral valve replacement** is indicated for:"),
 A("The correct answer is {reveal}C. {state}The woman with symptomatic mitral stenosis, thick leaflets and severely fibrosed, shortened chordae, not amenable to balloon valvuloplasty.",
   ["65-year-old man, severe MR, posterior leaflet prolapse", "25-year-old man, endocarditis, anterior leaflet vegetation over 1.5 cm",
    "55-year-old woman, mitral stenosis, fibrosed short chordae, not amenable to balloon", "70-year-old man, 3-vessel disease, NSTEMI, ischemic MR"], 2,
   "Stenosis that **cannot be ballooned or repaired**: replace the valve."),
 DIV,
 D("A funnel that will not open",
   "{o}In diastole, a healthy mitral valve opens wide, and blood pours into the ventricle. {s}Rheumatic disease thickens the leaflets, and fibroses and shortens the chords. The valve becomes a stiff funnel with a small opening. {b}A balloon can split fused commissures. It cannot free a valve tied down by short, scarred chords. {r}With symptoms on minimal effort, that valve is replaced.",
   svg,
   lf("o", *OPEN, note="Normal diastole: a wide opening.") + [flow("#in", at=0.4, until="s", count=7, dur=1.2, color="#C0392B", r=9), show("#l-o", at=0.2)]
   + lf("s", *MS, dur=1.4, note="Mitral stenosis: thick leaflets, fibrosed and shortened chordae.") + [to("#ant, #post", strokeWidth=18, dur=1.4), to("#ca, #cp", strokeWidth=9, dur=1.4), hide("#l-o", dur=0.2), show("#l-s", at=0.4), flow("#in", at=1.6, until="b", count=2, dur=2.4, color="#C0392B", r=7),
    show("#bal", "b", dur=0.5, note="Not amenable to percutaneous balloon valvuloplasty."), to("#bal ellipse", at=0.6, attr={"rx": 58}, dur=0.5, yoyo=True, repeat=3), show("#l-b", at=0.4),
    hide("#bal, #l-b, #l-s", "r", dur=0.3, note="Symptomatic, and neither ballooned nor repaired: valve replacement."), hide("#ant, #post, #ca, #cp", dur=0.5), show("#pro", at=0.6, pop=True), show("#l-r", at=0.6), flow("#in", at=1.4, count=7, dur=1.2, color="#C0392B", r=9)],
   hidden=["#bal", "#pro", "#l-o", "#l-s", "#l-b", "#l-r"]),
 WN("Why not the others? {a}A prolapsing posterior leaflet is repaired. {b}With a large vegetation, surgery is indicated, but repair is tried first. {d}Ischemic regurgitation: bypass, often with an annuloplasty.",
    [W("a", "A · posterior prolapse", "**repair**, not replacement"), W("b", "B · large vegetation", "surgery, with repair tried first"), W("d", "D · ischemic MR", "bypass, often with an **annuloplasty**")]),
 R("Take home. {a}Replace the mitral valve when it can be neither ballooned nor repaired. {answer}The woman with stenosis and severely fibrosed, shortened chordae.",
   [("a", "No balloon, no repair: **replace**")],
   "C · **Stenosis unfit for balloon valvuloplasty**"),
])
