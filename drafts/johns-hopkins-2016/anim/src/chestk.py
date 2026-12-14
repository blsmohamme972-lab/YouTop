"""chestk: the chest from the front, as on a chest film but drawn as anatomy: THE PATIENT'S RIGHT IS ON THE PICTURE'S LEFT."""
from atlas import *
from atlas import _id

RL = "M446 262 C392 206 304 232 254 332 C204 440 172 600 182 716 C232 760 384 742 434 702 C446 600 450 420 446 262 Z"
LL = "M554 262 C608 206 696 232 746 332 C796 440 828 600 818 716 C770 758 664 750 604 706 C574 650 600 566 574 486 C560 424 552 330 554 262 Z"
HEART = "M474 392 C444 430 434 520 446 600 C452 650 482 680 532 694 C592 710 652 708 680 680 C696 648 668 580 640 520 C612 460 584 404 556 380 C532 362 494 366 474 392 Z"
CHP = dict(rul=(318, 360), rll=(300, 640), lul=(690, 370), lll=(716, 640), heart=(560, 560), trachea=(500, 200), rupv=(396, 452))

def chest(ident="ch", veins=True):
    """The chest from the front: both lungs with their fissures, the trachea and main bronchi, the aortic knob, the heart.
    viewBox "150 130 700 680". THE PATIENT'S RIGHT LUNG IS ON THE PICTURE'S LEFT.
    Ids: #ch-lungr #ch-lungl #ch-heart #ch-trachea #ch-ao; hidden washes of fluid (show them or raise their opacity): #ch-ed-ru (the upper
    and middle zones of the right lung) #ch-ed-r (the whole right lung) #ch-ed-l (the whole left lung); #ch-eff-r, #ch-eff-l (a pleural
    effusion at each base). veins=True: #ch-rupv, the right upper pulmonary vein, with the flow path #f-ch-rupv that runs BACKWARDS
    along it, from the heart into the right upper lobe, and #f-ch-in, air down the trachea. Points: chestk.CHP."""
    cr, cl = _id(), _id(); W = "#7F9CC9"
    o = DEFS + f'<defs><clipPath id="{cr}"><path d="{RL}"/></clipPath><clipPath id="{cl}"><path d="{LL}"/></clipPath></defs>'
    o += tube("M500 130 L500 300", 36, "tis", f"{ident}-trachea") + tube("M500 286 C478 318 452 338 420 352", 24, "tis", cap="round") + tube("M500 286 C524 320 556 342 590 360", 24, "tis", cap="round")
    o += "".join(f'<path d="M483 {y} L517 {y}" stroke="#A8935F" stroke-width="2.5" opacity=".6"/>' for y in range(150, 290, 22))
    o += vol(RL, "lung", f"{ident}-lungr", lx=.6, ly=.2) + vol(LL, "lung", f"{ident}-lungl", lx=.35, ly=.2)
    o += '<path d="M214 520 C290 500 370 440 442 400 M250 408 C310 420 380 428 444 428 M592 470 C660 520 740 560 806 600" fill="none" stroke="#A8726A" stroke-width="3" opacity=".55" stroke-linecap="round"/>'
    o += f'<path id="{ident}-ed-ru" d="M150 130 H470 V470 C380 500 280 520 150 540 Z" fill="{W}" opacity="0" clip-path="url(#{cr})"/>'
    o += f'<path id="{ident}-ed-r" d="M150 130 H470 V800 H150 Z" fill="{W}" opacity="0" clip-path="url(#{cr})"/><path id="{ident}-ed-l" d="M530 130 H850 V800 H530 Z" fill="{W}" opacity="0" clip-path="url(#{cl})"/>'
    o += f'<path id="{ident}-eff-r" d="M150 640 C250 610 360 650 470 660 V800 H150 Z" fill="#5E7FBF" opacity="0" clip-path="url(#{cr})"/><path id="{ident}-eff-l" d="M530 660 C640 650 750 610 850 640 V800 H530 Z" fill="#5E7FBF" opacity="0" clip-path="url(#{cl})"/>'
    if veins: o += tube("M470 470 C440 452 404 440 372 410 C350 388 336 366 322 340", 15, "art", f"{ident}-rupv", cap="round") + '<path id="f-ch-rupv" d="M486 480 C440 452 404 440 372 410 C350 388 330 356 300 318" fill="none" stroke="none"/>'
    o += tube("M512 404 C500 336 522 300 552 304 C578 308 584 342 574 392", 34, "art", f"{ident}-ao")
    o += vol(HEART, "mus", f"{ident}-heart", lx=.35, ly=.25)
    o += '<path d="M168 748 C262 706 396 706 462 744 M540 748 C628 710 756 708 832 746" fill="none" stroke="#A8726A" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
    return o + '<path id="f-ch-in" d="M500 130 L500 290" fill="none" stroke="none"/>'

VB_CH = "150 130 700 680"
SHEET = [("chest()", lambda: chest(), VB_CH), ("oedema of the right upper zones", lambda: chest().replace('id="ch-ed-ru" ', 'id="ch-ed-ru" style="opacity:.6" '), VB_CH)]
