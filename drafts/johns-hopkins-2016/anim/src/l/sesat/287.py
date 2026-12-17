from sb import *
from flow_atlas import *

question = Q(
    "After a child has an atrial defect patched, oxygen saturation falls to eighty six percent. Bubbles injected into a leg vein appear first in the left atrium. {ask}What needs to change?",
    "After ASD repair, **femoral bubbles** reach the left atrium first.", "What is the next step?", ['SpO₂ 86%', 'Lungs inflated'])
answer = A(
    "The answer is {reveal}D. Revise the patch. {state}It diverts blood from the lower body into the left atrium.",
    ['Add a Glenn shunt', 'Start inhaled nitric oxide', 'Ligate the vertical vein', 'Revise the patch'],
    3, "Restore **inferior caval flow** to the right atrium.")

scene1 = ("Follow the bubbles",
          "{leg}Start in the leg. Saline travels up the inferior vena cava. {expect}Which chamber should light up first? {right}The right atrium. {error}Now watch what happens if the lower edge of the patch catches the wrong fold of tissue.")

scene2 = ("A detour past the lungs",
          "{test}Repeat the injection. The bubbles turn left, {left}entering the systemic side before reaching the lungs. {rim}Reattach the patch to the true lower rim of the defect. {again}Run the test again. Where do the bubbles go now? {done}Into the right atrium.")

recap = R("{key}The injection site tells you which vein to trace. {answer}Follow the inferior vena cava and correct its course.",
          [("key", "Leg injection → **inferior vena cava**")], "D · **Revise the patch**")

# The patch and the boundary of the blue cavity share the same control points.
GOOD = "M450 313 L450 390 C450 498 464 562 450 643"
BAD = "M450 313 L450 390 C414 518 290 542 261 649"
CAVITY = " Q202 709 116 508 C64 313 320 239 450 313 Z"


def bubble_view(seam):
    body = atria() + area(seam+CAVITY, paint("bluepool"), BLUE, 3, "pool") + ridges()
    body += disk(276,329,47,"#425A97",ry=20)
    body += area("M279 625 Q338 577 403 622 L406 774 Q343 805 282 774 Z",paint("bluepool"))
    body += disk(342,619,63,"#476FA9","#A4C8EE",5,ry=23)
    body += gloss("M281 624 Q333 659 403 628",6,.8)
    body += group("patch",stroke(seam, "#60383C",35)+stroke(seam,"#FFD579",26)
                  +stroke(seam,"#925623",7,extra='stroke-dasharray="3 17"'))
    body += atrial_names()+label("",581,803,"From leg",(376,759),BLUE)
    body += route("rv","M345 814 C340 696 362 631 321 562 Q281 480 237 473")
    body += route("lv","M341 814 C343 738 332 632 402 574 Q508 465 628 478")
    body += label("ok",548,143,"Right atrium first",(297,499),SEA)
    body += label("fold",566,143,"Misplaced patch",(345,525),RED)
    body += label("fix",572,143,"True lower rim",(451,636),SEA)
    body += label("detour",580,143,"Left atrium first",(590,489),RED)
    body += disk(344,620,66,"none","#FFD260",9,"entry",ry=26)
    # The saline cloud disperses at its destination after the first bubbles arrive.
    for x, name in ((249,"rcloud"),(619,"lcloud")):
        dots = ""
        for i in range(23):
            a, r = i*2.4, 15+i*3.4
            dots+=disk(round(x+cos(a)*r), round(511+sin(a)*r*.66), 6+(i*7)%8,
                       WHITE,"#567BA4",2,extra='fill-opacity=".88"')
        body += group(name,dots)
    return body


s1 = plate(scene1, bubble_view(GOOD), [
    show("#entry","leg",note="Watch the inferior vena cava (IVC)."),
    stream("rv","leg",seconds=2.1,r=13,dots=9,until="error",at=2.6),
    hide("#entry","expect"), show("#rcloud ellipse","right",stagger=.026,dur=.35),
    show("#ok",note="Normally, leg blood reaches the **right atrium**."),
    hide("#ok,#rcloud","error"), shape("#patch path", BAD,at=.45,dur=1.6),
    shape("#pool", BAD+CAVITY,at=.45,dur=1.6),
    show("#fold",at=1.95,note="The patch now passes in front of the IVC.")
],hidden=["#lcloud","#fix","#detour"])

s2 = plate(scene2, bubble_view(BAD), [
    stream("lv","test",seconds=2.3,dots=10,r=13,until="rim"),
    show("#lcloud ellipse",at=1.9,stagger=.034),show("#detour","left",note="Venous blood bypasses the lungs."),
    hide("#detour,#lcloud","rim"),shape("#patch path",GOOD,dur=1.3),
    shape("#pool",GOOD+CAVITY,dur=1.3),show("#fix",at=1.3,note="Leave the IVC on the **right** side of the patch."),
    hide("#fix","again"),stream("rv","again",seconds=1.8,r=13,dots=8),
    show("#rcloud ellipse",at=1.68,stagger=.028),show("#ok","done",note="The vein now drains into the right atrium.")
],hidden=["#fold","#entry"])

finish(287, "The bubble test", [question, answer, DIV, s1, s2, recap])
