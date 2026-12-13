"""En-face prosthetic valves for MedCosmos films 75-78."""
from atlas import trefoil, CARBON

def mech(ident, cx, cy, r=110):
    return (f'<g id="{ident}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#FBF9F4" stroke="#8F8A80" stroke-width="14"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r - 16}" fill="#E9E4DA" stroke="#565A61" stroke-width="6"/>'
            f'<path d="M{cx - r + 22} {cy - 8} A{r - 22} {r - 22} 0 0 1 {cx + r - 22} {cy - 8} Z" fill="#6A6E76" stroke="#2C2F34" stroke-width="4" opacity=".92"/>'
            f'<path d="M{cx - r + 22} {cy + 8} A{r - 22} {r - 22} 0 0 0 {cx + r - 22} {cy + 8} Z" fill="#6A6E76" stroke="#2C2F34" stroke-width="4" opacity=".92"/>'
            f'<text class="s" x="{cx}" y="{cy + r + 56}" text-anchor="middle">mechanical</text></g>')

def tissue(ident, cx, cy, r=110):
    return (f'<g id="{ident}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#FBF9F4" stroke="#8F8A80" stroke-width="14"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r - 16}" fill="#F3DDC8" stroke="#B08A64" stroke-width="4"/>'
            + "".join(f'<path d="M{cx} {cy} L{cx + (r - 16) * c:.0f} {cy + (r - 16) * s:.0f}" stroke="#8C6A48" stroke-width="5"/>' for c, s in ((0, -1), (.866, .5), (-.866, .5)))
            + f'<text class="s" x="{cx}" y="{cy + r + 56}" text-anchor="middle">tissue</text></g>')

def mitral(ident="mvx", cx=450, cy=460, rx=230, ry=150):
    """The mitral valve seen from the atrium: annulus, anterior leaflet above, posterior below, closure line."""
    return (f'<g id="{ident}"><ellipse id="{ident}a" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#F3D3C4" stroke="#A9574A" stroke-width="10"/>'
            f'<path d="M{cx - rx + 20} {cy + 10} C{cx - rx / 2} {cy + ry * .45} {cx + rx / 2} {cy + ry * .45} {cx + rx - 20} {cy + 10}" fill="none" stroke="#7A3B30" stroke-width="7" stroke-linecap="round"/>'
            f'<text class="s" x="{cx}" y="{cy - ry * .35:.0f}" text-anchor="middle">anterior leaflet</text>'
            f'<text class="s" x="{cx}" y="{cy + ry * .75:.0f}" text-anchor="middle">posterior</text></g>')
