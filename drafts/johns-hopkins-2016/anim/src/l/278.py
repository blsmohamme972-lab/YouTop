from sb import *
from atlas import *

view, T = inset(heart(), (500, 270, 330, 330), (65, 30), 2.33)
P = lambda d: tr(d, T)
EJ = "M646 446 C610 432 584 400 584 366 C592 322 650 306 706 314 C748 322 766 356 760 392 C752 416 730 424 706 424"
svg = SVG("0 0 900 1010", f"""
  {view}
  <path id="cj" fill="none" stroke="none" d="{P('M646 446 L660 340')}"/>
  <ellipse id="puff" class="sysC" style="fill-opacity:.55;stroke:none" cx="{T(654, 0)[0]:.0f}" cy="{T(0, 384)[1]:.0f}" rx="52" ry="118"/>
  <path id="swirl" stroke="#E8472A" stroke-width="30" stroke-linecap="round" fill="none" opacity=".45" d="{P(EJ)}"/>
  <path id="ej" fill="none" stroke="none" d="{P(EJ)}"/>
  <g id="l-c"><text x="65" y="868">Central jet</text><text class="s" x="65" y="906">its colour area shows its size</text></g>
  <g id="l-e"><text class="bad" x="65" y="868">Eccentric jet</text><text class="s" x="65" y="906">it clings to the atrial wall</text></g>
  <text id="l-s" class="bad big" x="65" y="980">Looks small, is severe</text>
""")
FLAIL = "M694 448 C676 436 660 428 640 424 C660 422 680 430 690 440 Z"

save(278, "Intraoperative echocardiography", "56.3", [
 Q("The question. Which of the following is an echocardiographic finding of severe mitral regurgitation?",
   "Which is an echo finding of **severe mitral regurgitation**?"),
 A("The correct answer is {reveal}C. {state}An eccentric jet that strikes the atrial wall and swirls round it means severe mitral regurgitation.",
   ["Regurgitant jet >20 percent of LA area", "Vena contracta >4 mm", "Eccentric wall-impinging jet", "LV end-diastolic dimension >60 mm", "LA dimension >4.5 cm"], 2,
   "An **eccentric wall-impinging jet** is a sign of severe mitral regurgitation."),
 DIV,
 D("The jet that hides",
   "{c}A central jet spreads freely in the atrium, so its colour area shows its size. {f}Now a leaflet flails. {e}The jet is thrown sideways, strikes the wall, and clings to it all the way round: the Coanda effect. {s}Flattened on the wall, it looks small on colour Doppler. Its area underestimates a severe leak.",
   svg,
   [show("#puff", "c", note="A central jet: colour area reflects severity."), flow("#cj", count=3, dur=0.8, color="#5F6DB8", r=10), show("#l-c", at=0.4),
    hide("#puff", "f", dur=0.4), hide("#l-c", dur=0.3), to("#mvp", attr={"d": FLAIL}, dur=0.7, ease="power2.out", note="A flail posterior leaflet throws the jet toward the opposite wall."),
    flow("#ej", "e", until="s", count=6, dur=1.7, color="#E8472A", r=11, note="Coanda effect: the jet adheres to the atrial wall."), drw("#swirl", dur=1.7), show("#l-e", at=0.6),
    show("#l-s", "s", note="Jet area underestimates an eccentric jet.")]),
 TB("The numbers for severe",
    "{a}A jet area above 40 percent of the atrium, not 20. {b}A vena contracta of 7 millimetres or more, not 4. {c}Large chambers support the diagnosis, but are not specific.",
    ["Sign", "Severe when"],
    [ROW(["Jet area", "Over 40 percent of the left atrium"], "a"), ROW(["Vena contracta", "7 mm or more"], "b"), ROW(["Large LV or LA", "Supportive, not specific"], "c"),
     ROW(["Eccentric wall-impinging jet", "{-Severe-}"], None, True)]),
 R("Take home. {a}A jet on the wall is bigger than it looks. {answer}An eccentric wall-impinging jet means severe mitral regurgitation.",
   [("a", "On the wall: **bigger than it looks**")],
   "C · **Eccentric wall-impinging jet**"),
])
