from sb import *
from flow_atlas import *
from clue_atlas import *

question = Q(
    "A four month old struggles to feed and breathe. {leak}A limited scan shows a primum defect and a leaking left sided valve. {one}You see just one papillary muscle. {ask}What should you check next?",
    "A ventilated infant has an **ostium primum defect**. The initial echo is limited.",
    "What should be done before planning repair?",
    [dict(cue="leak", text="Moderate–severe left AV leak"), dict(cue="one", text="One papillary muscle")])
answer = A(
    "That single muscle is the clue. {reveal}Look for other narrowings. {state}Check the entire path through the left heart, all the way out to the aortic arch.",
    ["Check for other levels of left-sided obstruction", "Treat heart failure and delay repair to age one",
     "Band the pulmonary artery and defer repair", "Repair the primum defect and partly close the cleft"],
    0, "A **single papillary muscle** warrants evaluation for obstruction at other levels of the left heart.")

scene1 = ("Look below the valve",
          "{pair}Normally, the cords fan out toward two muscle groups. {one}Now bring both sets to one point. {funnel}The cords crowd together like the lines of a parachute. {leak}The valve can leak as it closes and still open poorly.")
scene2 = ("Beyond the first finding",
          "{valve}Start at the valve. {above}Look just above it for a ring of tissue. {below}Then follow blood out of the ventricle. Is there a ridge below the aortic valve? {arch}Finally, check the arch for a narrowing called coarctation.")
scene3 = ("Back to the echo",
          "{view}Try spotting the clue on this echo. {tip}The cords converge here, on one dominant muscle.")

recap = R("{key}A limited scan may miss a second obstruction. {answer}Map the whole left side before repair.",
          [("key", "**One muscle** suggests a parachute valve")], "A · **Check other levels**")

# ILLUSTRATIONS
# First shorten the span of the two fans, then show the limited leaflet excursion.
g = shadow(y=851)+ventricle(450,474,1.64)
g += tube("M260 322 Q443 276 641 322",48,"tis")
g += label("",449,125,"Left AV valve",None,INK,46)
g += disk(450,325,150,paint("redpool"),ROSE,6,ry=48)
cords = []
for s in (-1,1):
    x = 450 + s*124
    name = "first" if s==-1 else "second"
    g += group(name,vol(f"M{x-39} 675 Q{x-39} 501 {x+1} 501 Q{x+36} 511 {x+38} 666 Q{x} 701 {x-39} 675 Z","mus")
               + gloss(f"M{x-21} 606 Q{x-12} 518 {x} 524",7,.55))
    cords.append(to("#"+name,"one",x=-s*124,dur=1.7))
    for i in range(6):
        a = 450+s*(70+i*14)
        b = 450+s*(34+i*22)
        end = x+s*(i-3)*4
        ident = name+str(i)
        g+=stroke(f"M{a} {401-11*i} Q{a} 469 {end} 528","#653D37",9,ident)
        g+=stroke(f"M{a} {401-11*i} Q{a} 469 {end} 528","#F8D2A8",5,ident+"h")
        cords.append(shape("#"+ident+",#"+ident+"h",f"M{b} {401-11*i} Q{b} 437 {end-s*124} 528","one",1.7))
    d = f"M{450+s*155} 317 Q{450+s*63} 328 {450+s*70} 406"
    g+=leaflet(d,name+"flap")
    cords.append(shape("#"+name+"flap path",f"M{450+s*155} 317 Q{450+s*70} 317 {450+s*34} 406","one",1.7))
g+=label("two",450,885,"Two supports",None,SEA,45)+label("single",450,885,"One support",(450,598),RED,45)
g+=route("forward","M446 183 Q450 371 454 434 Q450 476 517 499")
g+=route("backward","M497 475 Q425 418 455 366 L421 181")
g+=focus("neck",450,429,84,60)
s1 = plate(scene1,g,[
    show("#two","pair"),stream("forward","pair",WHITE,1.8,5,12,until="leak"),
    hide("#two","one"),*cords,show("#single","one",at=1.77,note="Chordae converge on **one papillary muscle**."),
    show("#neck","funnel",note="Crowding below the valve can limit inflow."),
    hide("#neck","leak"),shape("#firstflap path","M295 317 Q395 317 437 354","leak",.55),
    shape("#secondflap path","M605 317 Q505 317 463 354","leak",.55),
    stream("backward","leak",RED,1.24,5,11,at=.5,note="Leakage on closure can coexist with restricted opening.")
])

# Display possibilities one at a time. No diagnosis inferred from the screening echo.
g = shadow(y=795)
g += branch(519,391,1.02) + ventricle(449,575,1.04)
g += disk(326,306,115,paint("redpool"),ROSE,10,ry=121)
g += tube("M521 471 V349",103,"art")+tube("M331 375 L372 472",113,"art")
g += leaflet("M288 423 Q343 414 333 473 M400 396 Q376 428 411 464","mv")
g += leaflet("M475 391 Q489 431 519 396 Q552 432 570 391","av")
g += label("check",193,553,"Inflow",(326,432),SEA)
g += label("ring",172,145,"Above the|valve",(329,374),RED)
g += label("ridge",701,666,"Below the|aortic valve",(516,460),RED)
g += label("arch",459,84,"Aortic arch",(692,247),RED)
g += focus("sr",328,375,80,27) + focus("sa",519,458,66,27)+focus("co",701,261,72,32)
g += route("through","M312 246 Q329 446 400 550 C492 674 525 518 522 391 V268 C522 149 715 162 715 286 V431")
s2 = plate(scene2,g,[
    show("#check","valve"),stream("through","valve",WHITE,4.1,10,10),
    show("#ring,#sr","above",note="Look for a **supravalvar ring**."),
    show("#ridge,#sa","below",note="Look for **subaortic obstruction**."),
    show("#arch,#co","arch",note="Check the isthmus for **coarctation**. These are sites to screen.")
])
s3 = F(*scene3,"lib:images/pediatric-cardiology-2024/fig-16-p1578.jpg",
       "Pediatric Cardiology (2024), Fig. 16d, p. 1578",[
           M("zoom","view",x=.793,y=.734,scale=1.16),
           M("ring","tip",x=.828,y=.784,r=.034,note="The asterisk marks the **dominant papillary muscle**.")
       ],crop=dict(x=.516,y=.48,w=.474,h=.5))

finish(314, "One papillary muscle", [question, answer, DIV, s1, s2, s3, recap])
