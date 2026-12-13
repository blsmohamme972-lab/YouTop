"""A plain thoracic aorta from the front: ascending, arch with three branches, descending to the coeliac axis.
Ids: #ao (the aorta), #br (branches). Points: ascending (360, 300-620), arch top (520, 150), left subclavian origin (600, 175),
descending (680, 300-940), coeliac origin (680, 860). viewBox about "60 20 1240 960"."""
from atlas import tube, DEFS
ASC = "M360 640 L360 300 C360 110 680 110 680 300 L680 950"
INN = "M420 190 L390 110 C360 70 280 60 160 70"      # innominate, then the right subclavian and axillary
LCC = "M510 150 L510 40"
LSC = "M600 168 L640 100 C680 60 760 50 860 60"
CEL = "M690 860 L800 860"
def aorta():
    return DEFS + '<g id="br">' + tube(INN, 34, "art") + tube(LCC, 30, "art") + tube(LSC, 32, "art") + tube(CEL, 26, "art") + '</g>' + tube(ASC, 84, "art", "ao")
