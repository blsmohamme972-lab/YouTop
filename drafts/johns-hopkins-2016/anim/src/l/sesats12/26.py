from sb import *
from atlas import *
from cabgk import flowp
from propk import *
from lax import *

jet = '<path id="hj" d="%s" fill="#C7392B" opacity="0"/>' % plume_d((664, 500), (682, 472), (708, 446), 9)
heart = SVG(VB, lax(ring=True, sysmv="closed") + lx_ring(on=True) + jet + lx_names() + flowp("f-hj", "M660 520 C672 492 690 466 710 444") + flowp("f-frag", "M716 428 C738 380 728 310 690 250")
            + lab("l-r", 768, 566, "ring", (720, 436)))
X = lambda f: f * 780
labs = SVG("0 0 1000 900", txt(110, 100, "Haematocrit", anchor="start") + scale("hc", 110, 180, 780, [(0, 1, "sky", "")], [(.2, "25%"), (.64, "36%")], start=.64)
           + txt(110, 380, "LDH (from broken cells)", anchor="start") + scale("ld", 110, 460, 780, [(0, .125, "good", "normal"), (.125, 1, "bad", "")], [(.775, "1550 U/L")], start=.1)
           + txt(110, 660, "Haptoglobin (binds free haemoglobin)", anchor="start") + scale("hp", 110, 740, 780, [(0, .2, "bad", "low"), (.2, 1, "good", "")], [(.15, "30 mg/dL")], start=.6))

save(26, "Haemolysis after mitral repair", "26", [
 Q("The question. Three months after a mitral repair, the haematocrit has fallen from thirty-six to twenty-five, with a high LDH and a low haptoglobin. The majority of patients with this condition have what?",
   "Mitral repair, trivial MR afterwards. **3 months later**: haematocrit **36% to 25%**, **LDH 1550 U/L**, **haptoglobin 30 mg/dL**.", ask="The majority of patients with this condition have:"),
 A("The answer is {reveal}D. {state}Relief with a repeat mitral valve procedure.",
   ["No physical symptoms", "Less than 2+ MR", "A disrupted annuloplasty ring", "Relief with a repeat MV procedure"], 3,
   "**Relief with a repeat mitral valve procedure**."),
 DIV,
 D("A jet that breaks red cells",
   "{j}After the repair a small leak remains. Its fast jet strikes the ring or a suture, {h}and red cells are torn apart: mechanical haemolysis.",
   heart,
   [cam(None, "j", view="480 200 340 399", dur=1.3), *lax_beat("closed", "open", ring=True), loop("#hj", opacity=.9, dur=.45), flow("#f-hj", "j", color="#D9584A", r=6, count=5, dur=.7, note="A small, fast jet strikes the ring."),
    pulse("#lx-ring", "h", times=2), flow("#f-frag", "h", color="#7A1E19", r=4.5, count=9, dur=1.8, note="Red cells are torn apart: haemolysis.")]),
 D("What the blood shows",
   "{c}The haematocrit falls. {l}The enzyme from broken cells, LDH, rises. {p}Haptoglobin, which binds free haemoglobin, is used up.",
   labs,
   [to("#hc-m", "c", x=X(.2), dur=1.6, note="The haematocrit falls."), to("#ld-m", "l", x=X(.775), dur=1.6, note="LDH rises."),
    to("#hp-m", "p", x=X(.15), dur=1.6, note="Haptoglobin is used up.")]),
 WN("{a}Most patients have symptoms of anaemia. {b}Most have regurgitation of two plus or more on a careful study. {c}And the ring is usually intact.",
    [W("a", 0, "Most **have symptoms** of anaemia."), W("b", 1, "Most have **2+ or more**."), W("c", 2, "The ring is usually **intact**.")]),
 R("Take home. {a}Anaemia, high LDH, low haptoglobin after repair: haemolysis from a jet. {b}Iron and transfusion rarely suffice. {answer}Most are relieved by a repeat procedure.",
   [("a", "Anaemia, high LDH, low haptoglobin: **haemolysis**"), ("b", "Iron and transfusion **rarely suffice**")],
   "**Relief with a repeat MV procedure**"),
])
