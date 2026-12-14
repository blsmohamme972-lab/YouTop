from sb import *
from atlas import *
from cabgk import *
from propk import *
from avk import valve_top, beat_steps

valve = SVG("40 90 920 1010", valve_top("closed", "stenosis") + txt(500, 925, "mean gradient, mmHg")
            + scale("gr", 160, 1010, 680, [(0, 1 / 3, "good", "mild"), (1 / 3, 2 / 3, "gold", "moderate"), (2 / 3, 1, "bad", "severe")], [(0, "0"), (1 / 3, "20"), (2 / 3, "40"), (1, "60")]))
later = SVG("0 0 1000 1250", heart_front() + graft("lima") + graft("ao-om") + graft("ao-rca")
            + bars("b", 110, 1040, 520, [("Valve replaced with the CABG", 30, "good", "one operation"), ("Valve left: a redo in a few years", 85, "bad", "far riskier")], gap=108, vmax=100))

save(53, "Aortic stenosis at CABG", "53", [
 Q("The question. An active man of seventy-two with severe multivessel coronary disease is referred for bypass surgery. Which finding is the best reason to replace his aortic valve at the same operation?",
   "Age 72, active, diabetic. Severe multivessel disease, preserved LV function; referred for CABG.", ask="The best indication for aortic valve replacement at the same time?"),
 A("The answer is {reveal}D. {state}A mean gradient of thirty-two millimetres of mercury.",
   ["Aortic Vmax of 2.5 m/sec", "Aortic root diameter of 4.5 cm", "Aortic regurgitant volume of 28 mL/beat", "Mean gradient across the aortic valve of 32 mmHg"], 3,
   "A **mean gradient of 32 mmHg**: moderate stenosis."),
 DIV,
 D("Moderate stenosis",
   "{v}His valve is stiff and calcified, and opens only partly. {g}A mean gradient of thirty-two is moderate stenosis: twenty to thirty-nine. {r}That is the threshold for replacing the valve at bypass surgery.",
   valve,
   [*beat_steps("half", "stenosis"), note("Stiff, calcified cusps: a partial opening.", "v"),
    to("#gr-m", "g", x=363, dur=1.5, note="32 mmHg: moderate (20 to 39)."), note("Moderate or worse: replace it at CABG.", "r")]),
 D("Why not leave it?",
   "{p}Aortic stenosis progresses. {l}Left alone, the valve brings him back in a few years for a redo past patent grafts, at far higher risk. {n}Both at once is much safer.",
   later,
   [flow("#f-g-lima", color="#D9584A", r=7), flow("#f-g-ao-om", color="#D9584A", r=6), flow("#f-g-ao-rca", color="#D9584A", r=6),
    note("Aortic stenosis always progresses.", "p"), *grow("b", 1, "l"), *grow("b", 0, "n")]),
 WN("{a}A velocity of two point five is mild stenosis. {b}A wide root concerns the aorta, not the valve. {c}Twenty-eight millilitres of regurgitation is mild.",
    [W("a", 0, "**Mild** stenosis: under 3 m/s."), W("b", 1, "About the **aorta**, not the valve."), W("c", 2, "**Mild** regurgitation.")]),
 R("Take home. {a}At bypass surgery, replace an aortic valve with moderate stenosis or worse. {b}Moderate: a gradient of twenty to thirty-nine. {answer}A mean gradient of thirty-two.",
   [("a", "At CABG: replace a valve with **moderate** stenosis or worse"), ("b", "Moderate: gradient **20 to 39**, velocity **3 to 3.9**")],
   "A **mean gradient of 32 mmHg**"),
])
