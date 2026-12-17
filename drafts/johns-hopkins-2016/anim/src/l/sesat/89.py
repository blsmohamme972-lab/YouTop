from sb import *
from atlas import *
from cabgk import *
from propk import *
from avk import valve_top, top_d, beat_steps, steps as av_steps

LEAK = {k: v for k, v in top_d("leak").items() if "wall" not in k and "lumen" not in k}
valve = SVG("40 90 920 780", valve_top("closed") + lab("l-g", 60, 150, ["the cusps", "do not meet"], (500, 470)))
sect = SVG("40 40 880 920", heart() + flowp("f-cp", "M432 296 C430 350 476 410 552 456 C600 520 610 620 590 740") + lab("l-c", 46, 150, ["cardioplegia", "in the root"], (434, 300)))

save(89, "Aortic regurgitation found at CABG", "89", [
 Q("The question. During routine bypass surgery, the echo shows moderate aortic regurgitation through a three-leaflet valve. He had no heart failure symptoms. The best management?",
   "Routine CABG. Intraoperative TEE: **moderate aortic regurgitation**, trileaflet valve, EF 45%. No heart failure symptoms.", ask="The best management of the regurgitation?"),
 A("The answer is {reveal}B. {state}Aortic valve replacement, with the bypass grafting.",
   ["CABG with antegrade and retrograde cardioplegia", "CABG with aortic valve replacement", "CABG with delayed percutaneous valve replacement", "CABG with serial echocardiograms, intervening when regurgitation is severe"], 1,
   "CABG with **aortic valve replacement**."),
 DIV,
 D("A leak found on the table",
   "{v}A three-leaflet valve whose cusps no longer meet: {l}moderate regurgitation. {g}With the heart already open, guidelines support replacing it now, even without symptoms.",
   valve,
   [*beat_steps("open", until="l"), *av_steps(to, LEAK, "l", dur=1.0, note="Moderate regurgitation: a central gap."), show("#l-g", "l", at=.7),
    note("Another heart operation is under way: replace it now.", "g")]),
 D("Why not leave it?",
   "{c}There is a practical reason too: cardioplegia given into the root leaks through the valve into the ventricle, {d}which distends, unprotected. {r}And a valve left behind means a redo later, past patent grafts, at much higher risk.",
   sect,
   [show("#l-c", "c"), flow("#f-cp", "c", color="#5B8FD0", r=8, count=6, dur=2.0, note="Cardioplegia leaks through the valve."),
    pulse("#lv", "d", times=2, note="The ventricle distends, unprotected."), note("Left behind: a redo later, past patent grafts.", "r")]),
 WN("{a}Retrograde cardioplegia protects the heart but leaves the leak. {b}A delayed transcatheter valve works poorly without calcium. {c}Serial echoes only postpone a harder operation.",
    [W("a", 0, "Protects the heart, **leaves the leak**."), W("b", 2, "Poor for **regurgitation** without calcium."), W("c", 3, "Postpones a **harder** operation.")]),
 R("Take home. {a}Moderate valve disease found at another heart operation is fixed at the same time. {b}Avoid the redo past patent grafts. {answer}Aortic valve replacement.",
   [("a", "Moderate valve disease at another operation: **fix it now**"), ("b", "Avoid a **redo** past patent grafts")],
   "CABG with **aortic valve replacement**"),
])
