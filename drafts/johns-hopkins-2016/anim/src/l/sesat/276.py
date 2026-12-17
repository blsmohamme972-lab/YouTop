from sb import *
from flow_atlas import *

question = Q(
    "After a Norwood operation with an arterial shunt, oxygen saturation is eighty percent in the aorta, fifty in the upper cava and ninety five in the pulmonary veins. {ask}What is the lung to body flow ratio?",
    "Estimate **Qp / Qs** after a Norwood with a systemic-to-pulmonary shunt.", "How much flow goes to the lungs?", ['Aorta 80%', 'SVC 50%', 'PV 95%'])
answer = A(
    "Choose {reveal}C, two to one. {state}About twice as much blood goes to the lungs as to the body.",
    ['1 to 1', '1 to 2', '2 to 1', '3 to 1'],
    2, "Pulmonary flow is about **twice systemic flow**.")

scene1 = ("Find the missing value",
          "{out}One ventricle pumps mixed blood at eighty percent. {shunt}The shunt takes blood from that same supply, so pulmonary arterial saturation is also eighty. {return}Use the caval sample as an estimate of mixed venous saturation.")

scene2 = ("Two oxygen differences",
          "{body}Across the body, eighty minus fifty gives thirty points. {lungs}Across the lungs, ninety five minus eighty gives fifteen. {divide}Divide the systemic difference by the pulmonary difference. {ratio}Thirty over fifteen gives two. Each unit crossing the lungs gains only half what a unit crossing the body loses.")

recap = R("{key}Put the body difference on top. {answer}The smaller lung difference means more pulmonary flow.",
          [("key", "**(80 − 50) / (95 − 80)**")], "C · **Qp / Qs ≈ 2 to 1**")

# Flow map of a Norwood with a systemic arterial shunt. Oxygen saturations
# refer to the blood on that side of each capillary bed, not the tissue.
ao = "M440 589 C432 278 426 197 280 198 Q128 198 129 360"
shunt = "M412 269 Q601 122 723 306 L761 379"
body_return = "M118 490 C99 708 168 798 362 705"
pv_return = "M765 490 C765 705 724 748 521 706"
a = shadow(442,846,236)+tube(ao,76,"mix")
a += tube(body_return,66,"ven")+tube(pv_return,66,"art")
a += group("shunt",tube(shunt,50,"mix")+stitches("",427,221,459,269,5,9))
a += group("bed","".join(artery(f"M130 330 C{17+36*j} 369 {25+32*j} 483 118 528",13,
                               "mix" if j%2 else "ven") for j in range(7)))
a += lung(716,444,.48)+lung(793,444,.48,True)
a += group("pump",vol("M449 557 C366 502 258 586 306 694 Q340 785 459 824 Q568 745 592 640 C608 541 511 515 449 557 Z","mus")
           +area("M444 614 Q353 539 349 653 Q366 730 455 774 C523 725 595 515 444 614 Z",paint("mixed"),PURPLE,4)
           +gloss("M322 603 Q341 540 415 555",11,.68))
a += text(455,674,"80%",INK,46)
a += label("out",243,95,"Aorta 80%",(312,198),PURPLE,43)
a += label("pa",679,100,"PA 80%",(688,264),PURPLE,43)
a += label("feed",545,399,"Shunt",(543,218),GOLD,39)
a += label("sv",154,861,"SVC 50%",(163,711),BLUE,43)
a += label("pv",731,861,"PV 95%",(727,693),RED,43)
a += text(267,448,"Body",BLUE,38)+text(588,461,"Lungs",RED,38)
a += route("aorta",ao)+route("graft",shunt)+route("ven",body_return)+route("pvroute",pv_return)
s1=plate(scene1,a,[
    show("#out","out",note="One mixed source supplies both circuits."),
    to("#pump",scale=.945,svgOrigin="453 624",dur=.47,repeat=25,yoyo=True),
    stream("aorta","out",WHITE,2.1,8,12),
    show("#shunt","shunt"),show("#feed",at=.35,note="The shunt carries systemic arterial blood."),
    stream("graft","shunt",WHITE,1.33,6,10,at=.22),
    show("#pa",at=2.45,note="Pulmonary artery (PA) ≈ aorta ≈ **80%**"),
    show("#sv,#pv","return",stagger=.25,note="SVC estimates mixed venous blood. PV is pulmonary venous."),
    stream("ven","return",WHITE,1.65,5,10),stream("pvroute","return",WHITE,1.56,6,10)
])

# Both differences use the same percentage-point scale. One additional bar
# fills exactly the missing half of the 30-point reference.
def difference(y, title, a, b, color, key):
    g = text(52,y,title,color,40,"start") + text(849,y,f"{a} − {b}",INK,54,"end")
    g += stroke(f"M62 {y+66} h586","#DBD6D0",37)
    g += stroke(f"M62 {y+66} h{(a-b)*586/30:.1f}",color,37,key+"bar")
    for j in range(1,6):
        g+=stroke(f"M{62+j*586/6} {y+51} v30",PAPER,3)
    g += text(844,y+89,str(a-b),color,60,"end",700,key+"value")
    return group(key,g)


b = difference(80,"Body",80,50,BLUE,"systemic")+difference(295,"Lungs",95,80,RED,"pulmonary")
b += group("divide",text(205,601,"Qp / Qs",INK,57)+text(404,606,"=",INK,68)
           +text(540,552,"30",BLUE,66)+stroke("M471 578 H609",INK,5)+text(540,651,"15",RED,66))
b += group("ratio",text(657,606,"=",INK,68)+text(774,606,"2",SEA,91,weight=700))
b += stroke("M62 425 H355",RED,37,"second")
b += stroke("M355 332 V395",PAPER,8)
b += group("units",text(207,761,"Body × 1",BLUE,40)+text(675,761,"Lungs × 2",RED,40)
           +stroke("M47 829 H368","#ACCAEA",49)+stroke("M505 802 H842","#F9BCAB",40)
           +stroke("M505 867 H842","#F9BCAB",40))
b += route("one","M44 829 H380")+route("two","M501 802 H854")+route("three","M501 867 H854")
s2=plate(scene2,b,[
    show("#systemic","body",note="Systemic oxygen drop in percentage points"),
    drw("#systemicbar",at=.55,dur=1.52),show("#systemicvalue",at=2.11),
    show("#pulmonary","lungs",note="Pulmonary oxygen gain in percentage points"),
    drw("#pulmonarybar",at=.47,dur=1.16),show("#pulmonaryvalue",at=2.05),
    show("#divide","divide",note="Use the systemic difference **on top**."),
    show("#ratio","ratio",pop=True),show("#units",at=.51),
    drw("#second",at=1.18,dur=1.22,note="Two lung passes of 15 balance one body pass of 30."),
    stream("one","ratio",BLUE,1.8,4,12,at=.76),
    stream("two","ratio",RED,1.8,4,12,at=.76),
    stream("three","ratio",RED,1.8,4,12,at=.76)
])

finish(276, "Norwood flow ratio", [question, answer, DIV, s1, s2, recap])
