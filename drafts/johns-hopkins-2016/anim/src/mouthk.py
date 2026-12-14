"""mouthk: a tooth in its socket, for endocarditis prophylaxis."""
from atlas import *

def tooth(ident="th"):
    """A lower molar cut through its socket: enamel, dentine, pulp, the gum (gingiva) on both sides, the bone, and a small vein in the gum.
    viewBox "200 110 600 640". Ids: #th-tooth #th-gum-l #th-gum-r #th-bone #th-vein (a venule that leaves the gum margin on the left),
    #th-tool (a scaler whose tip is at the left gum margin; hidden), #th-bugs (chains of cocci in the crevice between gum and tooth,
    on the left), #th-cut (a small bleeding tear of the gum margin; hidden). Flow path #f-th: from the gum margin down the vein."""
    ti, S = PAL["tis"], 'stroke-linejoin="round" stroke-linecap="round"'
    bone = "M200 500 L390 490 C396 560 404 640 416 700 C424 730 444 730 452 700 C462 620 474 540 500 496 C526 540 538 620 548 700 C556 730 576 730 584 700 C596 640 604 560 610 490 L800 500 L800 760 L200 760 Z"
    out = "M392 372 C372 300 372 210 410 170 C440 146 470 176 500 172 C530 176 560 146 590 170 C628 210 628 300 608 372 C612 440 604 560 584 690 C578 716 556 716 550 690 C540 610 528 520 500 478 C472 520 460 610 450 690 C444 716 422 716 416 690 C396 560 388 440 392 372 Z"
    enamel = "M392 372 C372 300 372 210 410 170 C440 146 470 176 500 172 C530 176 560 146 590 170 C628 210 628 300 608 372 L582 364 C598 300 596 236 574 206 C556 190 530 212 500 208 C470 212 444 190 426 206 C404 236 402 300 418 364 Z"
    pulp = "M456 300 C456 264 478 252 500 264 C524 252 544 264 544 300 C548 360 556 440 562 560 C564 600 568 646 562 664 C554 640 546 560 534 480 C524 430 512 402 500 400 C488 402 476 430 466 480 C454 560 446 640 438 664 C432 646 436 600 438 560 C444 440 452 360 456 300 Z"
    gl = "M200 440 C270 420 330 410 366 382 C376 364 384 350 394 352 C400 372 398 400 396 440 C396 470 394 480 390 502 L200 522 Z"
    gr = "M800 440 C730 420 670 410 634 382 C624 364 616 350 606 352 C600 372 602 400 604 440 C604 470 606 480 610 502 L800 522 Z"
    vein = "M384 380 C352 410 300 428 264 462 C238 488 224 524 212 566"
    o = DEFS + vol(bone, "bone", f"{ident}-bone", lx=.4, ly=.1)
    o += f'<g id="{ident}-tooth"><path d="{out}" fill="{ti[1]}" stroke="{ti[3]}" stroke-width="3.5" {S}/><path d="{pulp}" fill="#E79A8F" stroke="#B5645A" stroke-width="2.5" {S}/><path d="{enamel}" fill="#FBFAF5" stroke="{ti[3]}" stroke-width="3" {S}/></g>'
    o += vol(gl, "atr", f"{ident}-gum-l", lx=.4, ly=.2) + vol(gr, "atr", f"{ident}-gum-r", lx=.6, ly=.2)
    o += tube(vein, 11, "ven", f"{ident}-vein", cap="round") + f'<path id="f-{ident}" d="{vein}" fill="none" stroke="none"/>'
    bugs = ""
    for x0, y0, dx, dy in ((390, 338, -7, -9), (398, 356, 8, -8), (382, 362, -9, 5)):
        bugs += "".join(f'<circle cx="{x0 + k * dx}" cy="{y0 + k * dy}" r="5.5" fill="#6B4FA0" stroke="#3E2C66" stroke-width="1.5"/>' for k in range(4))
    o += f'<g id="{ident}-bugs">{bugs}</g>'
    o += f'<path id="{ident}-cut" d="M392 360 C386 368 384 378 388 388 C394 380 398 370 396 360 Z" fill="#B8322A" stroke="#7A1E19" stroke-width="2" opacity="0"/>'
    o += f'<g id="{ident}-tool" opacity="0">' + tube("M236 120 L350 316", 16, "steel", cap="round") + f'<path d="M350 316 C362 338 376 348 392 358" fill="none" stroke="{PAL["steel"][3]}" stroke-width="6" stroke-linecap="round"/></g>'
    return o

VB_TH = "200 110 600 640"
SHEET = [("tooth()", lambda: tooth(), VB_TH), ("tooth with the scaler", lambda: tooth().replace('id="th-tool" opacity="0"', 'id="th-tool"').replace('opacity="0"/>', '/>'), VB_TH)]


SKIN, SKIN_D, SKIN_O = "#EBC3A1", "#D9A882", "#8A5A3C"
UVULA = {"normal": "M222 204 C220 240 226 276 236 286 C239 288 240 288 240 288 C240 288 241 288 244 286 C254 276 260 240 258 204 Z",
         "bifid": "M220 204 C216 240 218 276 228 288 C236 284 240 258 240 232 C240 258 244 284 252 288 C262 276 264 240 260 204 Z"}

