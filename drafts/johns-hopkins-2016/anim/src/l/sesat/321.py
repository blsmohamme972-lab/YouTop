from sb import *
from flow_atlas import *
from clue_atlas import *

question = Q(
    "A two year old is mildly blue. {roof}A second upper vein drains into the left atrial roof. {bridge}The bridge between the veins is tiny. {low}There is also a low atrial defect. {ask}Which repair fits?",
    "The **left superior vena cava** enters the left atrium. A right superior vena cava is also present.",
    "How should the venous return and defect be repaired?",
    [dict(cue="roof", text="LSVC → LA roof"), dict(cue="bridge", text="Small bridging vein"), dict(cue="low", text="Low ASD")])
answer = A(
    "Give that vein a new route. {reveal}Build a tunnel across the roof. {state}Send its blood into the right atrium, then close the separate defect lower down.",
    ["Baffle the LSVC across the roof to the RA and close the ASD", "Right and left heart catheterization",
     "Ligate the left superior vena cava", "Close the ASD with a device"],
    0, "**Baffle the LSVC** across the left atrial roof to the right atrium and close the low ASD.")

scene1 = ("Why is the child blue?",
          "{right}On this side, blood heads to the right atrium as expected. {left}Across the roof, the other vein empties straight into oxygenated blood. It skips the lungs. {low}Closing this low hole alone leaves that shortcut open. {bridge}And the tiny bridge makes tying off the vein risky.")
scene2 = ("Two repairs, two sites",
          "{entry}Start at the misplaced vein. {tunnel}A curved patch forms a tunnel along the roof, opening into the right atrium. {blue}Watch the blue stream turn across. {close}Now close the low defect separately. {red}Only lung blood continues down the left side.")
recap = R("{key}Find the two levels. {answer}Redirect at the roof, then close the low hole.",
          [("key", "**High** venous entry · **low** defect")], "A · **Roof baffle and ASD closure**")

# ILLUSTRATIONS
def roof():
    # Anterior view. The child's left is to the right of the picture.
    g = atrial_pair(527,604)
    g += tube("M268 154 Q449 127 622 155",22,"ven")
    g += tube("M644 80 Q613 186 630 330",107,"ven")+cut(644,80,107,100,"ven")
    g += disk(631,325,52,"#405595","#A4C2EB",6,ry=28)
    g += text(122,68,"Right SVC",BLUE,38)+text(793,141,"Left SVC",BLUE,38)
    g += text(237,497,"RA",BLUE,50)+text(615,510,"LA",RED,50)
    g += route("correct","M266 129 Q254 195 281 345 Q354 437 308 588")
    g += route("bypass","M644 80 Q613 191 632 325 Q513 491 660 612")
    g += route("lungs","M868 439 Q749 445 692 485 Q666 543 633 610")
    g += thread("M451 519 L451 610","lowpatch")
    g += label("asd",527,828,"Low ASD",(450,562),PURPLE)
    g += focus("lower",450,563,58,58)
    return g


g = roof()
g += label("bad",617,824,"Oxygen-poor blood",(589,389),BLUE)
g += label("tiny",452,57,"Small bridge",(451,140),BLUE)
s1=plate(scene1,g,[
    stream("correct","right",WHITE,2.15,6,11),
    stream("bypass","left",VEIN,2.5,7,13),show("#bad","left",note="A left SVC draining to the LA mixes venous blood into body flow."),
    hide("#bad","low"),show("#asd,#lower"),show("#lowpatch",at=1.1,note="ASD closure alone leaves the blue stream unchanged."),
    hide("#lower,#asd","bridge"),show("#tiny",note="The bridge may be too small to carry all the return after ligation.")
])
g = roof()+focus("inlet",629,327,68,40)
g += area("M681 312 C631 271 512 272 422 304 L390 422 Q568 401 639 383 Q688 361 681 312 Z",
          paint("bluepool"),VEIN,4,"tunnel")
g += thread("M388 422 Q581 398 632 385 Q684 359 683 315","baffle")
g += route("turn","M643 90 Q611 217 629 326 C529 398 310 289 292 589")
g += label("tunnelname",441,57,"Roof baffle",(502,404),BLUE)
g += label("lowername",576,838,"Separate patch",(453,572),GOLD)
g += label("redonly",590,830,"From lungs",(727,452),RED)
s2=plate(scene2,g,[
    show("#inlet","entry"),stream("bypass","entry",VEIN,1.93,6,11,until="tunnel"),
    hide("#inlet","tunnel"),show("#tunnel",dur=.88),show("#baffle",at=.58,dur=.65),
    show("#tunnelname",at=1.19,note="The baffle opens **into the right atrium** above the low ASD."),
    stream("turn","blue",WHITE,2.35,9,13),show("#lower,#asd","blue",at=2.05),
    hide("#lower,#asd","close"),show("#lowpatch,#lowername",at=.37,note="Close the low defect as a separate step."),
    hide("#lowername","red"),show("#redonly"),stream("lungs","red",RED,1.59,5,10)
])

finish(321, "A vein in the wrong atrium", [question, answer, DIV, s1, s2, recap])
