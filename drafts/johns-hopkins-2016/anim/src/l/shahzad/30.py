from sb import *
from atlas import *
from parts import torsade, vf, badge

def lqt(x0, y, w, beats, h=80):
    """Sinus rhythm with a long QT: a long ST segment and a late, broad T wave."""
    b = w / beats; d = f"M{x0} {y}"
    for _ in range(beats):
        d += (f" l{.08*b:.1f} 0 q{.04*b:.1f} {-h*.2:.0f} {.08*b:.1f} 0 l{.04*b:.1f} 0 l{.02*b:.1f} {h*.12:.0f} l{.03*b:.1f} {-h*1.12:.0f} l{.03*b:.1f} {h*1.25:.0f} l{.02*b:.1f} {-h*.25:.0f}"
              f" l{.3*b:.1f} 0 q{.1*b:.1f} {-h*.4:.0f} {.2*b:.1f} 0 l{.1*b:.1f} 0")
    return d

svg = SVG("0 120 1000 800", DEFS + f"""
  <rect x="20" y="180" width="960" height="560" rx="24" fill="#FBF6EA" stroke="#D8CBB0" stroke-width="3"/>
  <path id="sr" d="{lqt(40, 330, 920, 4, 80)}" fill="none" stroke="#25282D" stroke-width="5" stroke-linejoin="round"/>
  <g id="qt"><path d="M95 400 L233 400 M95 386 L95 414 M233 386 L233 414" stroke="#C0392B" stroke-width="5"/><text class="bad" x="164" y="446" text-anchor="middle">long QT</text></g>
  <path id="td" d="{torsade(40, 600, 920, 22, 70)}" fill="none" stroke="#C0392B" stroke-width="5" stroke-linejoin="round"/>
  <path id="vf" d="{vf(40, 600, 920, 40, 34)}" fill="none" stroke="#8E5C80" stroke-width="5" stroke-linejoin="round"/>
  {badge("b-f", 40, 780, "flecainide · class Ic", "#C0392B")}
  {badge("b-m", 560, 780, "IV magnesium", "#2F7D5B")}
  {lab("l-t", 40, 868, ["the points twist round the baseline"], cls="bad", lh=34)}
  {lab("l-v", 40, 868, ["it can turn into ventricular fibrillation"], cls="bad", lh=34)}
""")

save(30, "Arrhythmia", "30", [
 Q("The question. A patient on flecainide for supraventricular tachycardia has palpitations and fainting. What is the most likely diagnosis on the E C G?",
   "On **flecainide**, with palpitations and syncope. The ECG most likely shows", facts=["Flecainide for SVT", "Palpitations, syncope"]),
 A("The correct answer is {reveal}C. {state}Torsade de pointes.",
   ["AV nodal re-entrant tachycardia", "Wolff-Parkinson-White syndrome", "Torsade de pointes", "Ventricular fibrillation", "Atrial fibrillation with variable block"], 2,
   "A drug that lengthens QT, then **torsade de pointes**."),
 DIV,
 D("Twisting points",
   "{d}Flecainide is a class one C antiarrhythmic, one of the drugs that can provoke this rhythm. {q}Between attacks, the Q T interval is long. {t}Then comes a fast polymorphic ventricular tachycardia: the complexes swell and shrink, and their points twist around the baseline. At two hundred beats a minute it does not perfuse, so the patient faints. {v}It may stop by itself, or turn into ventricular fibrillation. {m}Treatment is intravenous magnesium, and shocks if fibrillation follows.",
   svg,
   [show("#b-f", "d", pop=True, note="Class Ia, Ic and III drugs can provoke torsade."), drw("#sr", at=0.4, dur=2.0),
    show("#qt", "q", dur=0.6, note="Between episodes: a long corrected QT interval."),
    drw("#td", "t", dur=3.0, ease="none", note="Polymorphic VT with twisting QRS polarity: torsade de pointes."), show("#l-t", at=0.8),
    hide("#td", "v", dur=0.6, note="It may stop, or degenerate into VF."), drw("#vf", at=0.4, dur=1.8, ease="none"), hide("#l-t", dur=0.2), show("#l-v", at=0.4),
    show("#b-m", "m", pop=True, note="Intravenous magnesium; DC shock for VF.")],
   hidden=["#sr", "#qt", "#td", "#vf", "#b-f", "#b-m", "#l-t", "#l-v"]),
 WN("Why not the others? {a}A V nodal re-entry and Wolff-Parkinson-White are narrow and regular. {d}Fibrillation has no complexes at all. {e}And atrial fibrillation has no twisting.",
    [W("a", "A, B · AVNRT, WPW", "**regular** tachycardias"), W("d", "D · VF", "no **complexes** at all"), W("e", "E · AF with block", "irregular, **no twist**")]),
 R("Take home. {a}A drug that prolongs Q T, then twisting points. {answer}The diagnosis is torsade de pointes.",
   [("a", "Long QT + twisting QRS = **torsade**")],
   "C · **Torsade de pointes**"),
])
