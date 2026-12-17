from sb import *
from flow_atlas import *
from clue_atlas import *

question = Q(
    "A premature baby with pulmonary atresia has a new shunt. {sat}Saturation sits in the low sixties. {patent}The shunt is wide open and the heart squeezes well. {ask}What could improve lung flow?",
    "After a **right systemic-to-pulmonary shunt** and duct ligation, the baby remains blue.",
    "What is the best next step in this case?",
    [dict(cue="sat", text="SpO₂ low 60s"), dict(cue="patent", text="Shunt open"), dict(cue="patent", text="Diastolic BP 40 mmHg")])
answer = A(
    "Look beyond the shunt. Try {reveal}inhaled nitric oxide. {state}It relaxes small arteries inside the lungs, so blood can get through more easily.",
    ["Give inhaled nitric oxide", "Give vasopressin", "Convert to a central shunt", "Give a heparin bolus"],
    0, "**Inhaled nitric oxide** can lower pulmonary vascular resistance and improve shunt flow.")

scene1 = ("Where is the resistance?",
          "{start}This is the route from the body artery to the lungs. {open}The scan shows an open connection. {end}And there is still pressure to drive blood through it. So what could slow the flow downstream?")
scene2 = ("Inside the lung",
          "{tight}Look at this small artery beside an air sac. When its muscle tightens, {slow}even an open shunt delivers little blood. {inhale}Inhaled nitric oxide reaches the ventilated air sac. {relax}The muscle relaxes, the channel widens, and {flow}more blood can pass.")
recap = R("{key}An open shunt can still have low flow. {answer}Here, target resistance inside the lungs.",
          [("key", "**Open shunt** with persistent cyanosis")], "A · **Inhaled nitric oxide**")

# ILLUSTRATIONS
s1 = F(*scene1,"lib:images/pediatric-cardiology-2024/fig-1-p1169.jpg",
       "Pediatric Cardiology (2024), Fig. 1, p. 1169",[
           M("ring","start",x=.299,y=.128,r=.053,note="The graft starts at a branch of the aorta."),
           M("pointer","open",x=.292,y=.316,note="The shunt is **patent** on echo."),
           M("ring","end",x=.302,y=.483,r=.065,note="Diastolic pressure is maintained at 40 mmHg.")
       ])

# Magnified airway and arteriole. The outer profile is fixed while muscle thins.
g = shadow(y=837)
g += tube("M253 130 Q328 251 435 241",91,"tis")+cut(253,130,91,61,"tis")
sacs = ""
for x,y,r in [(486,192,106),(598,251,113),(578,344,106),(435,345,108),(394,251,93)]:
    sacs += disk(x,y,r,paint("tissue"),"#B6845A",6)+disk(x,y,r-19,"#FFF5D7")
g += sacs + disk(505,271,115,"#FFF5D7")
g += label("",177,353,"Air sac",(422,295),GOLD)
g += tube("M62 618 H838",228,"mus")+cut(60,618,228,0,"mus")+cut(838,618,228,0,"mus")
for x in range(96,829,46):
    g+=stroke(f"M{x} 507 q-51 112 0 222","#A25548",9)
    g+=gloss(f"M{x+9} 513 q-46 108 2 210",9,.62)
small = "M52 545 Q450 651 849 545 L849 691 Q450 585 52 691 Z"
wide = "M52 545 Q450 542 849 545 L849 691 Q450 694 52 691 Z"
g += area(small,paint("bluepool"),VEIN,5,"channel")
g += route("narrow","M60 618 H840")
g += route("b1","M60 582 H840")+route("b2","M60 653 H840")
g += label("tight",438,850,"Tight muscle",(456,680),RED)
g += label("wide",438,850,"Lower resistance",(456,718),SEA)
g += route("gas","M233 101 Q295 252 473 264 Q519 279 525 520")
g += text(560,139,"NO",SEA,50,name="no")
s2 = plate(scene2,g,[
    show("#tight","tight",note="Small pulmonary arteries can restrict flow **beyond** the graft."),
    stream("narrow","slow",WHITE,4.6,5,10,until="flow"),
    show("#no","inhale",note="Nitric oxide diffuses into vascular smooth muscle."),
    stream("gas","inhale",TEAL,2.1,6,12),hide("#tight","relax"),
    shape("#channel",wide,dur=1.4),show("#wide",at=1.55,note="A wider lumen lets more blood pass at the same driving pressure."),
    stream("narrow","flow",WHITE,1.7,7,13),stream("b1","flow",WHITE,1.75,6,12,at=.10),
    stream("b2","flow",WHITE,1.6,6,12,at=.22)
])

finish(312, "Beyond the shunt", [question, answer, DIV, s1, s2, recap])
