from sb import *
from flow_atlas import *

question = Q(
    "A newborn with transposed great arteries has a wide open duct, yet oxygen saturation is only sixty percent despite prostaglandin and oxygen. {ask}How can we improve mixing now?",
    "In **d-TGA**, saturation stays at 60% despite a large duct.", "How can mixing improve now?", ['Intact ventricular septum'])
answer = A(
    "Choose {reveal}B, balloon atrial septostomy. {state}Open a wider route between the atria.",
    ['Arterial switch', 'Balloon atrial septostomy', 'Systemic-to-pulmonary shunt', 'Neck cannulation for VA ECMO'],
    1, "A wider **atrial opening** lets oxygenated blood reach the body.")

scene1 = ("Two parallel circuits",
          "{blue}Trace the blue loop. Blood from the body returns to the right heart and goes straight back to the body. {red}The left heart sends oxygenated blood back to the lungs. {duct}Even with an open duct, {gap}too little oxygenated blood may cross between the atria.")

scene2 = ("Make room for mixing",
          "{pass}Pass the catheter across the small opening. {inflate}Inflate the balloon in the left atrium. {pull}Pull it back into the right atrium to enlarge the opening. {mix}Now oxygenated blood can reach the right heart and the aorta.")

recap = R("{key}Septostomy improves mixing. {answer}The arterial switch is the definitive repair.",
          [("key", "Two loops need **mixing**")], "B · **Balloon atrial septostomy**")

# Parallel loops, shown as a circuit rather than an anatomic section.
systemic = ("M219 174 C52 174 53 276 65 426 C72 500 176 469 240 487 "
            "C248 562 219 716 271 730 C351 750 383 694 383 566 "
            "L383 292 Q383 174 219 174")
pulmonary = ("M681 174 C848 174 847 276 835 426 C828 500 724 469 660 487 "
             "C652 562 681 716 629 730 C549 750 517 694 517 566 "
             "L517 292 Q517 174 681 174")
body = shadow(450,837,358,46) + tube(systemic,59,"ven")+tube(pulmonary,59,"art")
body += group("duct",tube("M380 317 C425 299 475 301 520 317",39,"mix"))
for x,y,sgn,name,tone,pool in [(0,0,1,"bluehalf",BLUE,"bluepool"),(900,0,-1,"redhalf",RED,"redpool")]:
    half = area("M329 408 C116 327 101 604 204 736 Q264 828 365 788 Q460 727 450 471 Q433 421 329 408 Z",paint("pink"),"#8E4240",4)
    half += area("M420 466 C311 395 171 406 182 496 Q186 565 231 572 L395 572 Q422 556 420 466 Z",
                 paint(pool),tone)
    half += area("M213 580 Q224 790 324 758 Q420 734 415 580 Z",paint(pool),tone)
    half += stroke("M218 573 Q262 595 258 626 M407 573 Q370 593 365 625","#9E7744",15)
    half += stroke("M218 573 Q262 595 258 626 M407 573 Q370 593 365 625","#FFE9B8",8)
    half += tube("M363 668 C394 618 383 491 383 375",44,"ven" if sgn == 1 else "art")
    body += group(name, group("",half, f'transform="translate({x} 0) scale({sgn} 1)"'))
body += group("slot",stroke("M412 501 H488",PURPLE,15)+disk(450,501,46,"none","#FFC356",7))
body += text(311,520,"RA",BLUE)+text(321,691,"RV",BLUE)
body += text(589,520,"LA",RED)+text(579,691,"LV",RED)
body += text(219,72,"Body",BLUE,47)+text(681,72,"Lungs",RED,47)
for x,tone in [(219,BLUE),(681,RED)]:
    for j in range(-2,3):
        body += stroke(f"M{x-93} 189 Q{x} {106+37*j} {x+93} 189",tone,9)
