# The drawing kit (this folder)

Every Animation's drawings are built from this kit, so every film looks made by one hand. The films of all books are
written here: `l/<n>.py` (Johns Hopkins) and `l/<book key>/<n>.py`. Rules for whoever adds a drawing to the kit.

## The hand

- **An anatomy plate, not clip art and not boxes.** Shapes follow real anatomy and real proportions. Before drawing a
  thing, find two or three textbook figures of it in the image library (`tools/anim/figs.py`, then LOOK at the files) and
  draw its proportions from them. Never copy a figure's pixels; draw your own vector shapes.
- Light comes from the upper left. Use the primitives of `atlas.py`; they carry the shading:
  `tube(d, w, kind, id)` a vessel or any cylinder (cannula, graft, catheter); `cut(x, y, w, angle, kind)` its cut end;
  `vol(d, kind, id)` a closed organ with volume; `cel(d, cls, id, hatch=True)` a cut face (wall of a chamber in section);
  `artery(d, w, kind, id)` a small surface vessel; `gloss(d)` a highlight; `ground(cx, cy, rx)` the one contact shadow;
  `wall3(d, kind, fill, id)` a hollow organ in section; `leaf(id, d)` a thin leaflet seen edge-on.
  Colours come only from `PAL` (kinds: art ven neu mus gold atr lung tis fat mix liver bone graft steel) and from the
  classes of the plate look (`muscle`, `wall`, `tissue`, `neutral`, `sysA`, `sysB`, `sysC`, `accent`, lines `ln-…`).
  Oxygenated blood in a cut chamber is `RED`, deoxygenated `BLUE`, mixed `MIX`.
- Outlines are a darker shade of the part's own colour, never black; 3 to 4 units wide, fine detail 2 to 2.5.
- The canvas is about **1000 wide and 800 to 950 high**; the subject fills at least three quarters of it. No frame, no
  background rectangle, no title inside the drawing.
- No text inside a kit drawing (the film adds labels with `lab()`), no `<style>`, no `<script>`, no filters, no
  `width`/`height` on the svg. Gradients, masks and clip paths get their ids from `atlas._id()`.
- **Everything the film may move has an id.** A part that changes shape exists in each shape as path data with the same
  commands in the same order (a dict of variants, like `PSV` in atlas.py), so the film can morph it. Blood, air, a wire or
  a current runs along an invisible path `<path id="f-..." d="..." fill="none" stroke="none"/>` drawn in the direction of
  the flow and placed outside any translated or scaled group.
- The docstring of every function says: what it shows, the view (seen from where; which side is the patient's left),
  `viewBox`, every id, every flow path, every variant. Films are written from the docstrings alone.
- Be anatomically right: left and right, front and back, what joins what, which way blood runs, the order of the arch
  vessels, where the conduction tissue runs. A simple drawing that is right beats a rich one that is wrong.

## Looking

    python3 look.py "<expression>" "<viewBox>" /path/out.png [--grid]      # one drawing at full size; --grid shows its units
    python3 sheet.py <module> /path/sheet.png                               # every drawing the module lists in SHEET

Look at every drawing at full size, compare it with the textbook figure, and redraw until it could be printed in an
atlas. Then look at it at phone size (a third of that): it must still read.

## Writing a film to standard 3 (since 2026-12-14; copy `l/sesat/43.py`, `l/sesat/45.py`, `l/sesat/72.py`)

    export YOUTOP_IMAGES=<image library> YOUTOP_EXPORT=<publish.py --export folder> YOUTOP_SHEETS=<folder> YOUTOP_COMPACT=1
    python3 show.py sesat:43                 # the lesson: question, options, answer, explanation
    python3 run.py sesat:43                  # builds l/sesat/43.py, previews it; RESULT: ok, and ONE small sheet <sheets>/sesat-43-c1.png
                                             # (every moment of its drawings, four a row). Without YOUTOP_COMPACT: the full sheets.

One agent makes them in batches of six: read six lessons, write six sources, run them together
(`printf '%s\n' 30 37 42 | xargs -P 3 -I{} sh -c 'python3 run.py sesat:{} > log-{} 2>&1'`), look at the six small sheets, fix.

- **Shape**: `Q` (the deciding facts in 25 to 35 spoken words; `text` with `**marks**`; `ask`), `A` ("The answer is {reveal}C.
  {state}<the answer as a sentence>."; every option in the lesson's order, shortened to 90 letters at most; the index;
  the statement), `DIV`, **two scenes that show something** (`D` a drawing, `F` a library picture with marks), `WN`
  (`W(cue, option number, why in eight words)` for every wrong option), `R` (two lines and the answer).
  150 to 165 spoken words in all give 62 to 75 seconds.
- **The first drawing shows the patient's anatomy or problem** on a kit drawing; **the second shows the mechanism, the
  test, the operation or the evidence**: another kit drawing, a chart from `propk`, or a book picture with `trace`,
  `flow` and `area` marks (`tools/anim/figs.py` finds it, `tools/anim/grid.py` gives the points).
- **Labels are short tags** (a number, one or two words) put with `lab()` at the part; whole sentences go under the
  drawing with `note=` on a step or `note(text, cue)`. Never class `s` text in a drawing wider than 950 units (it falls
  under 28 px on the phone and the preview refuses it). A drawing scene must be at least 540 px high: stack things.
- **Things move**: `sew()` (cabgk: a graft is drawn and blood runs down it), `flow()`, `beat()`, `cam()` to a part and
  back, `spot()`, `to(attr=...)` for a level, a width, a shape, `drw()` for a band or a line, `grow()` (propk bars),
  `to("#<timeline>-m", x=...)`, `go()` (chdopk: from one stage of an operation to the next).

### The modules (run `python3 sheet.py <module> out.png` to see one)

| module | what it draws |
|---|---|
| `atlas.py` | primitives; `heart()` frontal section and its congenital variants; `ext()` whole heart; `root()`, `root_top()`; `coarct()`; `short_axis()`; `conduction()`; `kidney()`; `mapcas()` |
| `cabgk.py` | `heart_front()` with the whole coronary tree; `stenosis`, `beyond`, `stent`; `graft()` + `sew()`; `artery_long()` (plaque, rupture, stent, dissection...), `artery_cross()`, `ffr()`; `roots()` (coronary anomalies, ALCAPA) |
| `chdopk.py` | `single()` (HLHS, Norwood with BT shunt or Sano, Glenn, Fontan in its forms, failure, conversion) and `switch()` (arterial switch step by step); `go()` takes one state to the next |
| `mitralk.py` | `mitral()` from the opened left atrium: closed, open, prolapse, flail, Barlow, cleft, calcified annulus, vegetation, perforation; `veg()` |
| `avk.py` | `valve_top()` the aortic valve from above, closed and open (unfinished) |
| `mcsk.py` | `hf()` the heart in frontal section with moving walls (unfinished: no devices yet) |
| `ecgk.py` | `strip()` rhythm strips on paper, `ecg()` path data of many rhythms |
| `clink.py` | `heart4()` four-chamber section with states, `peri()` the pericardium (effusion, constriction) |
| `propk.py` | `bars()` + `grow()`, `timeline()`, `span()`, `pill()`, `bag()`, `stab()`; `chest_axial()` (a CT slice with sternum, heart, a mammary graft and a saw); `sternum_wall()` (the mammary arteries and the sternum's blood supply) |
| `parts.py` | older small parts: `clock`, `badge`, `axes`, `lv_long`, rhythm paths, `brain_small`, `sarcomere` |
