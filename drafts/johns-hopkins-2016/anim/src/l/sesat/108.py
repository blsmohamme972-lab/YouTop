from sb import *
from atlas import *
from propk import *
import mcsk

RED = "#D9584A"; GY, GH = 430, 300
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
ST = dict(mcsk.NORMAL); ST["rv"] = [(486, 812), (388, 768), (296, 694), (250, 604)]
FO = "M650 720 C640 620 590 540 563 463 C548 390 436 330 440 270 C446 170 540 112 628 150 C740 200 770 320 760 430"
def pic(mf, cf):
    return SVG("90 20 1100 910", '<g id="hw">' + mcsk.hf(ST) + '</g>' + fp("f-out", FO)
               + gauge("gm", 900, GY, 54, GH, RED, "", mf) + txt(927, GY + GH + 52, "MAP", "big") + gauge("gc", 1040, GY, 54, GH, "#5563B8", "", cf) + txt(1067, GY + GH + 52, "output", "big")
               + lab("l-epi", 892, 180, ["epinephrine", "dose up"], size="big"))
d1, d2 = pic(.45, .4), pic(.22, .15)

save(108, "Low output after heart surgery", "108", [
 Q("The question. After bypass grafting and mitral replacement, a man on a balloon pump and epinephrine has a mean pressure of sixty and cool limbs. Both ventricles are weak on echo. The next step?",
   "After CABG and mitral replacement, on a balloon pump and epinephrine. **MAP 60**, cool limbs. Echo: no leak, **weak left ventricle**, **dilated weak right ventricle**.", ask="The next step?"),
 A("The answer is {reveal}B. {state}Escalate the epinephrine infusion.",
   ["Administration of 500 mL normal saline", "Escalate infusion of epinephrine", "Start an infusion of phenylephrine", "Transfusion of 1 unit of packed red blood cells"], 1,
   "**Escalate the epinephrine** infusion."),
 DIV,
 D("A pump that is failing",
   "{h}After the operation both ventricles are weak: {l}the left squeezes poorly, {r}the right is dilated. {p}Pressure is low and the limbs are cool: {o}the heart is not pumping enough. That is low cardiac output.",
   d1,
   [beat("#hw", bpm=84, scale=.985), flow("#f-out", color=RED, r=6, count=1, dur=3.4),
    note("Both ventricles are weak:", "h"),
    pulse("#lv", "l", times=2, note="the left ventricle squeezes poorly;"),
    pulse("#rv", "r", times=2, note="the right is dilated."),
    to("#gmf", "p", attr=gset(GY, GH, .22), dur=1.2, note="Mean pressure 60, cool limbs:"),
    to("#gcf", "o", attr=gset(GY, GH, .15), dur=1.2, note="low cardiac output.")],
   hidden=["#l-epi"]),
 D("More squeeze",
   "{e}The pump needs more squeeze: the epinephrine infusion is raised. {s}Each beat ejects more, {m}pressure and flow recover. {x}If inotropes fail, mechanical support comes next.",
   d2,
   [beat("#hw", bpm=84, scale=.985, until="s"), flow("#f-out", color=RED, r=6, count=1, dur=3.4, until="s"),
    show("#l-epi", "e", note="More squeeze: raise the epinephrine."),
    beat("#hw", "s", bpm=92, scale=.94, at=.15), flow("#f-out", "s", color=RED, r=7, count=4, dur=1.8, note="Each beat ejects more;"),
    to("#gmf", "m", attr=gset(GY, GH, .5), dur=1.4), to("#gcf", "m", attr=gset(GY, GH, .55), dur=1.4, note="pressure and flow recover."),
    note("If inotropes fail: mechanical support.", "x")]),
 WN("{a}A fluid bolus {d}or a transfusion overloads a right ventricle that is already dilated. {c}Phenylephrine only raises the afterload of a heart that cannot pump.",
    [W("a", 0, "Overloads the **dilated right ventricle**."), W("d", 3, "More volume: **more overload**."), W("c", 2, "More **afterload**, less output.")]),
 R("Take home. {a}Low pressure, cool limbs, weak ventricles: low output. {b}Give the heart more inotrope. {answer}Escalate the epinephrine.",
   [("a", "Low pressure, cool limbs: **low output**"), ("b", "The heart needs **more inotrope**")],
   "**Escalate the epinephrine**"),
])
