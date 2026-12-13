"""Shared drawing for on-pump / off-pump films: the outside of the heart, a heart-lung machine (#pump),
a stabiliser on the beating heart (#stab) and three grafts (#gr)."""
from atlas import *
from parts import LIMA, SVG_RCA
G3 = "M452 300 C560 330 660 470 704 650"
PUMP = """<g id="pump"><rect x="-180" y="560" width="200" height="160" rx="20" fill="#DDD8CF" stroke="#6A665E" stroke-width="5"/>
    <circle cx="-120" cy="640" r="40" fill="#FBF9F4" stroke="#6A665E" stroke-width="5"/><circle cx="-30" cy="640" r="26" fill="#C0392B"/>
    <path d="M20 600 C140 520 260 380 430 250" fill="none" stroke="#C0392B" stroke-width="10"/><path d="M20 690 C120 690 220 640 300 580" fill="none" stroke="#3F4D94" stroke-width="10"/>
    <text class="s" x="-80" y="760" text-anchor="middle">heart-lung machine</text></g>"""
STAB = '<g id="stab"><path d="M840 360 C780 440 720 520 690 580" fill="none" stroke="#4E545B" stroke-width="12" stroke-linecap="round"/><path d="M640 600 L690 580 L740 600" fill="none" stroke="#4E545B" stroke-width="12" stroke-linecap="round"/></g>'
def opcab():
    return ext() + PUMP + STAB + f'<g id="gr">{tube(LIMA, 12, "art", cap="round")}{tube(SVG_RCA, 14, "ven", cap="round")}{tube(G3, 14, "ven", cap="round")}</g>'
