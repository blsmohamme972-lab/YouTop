from sb import *
from flow_atlas import *

question = Q(
    "A fetus has tetralogy of Fallot with an absent pulmonary valve. {ask}After birth, which complication is most likely to force urgent surgery?",
    "Tetralogy of Fallot with an **absent pulmonary valve**.", "What can force urgent neonatal surgery?", [])
answer = A(
    "The answer is {reveal}A, airway compromise. {state}The enlarged pulmonary arteries can squeeze the main bronchi.",
    ['Airway compromise', 'Congenital heart block', 'Heart failure', 'Pulmonary insufficiency'],
    0, "**Airway compression** can cause respiratory failure.")

scene1 = ("Which vessel is bigger?",
          "{aorta}Find the aorta in this reconstruction. {right}Compare it with the right pulmonary artery, {left}then the left. Both branches are enormous.")

scene2 = ("Behind the artery",
          "{tree}Follow air from the windpipe into the two main bronchi. {front}The right pulmonary artery crosses in front of the right bronchus. {grow}With severe valve leakage and repeated to and fro flow, the artery can become aneurysmal.")

scene3 = ("What happens to the air?",
          "{round}Look across the bronchus. The dark space is open for air. {squeeze}Now the artery expands against the soft airway. {trap}As the passage flattens, air can get trapped beyond the obstruction.")

recap = R("{key}The valve problem enlarges the vessels. {answer}A compressed bronchus can cause respiratory failure.",
          [("key", "A large artery can **flatten a bronchus**")], "A · **Airway compromise**")

s1=F(*scene1,"lib:images/kirklin-5e/fig-34.58.jpg",
     "Kirklin/Barratt-Boyes Cardiac Surgery, Fig. 34.58",[
    M("ring","aorta",x=.456,y=.415,r=.058,note="Ao · Aorta for scale"),
    M("ring","right",x=.415,y=.296,r=.111,note="R · Right pulmonary artery"),
    M("ring","left",x=.662,y=.386,r=.151,note="L · Left pulmonary artery")
])

# Anterior view. Right bronchus is more vertical than the left.
wind = "M433 104 L433 339"
a = shadow(450,826,375) + lung(224,533,1.31)+lung(679,533,1.31,True)
for x,side in [(238,-1),(712,1)]:
    for off,depth in [(97,93),(50,189),(-31,134)]:
        a+=tube(f"M{x} 541 q{off*side*.6} 31 {off*side} {depth}",34,"bone",cap="round")
a += airway(434,355,236,565,97,10)+airway(437,356,715,542,92,11)
a += airway(434,97,434,366,126,10)+cut(434,97,126,90,"bone")
a += route("airR",wind+" Q430 367 235 568")
a += route("airL",wind+" Q430 363 711 538")
a += label("air",226,158,"Trachea",(401,194),SEA)
a += label("cross",208,135,"Right PA",(306,434),BLUE)
a += label("big",237,124,"Dilated artery",(346,403),RED)
rpa = "M562 489 C469 428 353 410 191 485"
lpa = "M543 477 Q636 405 728 419"
a += group("vessels",tube("M495 757 Q445 610 548 474",116,"ven")
           + tube(lpa,84,"ven",cap="round")+tube(rpa,90,"ven",cap="round")
           +cut(495,757,116,74,"ven"))
a += group("swell",group("bulge",vol("M161 467 C157 351 421 279 541 403 Q607 342 733 352 C825 365 816 495 718 492 Q634 479 565 560 C463 639 406 477 266 535 Q158 578 161 467 Z","ven")
           +gloss("M192 437 Q288 325 449 387 M610 394 Q682 362 742 387",15,.6)))
a += route("pa","M489 746 C435 477 462 360 201 465")
a += route("back","M204 487 Q452 381 500 588 L498 736")
s2=plate(scene2,a,[
    to("#bulge","tree",scaleY=.36,scaleX=.9,svgOrigin="465 457",dur=.01),
    show("#air","tree",note="Air travels down both bronchi."),
    stream("airR","tree",SEA,1.95,7,11,until="grow"),
    stream("airL","tree",SEA,2.02,7,11,until="grow",at=.28),
    hide("#air","front"),show("#vessels",at=.22,dur=.85),
    show("#cross",at=1,note="The right pulmonary artery (PA) lies in front."),
    hide("#cross","grow"),show("#swell",dur=.3),
    to("#bulge",scaleY=1.05,scaleX=1,svgOrigin="465 457",dur=2.16),
    show("#big",at=1.85,note="The enlarged vessel crowds the airway behind it."),
    stream("pa","grow",WHITE,1.42,6,10,at=.88),
    stream("back","grow","#C9F1FF",1.46,5,9,at=2.52)
])
a = shadow(450,846,268)
a += group("bronchus",airway_section(451,618,197))
a += group("artery",disk(450,282,135,paint("bluepool"),"#394E87",7)+
           disk(450,282,116,"#4268AC","#ADC6FE",4)+
           disk(450,282,100,"#2A417A")+gloss("M355 214 Q423 136 509 184",11,.75))
a += text(452,298,"PA",WHITE,49,name="pa-text")
a += label("open",193,836,"Open airway",(350,650),SEA)
a += label("tight",449,873,"Compressed bronchus",(447,718),RED)
a += group("force","".join(stroke(f"M{x-25} 589 l25 24 25 -24",GOLD,12) for x in (322,450,578)))
s3=plate(scene3,a,[
    show("#open","round",note="Cross-section of the artery and bronchus."),
    to("#bronchus",scaleY=.95,svgOrigin="451 620",dur=.8,repeat=3,yoyo=True),
    hide("#open","squeeze"),
    to("#artery",scaleX=2.14,scaleY=2.25,y=58,svgOrigin="450 282",dur=2.18),
    to("#bronchus",scaleY=.36,scaleX=1.12,svgOrigin="451 776",dur=2.18),
    to("#pa-text",y=61,dur=2.18),
    show("#force",at=1.8),to("#force",y=19,at=1.97,dur=.55,repeat=5,yoyo=True),
    show("#tight","trap",note="Less room for air to move in and out."),
    to("#bronchus",scaleY=.27,svgOrigin="451 776",dur=.69,repeat=3,yoyo=True)
])

finish(275, "Airway compression", [question, answer, DIV, s1, s2, s3, recap])