body += text(305,303,"Ao",BLUE,34)+text(594,303,"PA",RED,34)
body += label("pd",452,160,"Duct",(449,308),PURPLE,35)
body += route("bodyflow",systemic)+route("lungflow",pulmonary)
s1 = plate(scene1,body,[
    stream("bodyflow","blue",WHITE,3.8,14,11,note="Body → right heart → aorta → body"),
    to("#bluehalf",scaleY=.975,svgOrigin="290 470",repeat=23,yoyo=True,dur=.53),
    stream("lungflow","red",WHITE,3.8,14,11,note="Lungs → left heart → pulmonary artery → lungs"),
    to("#redhalf",scaleY=.975,svgOrigin="610 470",repeat=13,yoyo=True,dur=.53),
    show("#duct,#pd","duct",note="An open duct links the great arteries."),
    show("#slot","gap",note="Only a **small atrial connection** for mixing."),
    pulse("#slot",at=.48,scale=1.14,times=2)
])

pool = "M451 311 C320 239 145 301 116 416 C93 545 204 716 450 623 Z"
wall1 = "M450 303 Q433 365 451 438"
wall2 = "M450 641 Q470 529 450 478"
shaft = "M340 821 C340 715 249 551 316 486 C381 428 538 467 651 459"
pulled = "M340 821 C340 715 207 551 219 486 C222 474 236 465 254 460"
ball = disk(591,460,83,"#60CECD","#155967",6,ry=62,extra='fill-opacity=".89"')
ball += disk(591,459,68,"none","#DFFFF9",3,ry=54,extra='opacity=".7"')
ball += gloss("M533 440 Q566 404 614 417",11,.9)
body = atria()+area(pool,paint("bluepool"),BLUE)+ridges()
body += disk(453,460,57,paint("mixed"),ry=29,name="opening")
for name,d in [("up",wall1),("down",wall2)]:
    body+=group(name,stroke(d,"#8A4144",39)+stroke(d,"#FFAF91",30)+stroke(d,"#FFE1C0",7))
body += group("cat",stroke(shaft,"#353546",17)+stroke(shaft,"#E3EDDC",9))
body += group("ball",group("balloon",ball))+text(214,391,"RA",BLUE,46)+text(604,370,"LA",RED,46)
body += label("across",600,112,"Small opening",(452,458),GOLD)
body += label("fill",605,112,"Inflate in LA",(610,426),SEA)
body += label("pullback",596,112,"Pull into RA",(244,453),BLUE)
body += label("wide",605,112,"Wider opening",(458,454),SEA)
body += route("mix","M716 423 C594 411 501 412 432 453 Q313 528 190 478")
body += route("mix2","M669 468 Q536 546 441 472 T212 489")
body += route("mix3","M248 519 Q350 493 451 493 T685 526")
s2 = plate(scene2,body,[
    to("#balloon","pass",scale=.11,svgOrigin="591 460",dur=.05),
    drw("#cat path","pass",dur=1.95,note="The catheter enters from the right atrium."),
    show("#across",at=.45),
    hide("#across","inflate"),show("#ball",dur=.21),
    to("#balloon",scale=1.0,svgOrigin="591 460",dur=1.3),show("#fill",at=.55),
    hide("#fill","pull"),to("#ball",x=-339,at=.27,dur=.75,ease="power3.inOut"),
    shape("#cat path",pulled,at=.27,dur=.75,ease="power3.inOut"),
    to("#opening",attr={"rx":79,"ry":66},at=.58,dur=.32),
    shape("#up path","M450 303 Q433 365 389 393",at=.59,dur=.32),
    shape("#down path","M450 641 Q467 571 401 527",at=.59,dur=.32),
    show("#pullback",at=.96,note="The pull enlarges the opening."),
    hide("#ball,#cat,#pullback","mix",dur=.28),show("#wide",at=.35),
    stream("mix","mix",RED,1.32,6,12,at=.35,note="Oxygenated blood crosses from **LA to RA**."),
    stream("mix2","mix",RED,1.45,6,8,at=.45),
    stream("mix3","mix",BLUE,1.8,4,8,at=.48)
],hidden=["#ball"])


finish(308, "Mixing in d-TGA", [question, answer, DIV, s1, s2, recap])
