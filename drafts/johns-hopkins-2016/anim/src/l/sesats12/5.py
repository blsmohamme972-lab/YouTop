from sb import *
from atlas import *
from propk import *
from lax import *
import mitralk as mk

bar = SVG(VB, lax(la="big", thick=True, sysmv="barlow") + lx_names())
rep = SVG(mk.VB_MV, mk.mitral("barlow", "billow neo ring ring-sut") + lab("l-ao", 700, 92, ["aortic", "valve"], (578, 190)) + lab("l-p", 640, 928, "posterior leaflet", (520, 730)))

save(5, "Barlow's valve", "5", [
 Q("The question. A healthy forty-three-year-old man has symptomatic mitral regurgitation: a Barlow's valve, with diffuse prolapse of both leaflets. The best management?",
   "43 years old, otherwise healthy. Symptomatic mitral regurgitation. Echo: **Barlow's valve**, diffuse **anterior and posterior leaflet prolapse**.", ask="The best management?"),
 A("The answer is {reveal}D. {state}Neochords to the posterior and anterior leaflets, and an annuloplasty ring.",
   ["Paracommissural leaflet repair", "Chordal sparing mitral valve replacement (MVR)", "Anterior leaflet resection and MVR", "Neochords to posterior and anterior leaflets and annuloplasty ring"], 3,
   "**Neochords to both leaflets** and an **annuloplasty ring**."),
 DIV,
 D("Too much tissue",
   "{b}Barlow's disease means too much tissue. Both leaflets are thick and billow above the annulus, {c}on chords that are too long, {j}and the valve leaks.",
   bar,
   [*lax_beat("barlow", "open", jet="mr"), pulse("#lx-al, #lx-pl", "b", times=2, note="Both leaflets billow above the annulus."),
    pulse("#lx-c1, #lx-c2, #lx-c3, #lx-c4", "c", times=2, note="The chords are too long."), note("The valve leaks.", "j")]),
 D("Support both leaflets",
   "{n}New chords of suture hold both leaflets at the right height, {m}and the billowing ends. {r}A large ring steadies the wide annulus. {k}His own valve is kept, without anticoagulation.",
   rep,
   [show("#neo", "n", note="New chords hold both leaflets down."), pulse("#neo", "n", at=.5, times=2),
    to("#billow", "m", opacity=0, dur=1.4, note="The billowing ends."),
    *mk.mv_to(to, "closed", frm="barlow", cue="r", dur=1.6), show("#ring", "r", at=.6), show("#ring-sut", "r", at=1.1, note="A large ring steadies the wide annulus."),
    note("His own valve is kept: no anticoagulation.", "k")]),
 WN("{a}A paracommissural repair treats only a prolapse at a commissure. {b}Replacement, {c}with or without resection, gives up a repairable valve.",
    [W("a", 0, "Only for prolapse **at a commissure**."), W("b", 1, "Gives up a **repairable** valve."), W("c", 2, "Gives up a **repairable** valve.")]),
 R("Take home. {a}Barlow's valve in a young patient: repair it. {b}Support both leaflets and add a ring. {answer}Neochords to both leaflets, and a ring.",
   [("a", "Barlow's valve, young patient: **repair**"), ("b", "Support **both leaflets**; steady the annulus")],
   "**Neochords to both leaflets and a ring**"),
])
