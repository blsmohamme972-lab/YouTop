from sb import *
from atlas import *

cells = lambda p, y, c: "".join(f'<g id="{p}{i}"><rect x="{120 + i * 130}" y="{y}" width="110" height="64" rx="18" fill="{c}" stroke="#A9574A" stroke-width="3"/><ellipse cx="{175 + i * 130}" cy="{y + 32}" rx="12" ry="8" fill="#7C3A30" opacity=".6"/></g>' for i in range(6))
scar = "".join(f'<rect x="{120 + i * 130}" y="640" width="110" height="64" rx="10" fill="#D8D2C6" stroke="#A39679" stroke-width="3"/>' for i in range(6))
svg = SVG("40 120 920 760", DEFS + tube("M100 260 L900 260", 40, "art", "art1") + f"""
  <g id="nar"><path d="M400 238 C440 252 480 252 520 238 L520 282 C480 268 440 268 400 282 Z" fill="#F2D97E" stroke="#7A6520" stroke-width="3"/></g>
  {cells("h", 340, "#E9C0B6")}
  <path id="graft" d="M200 160 C300 100 600 100 640 240" fill="none" stroke="#5B6EBA" stroke-width="22" stroke-linecap="round"/>
  <path id="fl" d="M100 260 L400 260" fill="none" stroke="none"/><path id="fl2" d="M640 260 L900 260 M200 160" fill="none" stroke="none"/>
  <g id="sc">{scar}</g>
  {lab("l-h", 120, 470, ["Hibernating: too little flow, so it rests. But it is alive."], cls="hl")}
  {lab("l-r", 120, 470, ["Bypass restores the flow: it contracts again"], cls="good")}
  {lab("l-i", 120, 770, ["Infarcted: scar. New flow cannot bring it back."], cls="bad")}
""")
beat = [to(f"#h{i}", at=1.4, scaleX=0.88, svgOrigin=f"{175 + i * 130} 372", dur=0.35, repeat=5, yoyo=True) for i in range(6)]

save(67, "Hibernating myocardium", "67", [
 Q("The question. Which myocardium has the best ability to return to normal after successful revascularization?",
   "Which myocardium best **returns to normal** after revascularization?"),
 A("The correct answer is {reveal}B. {state}Hibernating myocardium.",
   ["Aneurysmal myocardium", "Hibernating myocardium", "Infarcted myocardium", "Ischaemic myocardium", "Akinetic myocardium"], 1,
   "**Hibernating** muscle wakes when flow returns."),
 DIV,
 D("Asleep, not dead",
   "{h}Hibernating muscle has too little blood flow, so it stops contracting to save itself. But it is alive. {r}A bypass graft restores the flow, and the muscle contracts again. {i}Infarcted muscle is different: it has become scar, and no new flow can bring it back.",
   svg,
   [pulse("#nar", "h", times=2, scale=1.1, note="Hibernation: chronic reduced flow, viable but not contracting."), flow("#fl", at=0.4, until="r", count=3, dur=2.0, color="#6E1D16", r=6), show("#l-h", at=0.4),
    drw("#graft", "r", dur=1.0, note="Revascularization restores contraction."), flow("#graft", at=1.0, count=5, dur=1.4, color="#3F4D94", r=7), to("#h0, #h1, #h2, #h3, #h4, #h5", at=1.0, opacity=1, dur=0.2), *[to(f"#h{i} rect", at=1.0, fill="#E07A68", dur=0.8) for i in range(6)], *beat, hide("#l-h", dur=0.2), show("#l-r", at=0.6),
    show("#sc", "i", dur=0.8, note="Infarcted: irreversible; aneurysm: thinned scar."), show("#l-i", at=0.6)],
   hidden=["#graft", "#sc", "#l-h", "#l-r", "#l-i"]),
 CMP("Two kinds of sleeping muscle",
   "{a}Hibernating muscle needs the flow back. {b}Stunned muscle already has its flow back, after ischaemia, and recovers with time and support.",
   SIDE("a", "Hibernating", "good", ["Flow still **reduced**", "Recovers after **revascularization**"]),
   SIDE("b", "Stunned", "sky", ["Flow **already restored**", "Recovers with **time**; support it"])),
 R("Take home. {a}Alive but idle, until the blood comes back. {answer}Hibernating myocardium best returns to normal.",
   [("a", "Hibernating: **viable**, wakes with flow")],
   "B · **Hibernating myocardium**"),
])
