"""neurok: the head as the CT scanner shows it."""
import math
from atlas import *

def ct_head(ident="ct"):
    """An axial CT slice of the head on its black film. viewBox "90 30 820 880". As on every CT, the patient's left is on the picture's
    right. #ct-isc: an ischaemic infarct (a darker wedge in the patient's left hemisphere); #ct-bleed: fresh blood inside it (white).
    Both are in the drawing: a step that shows them first keeps them hidden until then. Texts on the film need class "inv"."""
    o = '<rect x="100" y="40" width="800" height="860" rx="26" fill="#0E0F12"/><ellipse cx="500" cy="470" rx="320" ry="390" fill="#34353B"/>'
    o += '<ellipse cx="500" cy="470" rx="300" ry="370" fill="#8E8F96" stroke="#F4F2EC" stroke-width="24"/>'
    for k in range(15):
        a = math.radians(12 + k * 24); x, y = 500 + 280 * math.cos(a), 470 + 348 * math.sin(a); l = 44 + 14 * (k % 3)
        o += f'<path d="M{x:.0f} {y:.0f} Q{x - l * .6 * math.cos(a) + 10 * math.sin(a):.0f} {y - l * .6 * math.sin(a) - 10 * math.cos(a):.0f} {x - l * math.cos(a):.0f} {y - l * math.sin(a):.0f}" fill="none" stroke="#63646B" stroke-width="5" stroke-linecap="round"/>'
    v = "M484 396 C452 372 430 330 448 292 C458 330 474 366 490 390 C494 430 492 480 482 524 C458 560 448 600 456 644 C428 604 432 546 460 504 C474 470 478 430 484 396 Z"
    o += f'<path d="{v}" fill="#2B2C31"/><path d="{v}" fill="#2B2C31" transform="translate(1000,0) scale(-1,1)"/><path d="M500 106 L500 836" stroke="#C4C4C9" stroke-width="4" stroke-linecap="round"/>'
    o += f'<path id="{ident}-isc" d="M566 430 C640 384 728 366 770 404 C788 470 778 560 744 622 C684 604 616 548 566 492 C556 470 556 448 566 430 Z" fill="#5A5B62"/>'
    return o + f'<path id="{ident}-bleed" d="M652 452 C690 432 732 454 730 494 C726 532 682 550 654 526 C632 506 630 470 652 452 Z" fill="#FDFDFB"/>'

SHEET = [("ct_head()", lambda: ct_head(), "90 30 820 880")]
