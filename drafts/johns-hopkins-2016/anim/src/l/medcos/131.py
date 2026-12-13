from sb import *
from atlas import *
from parts import plaque

svg = SVG("-60 30 1420 900", ext() + plaque("oc", 640, 580, 15) + f"""
  <path id="inf" d="M560 640 C620 600 720 640 730 740 C736 820 660 870 600 850 C560 810 540 720 560 640 Z" fill="#8C7A8F" opacity=".55"/>
  <g id="ntg"><rect x="980" y="120" width="150" height="190" rx="24" fill="#F2EFE9" stroke="#8F8A80" stroke-width="4"/><text class="s" x="1055" y="200" text-anchor="middle">IV nitro-</text><text class="s" x="1055" y="240" text-anchor="middle">glycerin</text></g>
  {lab("l-o", 910, 420, ["a coronary closes:", "ongoing pain"], (640, 580), "bad")}
  {lab("l-n", 910, 620, ["nitroglycerin eases the", "ischaemia and can limit", "the infarct"], (660, 760), "good")}
""")

save(131, "Early treatment of a heart attack", "131", [
 Q("The question. In the first management of a suspected acute myocardial infarction, which statement is true?", "Suspected **acute MI**: which is true?"),
 A("The answer is {reveal}B. {state}If the pain persists, intravenous nitroglycerin limits the infarct.",
   ["Prophylactic oxygen and lidocaine", "Persistent pain: IV nitroglycerin", "Calcium blockers limit infarct size", "Morphine has no therapeutic effect"], 1, "**IV nitroglycerin**."),
 DIV,
 D("Shrink the damage",
   "{o}When a coronary artery closes and the pain goes on, the muscle beyond it is dying. {n}Intravenous nitroglycerin dilates the vessels, lowers the heart's work, and relieves the ischaemia, so it can limit the size of the infarct.",
   svg,
   [show("#oc", "o", pop=True), show("#inf", at=0.3, dur=0.8, note="Ongoing ischaemia."), show("#l-o", at=0.4),
    show("#ntg", "n", dur=0.6, note="IV nitroglycerin."), to("#inf", at=0.6, scale=0.65, svgOrigin="640 740", dur=1.6, note="Smaller infarct."), show("#l-n", at=0.8)],
   hidden=["#oc", "#inf", "#ntg", "#l-o", "#l-n"]),
 WN("{a}Prophylactic lidocaine does not lower mortality, and may raise it. {c}Calcium channel blockers do not limit infarct size. {d}Morphine relieves pain and anxiety and lowers preload: it does help.",
    [W("a", "Prophylactic lidocaine", "**No** benefit, maybe harm."), W("c", "Calcium blockers", "Do **not** limit size."), W("d", "Morphine no effect", "It **helps**.")]),
 R("Take home. {a}Persistent pain: nitroglycerin into the vein. {answer}B.",
   [("a", "Acute MI pain: **IV nitroglycerin**")],
   "B · **IV nitroglycerin**"),
])
