from sb import *
from flow_atlas import *
from clue_atlas import *

question = Q(
    "A newborn has a tiny left heart. {closed}Both the mitral and aortic valves are sealed. {blue}Even with oxygen and prostaglandin, saturation stays in the fifties. {ask}What finding best explains this?",
    "A term baby has **hypoplastic left heart syndrome** and profound cyanosis despite treatment.",
    "Which finding best explains the very low saturation?",
    [dict(cue="closed", text="Mitral + aortic atresia"), dict(cue="blue", text="SpO₂ in the 50s")])
answer = A(
    "Look between the atria. {reveal}The wall is intact. {state}Oxygenated blood reaches the left atrium, but it has no way across to the pumping side.",
    ["Ascending aorta measures 1.5 mm", "Intact atrial septum", "Restrictive arterial duct", "Severe tricuspid regurgitation"],
    1, "With **mitral atresia**, an intact atrial septum traps pulmonary venous blood in the left atrium.")

scene1 = ("Two different connections",
          "{pump}The right ventricle pumps into the pulmonary artery. {duct}Prostaglandin helps keep this duct open, so blood can reach the aorta. {return}Now follow oxygenated blood back from the lungs. {cross}It needs a different opening, right here between the atria.")
scene2 = ("No way out",
          "{vein}Watch blood enter the left atrium. {floor}The sealed mitral valve blocks the way down. {wall}Now take away the opening in the wall. {back}Pressure backs up into the lungs. {mix}Very little oxygen reaches the right side to be pumped out.")
recap = R("{key}The duct supplies the body. The atrial opening lets lung blood join that supply. {answer}Here, that opening is missing.",
          [("key", "Mitral atresia → **atrial exit needed**")], "B · **Intact atrial septum**")

# ILLUSTRATIONS
# The open duct and the atrial communication are deliberately in different planes.
g=shadow(y=859)+ventricle(290,688,.7,False)
g+=tube("M255 130 L493 132 Q577 128 580 220 L580 375",83,"mix")
g+=tube("M272 131 C136 131 106 164 109 258",22,"mix")
g+=cut(580,375,83,90,"mix")
for x in (306,369,432):
    g+=tube(f"M{x} 129 V54",32,"mix")+cut(x,54,32,90,"mix")
g+=lung(729,421,1.00,True)
g+=tube("M289 625 C132 563 93 348 229 289 Q433 244 685 353",85,"mix")
g+=tube("M374 279 Q492 269 528 152",73,"mix")
g+=disk(327,474,114,paint("bluepool"),VEIN,9,ry=95)
g+=tube("M779 478 Q810 662 569 545",64,"art")
g+=disk(570,488,115,paint("redpool"),ROSE,9,ry=93)
g+=area("M395 436 L535 439 L535 515 L395 513",paint("mixed"))
g+=text(320,454,"RA",BLUE,43)+text(566,456,"LA",RED,43)+text(291,720,"RV",BLUE,48)
g+=route("pump","M289 666 C125 557 93 348 229 289 Q433 244 692 354")
g+=route("duct","M374 279 Q492 269 528 152 Q580 147 580 220 L580 375")
g+=route("pv","M779 478 Q810 662 569 509")
g+=route("asd","M573 504 Q421 452 330 506 Q294 532 293 640")
g+=label("pa",60,151,"PA",(218,295),PURPLE)
g+=label("arch",735,116,"Duct",(474,224),PURPLE)
g+=label("back",672,825,"Lung return",(687,578),RED)
g+=label("gate",617,817,"Atrial opening",(448,478),SEA)
g+=focus("hole",448,478,55,57)
s1=plate(scene1,g,[
    show("#pa","pump"),stream("pump","pump",WHITE,3.5,10,10),
    show("#arch","duct",note="The arterial duct lets the right ventricle supply the body."),
    stream("duct","duct",HONEY,1.9,6,11),
    show("#back","return",note="Pulmonary veins bring oxygenated blood to the **left atrium**."),
    stream("pv","return",WHITE,1.65,6,10),hide("#back","cross"),
    show("#gate,#hole",note="With mitral atresia, blood must cross from **left to right**."),
    stream("asd","cross",RED,2.6,6,10,at=.47)
])

g=atrial_pair(418,543)+atrial_names()
g+=route("inflow","M842 239 Q750 251 710 338 Q637 484 527 481")
g+=route("open","M535 480 Q433 454 300 497")
g+=thread("M537 628 Q620 641 692 587","floor")
g+=label("atretic",641,804,"Mitral atresia",(638,622),RED)
g+=group("seal",stroke("M450 418 V543",ROSE,34)+stroke("M450 418 V543","#FCB69D",25))
g+=label("sealed",484,127,"Intact wall",(450,476),ROSE)
g+=group("waves","".join(stroke(f"M{607+i*44} 477 q-94 -68 -30 -142","#BB2738",9) for i in range(3)))
g+=focus("trapped",594,467,125,130)
s2=plate(scene2,g,[
    stream("inflow","vein",WHITE,2.2,6,11,until="back"),
    stream("open","vein",RED,1.57,4,11,until="wall"),
    show("#floor,#atretic","floor",note="No route from the left atrium to the left ventricle."),
    show("#seal,#sealed","wall",note="An **intact septum** eliminates the remaining exit."),
    show("#waves path","back",stagger=.22,dur=.5),
    to("#waves",x=60,y=-92,opacity=0,dur=1.05,at=.69,repeat=1),
    show("#trapped","mix",note="An open arterial duct cannot release trapped lung blood.")
])

finish(320, "Two openings, two jobs", [question, answer, DIV, s1, s2, recap])
