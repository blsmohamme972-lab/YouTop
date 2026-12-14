from sb import *
from atlas import *
from propk import *
from lax import *

V = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r + 3}" fill="#8F7E2E"/>'
W_ = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#DCCB78"/>'
L = ((724, 408, 12), (706, 414, 11), (716, 396, 10))
veg = '<g id="veg">' + "".join(V(*c) for c in L) + "".join(W_(*c) for c in L) + '</g>'
base = lambda: lax("restricted", la="big", thick=True, ring=True, sysmv="closed") + lx_ring(on=True) + veg + lx_names()
sick = SVG(VB, base() + lab("l-v", 790, 880, ["vegetation", "on the ring"], (718, 408)))
oper = SVG(VB, base() + lx_mvr())

save(28, "Fungus on a mitral ring", "28", [
 Q("The question. Fifteen months after a mitral commissurotomy and ring annuloplasty, a woman has an embolic stroke. Blood cultures grow Candida, and a small vegetation sits on the ring. Besides amphotericin B, the best management?",
   "Rheumatic mitral valve: commissurotomy and **ring annuloplasty** 15 months ago. Now an **embolic stroke**; cultures: **Candida tropicalis**; echo: moderate mitral stenosis, **vegetation on the ring**.", ask="In addition to amphotericin B, the best management?"),
 A("The answer is {reveal}D. {state}Surgical mitral valve replacement.",
   ["Complete a full course of Amphotericin B and repeat blood cultures", "Switch to newer antifungal agents (e.g., flucytosine) and repeat blood cultures", "List the patient for a heart transplant", "Perform surgical mitral valve replacement"], 3,
   "**Surgical mitral valve replacement**."),
 DIV,
 D("A fungus on foreign material",
   "{v}Fungus on prosthetic material builds friable vegetations. {e}Pieces break off: she has already had a stroke. {d}And antifungal drugs penetrate the vegetation poorly.",
   sick,
   [*lax_beat("closed", ring=True), pulse("#veg", "v", times=2, note="Candida on the ring: a friable vegetation."),
    flow("#f-lx-in", "e", color="#8F7E2E", r=7, count=2, dur=1.3), flow("#f-lx-out", "e", at=1.2, color="#8F7E2E", r=7, count=2, dur=1.4, note="Pieces break off: an embolic stroke."),
    note("Antifungal drugs penetrate it poorly.", "d")]),
 D("Remove it all",
   "{r}So the infected ring and the diseased valve are removed, with all infected tissue, {p}and a prosthesis is implanted. {a}Amphotericin continues alongside.",
   oper,
   [*lax_beat("closed", ring=True, until="r"), hide("#veg", "r"), hide("#lx-ring", "r", note="The infected ring and the valve are removed."),
    *lax_to("r", mv="spared", la="big", ring=False, dur=1.0, at=.4), show("#lx-mvr", "p", note="A prosthesis is implanted."),
    *lax_beat("spared", cue="a"), *lx_mvr_beat("a"), flow("#f-lx-in", "a", color="#D9584A", r=7, count=3, dur=1.5), note("Amphotericin continues alongside.", "a")]),
 WN("{a}A full course of amphotericin, {b}or a switch to another antifungal, does not sterilise the ring. {c}A transplant is no treatment for an active infection.",
    [W("a", 0, "Drugs alone do **not sterilise** the ring."), W("b", 1, "Drugs alone do **not sterilise** the ring."), W("c", 2, "No treatment for an **active infection**.")]),
 R("Take home. {a}Fungal endocarditis on prosthetic material is a surgical disease, {b}above all after an embolus. {answer}Mitral valve replacement.",
   [("a", "Fungus on prosthetic material: **operate**"), ("b", "Drugs penetrate vegetations **poorly**")],
   "**Mitral valve replacement**"),
])
