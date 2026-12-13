from sb import *
from atlas import *
from parts import LIMA

N = lambda i, x, y, t: f'<g id="{i}"><circle cx="{x}" cy="{y}" r="30" fill="#25282D"/><text x="{x}" y="{y + 12}" text-anchor="middle" style="fill:#FBF9F4;font-size:34px;font-weight:700">{t}</text></g>'
RING = lambda i, x, y, r: f'<g id="{i}"><circle cx="{x}" cy="{y}" r="{r}" fill="#FBF9F4" stroke="#4E545B" stroke-width="9"/><path d="M{x - r + 8} {y} L{x + r - 8} {y}" stroke="#2C2F34" stroke-width="6"/></g>'
VD = "M736 590 C766 630 776 690 760 750"; VP = "M470 300 C610 320 720 440 736 590"
svg = SVG("-130 30 1090 900", ext() + f"""
  <g id="lima">{tube(LIMA, 12, "art", cap="round")}</g><g id="vd">{tube(VD, 15, "ven", cap="round")}</g><g id="vp">{tube(VP, 15, "ven", cap="round")}</g>
  <path id="aot" d="M410 300 C440 280 480 280 510 300" fill="none" stroke="#25282D" stroke-width="7" stroke-dasharray="10 9" stroke-linecap="round"/>
  {RING("pm", 736, 440, 40)}{RING("pa", 460, 372, 36)}
  {N("n1", 830, 700, "1")}{N("n2", 380, 230, "2")}{N("n3", 830, 440, "3")}{N("n4", 380, 420, "4")}{N("n5", 600, 250, "5")}
  {lab("l-1", -112, 110, ["1 · Distal", "anastomoses"], cls="hl")}
  {lab("l-2", -112, 110, ["2 · Excise the", "aortic valve"], cls="hl")}
  {lab("l-3", -112, 110, ["3 · Mitral valve", "replacement"], cls="hl")}
  {lab("l-4", -112, 110, ["4 · Aortic valve", "replacement"], cls="hl")}
  {lab("l-5", -112, 110, ["5 · Proximal", "anastomosis"], cls="hl")}
""")
H = lambda k: hide(f"#l-{k}", dur=0.2)
save(173, "Mitral valve surgery", "35.3", [
 Q("The question. For combined aortic valve replacement, mitral valve replacement and two vessel bypass, with the mammary artery to the LAD and a vein graft to the obtuse marginal, what is the correct order?",
   "AVR + MVR + CABG (LIMA to LAD, vein to OM): the **correct order**?"),
 A("The correct answer is {reveal}D. {state}Distal anastomoses, excise the aortic valve, mitral valve replacement, aortic valve replacement, proximal anastomosis.",
   ["Excise AV, MVR, AVR, distal anastomoses, proximal anastomosis", "Distals, excise AV, AVR, MVR, proximal anastomosis", "Distals, MVR, excise AV, AVR, proximal anastomosis", "Distals, excise AV, MVR, AVR, proximal anastomosis"], 3,
   "**Distals · excise AV · mitral · aortic · proximal**."),
 DIV,
 D("Five steps, in order",
   "{a}First, the distal ends of the grafts, while the heart is empty and can be lifted to reach its back. {b}Second, the aorta is opened and the aortic valve is cut out. That gives the best view of the mitral valve. {c}Third, the mitral prosthesis goes in. {d}Fourth, the aortic prosthesis: it would be in the way if it went in earlier. {e}Last, the proximal end of the vein graft is sewn to the aorta.",
   svg,
   [drw("#vd path", "a", dur=1.0, note="1. Distal anastomoses: the heart is empty and can be lifted."), drw("#lima path", at=0.6, dur=1.2), show("#n1", pop=True), show("#l-1", at=0.2),
    drw("#aot", "b", dur=0.8, note="2. Excise the aortic valve: the best view of the mitral valve."), show("#n2", pop=True), H(1), show("#l-2", at=0.2),
    show("#pm", "c", pop=True, note="3. Mitral valve replacement."), show("#n3", pop=True), H(2), show("#l-3", at=0.2),
    show("#pa", "d", pop=True, note="4. Aortic valve replacement."), show("#n4", pop=True), H(3), show("#l-4", at=0.2),
    drw("#vp path", "e", dur=1.4, note="5. Proximal anastomosis to the aorta, last."), show("#n5", pop=True), H(4), show("#l-5", at=0.2)],
   hidden=["#pm", "#pa", "#n1", "#n2", "#n3", "#n4", "#n5", "#l-1", "#l-2", "#l-3", "#l-4", "#l-5"]),
 CH("The order",
    "{a}Distals. {b}Excise the aortic valve. {c}Mitral. {d}Aortic. {e}Proximal.",
    [{"cue": "a", "text": "**Distal** anastomoses"}, {"cue": "b", "text": "**Excise** the aortic valve"}, {"cue": "c", "text": "**Mitral** valve replacement"}, {"cue": "d", "text": "**Aortic** valve replacement"}, {"cue": "e", "text": "**Proximal** anastomosis"}]),
 R("Take home. {a}Work from the back of the heart to the front, and from deep to superficial. {answer}Distals, excise the aortic valve, mitral, aortic, proximal.",
   [("a", "Deep before superficial")],
   "D · **Distals, excise AV, MVR, AVR, proximal**"),
])
