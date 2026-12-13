from sb import *
from atlas import *
from parts import ecg

svg = SVG("60 20 1200 1000", heart() + f"""
  <circle id="san" cx="296" cy="318" r="20" fill="#E6B94F" stroke="#9A7420" stroke-width="4"/>
  <path id="vag" d="M40 60 C120 120 180 200 230 260 C250 284 270 304 290 316" fill="none" stroke="#2F7D5B" stroke-width="9" stroke-linecap="round"/>
  <path id="cut" d="M150 150 L210 210 M210 150 L150 210" stroke="#C0392B" stroke-width="12" stroke-linecap="round"/>
  <path id="slow" d="{ecg(120, 930, 520, 3)}" fill="none" stroke="#2F7D5B" stroke-width="5"/>
  <path id="fast" d="{ecg(720, 930, 520, 6)}" fill="none" stroke="#C0392B" stroke-width="5"/>
  {lab("l-s", 900, 230, ["the sinus node:", "both nerves reach it"], (296, 318), "hl", frm=(894, 224))}
  {lab("l-v", 900, 230, ["at rest the vagus", "dominates: a brake", "on the heart rate"], cls="good")}
  {lab("l-i", 900, 230, ["inhibit the vagus:", "the brake is off,", "the rate rises"], cls="bad")}
""")

save(169, "The vagal brake", "169", [
 Q("The question. In a healthy person, which statement about the autonomic nerves and the circulation is correct?",
   "Autonomic nerves and the circulation: which is correct?"),
 A("The correct answer is {reveal}C. {state}Inhibiting the parasympathetic nerves increases the heart rate.",
   ["Parasympathetic stimulation weakens the ventricles", "Sympathetic stimulation weakens the ventricles", "Parasympathetic inhibition raises the heart rate",
    "Parasympathetic inhibition raises peripheral resistance", "Parasympathetic inhibition lowers peripheral resistance"], 2,
   "Release the **vagal brake**: the rate rises."),
 DIV,
 D("Lift the brake",
   "{s}The heart rate is set by the sinus node, which receives both sympathetic and parasympathetic nerves. {v}At rest the vagal tone dominates, and holds the rate well below the node's own intrinsic rate. {i}So when the parasympathetic nerves are inhibited, the brake is released, and the heart rate rises.",
   svg,
   [show("#san", "s", pop=True, note="The SA node gets tonic sympathetic and parasympathetic input."), pulse("#san", at=0.6, times=3, scale=1.25), show("#l-s", at=0.3),
    drw("#vag", "v", dur=1.4, note="At rest vagal tone predominates."), drw("#slow", at=1.0, dur=1.6), hide("#l-s", dur=0.2), show("#l-v", at=0.4),
    show("#cut", "i", pop=True, note="Parasympathetic inhibition: heart rate rises."), to("#vag", at=0.3, opacity=0.3, dur=0.6), drw("#fast", at=0.8, dur=1.6), pulse("#san", at=0.8, times=6, scale=1.25, dur=0.3), hide("#l-v", dur=0.2), show("#l-i", at=0.4)],
   hidden=["#san", "#cut", "#l-s", "#l-v", "#l-i"]),
 TB("Where the vagus reaches", "{a}The vagus reaches the sinus node richly. {b}The human ventricles get little of it, so it barely weakens their contraction. {c}And most vessels get none, so peripheral resistance hardly changes.",
    ["Target", "Parasympathetic supply"],
    [ROW(["Sinus node", "**rich**: sets the rate"], "a", hi=True), ROW(["Ventricles", "**little**: contraction barely changes"], "b"), ROW(["Blood vessels", "**almost none**: resistance unchanged"], "c")]),
 WN("{b}Sympathetic stimulation strengthens the ventricles; it never weakens them.",
    [W("b", "Sympathetic weakens", "It **strengthens** contraction.")]),
 R("Take home. {a}At rest the vagus holds the heart rate down. {answer}Inhibit it, and the rate rises.",
   [("a", "Vagus: SA node yes, ventricles little, vessels **none**")],
   "C · Parasympathetic inhibition: **rate rises**"),
])
