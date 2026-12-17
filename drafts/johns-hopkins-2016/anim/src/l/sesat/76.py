from sb import *
from atlas import *
from cabgk import *
from propk import *
from lax import plume_d

tv = ('<path id="tr" d="%s" fill="#4C5FB8" opacity=".8"/>' % plume_d((338, 562), (324, 500), (282, 404), 28)
      + '<g id="veg"><circle cx="356" cy="566" r="23" fill="#8F7E2E"/><circle cx="356" cy="566" r="20" fill="#DCCB78"/></g>'
      + flowp("f-l", "M360 600 C392 640 440 560 462 440 C472 388 506 316 566 270 C640 262 720 254 800 244") + flowp("f-r", "M360 600 C392 640 440 560 462 440 C472 388 506 316 566 270 C430 252 300 248 182 264"))
right = SVG("100 40 820 920", heart() + tv + lab("l-veg", 112, 812, "vegetation", (356, 566)))
row = lambda i, y, t: f'<g id="r{i}"><circle cx="126" cy="{y - 12}" r="12" fill="{BAD}"/>' + txt(154, y, t, anchor="start") + '</g>'
plan = SVG("0 0 1000 900", txt(110, 110, "Intravenous antibiotics", anchor="start") + span("ab", 122, 878, 190, "good", "", sw=30) + timeline("tl", 110, 280, 780, [(0, "start", ""), (.667, "4 weeks", ""), (1, "6 weeks", "")])
           + txt(110, 420, "Vegetation size", anchor="start") + scale("vs", 110, 490, 780, [(0, .667, "good", ""), (.667, 1, "bad", "")], [(.667, "2 cm")]) + txt(110 + .6 * 780, 562, "1.8 cm", ident="v-vs")
           + txt(110, 670, "Surgery only for:", anchor="start", ident="t-s") + row(0, 730, "Failure of antibiotics") + row(1, 790, "Right heart failure") + row(2, 850, "Over 2 cm, with repeated emboli"))

save(76, "Tricuspid endocarditis in a drug user", "76", [
 Q("The question. A man who injects drugs has Staphylococcus aureus endocarditis of the tricuspid valve: a mobile vegetation of one point eight centimetres, and moderate regurgitation. The best next step?",
   "Intravenous drug use. **Tricuspid valve: 1.8 cm mobile vegetation**, moderate regurgitation. Blood cultures: Staphylococcus aureus.", ask="The best next step in management?"),
 A("The answer is {reveal}B. {state}Antimicrobial therapy for four to six weeks.",
   ["Antimicrobial therapy for 2 weeks and lifetime suppression", "Antimicrobial therapy for 4-6 weeks", "Resection of the vegetation and tricuspid valve repair", "Resection of the vegetation and tricuspid valve replacement"], 1,
   "**Antimicrobial therapy for 4 to 6 weeks**."),
 DIV,
 D("The right side forgives",
   "{v}The vegetation sits on the tricuspid valve. {e}What breaks off goes to the lungs, not the brain, {a}and antibiotics cure most right-sided endocarditis.",
   right,
   [loop("#tr", opacity=.12, dur=.45), pulse("#veg", "v", times=2, note="A vegetation on the tricuspid valve."),
    flow("#f-l", "e", color="#8F7E2E", r=7, count=3, dur=2.0), flow("#f-r", "e", color="#8F7E2E", r=7, count=3, dur=2.0), note("Fragments go to the lungs, not the brain.", "e"),
    note("Antibiotics cure most right-sided endocarditis.", "a")]),
 D("Four to six weeks; when to operate",
   "{w}Four to six weeks, intravenously. {s}Surgery is kept for failure of antibiotics, {h}right heart failure, {t}or a vegetation over two centimetres with repeated emboli. {r}Drug use: a new valve is often reinfected.",
   plan,
   [drw("#ab", "w", dur=2.2), to("#tl-m", "w", x=780, dur=2.4, note="Four to six weeks, intravenously."),
    show("#t-s", "s"), show("#r0", "s", at=.3), show("#r1", "h"), show("#r2", "t"), to("#vs-m", "t", x=.6 * 780, dur=1.2, note="Hers is 1.8 cm: under the limit."), show("#v-vs", "t", at=1.0),
    note("Drug use: a new valve is often reinfected.", "r")]),
 WN("{a}Two weeks suit only selected uncomplicated cases, and suppression is not a treatment. {c}Repair {d}or replacement is for failure of medical therapy.",
    [W("a", 0, "Too **short**; suppression is no treatment."), W("c", 2, "Only if antibiotics **fail**."), W("d", 3, "A new valve is often **reinfected**.")]),
 R("Take home. {a}Tricuspid endocarditis: antibiotics cure most. {b}Surgery is for the few they do not cure. {answer}Antibiotics for four to six weeks.",
   [("a", "Tricuspid endocarditis: **antibiotics cure most**"), ("b", "Surgery: failed therapy, RV failure, **over 2 cm** with emboli")],
   "**Antibiotics for 4 to 6 weeks**"),
])
