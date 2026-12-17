from sb import *
from flow_atlas import *
from clue_atlas import *

question = Q(
    "A two month old has a large open duct. {flow}Blood crosses from the aorta to the pulmonary artery. {gap}The mean gradient is twenty millimeters of mercury. {ask}Which ventricle faces pressure, and which gets extra volume?",
    "A **large patent ductus arteriosus** connects the great arteries.",
    "What load does each ventricle face?",
    [dict(cue="flow", text="Left → right"), dict(cue="gap", text="Mean gradient 20 mmHg")])
answer = A(
    "Put the {reveal}pressure load on the right. {state}The right ventricle pumps against higher pressure. The left ventricle has to handle the extra returning blood.",
    ["Both loads on the LV", "Both loads on the RV", "LV pressure and RV volume", "RV pressure and LV volume"],
    3, "A large left-to-right PDA can **pressure-load the RV** and **volume-load the LV**.")

scene1 = ("Who pumps against it?",
          "{aorta}Start at the high pressure aorta. {duct}This wide duct lets blood cross with a mean pressure drop of just twenty. {pa}So pressure in the pulmonary artery is high too. {rv}Which chamber has to push against it? The right ventricle.")
scene2 = ("Who receives the extra blood?",
          "{entry}Now follow the extra blood. It joins the pulmonary artery after the right ventricle. {lung}It passes through the lungs, {return}comes back to the left atrium, {fill}and fills the left ventricle again. {more}That extra filling is a volume load.")
recap = R("{key}Trace pressure back to the pump. Follow extra flow forward to the chamber it fills. {answer}Right for pressure, left for volume.",
          [("key", "Higher PA pressure · More lung return")], "D · **RV pressure · LV volume**")

# ILLUSTRATIONS
# Same circulation in both views. The duct joins the PA distal to the RV.
def circulation():
    g = shadow(y=836)
    g+=lung(730,403,.96,True)
    g+=ventricle(228,616,.88,False)+ventricle(523,645,.85,True,"lv")
    g+=tube("M483 594 C391 488 380 370 394 229 C405 105 575 104 574 264 L574 358",82,"art")
    g+=cut(574,358,82,90)
    for x,dx,y in [(427,-19,160),(472,0,137),(518,22,159)]:
        g+=tube(f"M{x} {y} L{x+dx} 63",36,"art")+cut(x+dx,63,36,90)
    g+=tube("M219 531 Q135 337 271 327 Q431 304 682 377",88,"ven")
    g+=tube("M566 244 Q511 277 469 333",73,"art")
    g+=tube("M784 475 Q798 557 652 536",65,"art")
    g+=disk(627,529,89,paint("redpool"),RED,7,ry=76)
    g+=leaflet("M535 528 Q542 566 517 591 M640 606 Q611 563 592 624","flaps")
    g+=text(228,665,"RV",BLUE,52)+text(527,727,"LV",RED,52)+text(639,515,"LA",RED,43)
    g+=route("rvflow","M217 590 Q134 336 271 327 Q431 304 682 377")
    g+=route("shunt","M566 231 Q508 279 469 333 Q580 350 731 381")
    g+=route("extra","M731 381 Q848 438 784 503 Q746 555 618 538 L547 640")
    g+=route("outlet","M510 652 C413 515 378 380 394 229 C405 105 575 104 567 255")
    return g


g=circulation()
g+=label("ao",200,103,"Aorta",(408,174),RED,48)
g+=label("drop",743,111,"Mean drop|20 mmHg",(522,278),GOLD)
g+=label("pa",175,246,"PA",(314,321),BLUE,46)
g+=focus("duct",518,290,72,66)
g+=group("pressure", "".join(stroke(f"M{336-i*42} 304 l-23 21 23 22",HONEY,11) for i in range(3)))
g+=focus("right",228,620,151,195)
g+=label("load",263,890,"Pressure load",None,BLUE,48)
s1=plate(scene1,g,[
    show("#ao","aorta"),stream("outlet","aorta",WHITE,2.7,7,10),
    show("#duct,#drop","duct",note="The mean gradient measures the **difference** across the duct."),
    stream("shunt","duct",HONEY,1.68,6,11),
    show("#pa","pa",note="The large duct transmits aortic pressure to the pulmonary artery."),
    show("#pressure path",stagger=.21),to("#pressure",x=-41,dur=.9,opacity=0,at=.68,repeat=1),
    show("#right,#load","rv",note="The RV must generate enough pressure to eject."),
    stream("rvflow","rv",WHITE,2.54,9,11)
])

g=circulation()
g+=label("pda",726,119,"Duct",(517,284),GOLD,43)
g+=label("beyond",196,161,"After the RV",(470,333),BLUE)
g+=label("lung",747,169,"Lung",(752,294),RED,45)
g+=label("la",748,778,"Return",(689,552),RED)
g+=text(460,895,"Extra filling",RED,51,name="load")
g+=focus("before",523,648,144,180)
g+=group("volume","".join(disk(494+25*i,670-23*(i%2),10,HONEY,ROSE,3) for i in range(4)))
s2=plate(scene2,g,[
    show("#pda,#beyond","entry"),stream("shunt","entry",HONEY,2.6,6,12),
    hide("#pda","lung"),show("#lung",at=.24,note="The extra blood traverses the pulmonary circulation."),
    stream("extra","lung",HONEY,3.8,9,11),show("#la","return",note="Pulmonary veins carry it to the **left atrium**."),
    hide("#beyond,#la","fill"),show("#before",dur=.3),show("#volume",at=.4),
    to("#lv",scale=1.18,svgOrigin="523 645",at=.67,dur=1.38),
    show("#load","more",note="The LV fills with systemic return **plus recirculated blood**."),
    stream("outlet","more",WHITE,2.13,8,11)
])

finish(323, "Pressure and volume", [question, answer, DIV, s1, s2, recap])
