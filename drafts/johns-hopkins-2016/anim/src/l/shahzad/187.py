from sb import *
from atlas import *
from parts import badge, LIMA
from spasm import RINGS

svg = SVG("-60 0 1400 960", ext() + RINGS + f"""
  <g id="g1">{tube(LIMA, 12, "art", cap="round")}</g>
  <path id="rcah" d="M458 482 C380 520 330 600 322 709" fill="none" stroke="#E6B94F" stroke-width="22" stroke-linecap="round" opacity=".55"/>
  {badge("bp", 960, 620, "sudden hypotension", "#C0392B")}
  {lab("l-g", 960, 300, ["grafted, diseased", "arteries: not where", "spasm strikes most"], (668, 640), "", frm=(954, 294))}
  {lab("l-r", 960, 300, ["an UNGRAFTED, normal", "right coronary, often", "dominant: the usual site"], (360, 574), "bad", frm=(954, 294))}
""")

save(187, "Where spasm strikes after CABG", "187", [
 Q("The question. After coronary revascularisation, in which patients is postoperative coronary spasm most frequent?",
   "Spasm after **CABG** is most frequent with which artery?"),
 A("The correct answer is {reveal}E. {state}An ungrafted, normal right coronary artery.",
   ["Grafted LAD with proximal disease", "Grafted RCA with proximal disease", "Incomplete revascularisation", "Ungrafted normal LAD", "Ungrafted normal RCA"], 4,
   "An **ungrafted normal right coronary**."),
 DIV,
 D("The artery left alone",
   "{g}Grafted arteries with proximal disease are not where spasm is most frequent. {r}It strikes an ungrafted, relatively normal right coronary artery, especially a dominant one. {h}Sudden hypotension is often the first sign.",
   svg,
   [drw("#g1 path", "g", dur=1.4, note="Grafted, diseased arteries: not the usual site."), show("#l-g", at=0.6),
    show("#rcah", "r", opacity=0.55, dur=0.6, note="Ungrafted, relatively normal (dominant) RCA: the usual site."), show("#sp", at=0.6, pop=True), pulse("#sp", at=1.0, times=3, scale=1.15), hide("#l-g", dur=0.2), show("#l-r", at=0.3),
    show("#bp", "h", pop=True, note="Sudden hypotension is often the first sign.")],
   hidden=["#rcah", "#sp", "#bp", "#l-g", "#l-r"]),
 P("Warning and remedy", "{a}Angina at rest before the operation is another warning sign. {b}Nitroglycerin into the coronary artery or graft, or a calcium channel blocker, reverses it. Give vasodilators even when the pressure is low.",
   [I("a", "**Rest angina** before surgery: a warning", tone="hl"), I("b", "Intracoronary **nitroglycerin** or a **calcium blocker**", tone="good")]),
 WN("{d}An ungrafted normal left anterior descending is the tempting option, but it is not the vessel singled out. {c}And incomplete revascularisation is not the factor linked to spasm.",
    [W("d", "Ungrafted normal LAD", "Not the vessel **singled out**."), W("c", "Incomplete revascularisation", "Not the **linked** factor.")]),
 R("Take home. {a}Spasm after bypass picks the artery left alone. {answer}An ungrafted, normal right coronary artery.",
   [("a", "Ungrafted, normal, **dominant RCA**")],
   "E · **Ungrafted normal RCA**"),
])
