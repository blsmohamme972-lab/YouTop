from sb import *
from atlas import *
from cabgk import *
from propk import *

ax, ay, _ = at(graft_d("lima"), 1)
heart = SVG("0 0 1000 950", heart_front() + stenosis("lad", .2, "tight") + stenosis("rca", .3, "tight") + stenosis("om1", .2, "tight")
            + stab("stab", ax, ay + 4, 84) + graft("lima"))
ev = SVG("0 0 1000 1040", txt(270, 70, "On pump") + txt(730, 70, "Off pump") + bag("b1", 195, 130, frac=.92, label="RBC") + bag("b2", 655, 130, frac=.92, label="RBC")
         + bars("e", 150, 620, 520, [("Stroke", 1, "ink", "the same"), ("Infarction", 1, "ink", "the same"), ("Death", 1, "ink", "the same")], gap=130))

save(30, "Off-pump CABG", "30", [
 Q("The question. A healthy man of sixty-eight with three-vessel disease asks about off-pump bypass surgery. What is its principal advantage over on-pump surgery?",
   "Three-vessel disease, a normal ventricle. He asks about **off-pump** CABG.", ask="Its principal advantage over on-pump CABG?"),
 A("The answer is {reveal}A. {state}Off-pump surgery lowers the incidence of blood transfusion.",
   ["Incidence of blood transfusions", "Overall hospital cost", "Perioperative myocardial infarction rate", "Perioperative stroke rate"], 0,
   "Off-pump CABG means **fewer blood transfusions**."),
 DIV,
 D("Sewing on a beating heart",
   "{h}Off pump, the heart keeps beating and no circuit is used. {s}A stabiliser holds one small patch of the wall still, {g}and the graft is sewn there. {n}No circuit means no haemodilution and less damage to platelets.",
   heart,
   [beat("#vent", "h", scale=.972, bpm=70), show("#st-lad, #st-rca, #st-om1", "h", pop=True, stagger=.2),
    show("#stab", "s", pop=True, note="A stabiliser holds the target still."), *sew("lima", "g"),
    note("No circuit: no haemodilution, platelets spared.", "n")]),
 D("What the trials found",
   "{t}Fewer patients need a transfusion off pump. {e}But the large trials found no difference in stroke, infarction or death.",
   ev,
   [to("#b1f", "t", attr=bag_set("b1", .28), dur=1.5), to("#b2f", attr=bag_set("b2", .72), dur=1.5, note="Off pump: fewer transfusions."),
    show("#e0, #e1, #e2", "e", stagger=.15), *grow("e", 0, at=.2), *grow("e", 1, at=.2), *grow("e", 2, at=.2, note="Stroke, infarction, death: no difference.")]),
 WN("{a}Cost is similar. {b}Infarction and {c}stroke rates did not differ.",
    [W("a", 1, "Overall cost is **similar**."), W("b", 2, "**No difference** in the trials."), W("c", 3, "**No difference** in the trials.")]),
 R("Take home. {a}Off pump spares the circuit, so fewer transfusions. {b}It does not lower stroke, infarction or death, and one trial found fewer grafts open at a year. {answer}Fewer blood transfusions.",
   [("a", "No circuit: **fewer transfusions**"), ("b", "Stroke, infarction, death: **no difference**")],
   "A lower incidence of **blood transfusions**"),
])
