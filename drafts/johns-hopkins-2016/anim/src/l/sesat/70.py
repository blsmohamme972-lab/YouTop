from sb import *
from atlas import *
from cabgk import *
from propk import *
import ecgk

clot = '<g id="clot"><ellipse cx="770" cy="452" rx="34" ry="22" fill="#5B1818" opacity=".8" stroke="#2B0A0A" stroke-width="3" stroke-dasharray="6 5"/></g>'
emb = flowp("f-emb", "M770 452 C700 400 540 360 480 270 C452 210 446 150 440 112 C436 80 434 50 432 18")
lig = '<g id="lig"><path d="M852 388 C876 420 880 470 862 516" fill="none" stroke="#1D2433" stroke-width="7" stroke-linecap="round"/><circle cx="852" cy="388" r="9" fill="#1D2433"/></g>'
af = SVG("0 0 1000 1210", heart_front() + clot + emb + txt(64, 972, "atrial fibrillation", anchor="start", ident="t-af") + ecgk.strip("af", "ecg", x=60, y=990, w=880, h=200, secs=3.2))
close = SVG("0 0 1000 1250", heart_front() + clot + lig + txt(110, 1010, "Stroke or embolism after heart surgery", anchor="start")
            + bars("b", 110, 1076, 520, [("Appendage left open", 7.0, "bad", "7.0%"), ("Appendage closed", 4.8, "good", "4.8%")], gap=104, vmax=10))

save(70, "Atrial fibrillation at mitral surgery", "70", [
 Q("The question. An elderly woman with fifteen years of permanent atrial fibrillation and a giant left atrium needs surgery for severe mitral stenosis. She fears a stroke. During the operation, she must also undergo what?",
   "82 years, **permanent atrial fibrillation for 15 years**, class IV heart failure from severe mitral stenosis, a giant left atrium. She worries about **stroke**.", ask="During mitral surgery she must also undergo?"),
 A("The answer is {reveal}B. {state}Left atrial appendage ligation.",
   ["Biatrial Cox Maze IV (CMIV)", "Left atrial appendage ligation", "Left atrial CMIV", "Left atrial reduction"], 1,
   "**Left atrial appendage ligation** lowers her risk of stroke."),
 DIV,
 D("Where the clots form",
   "{f}In atrial fibrillation the atrium no longer contracts, and blood stagnates. {a}Most clots form in one place: the left atrial appendage. {e}From there they travel to the brain.",
   af,
   [beat("#vent", scale=.972, bpm=92), note("No atrial contraction: blood stagnates.", "f"),
    show("#clot", "a"), pulse("#laa", "a", times=2, note="Most clots form in the left atrial appendage."),
    flow("#f-emb", "e", color="#5B1818", r=8, count=3, dur=1.8, note="From there, to the brain.")]),
 D("Close it; a Maze will not hold",
   "{l}Closing the appendage during heart surgery lowers the risk of stroke: {n}in the randomised trial, from seven percent to under five. {m}A Maze rarely restores rhythm after fifteen years in a giant atrium.",
   close,
   [beat("#vent", scale=.972, bpm=92), show("#lig", "l", note="The appendage is closed at the operation."), to("#clot", "l", at=.8, opacity=.3, dur=.8),
    *grow("b", 0, "n"), *grow("b", 1, "n", at=1.3), note("A Maze rarely holds in a giant atrium.", "m")]),
 WN("{a}A biatrial Maze rarely restores rhythm here. {c}Nor does a left-sided one, and both prolong the operation. {d}Reducing the atrium does not by itself prevent stroke.",
    [W("a", 0, "Rarely restores rhythm **after 15 years**."), W("c", 2, "The same, and a **longer operation**."), W("d", 3, "Does not **prevent stroke**.")]),
 R("Take home. {a}The clots of atrial fibrillation form in the left atrial appendage. {b}Close it at heart surgery in a fibrillating patient. {answer}Left atrial appendage ligation.",
   [("a", "Clots of AF form in the **left atrial appendage**"), ("b", "**Close it** at heart surgery")],
   "**Left atrial appendage ligation**"),
])
