"""Pacemaker pieces over h4(): a generator in the upper left, leads to the right atrium and right ventricle."""
GEN = '<rect x="-150" y="110" width="170" height="110" rx="34" fill="#B9BEC6" stroke="#565A61" stroke-width="4"/><rect x="-36" y="130" width="40" height="26" rx="6" fill="#80858E"/>'
LEAD_V = "M20 150 C150 150 300 100 330 220 C350 320 340 520 380 700"
LEAD_A = "M20 170 C140 180 260 160 300 260 C310 300 320 330 340 350"
def gen(ident="gen"):
    return f'<g id="{ident}">{GEN}</g>'
def lead(ident, d):
    return f'<g id="{ident}"><path d="{d}" fill="none" stroke="#565A61" stroke-width="7" stroke-linecap="round"/><circle cx="{d.split()[-2]}" cy="{d.split()[-1]}" r="10" fill="#2C2F34"/></g>'
def torso():
    T = "M300 140 C380 110 620 110 700 140 C760 170 790 260 790 360 L780 860 L220 860 L210 360 C210 260 240 170 300 140 Z"
    return (f'<path d="{T}" fill="#F0C9B0" stroke="#B0805E" stroke-width="5"/>'
            '<path d="M260 210 C340 236 420 236 480 222 M520 222 C580 236 660 236 740 210" fill="none" stroke="#C99A7C" stroke-width="9" stroke-linecap="round"/>'
            '<path d="M440 300 C470 420 530 420 560 300" fill="none" stroke="#D9A98C" stroke-width="5"/>')
