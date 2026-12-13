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
