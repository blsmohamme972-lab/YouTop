from sb import *
from atlas import *

LUM = "M60 392 L690 392 C724 392 736 428 770 432 L900 432 L900 468 L770 468 C736 472 724 508 690 508 L60 508 Z"
NAR = "M60 424 L690 424 C724 424 740 432 770 432 L900 432 L900 468 L770 468 C740 468 724 476 690 476 L60 476 Z"
svg = SVG("-190 120 1120 720", f"""
  <path d="M60 372 L690 372 C730 372 744 412 770 414 L900 414 L900 486 L770 486 C744 488 730 528 690 528 L60 528 Z" fill="#B98E86" stroke="#7E544C" stroke-width="4"/>
  <path d="{LUM}" fill="#F0D88E"/>
  <path id="lum" d="{LUM}" fill="#D9584A"/>
  <path d="M40 360 L40 540" stroke="#7E544C" stroke-width="8" stroke-dasharray="10 8"/>
  <text class="mono" x="70" y="350">SAPHENOUS VEIN GRAFT</text><text class="mono" x="770" y="400">CORONARY</text>
  <path id="fl" d="M70 450 L900 450" fill="none" stroke="none"/>
  {lab("l-m", -170, 640, ["a wide vein sewn to", "a narrow artery"], cls="")}
  {lab("l-h", -170, 640, ["the intima thickens,", "smooth and even,", "to match the artery"], (300, 410), "hl", frm=(120, 640))}
  {lab("l-n", -170, 780, ["not progressive; less where the flow is high"], cls="s", lh=30)}
""")

save(86, "Vein graft failure", "86", [
 Q("The question. What is the most common cause of narrowing of a vein graft during the first 12 months after coronary bypass?",
   "Vein graft narrowing in the **first 12 months**: the commonest cause?"),
 A("The correct answer is {reveal}B. {state}Intimal hyperplasia.",
   ["Atherosclerosis", "Intimal hyperplasia", "Technical error", "Persistent spasm", "Progressing proximal coronary stenosis"], 1,
   "In the first year: **intimal hyperplasia**."),
 DIV,
 D("The vein remodels",
   "{m}A saphenous vein is sewn to a coronary artery much narrower than itself. {h}Over the first year its inner layer thickens, smoothly and evenly. This is intimal hyperplasia, found in practically every vein graft by one year. {n}It is not progressive: it is a remodelling that matches the vein to its artery, and it is less where the flow in the graft is high.",
   svg,
   [show("#l-m", "m", note="Size mismatch: vein graft versus coronary artery."), flow("#fl", at=0.3, until="h", count=6, dur=1.6, color="#F4C7BE", r=9),
    to("#lum", "h", attr={"d": NAR}, dur=2.4, note="Diffuse intimal hyperplasia: present in virtually all vein grafts by one year."), hide("#l-m", dur=0.2), show("#l-h", at=0.3),
    show("#l-n", "n", note="Non-progressive, smooth, diffuse; inversely related to graft flow.")],
   hidden=["#l-m", "#l-h", "#l-n"]),
 CH("What narrows a vein graft, and when",
   "{a}In the first weeks, a technical error. {b}In the first year, intimal hyperplasia. {c}Years later, atherosclerosis.",
   [I("a", "**Weeks**: technical error"), I("b", "**First year**: intimal hyperplasia", tone="good", icon="check"), I("c", "**Years**: atherosclerosis")]),
 R("Take home. {a}Every vein graft thickens its intima in the first year. {answer}Intimal hyperplasia is the commonest cause of early narrowing.",
   [("a", "Weeks: technique · year: **hyperplasia** · later: atheroma")],
   "B · **Intimal hyperplasia**"),
])
