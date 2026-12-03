from sb import *

def septum(cx, tag):
    x0 = cx - 60
    return f'''
  <rect x="{x0}" y="150" width="120" height="420" rx="16" class="muscle"/>
  <text class="mono" x="{cx - 104}" y="372" text-anchor="middle">LV</text><text class="mono" x="{cx + 104}" y="372" text-anchor="middle">RV</text>
  <path id="lb-{tag}" d="M{cx} 132 C{cx - 30} 160 {cx - 44} 230 {cx - 44} 548 M{cx} 132 C{cx - 16} 180 {cx - 22} 270 {cx - 22} 548" fill="none" stroke="#FFD166" stroke-width="6" stroke-linecap="round"/>
  <path id="rb-{tag}" d="M{cx} 132 C{cx + 30} 160 {cx + 44} 230 {cx + 44} 548" fill="none" stroke="#FFD166" stroke-width="6" stroke-linecap="round"/>
  <circle cx="{cx}" cy="128" r="15" fill="#FFD166" stroke="#0C0B0A" stroke-width="3"/>
  <path id="fl-{tag}" d="M{cx} 132 C{cx - 30} 160 {cx - 44} 230 {cx - 44} 548" fill="none"/>
  <path id="fr-{tag}" d="M{cx} 132 C{cx + 30} 160 {cx + 44} 230 {cx + 44} 548" fill="none"/>'''

svg = SVG("40 40 820 650", f"""
  <text class="hl" x="240" y="84" text-anchor="middle">Myectomy</text>
  <text class="hl" x="660" y="84" text-anchor="middle">Alcohol ablation</text>
  {septum(240, "m")}
  {septum(660, "a")}
  <rect id="trough" x="172" y="196" width="56" height="170" rx="10" fill="#16090B" stroke="#4ADE80" stroke-width="4"/>
  <g id="alc"><path d="M660 96 L690 180" fill="none" stroke="#7DD3FC" stroke-width="5" stroke-linecap="round" stroke-dasharray="3 9"/><ellipse cx="682" cy="268" rx="52" ry="78" fill="#6B7280" stroke="#9CA3AF" stroke-width="3"/></g>
  <g id="r-m"><text class="bad" x="240" y="622" text-anchor="middle">Left bundle</text><text class="bad" x="240" y="658" text-anchor="middle">branch block</text></g>
  <g id="r-a"><text class="bad" x="660" y="622" text-anchor="middle">Right bundle block,</text><text class="bad" x="660" y="658" text-anchor="middle">more pacemakers</text></g>
""")

save(230, "Septal myectomy", "46.5", [
 Q("The question. Which of these is a result of surgery for hypertrophic cardiomyopathy?",
   "**Results after surgery for HCM** include:"),
 A("The correct answer is {reveal}C: relief of symptoms in over 90 percent of patients. {state}Myectomy relieves symptoms in more than nine patients in ten.",
   ["Operative mortality of 5 percent", "Heart block and pacemaker incidence of 5 percent", "Relief of symptoms in over 90 percent of patients",
    "Long-term survival below the general population", "Higher incidence of new bundle branch block compared with septal alcohol ablation"], 2,
   "Surgical myectomy relieves symptoms in **over 90%** of patients."),
 DIV,
 F("What the operation changes", "{cut}The surgeon removes the bulging septal muscle, {aft}and afterwards the outflow jet runs free of the mitral leaflet.",
   "lib:images/bojar-perioperative-cardiac/fig-1.21.jpg", "Bojar, Manual of Perioperative Care in Adult Cardiac Surgery, Fig. 1.21",
   [M("ring", "cut", x=0.33, y=0.2, r=0.1, label="Muscle to be removed", tone="hl", side="bottom"),
    M("ring", "aft", x=0.79, y=0.75, r=0.1, label="After: a free outflow", tone="good", side="top")]),
 D("Which bundle pays",
   "{his}The left bundle runs down the left side of the septum, the right bundle down the right. {myo}Myectomy carves the left side: new left bundle branch block is common. {alc}Alcohol ablation infarcts the basal septum and takes the right bundle: more complete block, more pacemakers.",
   svg,
   [flow("#fl-m", "his", until="myo", count=2, dur=1.4, color="#FFF3C4", r=7, note="Left bundle on the left side of the septum, right bundle on the right."),
    flow("#fr-m", count=2, dur=1.4, color="#FFF3C4", r=7), flow("#fl-a", count=2, dur=1.4, color="#FFF3C4", r=7),
    flow("#fr-a", until="alc", count=2, dur=1.4, color="#FFF3C4", r=7),
    show("#trough", "myo", pop=True, note="Myectomy carves the left side of the septum: new LBBB is common."),
    to("#lb-m", stroke="#6B7280", dur=0.5, at=0.3), show("#r-m", at=0.6),
    show("#alc", "alc", note="Alcohol ablation infarcts the basal septum: RBBB, and more pacemakers."),
    to("#rb-a", stroke="#6B7280", dur=0.5, at=0.5), show("#r-a", at=0.8)]),
 P("The results of myectomy",
   "{a}Symptoms are relieved in over 90 percent. {b}Operative mortality is under 1 percent in experienced centres. {c}Heart block needing a pacemaker is uncommon. {d}And long-term survival matches the general population.",
   [I("a", "Symptom relief in over 90%", None, "good", "check"), I("b", "Operative mortality under 1%", "In experienced centres", "good", "check"),
    I("c", "Pacemaker rarely needed", None, "good", "check"), I("d", "Survival like the general population", None, "good", "check")]),
 R("Take home. {a}Myectomy is safe and durable, at the price of a left bundle branch block. {answer}Symptoms are relieved in over 90 percent of patients.",
   [("a", "Safe and durable, at the price of a **left bundle branch block**")],
   "C · Relief of symptoms in **over 90%**"),
])
