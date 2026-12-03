from sb import *

CV = lambda a, b, c: f"M120 190 C300 {a} 560 {b} 820 {c}"
B0, T1, T2, T3, DB = CV(370, 560, 640), CV(340, 500, 572), CV(310, 440, 504), CV(282, 386, 440), CV(430, 660, 700)
svg = SVG("0 0 900 880", f"""
  <path class="axis" d="M120 150 L120 720 L830 720"/>
  <text class="s" x="120" y="128" text-anchor="middle">alive</text><text class="s" x="830" y="764" text-anchor="end">years</text>
  <text class="mono" x="475" y="800" text-anchor="middle">SCHEMATIC, NOT TO SCALE</text>
  <path id="base" class="ln-neutral" stroke-width="8" fill="none" d="{B0}"/>
  <path id="tx" class="ln-sysB" stroke-width="10" fill="none" d="{B0}"/>
  <path id="dob" class="ln-accent" stroke-width="10" fill="none" d="{DB}"/>
  <text id="l-0" class="s" x="700" y="690">heart failure</text>
  <text id="t1" class="good" x="520" y="200">+ ACE inhibitor</text><text id="t2" class="good" x="520" y="246">+ beta-blocker</text><text id="t3" class="good" x="520" y="292">+ revascularisation</text>
  <g id="l-d"><text class="bad" x="150" y="600">dobutamine:</text><text class="bad" x="150" y="640">no gain in survival</text></g>
""")
def lift(d, k, cue, note): return [to("#tx", cue, attr={"d": d}, dur=1.0, ease="power2.out", note=note), show(f"#t{k}", at=0.2)]

save(274, "Treatment of heart failure", "55.4", [
 Q("The question. Which of the following treatments has not been shown to improve survival in patients with heart failure?",
   "Which treatment has **not** been shown to **improve survival** in heart failure?"),
 A("The correct answer is {reveal}C: dobutamine. {state}It makes the heart beat harder for a while, but it has never been shown to lengthen life.",
   ["Surgical revascularization", "Angiotensin converting enzyme inhibitors", "Dobutamine", "Beta-blockers", "None of the above"], 2,
   "**Dobutamine** has not been shown to improve survival in heart failure."),
 DIV,
 D("What lifts the curve",
   "{b}This is survival in heart failure, falling year by year. {a}An A C E inhibitor lifts the curve. {bb}A beta-blocker lifts it again. {r}Surgical revascularisation, in ischaemic cardiomyopathy, lifts it once more. {d}Dobutamine does not: long-term inotropes bring more arrhythmia, and more deaths.",
   svg,
   [drw("#base", "b", dur=1.4, note="Untreated heart failure with a low ejection fraction."), show("#l-0", at=1.2), show("#tx", at=1.5, dur=0.1)]
   + lift(T1, 1, "a", "ACE inhibitors improve survival.") + lift(T2, 2, "bb", "Beta-blockers improve survival.") + lift(T3, 3, "r", "Revascularisation improves long-term survival (STICH, 10 years).")
   + [hide("#l-0", "d", dur=0.2), drw("#dob", dur=1.4, note="Inotropes: more output today, not more years."), show("#l-d", at=0.8)]),
 P("What dobutamine is for",
   "{a}It raises contractility and output within minutes. {b}That helps in cardiogenic shock, or as a bridge to a device or a transplant. {c}It treats the moment, not the disease.",
   [I("a", "More **contractility**, more output", icon="check", tone="good"), I("b", "For **cardiogenic shock**, or as a **bridge**"), I("c", "Long term: **arrhythmia**, higher mortality", icon="alert", tone="bad")]),
 R("Take home. {a}Drugs that unload the heart prolong life; drugs that whip it do not. {answer}Dobutamine has not been shown to improve survival.",
   [("a", "**Unload** the heart, do not whip it")],
   "C · **Dobutamine**"),
])
