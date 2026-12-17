from sb import *
from flow_atlas import *
from clue_atlas import *

question = Q(
    "A newborn is blue and acidotic. {film}The lungs look wet, yet the heart looks small. {speed}Lung veins drain below the diaphragm at two point six meters per second. {ask}What needs to happen now?",
    "No pulmonary veins reach the left atrium. Blood crosses a **wide ASD** from right to left.",
    "What is the next intervention?",
    [dict(cue="film", text="Congested lungs · small heart"), dict(cue="speed", text="Descending vein 2.6 m/s")])
answer = A(
    "This baby needs {reveal}urgent surgical repair. {state}The blocked return from the lungs needs a direct, wide connection to the left atrium.",
    ["Balloon atrial septostomy", "Inhaled nitric oxide", "Prostaglandin infusion", "Urgent surgical repair"],
    3, "**Obstructed infracardiac TAPVC** requires urgent surgical repair to relieve pulmonary venous obstruction.")

scene1 = ("Find the descending vein",
          "{inlet}Behind the heart, the veins meet here. {down}Blood takes this long vein {below}below the diaphragm.")
scene2 = ("What does the speed mean?",
          "{fast}Watch the stream squeeze through a narrow segment. It speeds up. {clue}In this baby, that high velocity points to obstruction. {wet}Pressure builds upstream, pushing fluid into the lungs. {small}The heart gets little filling, so it can still look small.")
scene3 = ("Give the lungs an outlet",
          "{hole}The opening between the atria already lets blood cross freely. {where}Making it bigger would leave the obstruction here. {join}Surgery connects the common chamber directly to the left atrium. {relief}Now blood can return without taking the blocked route.")
recap = R("{key}Wet lungs, a small heart, and fast venous flow point to a blocked exit. {answer}Repair it urgently.",
          [("key", "**Obstructed** pulmonary venous return")], "D · **Urgent repair**")

# ILLUSTRATIONS
s1=F(*scene1,"lib:images/pediatric-cardiology-2024/fig-2-p932.jpg",
     "Pediatric Cardiology (2024), Fig. 2, p. 932",[
         M("ring","inlet",x=.521,y=.407,r=.059,note="Posterior view. The venous collector is **blue** on this scan."),
         M("pointer","down",x=.536,y=.526,note="The descending vein is marked by an asterisk."),
         M("pointer","below",x=.595,y=.669,note="Drainage below the diaphragm is **infracardiac**.")
     ])

# Magnify the change in velocity through the stenosis. Use the actual Doppler value only.
g=shadow(y=828)+lung(217,298,1.04)+lung(680,298,1.04,True)
g+=stroke("M94 597 Q251 529 448 586 Q664 524 804 598","#B48965",28)
g+=gloss("M94 591 Q251 523 448 580 Q664 518 804 592",8,.78)
g+=tube("M218 313 Q282 334 452 276 Q600 332 693 311",76,"art")
g+=area("M384 285 Q362 410 423 541 Q452 582 395 673 L374 780 Q452 826 526 780 "
        "L504 673 Q451 584 478 541 Q532 409 517 285 Z",paint("redpool"),ROSE,6)
g+=disk(450,270,116,paint("pink"),ROSE,4,ry=68)
g+=cut(450,783,148,90)
g+=label("dia",218,719,"Diaphragm",(260,568),GOLD)
g+=label("jet",685,688,"2.6 m/s",(451,578),RED,49)
g+=focus("tight",450,579,54,44)
g+=route("before","M450 278 V524")+route("jetflow","M450 524 V658")+route("tail","M450 659 V784")
for x,s in [(202,-1),(702,1)]:
    g+=route("vein"+str(x),f"M{x} 307 Q{x-110*s} 342 449 276")
drops=""
for x in (181,712):
    for i in range(13):
        px=x+((i*37)%102)-45
        py=147+i*24
        drops+=disk(px,py,12+i%4,"#4D9CC7","#E8F8FF",3)
g+=group("wet",drops)
g+=group("heart",ventricle(401,126,.35,False)+ventricle(500,117,.43))
g+=label("small",729,74,"Small heart",(535,120),RED)
s2=plate(scene2,g,[
    show("#dia","fast"),stream("vein202","fast",WHITE,2.08,5,10),stream("vein702","fast",WHITE,2.08,5,10),
    stream("before","fast",WHITE,2.2,7,11),stream("jetflow","fast",WHITE,.34,2,9),
    stream("tail","fast",WHITE,1.22,4,10),show("#jet,#tight","clue",note="Fast flow in the descending vein suggests a **narrow segment**."),
    show("#wet ellipse","wet",dur=.54,stagger=.064,note="Upstream venous pressure causes pulmonary edema."),
    show("#heart,#small","small",note="The congested lungs contrast with the small cardiac silhouette.")
])

g=shadow()
g+=disk(281,229,153,paint("bluepool"),VEIN,7,ry=119)
g+=disk(573,229,158,paint("redpool"),ROSE,7,ry=119)
g+=area("M344 191 L494 191 L495 266 L343 266 Z",paint("mixed"))
g+=text(243,244,"RA",BLUE,47)+text(592,244,"LA",RED,47)
g+=tube("M433 572 V781",78,"art","vertical")+cut(433,781,78,90)
g+=group("",four_veins(), 'transform="translate(82 169) scale(.82)"')
g+=label("asd",424,57,"Wide ASD",(415,225),PURPLE)
g+=route("rl","M289 223 Q414 235 541 226")
g+=group("blocked",stroke("M387 673 L484 707 M389 707 L482 674",RED,21)
         +stroke("M387 673 L484 707 M389 707 L482 674","#FFDE9C",10))
g+=label("obstruct",696,775,"Obstruction",(470,700),RED)
g+=group("bridge",area("M429 487 Q459 400 452 289 L650 312 Q635 417 611 497 Z",paint("redpool"),ROSE,5)
         +stitches("",457,309,650,328,11,11))
g+=label("wide",747,103,"Wide|connection",(564,351),SEA)
g+=route("go","M176 405 Q289 446 438 532 Q539 474 555 300 L578 233")
g+=route("right","M757 662 Q603 631 504 551 Q534 422 598 303")
g+=thread("M388 646 H480","stop")
s3=plate(scene3,g,[
    show("#asd","hole"),stream("rl","hole",WHITE,1.5,6,10,until="join"),
    show("#blocked,#obstruct","where",note="A septostomy cannot bypass this obstruction."),
    hide("#asd,#obstruct","join"),show("#bridge,#wide",dur=.94,at=.33,note="Join the pulmonary venous confluence to the **left atrium**."),
    show("#stop",at=1.53),stream("go","relief",WHITE,2.5,8,12),
    stream("right","relief",WHITE,2.48,7,10)
])

finish(324, "A blocked return", [question, answer, DIV, s1, s2, s3, recap])
