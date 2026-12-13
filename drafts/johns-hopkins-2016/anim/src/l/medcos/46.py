from sb import *
from atlas import *
from parts import plaque

svg = SVG("-60 30 1420 900", ext() + plaque("pq", 645, 560, 14) + f"""
  <path id="isch" d="M560 600 C600 640 660 700 640 860 C600 830 560 760 540 700 Z" fill="#F4E9D2" opacity=".85"/>
  {lab("l-p", 910, 300, ["a coronary blocked:", "infarction or a", "fatal arrhythmia"], (645, 560), "bad")}
""")

save(46, "How many die of coronary disease", "46", [
 Q("The question. About how many Americans die each year from complications of coronary artery disease?", "US deaths a year from **coronary disease**?"),
 A("The answer is {reveal}C. {state}About five hundred thousand.", ["100,000", "250,000", "500,000", "1,000,000", "Over 2,000,000"], 2, "About **500,000**."),
 DIV,
 D("One blocked artery",
   "{p}A plaque in a coronary artery ruptures, a clot forms on it, and the artery is blocked. {i}The muscle beyond it dies, or a fatal arrhythmia strikes. Many of these deaths are sudden, before the patient ever reaches hospital.",
   svg,
   [show("#pq", "p", pop=True, note="Coronary occlusion."), show("#l-p", at=0.4),
    show("#isch", "i", dur=1.2, note="Infarction or sudden arrhythmic death.")],
   hidden=["#pq", "#isch", "#l-p"]),
 NUM("A year in America",
   "{n}When the book was written, coronary disease killed about five hundred thousand Americans a year, more than any other single cause. The number has fallen since, to about three hundred and seventy thousand a year, but coronary disease is still the leading cause of death.",
   "n", "500", "k", None, "thousand deaths a year, then", "about 370,000 today"),
 R("Take home. {a}The leading killer. {answer}About five hundred thousand a year.",
   [("a", "**Half a million** a year")],
   "C · **500,000**"),
])