def face(ident="fc", at=(0, 0), s=1.0):
    """A face from the front, the eyes at a normal distance: #fc-eye-a (the picture's left) and #fc-eye-b; move them apart with
    to("#fc-eye-a", x=-30) and to("#fc-eye-b", x=30) for wide-set eyes. #fc-mouth. Box about 60..420 by 40..610 (before at and s)."""
    eye = lambda cx, i: (f'<g id="{ident}-eye-{i}"><path d="M{cx - 38} 224 C{cx - 18} 210 {cx + 18} 210 {cx + 38} 224" fill="none" stroke="#4A3327" stroke-width="8" stroke-linecap="round"/>'
                         f'<ellipse cx="{cx}" cy="262" rx="30" ry="16" fill="#FDFBF7" stroke="{SKIN_O}" stroke-width="4"/><circle cx="{cx}" cy="262" r="12" fill="#4A6FA5"/><circle cx="{cx}" cy="262" r="5.5" fill="#1E2126"/></g>')
    o = f'<g id="{ident}" transform="translate({at[0]} {at[1]}) scale({s})">'
    o += f'<path d="M190 500 L184 612 L296 612 L290 500 Z" fill="{SKIN_D}" stroke="{SKIN_O}" stroke-width="4" stroke-linejoin="round"/>'
    o += "".join(f'<ellipse cx="{x}" cy="292" rx="20" ry="38" fill="{SKIN_D}" stroke="{SKIN_O}" stroke-width="4"/>' for x in (80, 400))
    o += f'<path d="M240 64 C132 64 82 168 86 290 C90 424 152 528 240 532 C328 528 390 424 394 290 C398 168 348 64 240 64 Z" fill="{SKIN}" stroke="{SKIN_O}" stroke-width="5"/>'
    o += '<path d="M88 268 C62 130 150 38 240 38 C330 38 418 130 392 268 C378 180 326 130 240 126 C154 130 102 180 88 268 Z" fill="#4A3327"/>'
    o += eye(180, "a") + eye(300, "b")
    o += f'<path d="M240 290 C230 332 218 362 224 376 C234 390 250 388 258 378" fill="none" stroke="{SKIN_O}" stroke-width="5" stroke-linecap="round"/>'
    return o + f'<path id="{ident}-mouth" d="M192 446 C220 468 260 468 288 446" fill="none" stroke="#9A4A3F" stroke-width="7" stroke-linecap="round"/></g>'

def throat(ident="thr", at=(0, 0), s=1.0, bifid=False):
    """An open mouth from the front: lips, teeth, tongue, the soft palate with the opening of the throat and the uvula #thr-uv (one
    path: morph it with morph("#thr-uv", UVULA["bifid"])). Box about 20..460 by 60..540 (before at and s)."""
    import math
    o = f'<g id="{ident}" transform="translate({at[0]} {at[1]}) scale({s})">'
    o += '<ellipse cx="240" cy="300" rx="218" ry="234" fill="#C96B63" stroke="#8E3F3A" stroke-width="5"/><ellipse cx="240" cy="300" rx="184" ry="200" fill="#7A1F26"/>'
    o += '<path d="M64 270 C72 150 158 102 240 102 C322 102 408 150 416 270 C366 218 302 198 240 198 C178 198 114 218 64 270 Z" fill="#D98B86"/>'
    o += '<path d="M146 304 C146 232 194 206 240 206 C286 206 334 232 334 304 C334 360 292 388 240 388 C188 388 146 360 146 304 Z" fill="#3D0E12" stroke="#B4524E" stroke-width="12"/>'
    o += f'<path id="{ident}-uv" d="{UVULA["bifid" if bifid else "normal"]}" fill="#E58D8D" stroke="#8E3F3A" stroke-width="4" stroke-linejoin="round"/>'
    def teeth(a0, a1, n):
        out = ""
        for k in range(n):
            a = math.radians(a0 + (a1 - a0) * k / (n - 1)); x, y = 240 + 172 * math.cos(a), 300 + 188 * math.sin(a)
            out += f'<rect x="{x - 19:.0f}" y="{y - 22:.0f}" width="38" height="44" rx="11" fill="#FDFBF4" stroke="#B9AE93" stroke-width="3" transform="rotate({math.degrees(a) - 90:.0f} {x:.0f} {y:.0f})"/>'
        return out
    o += teeth(212, 328, 8) + teeth(38, 142, 7)
    o += '<path d="M92 424 C106 352 178 332 240 332 C302 332 374 352 388 424 C376 478 312 500 240 500 C168 500 104 478 92 424 Z" fill="#E88F8F" stroke="#A14848" stroke-width="4"/><path d="M240 348 L240 474" stroke="#C96B6B" stroke-width="4" opacity=".7" stroke-linecap="round"/>'
    return o + '</g>'
