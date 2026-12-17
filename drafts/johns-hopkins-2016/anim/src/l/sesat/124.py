from sb import *
from atlas import *
from propk import *
from lax import *
import lax as lx
from mouthk import *

gum = SVG(VB_TH, tooth() + lab("l-g", 660, 220, "gum", (690, 420)) + lab("l-v", 226, 660, "vein", (228, 520)))
G = lx._pv((762, 446)); B = lambda x, y: f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6.5" fill="#6B4FA0" stroke="#3E2C66" stroke-width="1.5"/>'
col = '<g id="col">' + "".join(B(*G(u, v)) for u, v in ((.03, -24), (.075, -22), (.0, -12), (.1, -10), (.05, -34))) + '</g>'
valve = SVG("40 20 920 950", lax("spared") + lx_mvr(on=True) + col + lx_names() + pill("ab", 120, 190, "cap", "gold", "neu")
            + txt(56, 268, "one dose,", anchor="start", ident="ab-1") + txt(56, 308, "30 to 60 min", anchor="start", ident="ab-2") + txt(56, 348, "before", anchor="start", ident="ab-3"))

save(124, "Antibiotics before procedures", "124", [
 Q("The question. A man with a tissue mitral valve asks when he needs oral antibiotics before invasive procedures. According to the American Heart Association, before which procedure?",
   "A **tissue mitral valve**. When should he take **oral antibiotics** before invasive procedures (American Heart Association)?", ask="Before which procedure?"),
 A("The answer is {reveal}B. {state}Dental procedures that involve manipulation of the gingival tissue.",
   ["Cardiac catheterization via the femoral artery", "Dental procedures that involve manipulation of gingival tissue", "Endoscopy procedures that involve biopsy of lower gastrointestinal tract", "Genitourinary procedures that involve catheterization of the urethra"], 1,
   "**Dental procedures** that manipulate the **gingival tissue**."),
 DIV,
 D("From the gum into the blood",
   "{g}The crevice of the gum is full of streptococci. {t}When dental work cuts the gum, {b}they enter the blood in a burst.",
   gum,
   [pulse("#th-bugs", "g", times=2, note="The gum crevice is full of streptococci."),
    show("#th-tool", "t"), show("#th-cut", "t", at=.5, note="Dental work cuts the gum."),
    flow("#f-th", "b", color="#6B4FA0", r=7, count=6, dur=1.6, note="A burst of bacteria enters the blood.")]),
 D("Where they settle",
   "{v}They settle most easily on a prosthetic valve: the highest risk of endocarditis. {p}One dose of antibiotic, thirty to sixty minutes before, {k}kills them in the blood.",
   valve,
   [*lax_beat("spared"), *lx_mvr_beat(), flow("#f-lx-pv", "v", color="#6B4FA0", r=6, count=4, dur=1.4),
    show("#col", "v", at=1.4, note="A prosthetic valve: the highest risk."),
    show("#ab", "p"), show("#ab-1", "p", at=.2), show("#ab-2", "p", at=.4), show("#ab-3", "p", at=.6, note="One dose, 30 to 60 minutes before."),
    flow("#f-lx-pv", "k", color="#9A9A9A", r=6, count=4, dur=1.4), to("#col", "k", opacity=0, scale=.3, transformOrigin="50% 50%", dur=1.2, note="The bacteria die in the blood.")]),
 WN("{a}Cardiac catheterisation, {c}gastrointestinal endoscopy {d}and urinary catheters do not call for endocarditis prophylaxis.",
    [W("a", 0, "**No** prophylaxis needed."), W("c", 2, "**Not** recommended."), W("d", 3, "**Not** recommended.")]),
 R("Take home. {a}Prophylaxis is for the highest-risk hearts, {b}and only before dental work on the gums. {answer}Dental procedures that manipulate the gingiva.",
   [("a", "Prosthetic valve: **highest risk**"), ("b", "Only before **dental work on the gums**")],
   "**Dental procedures on the gingiva**"),
])
