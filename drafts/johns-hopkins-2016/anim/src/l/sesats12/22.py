from sb import *
from atlas import *
from cabgk import flowp
from propk import *
from rightk import *
import rightk as rk

H = heart()
tvr = SVG(VB_R, H + tr_jet() + tv_prosthesis() + lab("l-tv", 112, 812, ["tricuspid", "valve"], RP["tv"]))
C = lambda u, v, r: '<circle cx="%.0f" cy="%.0f" r="%s" fill="#7A2323" stroke="#3D0E0E" stroke-width="2"/>' % (*rk._G(u, v), r)
clot = '<g id="clot" opacity="0">' + C(.31, 12, 6) + C(.345, 22, 7) + C(.30, 26, 5.5) + '</g>'
both = SVG(VB_R, H.replace('<g id="tv">', '<g id="tv" opacity="0">') + tv_prosthesis("mech", on=True, ident="tvm") + tv_prosthesis("bio", ident="tvp") + clot
           + flowp("f-tv", "M300 430 C316 470 332 506 342 548 C352 596 372 640 396 690"))
ma, mp = tvp_d("closed", "mech", "tvm").items()

save(22, "Tricuspid valve replacement on dialysis", "22", [
 Q("The question. A man of sixty-five has severe tricuspid regurgitation after endocarditis; the leaflets cannot be repaired. He is diabetic, and started dialysis four months ago. The appropriate replacement?",
   "65 years old. **Severe tricuspid regurgitation** after endocarditis; leaflets deformed, **not repairable**. Diabetes for 25 years; **dialysis** for 4 months.", ask="The appropriate replacement for his tricuspid valve?"),
 A("The answer is {reveal}B. {state}A bioprosthesis.",
   ["Mechanical prosthesis", "Bioprosthesis", "Homograft mitral valve", "Transcatheter valve"], 1,
   "**A bioprosthesis**: a tissue valve."),
 DIV,
 D("A valve beyond repair",
   "{d}The old infection has deformed his tricuspid leaflets, and they leak. {r}They cannot be repaired, so the valve is replaced.",
   tvr,
   [loop("#tr", opacity=.12, dur=.45, until="r"), pulse("#tv", "d", times=2, note="Deformed leaflets: severe regurgitation."),
    hide("#tr", "r"), hide("#tv", "r"), hide("#pm path:last-child", "r"), show("#tvp", "r", at=.4, note="Not repairable: the valve is replaced."),
    *[loop(s, "r", at=1.0, attr={"d": d}, dur=.45) for s, d in tvp_d("closed").items()]]),
 D("Which valve, on the right side",
   "{s}On the right side the pressure is low and the flow slow, {c}so a mechanical valve clots more often, {w}and its warfarin is hazardous on dialysis. {t}A tissue valve lasts longer here than on the left, and needs no warfarin.",
   both,
   [cam(None, "s", view="180 360 380 420"), flow("#f-tv", "s", color="#4C5FB8", r=6, count=3, dur=2.6, note="Right side: low pressure, slow flow."),
    loop(ma[0], "s", attr={"d": ma[1]}, dur=.6, until="c"), loop(mp[0], "s", attr={"d": mp[1]}, dur=.6, until="t"),
    show("#clot", "c", note="A mechanical valve clots more often here."), pulse("#clot", "c", at=.5, times=2),
    note("And warfarin is hazardous on dialysis.", "w"),
    hide("#clot", "t"), hide("#tvm", "t"), show("#tvp", "t", at=.3, note="Tissue: no warfarin, and it lasts longer here."),
    *[loop(s, "t", at=.9, attr={"d": d}, dur=.6) for s, d in tvp_d("closed", "bio", "tvp").items()]],
   hidden=["#pm path:last-child"]),
 WN("{a}A mechanical valve needs warfarin and clots more here. {c}A mitral homograft is a rarity, for active infection. {d}A transcatheter valve needs an earlier ring or prosthesis to hold it.",
    [W("a", 0, "Needs warfarin; **clots more** here."), W("c", 2, "A rarity, for **active infection**."), W("d", 3, "Needs a ring or prosthesis **to hold it**.")]),
 R("Take home. {a}On the right side, tissue valves last and mechanical valves clot. {b}Dialysis makes warfarin risky. {answer}A bioprosthesis.",
   [("a", "Right side: tissue **lasts**, mechanical **clots**"), ("b", "Dialysis: warfarin is **hazardous**")],
   "**A bioprosthesis**"),
])
