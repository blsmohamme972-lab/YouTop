from sb import *
from flow_atlas import *
from clue_atlas import *

question = Q(
    "A three month old has transposition and a {hole}small ventricular defect. Muscle narrows the pulmonary outlet. {ring}The valve ring measures just four and a half millimeters. {ask}Which repair fits?",
    "In **d-TGA**, the left ventricle faces a thick conal septum and a small pulmonary valve.",
    "Which repair goes with VSD closure?",
    [dict(cue="hole", text="Restrictive outlet VSD"), dict(cue="ring", text="Annulus 4.5 mm · Z −2.5")])
answer = A(
    "For this anatomy, choose the {reveal}Nikaidoh repair. {state}Move the aortic root over the left ventricle, and use a conduit to carry blood to the lungs.",
    ["Arterial switch and muscle resection", "Damus–Kaye–Stansel with RV–PA conduit",
     "Nikaidoh with RV–PA conduit", "Senning and muscle resection"],
    2, "The **Nikaidoh repair** moves the aortic root to the LV outlet. A conduit connects the RV to the PA.")

scene1 = ("Two narrow points",
          "{lv}Trace the left ventricle up to the pulmonary artery. {muscle}First, muscle pinches the outlet. {trim}Imagine taking that muscle away. {small}See how the valve itself stays small? An arterial switch would put that tiny valve on the way to the body.")
scene2 = ("Move the root",
          "{root}Watch the aortic valve move with its root. {move}It now sits over the opened left ventricular outlet. {patch}A patch closes the defect and guides blood straight into the aorta. {pipe}The right ventricle gets its own route to the lungs through this conduit.")
recap = R("{key}The narrowing reaches the valve itself. {answer}Moving the root gives the body a wider outlet.",
          [("key", "**Muscle and valve** both narrow the outlet")], "C · **Nikaidoh** with RV–PA conduit")

# ILLUSTRATIONS
# Keep the annulus fixed when the thick subvalvar tissue recedes.
bulge = "M339 531 C363 453 515 441 505 368 Q486 322 377 347 L305 455 Z"
trimmed = "M339 531 C337 466 386 431 398 375 Q395 348 377 347 L305 455 Z"
g = shadow() + ventricle(504,557,1.19)
g += tube("M535 420 Q528 202 650 149",130,"art") + cut(650,149,130,-22)
g += area("M398 484 L449 307 L618 307 L627 490 Q506 580 398 484",paint("redpool"))
g += vol(bulge,"mus","bulk")
g += group("ring",vol("M412 288 Q530 315 652 288 L652 338 Q531 363 412 338 Z","tis")
           + disk(532,310,39,"#7E293E",ROSE,4,ry=21))
g += label("",520,706,"LV",None,INK,48)
g += route("out","M519 646 C518 525 540 472 535 313 Q534 202 639 152")
g += label("pa",281,116,"Pulmonary|artery",(554,206),RED)
g += label("pinch",169,369,"Thick|muscle",(451,397),ROSE)
g += label("fixed",189,336,"4.5 mm|ring",(487,310),RED,44)
g += focus("small",532,309,69,39)
s1 = plate(scene1,g,[
    show("#pa","lv"),stream("out","lv",seconds=2.7,dots=5,r=11),
    show("#pinch","muscle",note="The conal septum narrows the **subvalvar** outlet."),
    hide("#pinch","trim"),shape("#bulk path",trimmed,dur=1.7),
    show("#small,#fixed","small",note="The pulmonary annulus would become the systemic outlet.")
])

# A frontal schematic. Lift the root, shift it over the opened LV outflow and seat it.
g = shadow(y=844) + ventricle(286,600,1,False) + ventricle(581,614,1.02)
g += area("M350 467 Q428 457 508 469 L522 514 Q428 502 344 526 Z",paint("mixed"))
g += tube("M261 224 Q443 227 583 209",106,"art","ascending")
g += branch(582,209,.65)
g += tube("M85 317 Q200 302 296 330",92,"ven") + cut(85,317,92,0,"ven")
g += group("root",tube("M263 197 V445",145,"art")
           + vol("M185 309 Q139 360 193 406 Q260 438 332 406 Q380 361 339 309 Q259 274 185 309 Z","art")
           + disk(263,355,76,"#8B2835","#FFADA0",6,ry=41)
           + area("M189 355 Q246 389 264 318 Q287 386 336 355 Q275 341 262 396 Q247 345 189 355","#FFEEC6"))
g += label("first",603,361,"Aortic root",(337,369),RED)
g += text(273,673,"RV",BLUE,47)+text(577,700,"LV",RED,47)
g += label("hole",431,867,"Restrictive VSD",(432,482),PURPLE)
g += route("ao","M565 666 Q550 537 576 437 L582 210 Q585 54 682 93 Q716 110 708 233")
g += thread("M434 564 Q422 486 503 415","patch")
g += label("repair",212,196,"Root over LV",(493,359),RED)
g += label("wall",391,860,"VSD patch",(448,495),GOLD)
pipe = "M268 531 C165 450 160 397 253 326"
g += group("conduit",tube(pipe,94,"graft")+stroke(pipe,"#A1ACBC",78,extra='stroke-dasharray="5 11"'))
g += route("lungs","M280 633 L268 531 C165 450 160 397 253 326 Q175 308 82 317")
g += label("rvpa",183,145,"RV–PA|conduit",(221,391),BLUE)
s2 = plate(scene2,g,[
    show("#first,#hole","root",note="Before repair the **aorta arises from the RV**."),
    hide("#first,#hole","move"), to("#root","move",y=-67,dur=.5),
    to("#root",x=316,at=.5,dur=1.6),to("#root",y=0,at=2.1,dur=.56),
    shape("#ascending path","M577 224 Q580 227 583 209",at=.5,dur=1.62),
    show("#repair",at=2.65,note="The native aortic valve now guards the **systemic outlet**."),
    show("#patch,#wall","patch"),stream("ao","patch",WHITE,2.25,7,11,at=1),
    hide("#repair","pipe"),show("#conduit,#rvpa",at=.27,note="The conduit completes a **separate path** to the lungs."),
    stream("lungs","pipe",BLUE,1.9,6,11,at=1)
])

finish(309, "Two levels of obstruction", [question, answer, DIV, s1, s2, recap])
