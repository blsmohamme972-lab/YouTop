# Where the work stands · 2026-12-17

[Ten new SESATS 13 animations](#sesats-13-animations-for-december-17-2026)

Updated 2026-12-13, daytime (Animations, "ten times better and faster": IN PROGRESS, see the first section; before that the night of "complete what is missing": the second section; before that, 2026-12-03: Animations: thirty more with a better drawing kit, 130 in all, see the first section; the second fifty in the plate look; the first fifty written and published; before that, 2026-11-26: pictures-first production line; a style and quotation source per hundred lessons; SESAT 13 pictures checked; SESATS 12 prompts 1-100 with 100 new symbols). Whoever works on YouTop next: read `CLAUDE.md`, then this, then
`docs/content-guide.md` and the `youtop-lessons` skill. Rewrite this file whenever the state changes (it replaces the
`status-<n>.txt` files in the Drive folder "YouTop private", which stop at 7).

## 2026-12-13, DAYTIME: ANIMATIONS "TEN TIMES BETTER AND FASTER" (IN PROGRESS; start here)

**The owner's order now (2026-12-14, after stopping the helpers the evening before):** «اصنع الانميشنات اعمل وحيدا ، اقتصد
بالمال دون تقليل الجودة ، ابدا دون توقف»: make the animations, **alone** (no helper agents, no workflows: the economy rule
is back), save money without lowering quality, and do not stop. So: one agent, films in batches of six (see `KIT.md`,
"Writing a film to standard 3"), few and large steps. The two-hour alarm is on again and its text says "alone".
**Progress: 145 of the 247 films are written to the new standard and pass the preview (SESAT 13: 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 118, 119, 120, 121, 124, 125, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261 [117 films]; SESATS 12: 4, 5, 22, 23, 25, 26, 28, 32, 35, 37, 38, 39, 41, 43, 44, 46, 47, 49, 50, 51, 52, 53, 54, 55, 56, 72, 94, 100 [28 films]); none is published yet; no APK yet.**
Next: the other coronary lessons, then mitral, aortic valve, aorta, bypass,
congenital, the rest; the APK (2.9.3) before the first films are published, because the old app does not know the new
steps (camera, beat, spotlight, note).

The owner: «كمل شغل الانميشن / اريد شغل عشر اضعاف افضل واسرع / Use any way any skill u can use». Read as: finish the
Animations that are missing, raise their quality at the root, and **the economy rule (one agent, no groups) is lifted for
this request**: sub-agents in parallel are used, each result checked by an independent reviewer. It is not lifted for
anything else.

**What is missing (247 films):** SESAT 13: 179 lessons (17-125 and 251-328 as far as they exist; 17-24 are old drafts in
`drafts/sesat-13/anim/`, never published, to be written again); SESATS 12: all 68 lessons. Everything else has its film
(Johns Hopkins 202, MedCosmos 151, Shahzad 116, SESAT 13 1-16).

**What was wrong with the films already published (found by playing all of them):**
- 190 films print the word "undefined" in the badges of "Why not the others" and lose the option's text there (JH 17,
  MedCosmos 97, Shahzad 53, SESAT 23): the kit's `W(cue, "option words", why)` gives words where the player wanted a number.
- 29 films show only a letter ("D.") as the answer's statement, 24 as the recap's answer (all SESAT, seven MedCosmos).
- Drawings sit small in an oversized frame, labels are 22-24 px, most "animation" is parts fading in, one drawing a
  film, and no film outside Johns Hopkins shows a picture from the owner's library.

**Done so far (committed on `claude/friendly-sagan-n1fe2n`; nothing published, no APK yet):**
- `tools/anim/player/player.js`, `style.css` (NOT yet copied into the app: run `tools/anim/sync-app.sh`, then build):
  - "Why not" finds the option a film names by its words (never the right one, never one twice) and shows its letter;
    a cross where none is clearly meant. A letter-only statement or recap answer is shown with the option's text.
    Published films are corrected by the new APK alone; nothing is republished for this.
  - **Auto-framing**: before anything is measured, a copy of each drawing is played unseen and measured after every
    step (`everShown`, `paintedBox`, `frameFor`); the drawing's frame becomes what it ever shows plus a margin, so the
    subject fills the screen. `"fit": false` on a drawing keeps its frame, `"view": "x y w h"` names one.
  - New draw steps: `cam` (the camera closes on a `target` or a `view`, or opens again), `beat` (a heart at work until
    a cue), `spot` (a spotlight: everything but one part dims), and `to` with `"until"`/`"loop"` (there and back until
    a cue). `MorphSVGPlugin` is registered when the page loads it.
  - Every label in a drawing has a rim of the page's colour (readable where it crosses a line).
- `tools/anim/regress.js`: plays published `.anim` files through a player (new or a copy of the old) without the voice
  and writes its issues, frames, label collisions and smallest letters. **Use it after every change to the player.**
- `tools/anim/look.js`, and in the kit (`drafts/johns-hopkins-2016/anim/src/`): `look.py` (one drawing alone, with a
  grid), `sheet.py` (a module's `SHEET` as one contact sheet), `KIT.md` (the rules of the hand). `atlas.py`: `tube`,
  `vol`, `cel`, `ground` shade better (same arguments, so every old drawing gains when its source is run again).
- Eleven kit modules are being drawn by sub-agents, one each: `aortak` (whole aorta, dissection, grafts, TEVAR),
  `perfk` (cannulation, brain and cord protection), `cpbk` (the heart-lung machine), `mcsk` (LVAD, ECMO, balloon pump,
  coagulation), `mitralk` (mitral and tricuspid), `avk` (aortic valve, root, TAVR), `cabgk` (coronaries and grafts),
  `chdk` (congenital lesions), `chdopk` (congenital operations), `ecgk` (rhythm strips, tracings, devices), `clink`
  (clinical scenes, pericardium, tumours). **A module file in the repository may be half written if the session ended
  early: run `python3 sheet.py <module> out.png` and look before trusting it.**

**The usage limit (learned the hard way, 2026-12-13):** eleven sub-agents started together used up the owner's
5-hour usage allowance in about twenty minutes; everything stopped from 14:20 to 18:40 UTC and all eleven ended with
"You've hit your 5-hour limit". **Never run more than two or three sub-agents at once**, give writers the cheaper model
where the work allows it, and keep the orchestrating session lean. A stopped agent keeps its context: continue it with
SendMessage after the limit resets. The owner then asked for an alarm every two hours («منبة كل ساعتين ، اكمل»): the
scheduled task "YouTop animations: two-hour alarm" wakes the session to continue and report; stop it (update_trigger,
enabled false) when the 247 films are published and the APK is sent.

State of the kit modules when the limit hit (all unfinished, none looked at yet): `cabgk`, `chdopk`, `clink`, `ecgk`,
`mcsk`, `avk`, `mitralk` have a first part written; `aortak`, `perfk`, `cpbk`, `chdk` have nothing yet.

Checked on all 485 published films with `regress.js` (old player against new): no issue in any film with either; with
the new player no film's smallest letters became smaller, 115 films' became larger, 134 old drawings are framed closer
(an old film's frame only ever closes in, and only when nothing it shows lies outside its author's frame).

**Added the same evening (the engine is now complete; `regress.js` on all 485 published films again: no issue, nothing
smaller, the same as before):**
- Marks that move on a library picture (`figure` scenes): `trace` (a line drawn along a vessel or an incision, `pts`),
  `flow` (drops running along `pts`), `area` (a tinted region). `tools/anim/grid.py <picture or lib:path> out.png` lays a
  numbered 0..1 grid over a picture to read the points off it.
- While the camera is close, labels keep their size on the screen (each shrinks about the dot it names). `lab()` sets
  its line height from its size. `render.js` knows that a drawing under the camera is cut at its frame.
- **Standard 3** (`"std": 3`, written by `sb.save()`; old films have no `std` and are not judged by it): `anim.py`
  refuses a "why not" item without an option number (or of the right option, or one twice), a statement or recap answer
  that is only a letter, fewer than two scenes with a drawing or picture, fewer than two steps that really move
  (`to`, `flow`, `beat`), and a label under 28 px on the screen. `bundle` stores each drawing's frame (`view`), so the
  phone does not measure new films. `sb.py`: `W(cue, option number, why)`, `cam()`, `spot()`, `beat()`, `loop()`,
  `morph()`, `D(..., view=, fit=)`.
- `MorphSVGPlugin` is in `app.html`, `sync-app.sh` and `anim.py page` (which now inlines the scripts instead of a CDN).
- `l/sesat/42.py` is a TEST of all of it (not a model film; to be made again with `cabgk`'s heart).

**Still to do, in order:**
1. Kit modules (two or three sub-agents at a time): `cabgk`, `chdopk`, `mitralk` are being finished; then `chdk`,
   `aortak`, `avk`, `cpbk` + `perfk`, `mcsk`, `ecgk`, `clink`. Look at each module's sheet (`sheet.py`); send weak ones
   back. Write the modules' index into `KIT.md`. The missing films by topic: congenital 77, aorta 43, mitral and
   tricuspid 37, coronary 37, bypass 32, aortic valve 27, heart failure 18, arrhythmia 18, other 17.
2. Two model films by hand with the new engine; then the guide (`docs/animation-guide.md`), the skill and `KIT.md`.
3. The 247 films: writer agents, lessons grouped by topic; then reviewer agents (medicine and sheets).
4. Publish (`anim.py attach`, `publish.py --no-check`), every ten or so.
5. New APK (2.9.3, versionCode 23): `sync-app.sh`, signed build, look at `app/build/screens/`, send it to the owner.
6. Rewrite this section, the guide and the skill; merge into `main`; stop the two-hour alarm.

## NIGHT OF 2026-12-12: "COMPLETE WHAT IS MISSING" (the owner: «اعمل دون توقف اثناء ليل اكمل نقص»); start here

The owner had uploaded about 210 pictures whose lessons were not on the phone. One agent, alone (the economy rule
stands), works through them in this order; this section is rewritten as each part is finished.

1. **Johns Hopkins: done.** 36 new pictures were in the Drive folder for unpublished lessons. **35 published complete**
   (picture, spots, circles, the kept recorded voice): 98, 99, 101, 103-113, 115-122, 344, 346, 353, 359, 362, 365, 368,
   374, 379-382, 392. Johns Hopkins now has **310 published lessons** (130 with an Animation). Work files:
   `drafts/johns-hopkins-2016/pictures-2026-12-12/` (also on `content` under `work/`).
   - **389 is held back: `389.png` shows the scene of lesson 354** (switchman, iron clamp on the money pipe, balloon and
     patch), not ALCAPA and Takeuchi. Ask the owner for the real picture of 389.
   - 344 is published: the folder now has the real picture (2,488,137 bytes) beside the old copy of 328.
   - Still without a picture: 11, 114, 124, 151, 161, 165, 174, 181, 185, 188, 196-202, 206, 264, 275, 284-285, 288-322,
     327, 332, 335-336, 341, 345, 348-350, 355-358, 366-367, 370-372, 376, 378, 384, 388-391, 393-422.
   - **A fault found and fixed in `batch.py build`:** rebuilding a batch dropped the `animation` of lessons that had one
     (18 lessons would have lost their Animation at the next publish). `build` now carries `animation` and `rev` over.
     After any rebuild, compare the folder with the export before publishing.
   - The local `.content` worktree of an old session can be on a history the `content` branch no longer has
     ("refusing to merge unrelated histories" from `publish.py --export`): remove it (`git worktree remove .content`,
     `git branch -D content`) and export again.
2. **SESAT 13, second hundred** (101-125 adult, 251-328 congenital): every lesson whose picture arrived is written to
   its real picture (story, quotation, explanation, voice lines, spots, circles). **All published (2026-12-13): 101-116,
   118-121, 124, 125, 251-261, 263-267, 269-272, 274-312 without 302, 314-328 (95 lessons; the book has 195, every one
   with picture, circles and voice).** Texts: `drafts/sesat-13/batch-02xx/…03xx/`; spots and circles:
   `drafts/sesat-13/pictures-2026-12-12/`.
   - **Waiting for the owner:** no picture at all for **117, 122, 123, 262, 268, 273, 313**; **302's picture is a flat
     line sketch, not a painting** (ask for it again with the same prompt). Their prompts are in the batch files.
   - The Drive folder holds several pictures twice under the same name (two different files). Used: the painting, not
     the sketch, for 279, 282, 283, 284, 289, 314, 319; the second copy for 300, 311 and 318; the first copy elsewhere.
   - Notes kept in the lessons (`note:`): 107, 121, 274, 283 (timing of surgery, guidelines differ), 317 (some centres
     would replace a 5.5 cm neo-aortic root). The book's key is kept everywhere.
   - Voices changed in `content/voices.json`: the third narrator and `old-man` (the two that sounded worst) are now
     `en-US-AvaMultilingualNeural` and `en-US-AndrewMultilingualNeural`.
   - A batch with a lesson that has no story yet cannot be built whole: copy the batch file without those lessons
     (split on `== N`, keep the blocks that have `story:`) into `.content-work/work/<book>/<batch>/batch.txt` and build
     that. `build` writes no prompts file for a batch with gaps.
   - `voice.py make` on a rebuilt batch used to give already published, unchanged recordings a `-v2` name; it now keeps
     the published name when the kept recording is the published file, byte for byte.
   - Not done: `voice.py check` (no speech recogniser in the session), a second agent's check (economy rule), any run
     on a phone. The circles of all 95 lessons were looked at on contact sheets.
3. **SESATS 12** (a new book on the phone; ligne-claire comic, al-Mutanabbi's Aleppo, the healer al-Razi): 76 pictures
   were in its folder. **All 68 lessons of 1-100 that have a picture are written to their real pictures** (story,
   quotation, explanation, spots, circles): 1, 3, 4, 5, 8, 9, 15, 17, 18, 19, 22, 23, 25, 26, 28, 29, 32, 35, 37, 38, 39,
   41, 43, 44, 46, 47, 49-59, 61, 63-66, 68-74, 77-85, 87-91, 93, 94, 98, 99, 100. Built in `.content-work`, circles looked
   at on contact sheets, voices recorded with `voice.py make`. **SESATS 12 published (2026-12-13, `content` commit
   `fbadf73`): 68 lessons, each with picture, circles and two recordings; the catalog now lists five books.**
   - Texts: `drafts/sesats-12/batch-00xx/` (`voice.txt`, `texts.txt`, `batch.txt`); spots and circles of all 68:
     `drafts/sesats-12/pictures-2026-12-12/`. Question figures (18, 52, 56, 69, 70, 71) were cut from the PDF by the
     tools and **not looked at**.
   - Every quotation is a genuine line of al-Mutanabbi (`source: المتنبّي`), at most three uses each, twenty lessons
     apart. Used three times already (do not use again in 101-200 without the 20-lesson gap): الرأي قبل شجاعة الشجعان;
     ومن صحب الدنيا; أبلغ ما يطلب النجاح; إذا غامرت; ووضع الندى; على قدر أهل العزم; خذ ما تراه; إذا رأيت نيوب الليث;
     ما كلّ ما يتمنّى; وما انتفاع أخي الدنيا; ومن يجعل الضرغام; ولم أر في عيوب الناس.
   - **Waiting for the owner:** no picture yet for 2, 6, 7, 10-14, 16, 20, 21, 24, 27, 30, 31, 33, 34, 36, 40, 42, 45, 48,
     60, 62, 67, 75, 76, 86, 92, 95, 96, 97 (32 lessons; their prompts are in the batch files). Pictures 102, 103, 107-110,
     114, 116 (claymation) are in the Drive folder and their prompts are now here (`drafts/sesats-12/batch-0101-0110`,
     `batch-0111-0120`; see "BRANCH JOINED" below): these eight can be written to their pictures next.
4. **Redo notes from the app: new picture prompts handed over (2026-12-13).** 65 open issues (#111-#193): 63 lessons
   sent back with Redo (28 Shahzad, 19 MedCosmos, 16 Johns Hopkins) and one GOOD.
   - 13 lessons already had prompts from 2026-11-22 (`drafts/redo-2026-11-22/`; no pictures have arrived for them).
   - **50 lessons got new prompts under rules 1-8** (`symbols.py check`: 0 problems): `drafts/redo-2026-12-13/`
     (`batch-<book>.txt` with the table of elements in `#` lines, `image-prompts-redo-2026-12-13.json` and
     **`redo-prompts-50.txt` = the file for the owner**; each prompt starts with the book's name and the number,
     because 42 and 45 exist in two books). **The owner was first sent an earlier file (`redo-prompts-all-63.txt`,
     removed) written before rule 8 was on this branch: sides were shown by position. The corrected file was sent
     afterwards; if a picture arrives without doves and bangles it was made from the first file: use it if its sides
     read clearly, otherwise ask again with the corrected prompt.**
   - **The 13 older prompts (`drafts/redo-2026-11-22/`) are NOT yet corrected to rule 8** (the merged checker finds
     about 50 problems in them, mostly Shahzad 37, 39, 44, 54, 70: directions by position, recurring concepts added
     since, too few one-off symbols). Correct them before the owner draws them, and send them again. Shahzad 30, 42, 45, 68, 71, 77, 78,
     82, 94, 96, 97, 99, 102, 103, 105, 106, 107, 109; MedCosmos 7, 18, 19, 23, 27, 31, 33, 35, 39, 40, 42, 43, 45, 51,
     56, 57, 62; Johns Hopkins 129, 130, 132, 134, 137, 138, 152, 153, 155, 156, 159, 173, 207, 209, 343.
   - What the owner's notes asked, and what was done: Shahzad 30 "long cute girl (long QT)" → the **torsades symbol is
     now a very tall, long-limbed cute ballerina**; Shahzad 45 a level banana scale; Shahzad 71 the tear drawn low on
     the front climb, not on the arch; Shahzad 77 the oval opening; Shahzad 105 a windmill for milrinone; MedCosmos 42
     "where is the OLD child" → a grey-bearded schoolboy on a scooter; MedCosmos 18, 27, 57 and Johns Hopkins 156, 173,
     207, 343 (picture not understood, "stupid", "worst", "confusing") → new, simpler ideas with one clear centre;
     Johns Hopkins 209 "money is the axis" → two equal chests of gold coins on a level balance (never dollar bills:
     those are the lungs).
   - **Two new recurring symbols** (audited, approved): `urinary-catheter` = a yellow FOAL (Foley) on a yellow tube;
     `nosocomial-infection` = green germs with very BIG NOSES. With the joined branch the list has 569 approved symbols.
   - **Next, when the pictures arrive:** for each lesson write the story to the new picture (`voice.txt`), keep or fix
     the explanation as its note says (the notes are in the issues; `explanation`, `english`, `question`, `answer`,
     `tags`, `voice`, `spotlight`, `circles` are ticked on some), `batch.py build` (masters of Shahzad and MedCosmos
     are in Drive "YouTop private": **the Drive connector must be signed in again by the owner first**),
     `batch.py pictures <book> <folder> --replace <letter>`, spots, marks, `voice.py make`, then **publish with
     `--redone <book>/<chapter>/<lesson>` for every one**, comment on its issue with the footer and close it. No issue
     was closed tonight: none is finished until its new picture exists.
   - **GOOD: MedCosmos 15** (`medcos-q0015`). The owner likes that lesson as it is: look at its picture and story
     before writing the redone MedCosmos lessons, and make them like it.

## SESATS 13 case walkthroughs, December 17, 2026

[Ten more animations are live](https://github.com/blsmohamme972-lab/YouTop/commit/d0b70f5fa78e47cc2bc265dd2ab56731f648a2aa).
SESATS 13 has **41 animated lessons out of 195**. All ten additions are in Questions 301–400.
Sync, open Books and enter a full ID such as `sesat-q0326`. Open the lesson and choose Animation.
The original questions, keys, explanations, stories, IDs and revisions are unchanged.

| Question | What the learner sees | Clinical reference |
| --- | --- | --- |
| 309 | The small ring persists after muscle resection. The aortic root moves onto the LV outlet. | [Bex–Nikaidoh](https://pmc.ncbi.nlm.nih.gov/articles/PMC7859148/) |
| 311 | Four body flow units and three lung flow units exchange equal amounts of oxygen. | [Shunt ratio](https://www.cardiacsurgery.org.uk/coronary-angiography.html) |
| 312 | The graft stays open while a small pulmonary artery relaxes. | [Nitric oxide after shunt placement](https://pubmed.ncbi.nlm.nih.gov/12440639/) |
| 314 | Chordae converge on one muscle. The learner checks the inflow, outflow and arch, then an echo. | [Parachute valve associations](https://pubmed.ncbi.nlm.nih.gov/19185158/) |
| 315 | The stitch line moves onto the surrounding pericardium, clear of the vein openings. | [Sutureless repair review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9095923/) |
| 320 | Ductal flow continues when the atrial exit disappears. | [HLHS guidelines](https://academic.oup.com/ejcts/article/58/3/416/5898365) |
| 321 | Venous blood crosses the roof baffle. A second patch closes the low defect. | [Left superior vena caval diversion](https://pubmed.ncbi.nlm.nih.gov/2946268/) |
| 323 | The RV ejects against elevated pressure. Additional lung return fills the LV. | [Duct size and pulmonary pressure](https://pmc.ncbi.nlm.nih.gov/articles/PMC7934417/) |
| 324 | A scan, a high-velocity jet and an open ASD localize the urgent problem to venous drainage. | [PCICS guidance](https://www.pcics.org/wp-content/uploads/Total-Anomalous-Pulmonary-Venous-Return.pdf#page=7) |
| 326 | The actual monitor trace leads into two contractions with different valve timing on one scale. | [AV dissociation](https://www.ncbi.nlm.nih.gov/sites/books/NBK563205/) |

The scripts under `drafts/johns-hopkins-2016/anim/src/l/sesat/` share anatomical details from
`clue_atlas.py` and `flow_atlas.py`. The 19 drawings and five annotated figures run in the existing app.
See [continuous scene narration](animation-guide.md#continuous-scene-narration) for the local voice.
All 10 previews passed. The app player passed 20 Chromium runs covering 1,294 sampled moments across
360 × 640 and 412 × 860. The public catalog, book, chapter and all 10 bundles matched the local build
byte for byte. A physical phone test and independent clinical review remain outstanding.

## SESATS 13 animations for December 17, 2026

[Published ten congenital surgery animations](https://github.com/blsmohamme972-lab/YouTop/commit/ab54c7cc495b6463a4f1422df29b0ffa3559fcb1).
The first set brought SESATS 13 to **31 animations across 195 lessons**. The earlier 21 are Q1–16 and Q25–29.
The ten additions below were absent from the live book and the drafts in PR #206 at the time of publication.
All ten retain the existing question, answer key, story, explanation, media, lesson ID and revision.
The app downloads the new Animation tabs on sync.

| Question | What to watch | Clinical reference |
| --- | --- | --- |
| 272 | The residual gap between four cusps closes after excision and annular reduction. | [Truncal valve repair, Fig. 5](https://academic.oup.com/ejcts/article-pdf/54/3/524/25490693/ezy080.pdf#page=6) |
| 275 | An enlarged pulmonary artery flattens a bronchus in cross-section. | [Absent pulmonary valve and airway compromise](https://academic.oup.com/atsscholar/article/1/4/456/8369206) |
| 276 | The pulmonary and systemic oxygen differences become bars. Two 15-point gains balance one 30-point drop. | [Norwood physiology, Stanford](https://clinicalpathways.stanfordchildrens.org/Clinical%20Pathways/Norwood.pdf#page=8) |
| 277 | Trace the supramitral shelf on echo, then watch flow through the preserved native valve. | [Supravalvar mitral ring](https://pubmed.ncbi.nlm.nih.gov/16488709/) |
| 278 | Follow blood from a lung vein to the right heart despite an intact septal patch. | [Missed anomalous venous return](https://pmc.ncbi.nlm.nih.gov/articles/PMC10748662/) |
| 285 | Opening the underside of the arch creates room for a longer anastomosis in this newborn. | [STS guidance on neonatal coarctation](https://pubmed.ncbi.nlm.nih.gov/38904587/) |
| 287 | Repeat the same leg injection before and after repositioning the patch. | [Inferior caval diversion after ASD repair](https://pubmed.ncbi.nlm.nih.gov/36818153/) |
| 289 | Trace both venous pathways as the upper cava and lower baffle are connected. | [Warden repair](https://www.mdpi.com/2308-3425/12/10/404) |
| 300 | Reposition the artery, slide the tracheal halves together and compare the endoscopic views. | [Pulmonary sling and tracheoplasty](https://pmc.ncbi.nlm.nih.gov/articles/PMC5385459/) |
| 308 | Follow the balloon across the atrial septum and see how mixing changes. | [Transposition and atrial septostomy](https://www.merckmanuals.com/professional/pediatrics/congenital-cardiovascular-anomalies/transposition-of-the-great-arteries-tga) |

The lesson scripts in `drafts/johns-hopkins-2016/anim/src/l/sesat/` use `flow_atlas.py`.
The 19 drawings and five annotated figure scenes use the existing app player. All ten previews passed.
The bundled audio durations match their timelines. Chromium tested playback, seeking, speed, mute, end and
replay at 360 × 640 and 412 × 860. See the [offline narration and playback checks](animation-guide.md#offline-narration-and-playback-checks).
A physical phone test and independent clinical review remain outstanding.

## ANIMATIONS FOR ALL CARDIAC LESSONS (the owner, 2026-12-13: «الانميسن شنو وضعة ؟ اكملة لدروس جراحة القلب»); in progress, start here for that work

The owner asked where the Animation stands and to complete it for the heart-surgery lessons. One agent, alone, one
film at a time (the economy rule stands), the plate look and the volume drawing kit, as in the last thirty.

- **Counted on 2026-12-13** (published lessons tagged cardiac, without an Animation): Johns Hopkins 72, Shahzad 116,
  MedCosmos 151, SESAT 13 195, SESATS 12 68. That is about 600 films: many sessions of work. Order chosen: Johns
  Hopkins first, in book order (`jh-q0111` on), then its late lessons (344, 346, 353, 359, 362, 365, 368, 374, 379-382,
  392), then the other books.
- **Done and published: see the list at the end of this section.** `sb.save()` writes only Johns Hopkins ids: for
  another book, give `save()` the book (add a parameter) before starting it.
- New in the kit (`anim/src`): `atlas.lab()` (a label with its leader and dot), `atlas.gauge()` + `gset()` (a bar that
  fills), `parts.sarcomere()`, `parts.af()` (an ECG in atrial fibrillation), and the arrested heart for cardioplegia
  films: `parts.clamp()`, `cannula()`, `cool()`, `flows()`, `badge()`.
- **A translucent overlay must be shown with `show(..., opacity=0.4)`**: a plain `show` makes it fully opaque, whatever
  the `opacity` attribute says. **Never put a drawn tube (`drw("#x path")`) in `hidden`**: its parent then stays hidden.
- Book pictures used: Cohn (Cardiac Surgery in the Adult) fig 1.4 (cross-circulation), Sabiston fig 65.9 (pumps). A wide,
  low picture (under about 280 px high on the phone) is refused by `anim.py`: choose a taller one.
- Checked for each film: `anim.py preview` gives `RESULT: ok`, the answer equals the published answer, every stage of
  every drawing was looked at on its sheet. Not done: a second agent's check of the medicine (economy rule), listening
  to the voice, a run on a phone.
- **Johns Hopkins is complete (2026-12-13): every one of its 197 cardiac lessons has an Animation** (202 lessons
  with one in all). Made in this stretch: `jh-q0111`, 112, 113, 115-123, 125-148, 152-160, 162-164, 166-173, 175-177,
  344, 346, 353, 359, 362, 365, 368, 374, 379-382, 392 (72 films).
- **Shahzad is complete (2026-12-13): all 116 of its cardiac lessons have an Animation.** Shared drawings added for it:
  `anim/src/spasm.py` (coronary spasm, an ST-elevation trace) and `anim/src/opcab.py` (on-pump / off-pump heart).
- **Next: the other books.** MedCosmos started 2026-12-13; published: `medcos-q0001`-0156 (all 151, complete; there is no q0111). To fix later: medcos-q0056 and medcos-q0079 explanations repeat one sentence ("The book prints option C..."); `anim/src/h4.py` is a four-chamber heart with septal holes and shunt paths. SESAT 13 started 2026-12-13; published: `sesat-q0001`-0016 (16 of 195; films 17-24 are written in `l/sesat/` but NOT published: re-run each, look at its sheet (flaps in 20, 21, 23 were being darkened, labels moved in 21 and 23), then attach and publish; sources `anim/src/l/sesat/`; helpers `apot.py` = an action potential, `aorta.py` = a plain thoracic aorta).
  Then SESATS 12, 68 cardiac lessons. Sources: `anim/src/l/medcos/<n>.py`. The kit now writes for any book: sources in `anim/src/l/<key>/<n>.py`,
  run with `run.py <key>:<n>` and read with `show.py <key>:<n>` (keys in `sb.BOOKS`: jh, shahzad, medcos, sesat,
  sesats12); each book's storyboards go to `drafts/<book id>/anim/`. Also new: `parts.axes()`, `torsade()`, `vf()`.
- Added to `parts.py` in this stretch: `brain_small()` (brain above `ext()`, emboli), `staged()` + `STAGED_TABLE`
  (carotid and coronary disease), `ta_heart()` (tricuspid atresia on `atlas.heart()`: muscular floor, small right
  ventricle, VSD, atrial way), `cor_tri()` + `MEMB` (a membrane across an atrium; cor triatriatum), and earlier
  `sarcomere, clamp, cannula, cool, flows, badge, af, LIMA, SVG_RCA, plaque, clock, stabilizer, heart4, lv_long`.
- Pitfalls met: `drw()` turns a dashed line solid (use `show`); `flow` dots are drawn in the SVG's own coordinates, so a
  flow path inside a translated `<g>` lands in the wrong place (put flow paths outside it); an id may clash with an id
  the kit already uses (`root_top()` uses `rt`); sliding a vessel with `x`/`y` can put it over another, rotate it about
  its far end instead (`svgOrigin`); look at every sheet: labels off the screen or over the drawing are the commonest fault.

## BRANCH JOINED (2026-12-13): `sesats-12-second-hundred` (work of 2026-11-26/29 that was never merged)

A session of 2026-11-26/29 left 14 commits on the branch `sesats-12-second-hundred` and never merged them. They are
now part of this branch and `main`:

- **Rule 8 (the owner, 2026-11-26): a side or a direction is a marker, never a position.** right = white dove, left =
  golden bangle, anterior = little anteater, posterior = little possum, superior = tiny caped superhero, inferior =
  little mole, medial = silver medal on a blue ribbon, lateral = little zebra, proximal = leather waterskin, distal =
  lone camel. It is in `CLAUDE.md`, the skill and `docs/content-guide.md`, and `symbols.py check` / `batch.py prompts`
  refuse a prompt that names a direction without its marker. The story names the marker.
- **SESATS 12 prompts 101-125 and 249-313** (`drafts/sesats-12/batch-0101-0110` … `batch-0304-0313`,
  `image-prompts-101-313-so-far.json`): claymation, al-Jahiz's Basra, the physician Hunayn ibn Ishaq. 314-323 remain to
  be written. No stories yet for any of them; pictures 102, 103, 107-110, 114, 116 have arrived.
- **103 recurring symbols** joined to the list (the direction family and others): `symbols.py audit` gives 569
  approved, 4 rejected, no two alike.
- Where both sides had changed a batch file (SESAT 13 `0101-0110`, `0251-0260`, `0271-0280`, `0301-0310`; SESATS 12
  `0051-0060`, `0061-0070`) the written stories of this branch were kept; the other side had only reworded prompts of
  pictures that are already drawn.
- `drafts/prompts-missing-all-2026-11-29.txt` (242 prompts of that date) is older than tonight's lists above; for what
  is still missing, trust the lists in the night's section.

## ANIMATIONS, THIRTY MORE WITH BETTER DRAWINGS (the owner, 2026-12-03): done and published

The owner, after the second fifty: «اكمل واجعل الرسم افضل في القادم. اصنع ٣٠». One agent, alone.

- **The thirty**: every published Johns Hopkins lesson after `jh-q0328` that had no Animation (27: `jh-q0329`, 330, 331, 333,
  334, 337, 338, 339, 340, 342, 343, 347, 351, 352, 354, 360, 361, 363, 364, 369, 373, 375, 377, 383, 385, 386, 387; the
  published book ends at 387) and then the first three of the book (`jh-q0001`, 2, 3). **Johns Hopkins now has 130 lessons
  with an Animation: `jh-q0001` to `0003` and `jh-q0151` to `0387`.** The next ones without: `jh-q0004` to `jh-q0150`.
- **The drawing was made better, as asked.** `src/atlas.py` now draws with volume instead of flat colour: vessels are lit
  cylinders (`tube`), cut ends show a lumen (`cut`), organs are shaded with a light from the upper left (`vol`), and there is a
  whole heart seen from the front with coronaries (`ext`), an aortic root in two views (`root`, `root_top`), an aortic arch
  with a coarctation (`coarct`), a hypoplastic left heart (`heart("hlhs")`) and a figure (`person`). All are listed in
  `docs/animation-guide.md`, "Drawings that look professional". Use this kit for every coming Animation; the owner has now
  twice asked for better drawing, so a scene made of boxes and text is not acceptable where anatomy can be drawn.
- The same drawing may be used in two scenes of one film: `sb.save()` gives each scene its own mask and gradient ids
  (before that, hiding a part in the first scene made the same part invisible in the second).
- Needs app 2.9.2 or newer, like the second fifty (nothing in the app changed for these thirty).

## ANIMATIONS, THE SECOND FIFTY (the owner, 2026-12-03): done and published

The owner: «اكمل ٥٠ انميشن، استخدم الستايل المناسب الافضل من github.com/blsmohamme972-lab/lemo-opuscar», then
«github.com/anthropics/skills Use». One agent, alone, no helpers (the economy rule below stands).

- **Style chosen: "Color-Coded Mechanism"** of lemo-opuscar (an anatomy plate: pale ground, one flat colour for each
  system, one accent, leader labels), refined with `frontend-design` of anthropics/skills (plain scenes as rows on
  hairlines instead of cards, numbered figures, the boldness kept for the drawing). It is the **plate look**:
  `"look": "plate"` in a storyboard; described in `docs/animation-guide.md`. The first fifty keep the dark page.
- **App 2.9.2 (versionCode 22)** knows the plate look (only `tools/anim/player` changed, synced into the app). Built,
  signed with the real key and sent to the owner on 2026-12-03. **On an older app the new films show wrong colours**:
  if the owner reports odd colours, they have not installed 2.9.2.
- **The fifty**: the next lessons in book order that have no Animation, `jh-q0239` to `jh-q0328` (ids missing in
  between do not exist). Sources `drafts/johns-hopkins-2016/anim/src/l/<n>.py`, written and checked one at a time.
- **Done and published: all 50, `jh-q0239` to `jh-q0328`** (2026-12-03). Johns Hopkins now has 100 lessons with an
  Animation (`jh-q0151` to `0328`). Next lessons without one start at `jh-q0329`.
- `jh-q0239` to `0269` have the earlier, simpler drawings; from `jh-q0270` on the drawings use the atlas kit (the owner's
  correction "الرسم ليس احترافي" was for the coming lessons). Redraw the older ones only if the owner asks.
- **The owner on 2026-12-03, after seeing the first thirty: «الرسم ليس احترافي، ارسم شكل افضل في الدروس القادمة».** Plain ellipses and
  boxes are not accepted. From `jh-q0276` on (and 270, 272, 273 redrawn) every drawing is built from `src/atlas.py`: real anatomy
  with two-tone shading, own-colour outlines, hatched cut faces and one contact shadow (`heart()`, `short_axis()`, `kidney()`,
  `skin()`, `valve_frame()`, `tube()`, `cel()`, `inset()` to enlarge a part). Draw new things the same way; look at each at full
  size before using it. See "Drawings that look professional" in `docs/animation-guide.md`. `src/parts.py` holds drawings to reuse (`heart4`, `lv_long` + `lv_morph`, `myocardium`, `cells`, `antibody`).
- Publish every ten: `anim.py attach <export> <the new json files>` then `publish.py <export> --no-check -m "..."`.

## ANIMATIONS (the owner, 2026-12-02): a third tab; start here for that work

The owner asked for a third tab beside «القصة» and «Explain»: **Animation**, about a minute of English that explains
the question and its right answer. Their rules, in their words and order:

- «Code and voice, not a rendered videos»: it is a storyboard played by code with a voice file, never a film file.
- «في بداية الشرح تركز على السوال وعبارة الجواب الصح بعدها تقول Additional info ثم تكمل»: question, the right
  answer said plainly, then the words "Additional info", then the rest.
- «I need real animation explanations … انميشن و رسومات دقيقة توصل الفكرة بسهولة»: drawings that move and explain,
  not text cards; «اسفل الصور اي في اي مكان مناسب»: a drawing may sit under a book picture or wherever it fits.
- Pictures may come from their library, the public repository `blsmohamme972-lab/b-ooksImages` (about 24,000 textbook
  figures with a catalogue), shown with a pointer and labels.
- «اصنع مبدئيا ٥٠ شرح من اي كتاب»: fifty to begin with.

What exists:

- **The tool**: `tools/anim/` (`anim.py check | preview | bundle | attach | page`, the player in `player/`,
  `figs.py` to search the picture library). Reference for whoever writes storyboards: `docs/animation-guide.md`.
  `anim.py` enforces the owner's order and that every film has an animated drawing.
- **The app, 2.9 (versionCode 20)**: `Lesson.animation` (a `.anim` file: storyboard, voice and pictures in one),
  `ui/AnimationPlayer.kt` (a web view showing `assets/anim`, which `tools/anim/sync-app.sh` copies from the tool),
  a third tab on the lesson page with its own row of buttons. After the explanation ends the Animation plays once
  by itself, then the question opens. The starter book's first lesson has one, for the screen test.
- **Storyboards**: `drafts/johns-hopkins-2016/anim/<lesson id>.json`. The first, `jh-q0178` (artificial chords), was
  made by hand as the model; the fifty are Johns Hopkins `jh-q0178` to `jh-q0238` in book order (where the owner was
  studying). See the list of finished ones below.
- **A live sample for the owner**: https://claude.ai/artifact/S4bHJ3dvGvC6ezV6SAXdPx (made with `anim.py page`).

How to publish animations (needs `git push` to `content`):

    python3 tools/content/publish.py --export <folder>
    python3 tools/anim/anim.py attach <folder> drafts/<book>/anim/*.json     # adds <id>.anim files and "animation" to the lessons
    python3 tools/content/publish.py <folder> -m "animations"

**The owner's economy rule (2026-12-02), standing:** «شغل نظام الاقتصاد مع المحافظة على الجودة، الجودة يجب ان لا تتاثر».
The first day of this work cost them many tokens (groups of agents). From now on: one agent per lesson at most, no
groups of agents or workflows unless the owner asks, no production before the owner has approved the look, few and
batched steps, short messages. Quality stays: `anim.py` checks every film, and the medicine and every preview sheet
are checked before anything is published.

State on 2026-12-03 (the owner: «اكمل ٥٠ درس بشكل احترافي جدا بنفسك دون فتح عدة عملاء»; the work took two days):

- **The fifty are done.** Johns Hopkins `jh-q0178` to `jh-q0238` in book order, every lesson of that range, each with
  its Animation: storyboards in `drafts/johns-hopkins-2016/anim/`, sources in `anim/src/l/`.
- **All fifty are published** on `content` (2026-12-03) and were read back from the public address. GitHub refused
  pushes twice in these two days (403, "push_denied"); each time the owner reconnected GitHub at
  claude.ai/connect-github and the push went through at once. If it happens again, ask them for exactly that.
- **Next, when the owner asks:** more Animations (the next lessons in book order are `jh-q0239` onwards; the owner
  first said "fifty to begin with"), or back to the pictures-first line below. Ask which.
- One agent wrote all of them, one lesson at a time, no helpers (the owner's order). Each film: question, answer,
  "Additional info", one or two drawings that move (a heart that dilates, a clot that organises, a cast peeled out,
  an action potential drawn), a book picture with a pointer where the library has a clear one, a short list or
  table, the recap. 60 to 75 seconds each. Every preview sheet was looked at; the medicine follows the lesson's own
  explanation and standard textbooks (numbers that could not be confirmed were left out).
- **How they are written (use this; it is fast):** `drafts/johns-hopkins-2016/anim/src/`. `sb.py` has small helpers
  so a storyboard is a short Python file (`src/l/<n>.py`, the drawing as plain SVG text); `run.py <n>` builds
  `anim/jh-q<n>.json`, runs the preview and saves compact sheets of the moments; `show.py <n> …` prints the lessons'
  questions. Set `YOUTOP_IMAGES`, `YOUTOP_EXPORT` (a `publish.py --export` folder) and `YOUTOP_SHEETS`. The 37+5
  sources in `src/l/` are the models: copy the closest one.
- Things learned the hard way:
  - The voice (edge-tts) fails with a certificate error in cloud sessions until the proxy certificate is added:
    `cat /root/.ccr/ca-bundle.crt >> $(python3 -c "import certifi;print(certifi.where())")`.
  - The voice speaks about 2.2 words a second: **keep a film under about 150 spoken words** or it passes 75 s.
  - In a drawing, `font-size` and `fill` on a `<text>` must be written as `style="..."`; plain attributes lose to the
    player's stylesheet.
  - A thing hidden by a step cannot be brought back with `show` (it would start hidden): use
    `{"do": "to", "to": {"autoAlpha": 1}}`. A dashed line that is drawn with `draw` ends up solid.
  - Punctuation right after a `**marked**` word wraps alone to the next line: `sb.py` moves it inside the mark.
  - `"random(-80, 80)"` works as a value in `to` (used for the muscle fibres in disarray, `jh-q0227`).
  - `preview` now also notes labels of a drawing that overlap or run off the screen (`render.js`).
  - `publish.py` without `--no-check` reads every file of every book back, one by one (over ten minutes): publish
    with `--no-check` and compare the new `.anim` files and `catalog.json` with `curl` yourself.
- App: 2.9.1 (versionCode 21) is what the owner has; **whether the black Animation tab is fixed on their phone is
  still not confirmed** (asked again on 2026-12-02, no answer yet). The player was not changed today, so no new APK
  is needed for these films.
- This branch is not merged into `main` yet (it holds drafts, this file and the small `render.js`/`anim.py` change;
  nothing the phone runs). Merge it when the fifty are done.

## THE OWNER'S PLAN OF 2026-11-26: PICTURES FIRST, ALL CARDIAC SURGERY; start here

- **Production line = pictures only, for now.** The owner: «اذا جعلنا خط الانتاج الان فقط الصور ... تجعل كل جهدك في
  كتابة الصور ومراقبة الصور التي تم انتجها بعد الانتهاء من الصور نكمل باقي النقوصات». So: write image prompts (table of
  elements, anchor, twelve symbols, rules 1-7) and check every picture the owner uploads; stories, quotations,
  explanations, voice, spots and marks come later, written to the real picture. Quality conditions agreed: check the
  book's key (and any misprint) **before** the prompt, because the picture carries the answer; keep each lesson's table
  of elements, `anchor:` and `keywords:` in its batch file so the story can be written from them later; vary palettes.
- **Every hundred lessons gets its own picture style and quotation source, chosen by the agent** («كل ١٠٠ سوال ستايل و
  اقتباسات من اختيارك»). Write them as `style:` and `theme:` lines at the top of the batch file (before the first `==`):
  `batch.py` uses them in place of the book's `style`/`theme` (`batch_config`). The recurring-symbol rules matter most
  («اهم شي قواعد الريكرنت سمبل»): the same audited symbols in every style.
- **All cardiac surgery, adult and congenital** («جميع جراحات القلب صغار وكبار»); thoracic and vascular are left out.
  Next: SESAT 13 adult cardiac 101-125 and congenital 251-328 (the book's second hundred, style below), then SESATS 12,
  then the other extracted cardiac books (section "CARDIAC QUESTIONS EXTRACTED" below).
- Styles so far: SESAT 13 1-100 = One Piece (the book's `style`); SESAT 13 second hundred = the Arabian Nights as a
  modern 3D animated feature film; quotations from Kalila wa Dimna, Arabic proverbs and classical poetry (genuine only).
- **Pictures checked 2026-11-26:** 64 of SESAT 13 1-100 are in the Drive folder (1-8, 10, 12-14, 16-38, 40-46, 49-68, 78,
  97); all show their anchor and symbols, no written digits, none a copy of another (21 and 78 were uploaded twice, same
  bytes). 8 came out as several comic panels (usable). Missing: 9, 11, 15, 39, 47, 48, 69-77, 79-96, 98-100; also the 13
  Redo pictures and JH 344. All missing prompts: `drafts/prompts-missing-all-2026-11-26.txt`.
- GitHub was disconnected on 2026-11-26 (push refused); commits waited locally on branch `missing-prompts-2026-11-26`.
- **SESAT 13 second hundred: all 103 picture prompts written (2026-11-26)**, questions 101-125 (adult cardiac) and 251-328
  (congenital), in the Arabian Nights style (`style:`/`theme:` at the top of each batch file). Batch files with the table of
  elements, anchor and keywords: `drafts/sesat-13/batch-0101-0110/` ... `batch-0321-0328/` (no story, quote or explanation
  yet; `# Q:` lines are our own short summaries, not book text). All pass `symbols.py check`. One file for the owner:
  `drafts/sesat-13/prompts-sesat-101-328.txt` and `image-prompts-101-328.json`. New recurring symbols, audited:
  `aaoca` (a nutcracker soldier), `qp-qs` (the water-carrier's yoke), `warden` (a prison warden).
  Keys checked before each prompt; debatable, kept, to be noted in the explanation later: 107 (antibiotics vs early surgery
  for a 1.6 cm mobile vegetation), 121 (CPET vs MRI first), 122 (echo vs MRI), 283 (stent in pregnancy), 317 (5.6 cm
  neo-aortic root watched). The owner said «الان جهز ١٠٠ وانتضرني»: prompts are ready; wait for the owner.
- Next after the pictures: stories (Kalila wa Dimna, Arabic proverbs and classical poetry as quotations), explanations,
  `batch.py build` (needs the master `sesat-13-2020-325-q.jsonl`), `voice.py`, then spots and marks.
- **SESATS 12 first hundred: all 100 picture prompts written (2026-11-26)**, adult cardiac questions 1-100, new book
  `sesats-12` (`content/books/sesats-12.json`; master `sesats-12-2017-325-q.jsonl` in Drive; the owner's pictures go in the
  Drive folder "17 SESATS 12 (2017) 325 Q" as `<n>.png`). Style: a ligne claire comic book; setting: al-Mutanabbi's world,
  Sayf al-Dawla's Aleppo, the physician al-Razi as healer; quotations later: genuine lines of al-Mutanabbi (the book's
  `author`). Batch files: `drafts/sesats-12/batch-0001-0010/` ... `batch-0091-0100/` (table of elements, anchor, keywords;
  no story yet; `# Q:` lines are our own summaries). One file for the owner: `drafts/sesats-12/prompts-sesats12-1-100.txt`
  and `image-prompts-1-100.json`. Book figures (from images-1/2/3.zip in the book's folder) needed later for 14, 18, 31,
  33, 36, 52, 56, 69, 70, 71.
- **100 new recurring symbols for this hundred** (the owner: «في كل ١٠٠ جديدة اصنع ١٠٠ ريكرنت سمبل جديد حسب القواعد»),
  all audited and used in these prompts; `firstUsed` = "SESATS 12 …" in `content/symbols.json` lists them. The last 30:
  coronary-button, cabrol, temporary-pacing, iatrogenic-dissection, coronary-obstruction, periaortic-hematoma,
  self-expanding, balloon-valvuloplasty, clamp-and-go, aneurysmal-degeneration (71-80); rbbb, balloon-expandable,
  fossa-ovalis, pheochromocytoma, pulsus-paradoxus, dip-and-plateau, ultrafiltration, vad-speed, rv-failure,
  retrograde-perfusion, cerebral-oximetry (81-90); reentry-injury, atheroma, wedge-pressure, svo2, gi-bleeding, hypoxemia,
  right-to-left-shunt, in-stent-restenosis, thrombolysis (91-100). Watch out: `re-entry` matches the arrhythmia symbol
  (toy train), so sternal re-entry is written `redo sternotomy` / `reentry injury`; `act` alone is not a term of the ACT
  symbol (write `activated clotting time`).
- Keys checked before each prompt; debatable, kept, to be noted in the explanation later: 11 (IABP as the "best" step),
  83 (MRI before alpha blockade), 97 (needle drainage of a purulent effusion; many would drain it surgically), 98 (ACT
  drift put down to endothelial cells). The owner said «Next 100» and then wait: prompts are ready; wait for the owner.

## SESAT 13: 100 NEW HEART-SURGERY LESSONS WRITTEN, WAITING FOR PICTURES (2026-11-24); start here

The owner (2026-11-24): «من الان فصاعدا نكتب فقط جراحة القلب / حسب القواعد / اكتب صور و قصص ١٠٠ سوال جديد» — from
now on only cardiac surgery; by the rules, write the pictures and stories of 100 new questions. Chosen: **SESAT 13
(2020), adult cardiac questions 1-100** (recent, keyed, few figures). New book `sesat-13` (`content/books/sesat-13.json`:
master `sesat-13-2020-325-q.jsonl` in Drive, pictures folder "18 SESAT 13 (2020) 325 Q" = `imagesFolder`). Lessons keep
the book's numbers (`sesat-q0001`...); still to do in this book: adult cardiac 101-125 and congenital 251-328
(thoracic 126-250 left out). The theme is One Piece, like Johns Hopkins.

- **Picture prompts: all 100 sent to the owner** (ten text files `drafts/sesat-13/prompts-sesat-<a>-<b>.txt`, the json
  beside them), every one passing rules 1-7 (`symbols.py check`: anchor, 4+ recurring, 5 one-off, numbers as digit
  symbols). The owner saves each picture in the Drive folder as `<n>.png`.
- **Stories, quotations, explanations, titles and tags: all 100 written and built** in `.content-work`, and the voice
  recorded (`voice.py make`; recordings kept in `work/sesat-13/recorded/`, on `content` too). Sources:
  `drafts/sesat-13/batch-*/batch.txt`, `voice.txt` (the vowelled story) and `texts.txt` (explanations). Quotations: One
  Piece lines and classical Arabic lines, each at most 3 times, 20 lessons apart.
- **Not published yet**: by the owner's rule only lessons with a picture go out, so the book appears on the phone with the
  first pictures. When they arrive: `batch.py pictures sesat-13 <folder>`, spots, marks, then `publish.py F --complete-only`
  from a folder holding only `books/sesat-13` and `work/`. If `.content-work` is gone: rebuild each batch with
  `batch.py build` (master from Drive), put back the figures, then `voice.py make` (it reuses the saved recordings).
- **Figures**: questions 27, 28, 35, 70 and 78 show the book's figure above the options (`media/figure-qNNNN.png`; 27 and
  78 are two images stacked), made from `images-1.zip`/`images-2.zip` in the book's Drive folder; copies in
  `work/sesat-13/figures/`. `batch.py` now takes a figure from the extraction's `images` field.
- Key notes: Q3 option C was misprinted ("inTA to LAD"), shown corrected (x:key-corrected); notes added to Q20 (CT vs
  TEE in an unstable patient), Q39 (CTSN results) and Q100 (lysis or surgery); every key kept.
- Lesson recordings of 1-10 were once lost when a recording run rewrote the chapter file it had loaded before other
  batches were built: **never run `batch.py build` while `voice.py make` works on the same folder**. Recording now runs in
  private copies (`--folder`, shared `--store`), then one `voice.py make` in `.content-work` reuses everything.
- Still open: Redo issues #135-#154 from the app; the 13 redo lessons of 2026-11-22 wait for pictures; Johns Hopkins 344
  (duplicate picture).

## CARDIAC QUESTIONS EXTRACTED FROM THE BOOKS FOLDER (2026-11-24)

The owner (2026-11-24): «من هذا الملف ناخذ فقط اسئلة جراحة القلب ... الان فقط استخرج» — from the books folder
`1ZgnGkm9Q2sEIwLsJjXpJry6TOf0hqRnc` take only the heart-surgery questions; for now only extract them (no lessons yet).
Done from each book's master `.jsonl` (same folder, next to `report.md`):

| Book | Questions | Cardiac kept | How |
|---|---|---|---|
| 14 CARDIOTHORACIC (2015) | 2000 | 914 | no sections; a general perioperative bank (anaesthesia, ICU, medicines). Kept only questions about the heart: cardiac disease, surgery, bypass, cardiac drugs, ECG, congenital, thoracic aorta, cardiac transplant. Read one by one where unsure. |
| 12 OSLER (2008) | 553 | 500 | its own Cardiac section C-1..C-500 |
| 18 SESAT 13 (2020) | 328 | 203 | Adult Cardiac 1-125 + Congenital 251-328 |
| 17 SESATS 12 (2017) | 394 | 240 | adult cardiac 1-125, congenital 249-333 (not 324), cardiac items of the critical-care part 334-394 |
| 10 SHAHZAD (2014) | 303 | 134 | chapter 2 (adult cardiac) whole, cardiac items of chapter 1 (basic sciences) and 4 (paediatric) |
| 09 SHAHZAD (2017) | 249 | 133 | mixed; read one by one |
| 20 TSRA MCQ | 836 | 440 | 1-405 cardiac (not the carotid trials 53, 57, 60, 61, 64), cardiac items of critical care 406-466 |
| **Total** | | **2564** | |

Left out: 11 SHAHZAD (2015) (3) = the published `shahzad-2015`; 13 JOHN HOPKIN'S and 03 MedCosmos Cardiac (already
books); thoracic, oesophagus and vascular books. Pulmonary embolism, ARDS, ventilation and general hypertension or
lipid drugs were not counted as cardiac; HIT, protamine, CPB, ECMO and pulmonary endarterectomy were. Overlap with the
published books is tiny (Osler C-8, 17, 36, 65, 77; Shahzad 2017 185, 192; Cardiothoracic 76); one exact duplicate
inside Cardiothoracic 2015 (1914 = 1923), and that bank repeats some questions in other words.
The cardiac-only files (`<book>-cardiac.jsonl`, the master records unchanged) were made in the session scratchpad only
(book text never goes on GitHub). The script that picks them, with every question number kept or dropped by hand, is not
committed either; ask before re-running. **Next: the owner chooses which to turn into lessons and where the files go.**

## JOHNS HOPKINS PICTURES OF 2026-11-22 (second set): 177 lessons published (2026-11-22/24)

The owner uploaded 178 pictures (folder `11gZ6LUEbDqbeyBc45sVLsKRQ6gpwLtdx`, 17:43-19:06 UTC): 123, 125-150, 152-160,
162-164, 166-173, 175-180, 182-184, 186, 187, 189-195, 203-205, 207-263, 265-274, 276-283, 286, 287, 323-326,
328-331, 333, 334, 337-340, 342-344, 347, 351, 352, 354, 360, 361, 363, 364, 369, 373, 375, 377, 383, 385-387.
All 177 except 344 are published complete (picture, spots, circles, recorded voice), in six publishes, each read back.
**344.png is a byte-for-byte copy of 328.png**: lesson 344 is held back; ask the owner for its real picture.
Johns Hopkins now has **275 lessons with a picture**; still without one: 11, 98-99, 101, 103-122, 124, 151, 161, 165,
174, 181, 185, 188, 196-202, 206, 264, 275, 284-285, 288-322, 327, 332, 335-336, 341, 344-346, 348-350, 353,
355-359, 362, 365-368, 370-372, 374, 376, 378-382, 384, 388-422. Spots, circles and notes:
`drafts/johns-hopkins-2016/pictures-2026-11-22b/` (also on `content` under `work/`). Not run on a phone.

## APP 2.8 (2026-11-22): a Redo holds the lesson back until it is redone

The owner: after Redo the lesson must disappear and come back only when fixed, the new one in place of the old,
with no mistake. Done: the phone keeps the lesson out of the feed (no review, no rating) until a newer `rev` of it is
synced; then it comes back as a new lesson. **Publish every redone lesson with `publish.py --redone <key>`**
(CLAUDE.md, "Lesson feedback from the app"). 2.7 added "Recurring symbols" and "English" to the Redo choices.
Note: in this container `.content/` was out of step with GitHub (`merge --ff-only` refused: unrelated histories);
the publish change was tested on its own (`set_revisions`), not by a real publish.

## APP 2.6 (2026-11-22): "Good" and "Redo" buttons on every lesson

The owner asked for two buttons on the left of the lesson screen: Good (they like the lesson) and Redo (tick what is
wrong, write what should change). They reach the agent as GitHub issues titled `Lesson feedback: …`; **check them at
the start of every session** (CLAUDE.md, "Lesson feedback from the app"). Not tested on a real phone; the owner must be
signed in to GitHub in the phone's browser for "Create" to work.

## REDO NOTES FROM THE APP (2026-11-22, evening): 13 lessons, new prompts handed over; start here

Open issues #111, #113, #115, #117-#125, #127, #128, #130 (15 notes, 13 lessons; #117 = #119 and #113 = #118):
MedCosmos 22, 67; Shahzad 37, 39, 44, 49, 54, 67, 70, 72, 74, 75; Johns Hopkins 84. The owner marked almost
everything wrong ("scene is bad", "all", "TOF bad symbols, make a strong new one", "new idea for the picture's
characters", MC 67 "the mixers are better on top of the building", JH 84 "picture"). All are held back on the phone.
- **Done: new picture prompts under rules 1-7**, handed to the owner on 2026-11-22: `drafts/redo-2026-11-22/`
  (`image-prompts-redo-2026-11-22.json` and the three batch files with the table of elements in `#` lines). Every
  lesson: an anchor, 12-14 symbols, 4-8 recurring, 5-7 one-off (`symbols.py check`: 0 problems). The batch files
  also live in `.content-work/work/redo-2026-11-22/` (not on GitHub; copy from drafts).
- **Recurring symbols, under the owner's permission to edit:** tetralogy of Fallot is now a RAFT of four LOGS
  tipping over a WATERFALL, a blue-lipped boy squatting on it (طوف = TOF; tetra-LOG-y; FALL-ot), replacing the
  Tetris piece the owner called weak ("tetris" kept as an anchor); new **Klinefelter**: a very tall climber in a
  FELT hat with two crossed ice axes and a Y-shaped staff (KLINE-FELT-er; XXY).
- **Next, while the owner draws:** for each lesson write the story (`voice.txt`, to the new scene, numbers said by
  their symbols' names), the quotation, and the explanation (keep the published one unless the note says
  otherwise); `voice.py fill`, `batch.py build` (needs the masters; Shahzad's are listed in its json), `voice.py
  make`. **When the pictures arrive:** `batch.py pictures <book> <folder> --replace c` for MedCosmos 22, 67 and JH 84
  (they already have `-b` pictures) and `--replace b` for the Shahzad ones, spots, marks, then publish **with
  `--redone <book>/<chapter>/<lesson>` for each one** (or the phone never shows them again), comment on each issue
  with the footer and close it.

## STORY STYLE OF THE QURAN: CANCELLED (2026-11-22, evening)

The owner asked for the Arabic stories to be written in the linguistic styles of the Quran's parables (PR #132), then
wrote «الغي فكرة اسلوب القران الكريم نهائيا» (cancel the idea entirely). Everything of it was removed (the style file,
the check in `batch.py`, the lines in the skill, the guide and CLAUDE.md). Stories are written as before. Do not bring
it back.

## RULES 6 AND 7 (2026-11-22, evening): numbers drawn small; an anchor and twelve symbols per lesson

The owner: "new rules, add them to the rules, and add the number rules. Some lessons have no anchor and not enough
recurring symbols. The important things and the MCQ stem must have recurring symbols and an anchor. Focus on the
question and the text of the correct option. Total symbols 12: recurring symbols 4/12, symbols 5, others. You can
modify or edit recurring symbols."
- **Rule 6 (numbers)** is now its own rule in the skill (it was a paragraph of rule 5), plus: no written digits in
  what is drawn (`keywords:` objects, `anchor:`); `words` with digits only warns.
- **Rule 7**: focus on the stem and the correct option; one **anchor** per lesson (`anchor: what is asked -> the image`,
  the dominant focal point, naming at least one recurring symbol; the word "anchor" here is the lesson's central
  image, not a symbol's anchor words); **twelve symbols** in `keywords:`, at least **4 recurring** (rule 5 raised from
  3), **5 one-off**, up to 3 others; recurring symbols may be improved or edited (through the audit, keeping old anchor
  words). Before this rule, recent Johns Hopkins lessons had a median of 6 symbols (3 recurring, 1-2 one-off).
- Tools: `symbols.py` (`rule7`, `lesson_counts`, `anchor_problem`, `written_numbers`, `MIN_PER_LESSON = 4`);
  `batch.py` (`anchor` field and template line; with an anchor the prompt makes it the focal point and the other
  symbols "smaller but never tiny or muddled"; prompts without an anchor keep the old text). `prompts` refuses,
  `build` warns. Tested by hand.
- Symbol edited under the owner's permission: Down syndrome's football shirts no longer show a written 21; each shirt
  is printed with a little dragon and a little unicorn (21).
- **The owner's decision (2026-11-22): the 329 lessons whose prompts the owner already has keep the previous style**
  («نبقى على الأسلوب السابق»): Johns Hopkins 11, 98, 99, 101, 103-422, MedCosmos 111, 123, 125, 128, 149, and the 5
  redraws 1, 34, 94, 96, 97 keep their prompts, stories and recorded voices as they are. When their pictures arrive,
  build them as usual (`batch.py build` only warns about rules 5 and 7). Rules 6 and 7 apply to new prompts only
  (new lessons, and lessons redone from the app's Redo notes).

## NUMBER SYMBOLS (2026-11-22, late): one recurring symbol for each digit

The owner: "make recurring symbols as visual representations of the numbers 0 to 9 ... very, very smart, so we can
use or mix them and never lose them from mind; sexy numbers, sound-alike, the best methods to make them stick".
Done, as eleven approved symbols in `content/symbols.json` (family `digits`, field `digit`; readable table at the top
of `content/symbols.md`): 0 golden whistle (صفّارة), 1 white unicorn (وحيد القرن), 2 green dragon (تنّين), 3 red fox
with three tails (ثعلب), 4 square graduation cap (قبّعة مربّعة), 5 blue Hamsa hand (خمسة), 6 the Sitt in a golden gown
(الستّ; six = sexy), 7 swimmer diving (سبّاح), 8 violin (كمان), 9 monkey hanging by its tail (سعدان), and the golden
drop (نقطة) for the decimal point. Each joins three hooks: its Arabic name sounds like the digit, it holds the number
(one horn, two wings, three tails, four corners, five fingers) and it looks like the digit. Each was checked against
the 409 objects already used (the egg, lion, swan, octopus, trident, tennis, balloon, ring and coin were taken).
- **How they appear (the owner, same evening): "in the picture the numbers are a drawing on a wall that has meaning,
  or a tattoo on a hand, or a drawing on one of the picture's elements, very clear and harmonious, and not taking a
  big space".** So: small drawings that belong in the scene (tattoo, wall painting or sign, a design painted, carved
  or printed on an object, best on the thing whose value it gives), the digits side by side, the same size, left to
  right; a repeated digit twice; the golden drop low between whole and fraction; the story names the digits in order
  by their Arabic names; units are not drawn. (The first version, "first digit biggest", is gone.)
- Tools: `keywords:` `number 5.5 (what) -> a small tattoo on ...: objects in digit order`; `symbols.py check` (and
  `batch.py prompts`) refuses missing or out-of-order digits and a number that does not say where it is drawn (a
  repeat may be named once with its count: "two hamsa hands"); `batch.py`'s prompt puts numbers in their own sentence
  (small, neat, crisp, the same size, left to right, never written digits) instead of among the big objects; a
  number counts as one of the three recurring symbols. Tested by hand.
- For the owner: a learning page with the eleven characters, their hooks, the rules with real thresholds (5.5, 10,
  0.8, 480, 2.5), the 0-9 parade story in Arabic and a practice game: https://claude.ai/artifact/LpfpkXnsbQUFQxmEQmjR3i
  Optional prompts for one small emblem of each character (tattoo-design style): `drafts/number-symbols-prompts-2026-11-22.txt`
  (not needed for lessons).
- Not yet used in any lesson. Lessons already published are unchanged.
- **Open from the app (not done yet):** three Redo notes, issues #111 (JH 84 picture), #113 (Shahzad 72: a new idea
  for the whole picture), #115 (MedCosmos 67: "the mixers are better on top of the building").

## HANDOFF (2026-11-22, late): EVERY MISSING VOICE RECORDED (340 Johns Hopkins + 5 MedCosmos) AND KEPT ON GITHUB; 51 PICTURES PUBLISHED; start here

**Recorded voices are no longer lost with the container.** `voice.py make` now writes every track it records, with its
timings, to `.content-work/work/<book>/recorded/` (`<lesson id>-story.json` + the `.m4a`, same for `-explanation`), and
publish.py copies `work/` onto `content` as it is. A folder holding only `work` (a symlink to `.content-work/work`)
publishes the recordings and touches no lesson, so held-back lessons (no picture) keep their voice. Before recording,
`make` takes a kept recording of exactly the same words, voices and pauses from there or from
`.content/work/<book>/recorded/` (refreshed by `publish.py --export`), in seconds. **So when pictures arrive: export,
copy the drafts batches, build in order, `voice.py make --only <the lessons>` (it reuses), pictures, spots, marks,
publish `--complete-only`.** Nothing needs recording again unless a story or explanation changes.
- Also in voice.py: the speech service is reached through the session's proxy (it failed with "Name or service not
  known" before), temporary files are per process, so several `make` runs can work at once (each in its own `--folder`
  copy, one shared `--store`), and `check --threads N`. Recording now takes about 15 seconds a lesson.
- **Recorded this session (2026-11-22), saved under `work/johns-hopkins-2016/recorded/` and
  `work/medcosmos-cardiac/recorded/` on `content`:** Johns Hopkins **340 of the 340 lessons that were unpublished** (11, 14, 23, 26, 31, 36, 38, 54, 59, 64-65, 76, 80-81, 90, 92, 98-99, 101-422); none left. MedCosmos 5 of 5 (111, 123, 125, 128, 149).
- `voice.py check` (speech recogniser) of every recorded batch: all 44 batches checked, 25 sentences flagged (batches 0071-0080 (1), 0111-0120 (2), 0141-0150 (2), 0151-0160 (2), 0161-0170 (2), 0171-0180 (2), 0231-0240 (1), 0251-0260 (1), 0271-0280 (2), 0321-0330 (2), 0341-0350 (1), 0361-0370 (3), 0371-0380 (1), 0391-0400 (1), 0411-0420 (1), 0121-0130 (1)).
  - All 25 flagged sentences were cut out of their recording and transcribed alone (ffmpeg at the kept timings, then faster-whisper; the four with a phrase said twice also in two halves): every one is spoken whole and right; none needs recording again. Why they were flagged: numbers written as digits by the recogniser (JH 154, 164, 276, MedCosmos 128 "مئة وثمانية وأربعون" = "108 و40" = 148), a phrase said twice heard once (JH 155, 180, 274 "القراصنة قادمون!" x2, JH 233 "يطنّ ويطنّ"), names and invented words (JH 80, 113, 148, 149, 168, 174, 369, 374 Nicks/Manouguian/Konno), short proverbs and cries in a character's voice heard roughly but with every syllable there (JH 120, 256, 327, 328, 346, 361, 364, 400, 418).

**Pictures (the owner uploaded 51 Johns Hopkins pictures on 2026-11-22, 10:32-11:06 UTC, after the new prompts):**
- **16 new lessons published complete** (picture, spots, circles, recorded voice): 14, 23, 26, 31, 36, 38, 54, 59, 64,
  65, 76, 80, 81, 90, 92, 102.
- **35 of the 40 redrawn pictures published** (`batch.py pictures ... --replace b`, so `jh-qNNNN-b.webp`; new spots
  and circles; recorded text unchanged): 3-10, 17, 18, 20, 21, 28, 35, 39, 40, 42, 45, 47, 55, 57, 61, 72, 73, 82-84,
  86-89, 91, 93, 95, 100. **Still to come from the owner: redraws 1, 34, 94, 96, 97, and new pictures for 11, 98, 99,
  101, 103-150, 151-422 and MedCosmos 111, 123, 125, 128, 149** (prompts: `drafts/image-prompts-all-2026-11-22.json`).
- Johns Hopkins now has **98 published lessons**. Every grid, spot drawing and circle drawing was looked at by this
  agent alone (the owner's standing rule: no subagents). Two circles were moved after looking (31 the mop, 82 the
  hotel). Spots, circles and picture-against-story notes: `drafts/johns-hopkins-2016/pictures-2026-11-22/`
  (also `work/johns-hopkins-2016/pictures-2026-11-22/` on `content`). The notes list where a picture differs from its
  recorded story (a speaker not drawn, 10's pot on the boy's right, 38's fist not drawn); stories were left as
  recorded (this session's instruction: stories are final).

## HANDOFF (2026-11-22, evening): THREE SYMBOLS and QUOTATIONS done for every Johns Hopkins lesson; waiting for pictures; start here

The owner (2026-11-22): "every lesson contains 3 recurring symbols". Counted as at least three approved symbols from
`content/symbols.json`, each named in the lesson's `keywords:` (a term of the symbol -> an object containing its anchor)
and drawn; the HART Hotel and its lobbies and engine rooms (the frame) do not count. Written into the skill (rule 5),
`CLAUDE.md` and the tools: `symbols.py` (`lesson_symbols`, `too_few`); `symbols.py check` and `batch.py prompts` refuse
a lesson with fewer; `batch.py build` only warns, so lessons already drawn can still be rebuilt.

**DONE (all lessons that have no picture yet):**
- Johns Hopkins 151-422 (morning session; new audited symbols: antigen-presenting cells = a TV presenter, mTOR
  inhibitors = a pruning hook, protein-losing enteropathy = spaghetti leaking egg-white; 353 symbols, 350 approved).
  33 of them got a new or changed object: 169, 195, 198, 199, 200, 202, 209, 215, 218, 219, 227, 230, 242, 247, 248,
  249, 251, 254, 257, 261, 262, 264, 271, 276, 277, 284, 285, 289, 345, 372, 392, 411, 417.
- **Johns Hopkins 1-150 without a picture (54 lessons) and MedCosmos 128 (afternoon session, no new symbol needed).**
  Same method: name what the scene already draws, rename a keyword term to the symbol's own term, and only then add an
  object chosen for its meaning in that question (mostly a wrong option shown wrong, or the mechanism of the answer).
  - **28 pictures got a new or changed object:** 23 (ribbed-hose yoke into the sacks = hila; a cheese-oozing tuba pushed
    away = caseation is TB), 31 (the sack holed like Swiss cheese = emphysema), 36 (leaking seam), 64 (other cake slices
    topped with ribbed hoses and glass aquariums = bronchogenic and pericardial cysts), 65 (the needle is on a lantern
    periscope = no endoscopic aspiration), 90 (potion + violet rays = treatment), 92 (orca balloon with swollen salsa
    bowls = Marfan aortic root), 98 (beach ball = recurrent pneumothorax), 101 (asbestos -> crab spinning a rind round a
    money sack = mesothelioma), 104 (potion = with chemotherapy), 107 (cut telephone cable = phrenic injury; idle
    drummer = no pacing; the deck "like a loose trampoline", no longer "drum skin"), 109 (baby crabs from a money sack =
    most diaphragmatic tumours are secondary), 112 (**the black clot is now a beaver's dam of white plates**), 113
    (starling bird, tachometer, water meter: all three tricks raise force and stroke volume, not speed), 115 (coal chute
    from the crown, a steam pump sucking glue = calcium reuptake, two lace balloons = Laplace), 116 (money sacks on the
    father's chest = his lungs too; a man with a huge elbow and a frosted thermometer = BIG-elow, hypothermia), 117 (city
    gates = afterload), 118 (compliments where air touches the water, soap bubbles out of the vent, roller-pump truck),
    119 (bowling balls in the suction, white plates thrown out), 120 (frosted thermometer, roller-pump truck; **the black
    pebbles are now bowling balls**), 122 and 123 (red doughnuts in the bucket; 123 also a closed glue can = low
    calcium), 127 (Uncle Sam = SAM obstruction when underfilled), 130 (switched-off bellows, sternotomy line, pencil put
    away), 133 (lima bean vines, a small coffin), 135 (mist from a roller-pump truck, one far lightning bolt), 139 (fans
    keep turning = off-pump, a cabbage leaf sewn on), 146 (bowling ball from the arch to the head, lightning).
  - **20 keep their picture; only the prompt text names its symbols:** 54, 59, 76, 80, 81, 99, 103, 105, 110, 114, 121,
    124, 131, 136, 137, 138, 142, 144, 149, 150 (and MedCosmos 128). 14, 108, 111, 125, 134, 140 only had a keyword term
    renamed (prompt unchanged).
  - Stories: 112 and 120 were changed to match (`voice.txt` + `voice.py fill`; 112 no longer says "clot"). **Since the
    evening of 2026-11-22 every other new object is named in its story too** (see the top). Explanations got a matching sentence where a new fact came in: 64, 65, 92, 112
    (memory hook), 113, 115, 118. Tables (`#` lines) updated for every change.
  - Checks: `symbols.py check` passes on every unpictured lesson; prompts regenerated with `batch.py prompts` (consecutive
    groups; validate.py OK); the 20 untouched prompts came out byte-for-byte as before; a dry `batch.py build` of every
    changed batch into `.content-work` passed (nothing published).
  - **Sent to the owner (2026-11-22, afternoon): `drafts/prompts-missing-2026-11-22.txt`**, 73 prompts = every picture
    still to make except JH 151-422: JH 11, 14, 23, 26, 31, 36, 38, 54, 59, 64, 65, 76, 80, 81, 90, 92, 98, 99, JH 101-150,
    MedCosmos 111, 123, 125, 128, 149. It replaces `prompts-missing-2026-11-21.txt` (deleted). `prompts-jh-1-50.txt`,
    `-51-100.txt`, `-101-150.txt` and `drafts/medcosmos-cardiac/prompts-missing.txt` / `image-prompts-missing.json` updated.
- No new JH pictures had arrived (Drive folder checked 2026-11-22: still the 82 of 2026-11-21).

**The owner's answers (2026-11-22, afternoon):** (a) "Redo Johns Hopkins 69" (MedCosmos and Shahzad stay as they are);
(b) quotations for JH 242+: "اصنع اي شي قوي متناسق" (make anything strong and consistent), so: genuine lines only, a
third use of each One Piece line at least 20 lessons apart first, then other genuine sources that fit the book.

**DONE: the 69 published JH lessons (1-100) now carry three symbols too. Every JH lesson 1-422 passes `symbols.py check`.**
- Recorded text untouched (story and explanation are recorded and published): only `keywords:`, `scene:`, `must:` and the
  `#` table changed; a dry build of 1-100 passed with no complaint about recorded text. New objects were chosen from
  facts the (recorded) explanation already teaches, so their marks can quote it.
- **29 need no new picture**: the published picture already shows the symbols (each checked by eye): 13, 15, 16, 19, 22,
  24, 27, 29, 30, 32, 33, 41, 43, 44, 46, 48, 52, 53, 60, 63, 66, 67, 70, 71, 74, 75, 77, 78, 79.
- **40 need a new picture** (one to three objects added to the old scene): 1, 3-10, 17, 18, 20, 21, 28, 34, 35, 39, 40,
  42, 45, 47, 55, 57, 61, 72, 73, 82-84, 86-89, 91, 93-97, 100. Prompts sent to the owner as
  `drafts/prompts-redo-jh-2026-11-22.txt`; `prompts-jh-1-50.txt` and `-51-100.txt` updated. The owner saves each with its
  usual number in the usual folder, so Drive will hold two files of that name: **take the newest** for each number,
  then `batch.py pictures johns-hopkins-2016 <folder> --replace b` (publishes `jh-qNNNN-b.webp`, the old file stays), new
  spots and marks (positions change; the story timing does not), look at every drawing, publish.
- Still short and left as they are (the owner's choice): MedCosmos 54 published lessons (1, 2, 4, 6, 9, 14, 15, 16, 19,
  23, 29, 46, 47, 48, 52, 53, 54, 57, 59, 60, 62, 68, 69, 71, 75, 80, 81, 83-95, 101, 102, 104, 106, 107, 108, 113, 115,
  117, 129, 132, 133, 143, 152) and Shahzad (its batch files on `content` have no `keywords:` lines at all; 198 of 200
  have pictures, **133 and 154 have none**: if the owner still means to draw them, give them keywords and three symbols
  first).

**DONE: quotations. Every Johns Hopkins lesson, 1-422, now ends with a lead-in and a quotation.** 242-422 (181 lessons,
all of them pending before): 106 got a One Piece line used again (`quoteRepeats` is now max 3, gap 20) and 75 a famous
classical Arabic line or proverb, read out by Robin, with the lead-in naming the poet when there is one. 177 distinct
lines in the book; none used more than three times, uses always at least 20 lessons apart. Written in `voice.txt`
(lead-in N line ending with ":" + Q line), then `voice.py fill` (story, quote and `source:` in `batch.txt`). The old
"QUOTATION PENDING" notes are replaced by a short note on the policy. The classical lines used: end of
`drafts/johns-hopkins-2016/quote-bank.md`. A dry `batch.py build` of all 43 batches, in order, into `.content-work`
passed with no problem (repeat rule included). Nothing recorded or published: audio cannot be kept in the repository,
so record each lesson only when its picture arrives, just before publishing.

**Picture prompts as ONE JSON file (2026-11-22, evening; the owner asked "جيسون الصور", then "ملف واحد جيسون"), sent
to the owner: `drafts/image-prompts-all-2026-11-22.json`**, 385 prompts = every picture still to make: Johns Hopkins 380
in number order (68 never made: 11, 14, 23, 26, 31, 36, 38, 54, 59, 64, 65, 76, 80, 81, 90, 92, 98, 99, 101-150; the 40
redos; 151-422), then MedCosmos 111, 123, 125, 128, 149, whose `info` starts "MedCosmos 111." etc. because the numbers
collide with Johns Hopkins. Same format as `batch.py prompts` writes (`{"items": [{"info": "N. ..."}]}`), made from the
current `batch.txt` files; every prompt is identical to the text files sent before (checked). (`validate.py` would only
note the numbering gaps and the MedCosmos prefix; both on purpose.)

**Next, in order:** pictures as they arrive (skill steps 4-5): build every batch **in order** from `drafts/` (the repeat
check counts the lessons already built in the folder), `voice.py make` + `voice.py check` for the lessons being
published (audio made in earlier containers is gone; every unpublished lesson is recorded again), spots, marks, look at
every drawing, publish `--complete-only`; the 40 redone ones with `--replace b`. Rebuilding also mends the NUL signs
still in published 11, 127, 163, 237, 238.

**DONE (evening): the stories now name the objects added to unrecorded pictures.** A phrase or one sentence each (no
medical explanation, only what is seen), in `voice.txt` + `voice.py fill`, for 23, 31, 36, 64, 65, 90, 92, 98, 101,
104, 107 (the floor is now "like a slack trampoline", as in the picture), 109, 113, 115-119, 122, 123, 127, 130, 133,
135, 139, 146, 169, 195, 198, 200, 202, 209, 215, 218, 219, 227, 230, 242, 247, 249, 251, 257, 261, 262, 264, 271, 276,
277, 284, 285, 289, 345, 372, 392, 411, 417 (199, 248 and 254 already named theirs). Twelve lead-ins that repeated the
line before them were reworded: 251, 295, 314, 320 (now names Tarafa), 339, 345, 362, 368, 410, 416, 418, 421. Only
these lessons changed (no published lesson); a dry build of all 43 batches, in order, passed. The JH master: Drive id `1JmU8REE6sMtOSk6Ty664l8Q9__jtRogW`, save outside the repo.
The `content` branch's work copies of the JH batches are older than `drafts/`: always rebuild from `drafts/`.

## HANDOFF (2026-11-21, ~13:15 UTC): the owner closed this conversation; start here

**Two books are in progress. Nothing is waiting on the agent except what the owner asks; work only when asked.**

**DONE (2026-11-22, morning, session_012MyNmqmmG9ub2J54gmSHZY): Johns Hopkins 151-422 are all written**
(tables, scenes, prompts, stories, explanations, and quotations as far as the pool allowed) in batches of ten, each saved
to `drafts/johns-hopkins-2016/` and merged to main. The hourly wake-up scheduled task (trig_01PU9vpvigNUp6wUdpdP37Yc) is
disabled. **Waiting on the owner:** (1) ~~the quotation policy~~ (decided and done 2026-11-22, see the top);
(2) the pictures for 151-422 (all prompts sent, 2026-11-22: 151-300 in one file, 301-422 in another).
**Next agent**, once the owner decides on quotations: add the lead-in (an N line ending with ":") and the Q line to each
pending lesson in its `voice.txt` (and quote/source in `batch.txt`), run `voice.py fill`, build (`batch.py build`, which
also checks the repeats), record (`voice.py make`), then publish complete lessons as pictures arrive. A dry build of
381-422 with stand-in quotations passed with no problems (2026-11-22).
- Progress (update as it goes): **151-422 written** (tables, scenes, prompts, vowelled stories, quotations, explanations;
  `drafts/johns-hopkins-2016/batch-0151-0160` ... `batch-0421-0422`; prompts for the owner: `prompts-jh-151-180.txt`,
  `prompts-jh-181-190.txt` ... `prompts-jh-421-422.txt`; sent to the owner on 2026-11-22 as two files, 151-300 and 301-422). **Quotation pending** (DONE 2026-11-22: all have their quotation now; they still
  need recording): 242, 243, 246, 247, 248, 250, 251, 252, 254-259,
  261-263, 265-267, 269-422. Voices: 151-241, 244, 245, 249, 253, 260, 264, 268 recorded (built one by one from `.content-work/work/johns-hopkins-2016/single-<n>/`,
  because the validator refuses gaps). Audio only in this container; rebuild + `voice.py make` reproduces it; a worker
  restart at ~01:00 UTC interrupted 211-220, which were recorded again.
  `voice.py check` of 151-180: 5 sentences flagged, all false alarms when each clip was transcribed alone (155 and 180:
  "Pirates are coming!" said twice, heard once; 164 S8: numbers heard as digits; 168 S10: "Gomu Gomu no... Pistol"
  heard whole alone; 174 S9: "Binks" heard as a different word, the rest right). Since 151 each quotation has a lead-in
  saying who speaks it and why (the owner, 2026-11-21: "not cut, not incomprehensible").
  Corrections shown in the quiz, keys checked: 191 and 192 misprinted options ("MS" -> MFS, "medial crest" -> neural
  crest), 205 and 217 options ("-Blocker" -> Beta-blocker; "LBBB and LBBB" -> RBBB and LBBB), and **201's key: the book says C (Stanford A and DeBakey III), which
  is impossible (DeBakey III never involves the ascending aorta); corrected to A (Stanford A and DeBakey II)**, with
  `x:key-corrected` and a `note:` each. Keys kept but debatable (said in `note:`): 212 (triggers in the pulmonary veins
  "about half the time"), 214 (an appendage thrombus "not an indication" for surgical ablation), 229 (the book makes
  "an incision below the left-right coronary commissure" the exception in HCM surgery, while classic Morrow descriptions
  carry the trough toward that commissure).
- (RESOLVED 2026-11-22: the owner chose "make anything strong and consistent"; every lesson now has a quotation, see the
  top.) **Quotation pool: exhausted after 241.** Every One Piece line used in 1-240 has been used
  twice (the book's limit, `quoteRepeats` max 2). The last second uses went to 241 (Oden), 245 (Bon Clay), 249,
  253 and 260 (Zoro), 264 (Kureha's "Hee-hee-hee! Are you happy?") and 268 (Zoro's "minimal injuries"); one line can
  still serve once more where it fits a story: Koshiro's "the sword is yours" (from 256). `drafts/johns-hopkins-2016/quote-bank.md` lists the
  checked lines. Searching for more (Wikiquote, quote lists) found almost nothing usable. Options for the owner:
  (1) allow a third use of each line, still 20 lessons apart (simplest; enough for about 115 more lessons);
  (2) allow other genuine sources (another anime, or Arabic poetry and proverbs as in MedCosmos);
  (3) end stories without a quotation. Never invent or adapt a line.
  Meanwhile lessons 242+ are written in full (tables, scenes, prompts, stories, explanations) except the last line
  (the lead-in) and the quotation; they cannot be built or recorded until the quotation is added.
- `content/symbols.json`: new symbol **antibiotics = a giant pencil** (PENCIL-lin = penicillin; Johns Hopkins 27
  already drew it); "vegetation" now also names the endocarditis cards.
- `content/symbols.json`: the VSD symbol also covers ventricular septal rupture after infarction (same hole, same drawing).
- `content/symbols.json`: new symbol **stem cells = seedlings on long stems planted into the scar** (STEM cells; JH 262-265);
  the kind of cell is told by where the seedlings come from (a cracked bone = marrow, a messy heap = MESS-enchymal,
  tiny skeletons = skeletal myoblasts).
- `content/books/johns-hopkins-2016.json` has a `typos` map (used by `batch.py build` on the quiz text): it mends the OCR
  misprints of 261, 263, 268 and 269 ("1 00,000", "L VEF", "MID CAB", "cross-damp"...). **Many earlier questions
  carry the same kind of misprint** ("An 1 8-year-old", "1 00 mm Hg", "r egarding", "a fter"; about 90 places, found by
  scanning the master for a digit, a space and a digit, or a split word); adding them to the map and rebuilding would
  mend the published lessons too (ids do not change). Not done yet.
  The book's file also LOST some signs (NUL characters where beta, >, < stood): 11 (PaCO2), 127, 163, 205, 237, 238,
  274, 276, 323, 383. The map now mends all of them at build time, but lessons already built or published (11, 127,
  163, 237, 238) still carry the NUL in their quiz text until they are rebuilt or patched and published again.
  384 E prints "1 5 mm/year" (1.5 or 15? not known): the map keeps it as printed, and lesson 384 (key D) never states that number.
  387 C prints "late reintervention in aortic regurgitation"; the map reads it as "is" (key A kept; the explanation does not call C true).
  392: option D printed corrected ("right-to-left" -> "left-to-left": a coronary fistula never shunts right-to-left), key D kept,
  `x:key-corrected` + note. 397: key C ("mortality for PA sling repair is zero") kept with a note. **399: the book prints
  80.2 (lesson 381) again as 85.2** (the real 85.2, on Ebstein's anomaly, is lost); so the owner is not asked the same
  question twice, 399 asks the same five statements the other way round (`asks:`, "which are NOT true" = A, C, D, E), with a note.
  Keys kept with a note on what is debated: 403 (single ventricle "not a risk factor" on VA-ECMO), 404 (B, lower survival
  after ECMO bridging, is debated), 407 (Amicar and intracranial haemorrhage, from early reports). 402 states only the keyed
  figure (80 percent at 20 years after the Carpentier repair). 414 is a true/false item in the book (no options): asked
  with the options True / False in `asks:` (note). 415: key B (ACE inhibitors not used against allograft vasculopathy) kept
  with a note.
- 275 (PFO closure): the book's key "none of the above" was right when it was written; since October 2016 PFO
  closure IS FDA-approved for cryptogenic stroke thought to be paradoxical embolism. Key kept (not a book error);
  the story and the explanation teach both. The owner may prefer key A.
- 315 (AVSD results): the book's option D reads "Closing the zone of apposition is associated with early reoperation",
  the opposite of what its key means; shown corrected ("Leaving ... open"), with x:key-corrected and a note.
- **Keys corrected: 321** (tetralogy's essential feature: the book says D, aortic override; corrected to A, anterior
  deviation of the infundibular septum, from which override, VSD, outflow obstruction and RVH follow) and **322**
  (not a treatment for a cyanotic tetralogy neonate: the book says E, ductal stenting, which the book itself accepts in
  chapter 62 / lesson 291; corrected to D, balloon atrial septostomy, which does nothing for tetralogy). Both with
  x:key-corrected and a note; the owner may reverse them.

**Update (2026-11-21, ~15:45 UTC, a new session): JOHNS HOPKINS 2016: 82 LESSONS PUBLISHED.**
- The owner had uploaded 82 JH pictures (11:06-11:52 UTC; the handoff below missed them). All 82 are published
  (`publish.py --complete-only`): 1-100 except the 18 still without a picture: **11, 14, 23, 26, 31, 36, 38, 54, 59,
  64, 65, 76, 80, 81, 90, 92, 98, 99**. 101-150: no picture yet. Prompts for all 73 missing pictures (those 18,
  JH 101-150, MedCosmos 111/123/125/128/149) were re-sent: `drafts/prompts-missing-2026-11-21.txt` (since replaced by
  the corrected `drafts/prompts-missing-2026-11-22.txt`).
- Every grid, spots drawing and circle drawing was looked at (by this agent alone; the owner asked for no subagents,
  so the skill's second-agent check was not done). Spots, marks, notes: `drafts/johns-hopkins-2016/pictures-2026-11-21/`
  (also `work/johns-hopkins-2016/pictures-2026-11-21/` on `content`). Picture-against-story differences are in
  `notes.txt` and were left as they are (the owner decides). The one worth a redraw: **63** (the green acid seems to
  pour down into the pot instead of splashing up out of it).
- Voices: JH 1-150 and MedCosmos 111, 123, 125, 128, 149 were recorded again in this container (14:06-14:48 UTC).
  `voice.py check` of JH 1-100: 1,459 sentences, 3 flagged, all three false alarms (each clip transcribed alone:
  49 S11 and 80 S11 are short quotations, 66 E2 says "mm Hg" as "millimetres of mercury"). Checks of 101-150 (764
  sentences, 5 flagged) and of the five MedCosmos lessons (80 sentences, 1 flagged): every flagged clip was heard whole
  when transcribed alone, so all recordings passed (details in `pictures-2026-11-21/notes.txt`).
  **The audio of every unpublished lesson exists only in this container**: if it is lost, rebuild and `voice.py make`
  again as below (same voice files, same result).
- Lesson 38's `keywords:` line was refused by the symbol check (the oesophagus symbol came after its prompt was sent).
  Its term now reads `trachea (... the prompt was sent before the oesophagus symbol existed)`; the scene is unchanged.
- The keyword terms reworded by the symbol sessions (#71, #72) are now also in the `content` branch's work copies
  (published 2026-11-21 evening), so `content` and `drafts/` agree again.
- Restart note: `voice.py make` rewrites a whole chapter, and checks are slow (about 5 minutes per 10 lessons), so
  record every batch first and check afterwards; `batch.py pictures/spots/marks` only rewrite the chapters they change.

**100 more symbols, for heart surgery (2026-11-21, night, same session):** the owner asked for "100 you think missing
and important for heart surgery". `content/symbols.json` now holds 345 approved. Chosen from the heart chapters still
to come (Johns Hopkins 151-422, MedCosmos) and the cardiac surgery syllabus: physiology (Starling, afterload, Laplace,
output), bypass (cannons, X-tongs, rolling pin, spinning cone, air embolism, octopus off-pump), clotting (ACT magician,
protamine tamer, ant jockey, clogs, leech), valve repair (Uncle Sam = SAM, bow tie, carpenter, scallops), aorta
(blood blister, pothole, elephant trunk, porcelain), rhythm (ballerina = torsades, two drummers = CRT, island = PVI),
congenital (Saint George, key ring, treasure map, porthole, mirror, jester = lusoria, the Count = LeCompte) and more.
- Kept the earlier drawings where they existed (Johns Hopkins: spinning cone, fans turning off-pump, bellows, white
  tiles, side lid; MedCosmos: city gates, compliments, drum skin, submarine, third lobby, two orcas closing a ring,
  scimitar, blue wand, lion's den, numbing needle, gold-medal crab).
- Families added (drawing unchanged): echo + TEE share the bat; rheumatic + viridans are the strep family (scarlet vs
  green beads); nitroglycerin + inhaled nitric oxide are the nitro family.
- 2 more old MedCosmos keyword terms marked "drawn before the symbol existed" (104 afterload, 145 low cardiac output);
  prompts unchanged; `symbols.py check` passes on all 31 draft batches.
- `tools/content/symbols.py`: term and anchor patterns are now compiled once (with 3,000+ terms the check had become
  minutes long; now about a second). Same results (checked on a sample of real keywords).

**100 new recurring symbols (2026-11-21, evening, a new session, alone):** the owner asked for 100 new reusable
symbols, "better than the earlier ones, because they cannot be fixed later", built on sound-alikes joined logically
with the meaning, for fast memory with understanding. `content/symbols.json` now holds 245 approved (was 145).
- Chosen by evidence: every stem and option of the three masters (778 questions: Johns Hopkins, MedCosmos, Shahzad)
  was searched for concepts that recur and had no symbol, plus core vascular concepts for the planned vascular books.
- Where earlier pictures had already drawn a concept, the symbol keeps that drawing so old and new pictures join one
  memory: the knot (AV node), bananas (potassium), the bodyguard (ICD), nitro dynamite, the woodcutter (Norwood),
  the right spike of the crown (RCA), the post/pillar (papillary muscle), the orca's collar (annulus), valves pinched
  narrow (stenosis, now also turned to STONE), the horseshoe magnet, stereo, scales, podium, potion, violet rays,
  periscope, keyhole, fishnet, brass horn, ox in a treadmill wheel, bull balloon, milk pipe, jail cell, cracked egg,
  bees, the photographer, the hoarse horse, the lights going out (shock).
- Bare words that mean two things were kept out of the terms (dissection, leak, flutter, effusion of the pericardium,
  segmental resection, rib fractures, induction therapy, Chamberlain, extrapleural pneumonectomy, scimitar, cooling).
- Two existing symbols got a `family` only (drawing unchanged): atrial fibrillation (shares Pinocchio with the new
  ventricular fibrillation, moved into the engine room) and cardioplegia (shares bananas with potassium).
- 17 keyword terms in older drafts named a concept that now has a symbol but was drawn otherwise (prompts already
  sent). As with lesson 38, only the term on the left of `->` was reworded, with "(X, drawn before the X symbol
  existed)"; the prompt side is byte-for-byte the same. `symbols.py check` passes on all 31 draft batches.
  The `content` branch's own work copies of MedCosmos 0001-0020, 0101-0110 and 0121-0130 still carry the 4 old
  terms: rebuild those batches from `drafts/medcosmos-cardiac/`, not from the `content` copies.
- Readable list: `content/symbols.md` (all of them; 346 approved after the antibiotics pencil, 2026-11-21 night). New symbols are used from the next batch on (Johns Hopkins 151+).

1. **MedCosmos Cardiac (`medcosmos-cardiac`, 156 lessons): 151 published.** Lessons 111, 123, 125, 128, 149 are written
   (batches in `drafts/medcosmos-cardiac/`) but held back until their pictures arrive (prompts:
   `drafts/medcosmos-cardiac/prompts-missing.txt`). When they arrive: rebuild those batches, re-record them
   (`voice.py make --only ...`), set pictures, spots, marks, look at every drawing, publish `--complete-only`.
2. **Johns Hopkins 2016 (`johns-hopkins-2016`, 422 questions, One Piece style): 150 written, 82 published (see the update above).**
   - Lessons 1-150: scenes, stories (vowelled `voice.txt`), quotations, explanations all written, built and checked;
     everything is in `drafts/johns-hopkins-2016/batch-0001-0010` ... `batch-0141-0150` (batch.txt + voice.txt).
   - Picture prompts SENT to the owner: `prompts-jh-1-50.txt`, `prompts-jh-51-100.txt`, `prompts-jh-101-150.txt`.
     82 pictures arrived 2026-11-21 (see the update above). The owner saves them as `N.png` in their Drive folder
     `11gZ6LUEbDqbeyBc45sVLsKRQ6gpwLtdx` (the book's `imagesFolder`; private, so download with the Drive connector).
   - Recording: 1-120 recorded and voice-checked in the old container (51-100: only lesson 66 needed a fix, done); 121-150
     were recording when the conversation closed. **The recordings lived only in that container**: a new session must
     rebuild and re-record (below). Do not commit audio to main.
   - Next questions: lesson 151 = book question 31.1 (`python3 tools/content/batch.py questions johns-hopkins-2016 151 160
     --master <jsonl>`). The owner works in steps of 50 ("Next 50"), with the standard order: scenes + prompts first
     (send the combined prompts file at once), then stories, explanations, quotations, build, record, voice check.
   - The owner's wishes for this book: One Piece (Oda) style pictures; One Piece quotations, from memory but genuine,
     source named; "highest creativity, understanding and memory". Since 101: each story = a hook, a wrong try that
     fails, the answer acting, a payoff line naming the symbol; each explanation ends with a "Memory hook:" sentence.
   - Quotations: each line at most twice per book, at least 20 lessons apart (`quoteRepeats` in
     `content/books/johns-hopkins-2016.json`; `batch.py build` enforces it; `batch.py quotes johns-hopkins-2016` lists
     them). After 150, 70 lines are used twice (finished) and only the 10 new lines of lessons 101-150 are left once
     (Sogeking, Usopp's island disease, Whitebeard to Teach, Binks' Sake, Oni Giri, Franky SUPER and "not crying",
     Gomu Gomu no Pistol, Luffy to Coby, Thunderbolt Tempo; usable again from lesson ~165): lessons 151+ need many
     NEW genuine lines.
   - Keys corrected: 61 (book D -> E). Keys kept with a note: 24, 28, 38, 78, 80, 88, 138, 139, 149.

**How to restart in a new container (JH):**

    tools/setup-env.sh   # only if an APK is needed; content work needs only python3 and ffmpeg
    python3 tools/content/publish.py --export .content-work        # published books + their work files
    # download the JH master with the Drive connector: file id 1JmU8REE6sMtOSk6Ty664l8Q9__jtRogW
    #   (john-hopkin-s-2016-450-q.jsonl), save it outside the repo, pass it as --master
    mkdir -p .content-work/work/johns-hopkins-2016 && cp -r drafts/johns-hopkins-2016/batch-* .content-work/work/johns-hopkins-2016/
    for b in .content-work/work/johns-hopkins-2016/batch-*/; do python3 tools/content/batch.py build $b/batch.txt --master <jsonl>; done
    python3 -m venv <venv> && <venv>/bin/pip install edge-tts faster-whisper
    <venv>/bin/python tools/content/voice.py make .content-work/work/johns-hopkins-2016/batch-0001-0010/voice.txt   # each batch
    <venv>/bin/python tools/content/voice.py check  ...same file...   # "LISTEN TO THIS ONE" = look; a short quote or
    #   "mmHg" read as "millimeters of mercury" often scores low while correct: cut the clip with ffmpeg and transcribe it
    #   alone (padded) before rewriting anything.

  Recording 150 lessons takes about 2.5 hours; run it detached (`setsid nohup script &`), because a background job
  is killed after 2 hours. `voice.py make` rewrites the whole chapter (`q0001-0100`, `q0101-0200`): never build or
  publish into a chapter while make runs on it. MedCosmos: same, with `drafts/medcosmos-cardiac/` and its master id in
  `content/books/medcosmos-cardiac.json`.

**When JH pictures arrive:** download them from the folder above into a scratch folder, `batch.py pictures <batch>`,
then `spots`, `marks`, look at every grid and every circle drawing yourself, write `notes.txt`, then publish with
`publish.py --complete-only` from a folder that links only `books/johns-hopkins-2016` and `work`. Save spots/marks/notes
to `drafts/johns-hopkins-2016/pictures-<date>/`, update this file, PR + merge to main.

**Standing rules from the owner (all still in force):** work alone (no subagents, no other sessions); no scheduled
tasks or automatic rounds unless the owner asks; correct an answer key only for a clear, undisputed error (`key:` +
`x:key-corrected` + `note:`); never commit book text outside `drafts/` work files; never upload to Drive; save to
GitHub as you go (PR + squash merge to main); explain plainly and send files directly. The old hourly task
trig_01CgSmtZZ33N4gFXAr9mtxZy no longer exists.

## START HERE (2026-11-19, night): automatic rounds every hour until the whole MedCosmos book (156) is done

- **Answer keys (the owner, 2026-11-19):** correct only a clear medical error in the book's key on which there is no
  disagreement; no complex medical review. In the batch: `key: C` (letters), the tag `x:key-corrected`, and a `note:`
  saying what the book's key was and why; `batch.py build` refuses a corrected key without both.
- **The owner's plan:** finish the whole MedCosmos Cardiac book (questions 1-156; first 1-100) with the highest accuracy, in automatic rounds, by
  this one agent **alone (no subagents, no other sessions; the owner said so twice)**. A scheduled task "YouTop:
  MedCosmos whole book (156), every hour" (trig_01CgSmtZZ33N4gFXAr9mtxZy) fires into session
  session_01TX4PEBKfzepCPexupsMsgY at minute 14 of every hour; its prompt lists the round. It also carries the
  work over a usage-limit pause: a firing during the pause fails, the next one resumes. Disable it with
  update_trigger (enabled=false) when all 156 lessons are published, or when the owner says stop.
- **One chapter holds lessons 1-100** (`q0001-0100`), another 101-156 (`q0101-0200`). `voice.py make` reads it when it starts and rewrites it when it
  ends: while it runs, never build, set pictures, spots or marks, or publish. Start make as a round's last step.
- **Unpublished work** lives in `.content-work/work/medcosmos-cardiac/batch-*/` (batch, voice, spots, marks) and is
  backed up on the work branch under `drafts/medcosmos-cardiac/` until it is published to `content`.
- **No automatic work (the owner, 2026-11-20):** do NOT create scheduled tasks or hourly rounds unless the owner
  asks for it in their own words. Work only when the owner asks.
- **Handover (2026-11-20, 13:30 UTC): the owner is closing this conversation.** Everything is on GitHub: main holds
  the tools, symbols and this file; `content` holds the 96 published lessons and every batch's work files under
  `work/medcosmos-cardiac/`; `drafts/medcosmos-cardiac/` on main holds the same files plus
  `prompts-missing.txt` / `image-prompts-missing.json` (the 41 pictures still wanted, prompts unchanged).
  To restart: `python3 tools/content/publish.py --export .content-work` rebuilds the scratch folder (media are on
  `content`); download the master `.jsonl` from Drive (id in `content/books/medcosmos-cardiac.json`); make a venv with
  edge-tts and faster-whisper for `voice.py`. Pictures still wanted: 1, 10, 16, 21, 25, 31, 38, 45, 60, 65, 76,
  81-110 (86-96, 99, 102, 103 never had one). The hourly scheduled task trig_01CgSmtZZ33N4gFXAr9mtxZy fires into
  THIS session; a new session should disable it (update_trigger enabled=false) and create its own if wanted.
- **NEW BOOK (2026-11-21): Johns Hopkins 2016 (Cardiothoracic Surgery Board Review), 422 questions** — the owner's
  folder "13 JOHN HOPKIN'S (2016) 450 Q" (`11gZ6LUEbDqbeyBc45sVLsKRQ6gpwLtdx`; master `.jsonl` id in
  `content/books/johns-hopkins-2016.json`). The book numbers questions by chapter ("47.3"); `batch.py` now numbers such a
  file 1-422 in file order and shows the book's own number in the quiz source (`ref`). The owner asked: first 50 lessons,
  "great creativity", **One Piece style pictures and One Piece quotations** (stories in the Straw Hats' world, Chopper the
  healer). The pictures go into that same Drive folder (`imagesFolder`), named 1.png ... 50.png.
  - Lessons 1-50 (book 1.1-10.5, thoracic): tables, scenes and prompts written and SENT (`drafts/johns-hopkins-2016/`,
    `prompts-jh-1-50.txt`). New audited symbols: metastasis (baby crabs; lung cancer = the existing crab), CT (a cat
    slicing a loaf), PET (a glowing puppy), lymph node stations (numbered railway stations), trachea (a ribbed hose that
    forks), tuberculosis (a holed tuba oozing cheese). Keys kept with a note: 28 (sulfur granules are classically
    actinomycosis), 38 (repair usually waits until the patient is off the ventilator), 24 (the book's 30 percent).
  - Stories (vowelled `voice.txt`), One Piece quotations (from memory; sources named per lesson) and explanations
    for 1-50 written and built; 1-10 recorded; 11-50 recording (2026-11-21). NEXT: voice check, then the pictures.
  - Lessons 51-100 (book 11.1-20.5: transplant, oesophagus, mediastinum, chest wall, pleura): scenes and prompts written and
    SENT (`prompts-jh-51-100.txt`). New audited symbols: oesophagus (a pink sofa slide), stomach (a copper cooking pot),
    LES (a drawstring), reflux (acid soup splashing up), Barrett (barrel staves), achalasia (a chalice in the drawstring),
    fundoplication (the pot's rim as a scarf), thymus (thyme), pectus excavatum (an excavator). Key CORRECTED: 61 (book D,
    now E: about half have other anomalies, and CHARGE includes heart defects). Keys kept with a note: 78, 80, 88.
  - Lessons 51-100: stories, explanations and quotations written and built; recording (2026-11-21). The owner chose
    (2026-11-21) that One Piece quotations may repeat: each line at most twice in a book, at least 20 lessons apart
    (`quoteRepeats` in the book's json; `batch.py build` enforces it). Lessons 71-100 reuse lines from 1-80.
    Lesson 5's line S7 was misheard by the voice check; it was rewritten and re-recorded.
  - Lessons 101-150 (book 21.1-30.5: pleura, diaphragm, heart physiology, bypass machine, cardioplegia, care after heart
    surgery, CABG, off-pump CABG, redo CABG, carotid disease): scenes and prompts written and SENT
    (`prompts-jh-101-150.txt`, `drafts/johns-hopkins-2016/batch-0101-0110` ... `0141-0150`). The owner asked for more work
    on memory and stories. New audited symbols: carotid (a carrot pipe up to the head lantern), amiodarone (ammo),
    diaphragm (a deck / trampoline), hiatal hernia (a widened hole in the deck), hibernating myocardium (a sleeping bear),
    mesothelioma (a rind). Keys kept with a note: 138 (full-dose heparin; many centres use less off-pump), 139 (routine
    shunts; many use them selectively), 149 (NASCET's absolute reduction was about 17 percent).
  - Lessons 101-150: stories (each: a hook, a wrong try that fails, the answer acting, a payoff line naming the symbol),
    explanations (each now ends with a "Memory hook:" sentence) and quotations written and built (chapter q0101-0200).
    41 lines reused once (each line now used at most twice in the book) plus new genuine lines: Franky "I'm not crying!"
    and "SUPER this week!", Usopp's "can't-go-on-this-island disease" and Sogeking, Zoro's Oni Giri, Luffy to Coby,
    Whitebeard to Teach, Gomu Gomu no Pistol, Nami's Thunderbolt Tempo, Brook's Binks' Sake. Recording 101-150 queued
    after 51-100 (2026-11-21). No JH picture has arrived yet.
  - **Restart warning (fixed 2026-11-21):** `batch.py build` for a NEW book used to run `publish.py --export` into
    `.content-work`, which overwrote the other books' unpublished lessons with their published copies (it wiped
    MedCosmos 111, 123, 125, 128, 149; they were rebuilt from their batches and their voices re-timed from the cache).
    It now exports only into an empty folder.
- **2026-11-21, morning: 151 of 156 lessons PUBLISHED.** 45 of the 50 wanted pictures arrived (05:26-05:29 UTC):
  1 and 104 (`--replace b`), 91, 93, and 112-156 except the five below. Every grid, every spots drawing and every
  circle drawing was looked at (by this agent alone; the owner asked for no subagents, so the skill's second-agent
  check was not done). Work files: `work/medcosmos-cardiac/pictures-2026-11-21/` (spots, marks, notes), also in
  `drafts/medcosmos-cardiac/pictures-2026-11-21/`. **Pictures still wanted: 111, 123, 125, 128, 149**
  (`drafts/medcosmos-cardiac/prompts-missing.txt`); those five lessons are written and recorded, held back until their
  picture comes. Found when looking (left; the owner decides), in `notes.txt`: 93 drummers seem to blow the trumpets;
  104 water seems to fall from the crown; 114 egg upright, not on its side; 118 the baby smiles; 122 the narrow trunk door
  is not visible; 127 the rosette hides the narrow mouth; 130 the surgeon carrying the trident is not painted; 142 the
  pill man has no crown; 155 the wolf holds the blowtorch and the knot sits inside the tunnel; 156 the goalkeeper is
  not painted.
- **2026-11-20, evening (a new session, alone): 108 lessons PUBLISHED.** 37 of the 41 wanted pictures arrived
  (14:08-14:11 UTC) and are published with new spots and marks, every grid and every circle drawing looked at:
  redrawn 10, 16, 21, 25, 31, 38, 45, 60, 65, 76, 81-85, 97, 98, 100, 101, 105-110 (`--replace b`), and the first
  pictures of 86-90, 92, 94-96, 99, 102, 103. Those 14 lessons were never published, so their audio was not on
  `content`: they were rebuilt from their batches and their voices made again (`voice.py make --only ...`;
  `voice.py check`: every sentence heard). Work files: `work/medcosmos-cardiac/pictures-2026-11-20/`
  (spots, marks, notes). **Pictures still wanted: 1, 91, 93, 104** (`drafts/medcosmos-cardiac/prompts-missing.txt`);
  91 and 93 are written and recorded but held back until their picture comes.
  - Found when looking (left as published; the owner decides): 25 lacks the "brick wall with a hole" block (VSD), the
    big 4 fills that block; 105 lacks the snapped harp post (papillary muscle rupture, one of the four answers);
    106 shows a woman (the story says a man) and the frozen leg is not the one the tube enters; 31's third hole is not
    visible; 84's thermometer looks like a cigarette.
  - Restart notes: the old `.content` worktree from an earlier session refused to update ("unrelated histories");
    delete `.content` and `git worktree prune`, then export. `publish.py --export` writes books only: copy
    `.content/work/medcosmos-cardiac` into `.content-work/work/` by hand.
  - Questions 111-120: tables, scenes and prompts written (no key corrected; 120 C "restrictive" at half-systemic RV
    pressure is the book's key, keep it with a note); prompts sent to the owner with those of 1, 91, 93, 104.
    Drafts in `drafts/medcosmos-cardiac/batch-0111-0120/`. Stories, Rumi lines (from memory: Book V guest house, Book I mirror hadith,
    lion that breaks itself, ten lamps, wine drunk on us, patience is the key, Book II names quarrel and hearing vs
    seeing, Book III 'not a single you', Book I mother of idols), explanations: written and built; recording.
  - Questions 121-130: tables, scenes and prompts written and sent (drafts `batch-0121-0130/`). Key of 130 kept
    on purpose: the book says gram-negative and fungal organisms; Staphylococcus aureus is in truth the commonest
    (a golden grape cluster in the picture, and a note); correcting it would leave no right option.
    Stories, Rumi lines (Book I opening: raw and ripe, burst your chains, lip of my confidant, days gone,
    every night You free the spirits, reed companion, the pen split, tongue like stone and iron, reason like an ass
    in mud, parted from one who speaks your tongue) and explanations written (`batch-0121-0130/`), not yet built.
  - Questions 131-140: tables, scenes and prompts written and sent (`batch-0131-0140/`). 136's key is kept with a
    note (the book says tPA is no better than streptokinase; GUSTO found it slightly better).
    Stories of 131-140 written (Rumi: endure the lancet, lion of God, lion without tail, bird without wings,
    the Beloved is all, listen to this tale, the Greeks polished their breasts, imitation, the fool's love is the
    bear's, love makes the sea boil).
  - Questions 141-156: tables, scenes and prompts written and sent (`batch-0141-0150/`, `batch-0151-0156/`). 156's
    option D corrected (`option: D = ...`, x:key-corrected): the book says class 3 drugs "inhibit potassium influx";
    they block the outward potassium current. ALL 156 PROMPTS ARE NOW WITH THE OWNER.
  - ALL 156 QUESTIONS ARE WRITTEN (2026-11-20, night). Stories of 141-156 with Rumi lines (Book I: "they did
    not say 'if God wills'", love's green garden, only the senseless is confidant, effort and medicine are real, before
    and behind, I am a mountain, I strike the sword for God, since they cut me from the reed-bed, love is the soul of
    Sinai, love wills this speech shown forth, ask God for courtesy; Book II: the Masnavi delayed till blood became
    milk, until your fortune bears a new child, love's religion is apart, the ruby without a seal; Book IV: the gardens
    are in the heart).
  - **ALL 156 ARE BUILT AND RECORDED (2026-11-20, night);** `voice.py check` heard every sentence of 111-156 (and the
    re-recorded stories of 112 and 120: 112's quotation is now the hadith "the believer is the mirror of the believer",
    120's S10 lead-in was lengthened). The audio of 111-156 exists only in the session's `.content-work` until it is
    published; if it is lost, rebuild the batches and run `voice.py make` again (same voice files, same result).
  - (Done 2026-11-21, see above.) Was: pictures 1, 91, 93, 104 and 111-156 from the owner. When they come: `batch.py pictures` (`--replace b`
    for published 1 and 104), spots, marks, look at every drawing, publish with `--complete-only`.
- **Where things stand (2026-11-20, 10:30 UTC):** texts and voices for 1-110 done. **96 lessons PUBLISHED** (complete
  only), published with `publish.py <scratchpad>/pub-mc --complete-only` (pub-mc links only `books/medcosmos-cardiac`
  and `work`).
  - **The owner is redrawing all pictures (2026-11-20)** with the same prompts and deleted the old ones from the Drive
    folder. New pictures are set with `batch.py pictures medcosmos-cardiac <folder> --replace b` (a published media name
    never changes), then NEW spots and marks go in each batch's `spots-v2.txt`/`marks-v2.txt` (round 2) or
    `spots-v3.txt`/`marks-v3.txt` (round 3). Redrawn: 2-9, 11-15, 17-20, 22-24, 26-30, 32-37, 39-44, 46-59, 61-64,
    66-75, 77-80. Still on the old pictures: 1, 10, 16, 21, 25, 31, 38, 45, 60, 65, 76, 81-85, 97, 98, 100, 101,
    104-110. 38 and 45 were uploaded as copies of 49; two files named 52 came, the clearer one was used.
  - Never had a picture: 86-96, 99, 102, 103.
  - NEXT writing: 111-156 (when fewer than 20 prompts wait).
  - New symbols must join two or three layers (sound, meaning, place); `symbols.py audit` rejects fewer.

## NEW BOOK (2026-11-19): MedCosmos Cardiac, 156 questions — New York City, quotations of Rumi

- **The owner's five picture rules (2026-11-19)** are now in the `youtop-lessons` skill ("The picture prompt is
  the most important step") and in `tools/content/batch.py` (`keywords:` field, prompt frame): interacting scene;
  abstract terms as concrete English sound-alike objects; answer signalled, decoration removed; memory palace for
  order; recurring symbols from `content/symbols.json`. The owner asked for an audit to approve symbols instead of
  them: `tools/content/symbols.py audit` (36 approved, 3 rejected on 2026-11-19: the Wall Street crash, the echo in
  the Whispering Gallery, Shahzad's split red weight); `batch.py` refuses prompts that draw a listed concept otherwise.
- Book facts: `content/books/medcosmos-cardiac.json` (id `medcosmos-cardiac`, lessons `medcos-q0001`…). The question
  file is a .jsonl in Drive (`03 MedCosmos Cardiac 156 Q`, file `1vymXJ2XpnuyoU5_twkwYxlQu0H2SOng4`); download it and
  pass it to `batch.py` as `--master` under its own name (`medcosmos-cardiac-156-q.jsonl`). Pictures go to "YouTop books/MedCosmos Cardiac/images" (`14D6AQoOofKzp8Z1jwMzGEqaOI5_GaGKm`, made 2026-11-19).
- **Questions 1-20 are written** (titles, tags, table, keywords, scene, story, Rumi quotation, explanation) in
  `work/medcosmos-cardiac/batch-0001-0020/batch.txt` on `content`, with `image-prompts-1-20.json`. The owner asked for
  these three things only: **no voice, not built, not published as lessons yet.** Quotations are from the Masnavi,
  translated from the Persian from memory; check them before recording.
- **Several right answers: done in app 2.5 (versionCode 16, 2026-11-19).** 83 of the 156 questions have several
  correct options (7 of the first 20: 7, 9, 10, 12, 18, 19, 20). The owner left the choice to the agent: the app now
  takes `answers` (tick every right option, then "Check"; right only when exactly those are ticked). `batch.py` reads
  the extraction `.jsonl` directly as `--master` and turns letter keys into `answers`. Question 82 has a matching
  key ("A-1. B-1,2 ...") and cannot be asked yet: `build` refuses it; decide later (rewrite as several questions?).

## START HERE (2026-11-17, night): automatic rounds of 20 lessons every two hours

- **The owner asked (2026-11-17, ~20:40 UTC):** every two hours make 20 new lessons with the highest accuracy
  and creativity, save the progress at the end of each round, and **do not stop until they say stop**. A
  scheduled task "YouTop: 20 new lessons every 2 hours" (trig_01TXiqB1Lo3S8bobTNg4WmKU) fires into session
  session_012MyNmqRZ5VoyLaDGc4zwec at minute 42 of every even hour UTC; its prompt lists the steps
  (catch up, pictures, 20 new lessons the standard way, save, message the owner). If the owner says stop,
  disable it with update_trigger (enabled=false).
- **Round 1 (2026-11-17, 20:40-23:00 UTC): lessons 106-125 published** with text and voice (work files
  `work/shahzad-2015/batch-0106-0115/`, `batch-0116-0125/`). Image prompts handed to the owner first.
  Two writer agents wrote the stories and explanations from my tables and scenes; a checker agent per ten
  found 0 errors and 11 warnings; fixed: tags of 119, story wording in 117, 120, 121, 123, explanation wording
  in 109, 111, 125, a word in 110. Left on purpose: characters who speak but are not painted (106, 107, 114,
  116). `voice.py check`: every sentence heard; the formulas of 110-112 were rewritten in words because the
  voice read "open parenthesis".
- **Pictures 21 and 22 arrived and are published** with spots and marks (`work/shahzad-2015/batch03/`).
- **Lessons 76-105 are complete** (pictures, spots, marks); see the git log of `content` and the work folders.
- **Round 2 (2026-11-17, 22:42 to about 01:30 UTC): lessons 126-145 published** with text and voice (work files
  `work/shahzad-2015/batch-0126-0135/`, `batch-0136-0145/`); figures of 138-140 published. Checkers found 3 errors,
  all fixed before the voice (verb vowels in 126 and 141, "ابنة الستّ والثلاثين" in 132) and 11 warnings, fixed:
  127, 132 (unnamed speakers now introduced), 133 explanation (the book's "enucleation" means resection; plexus
  invasion "uncommon"), 137 (a whole paw, not a claw), 141, 143, 145 (feeding, not drinking; the duct may heal,
  not "often"), names that began with a sukun. Left on purpose: 143's story is set in a hospital because its scene
  is. `voice.py check`: every sentence heard (two flags were digits and a clipped word).
- **Round 3 (2026-11-18, 00:43 to about 04:30 UTC, interrupted by the usage limit at about 01:10 and resumed at
  02:43): lessons 146-165 published** with text and voice (work files `batch-0146-0155/`, `batch-0156-0165/`);
  figures of 150, 154, 156 published. The tables and scenes were drafted by a designer agent this time and
  checked against the book's keys before the prompts were sent. Checkers: 1 error (164, Crimea mis-vowelled)
  and 8 warnings, all fixed before the voice: quotation lead-ins of 148 (cut before "I killed") and 149 ("come
  forth to me"), unattributed speech in 160, 161, 165, explanation of 154, 158 (the left main bronchus crosses in
  front) and 159 (why lymph node metastases is tempting). `voice.py check`: every sentence heard.
- **Round 4 (2026-11-18, 04:43 to about 07:15 UTC): lessons 166-185 published** with text and voice (work files
  `batch-0166-0175/`, `batch-0176-0185/`); figure of 173 published. Checkers: 1 error (172: "statins lower LDL more
  than any other class" removed) and 13 warnings; fixed: 170's unit, 172's candle that is not painted, 177 vowel,
  180 "2,3-DPG" read aloud, 182, 184, 185 Arabic. Left on purpose: quotations of 170, 172, 173 come from passages
  near earlier quotations of the same chapters (different sentences); 180's cynical line in a kind mouth; a few
  stories mention a voice that is not painted (166 Prokhor through the speaking tube). `voice.py check`: all heard.
- **Round 5 (2026-11-18, 06:42 to about 10:00 UTC): lessons 186-200 published, the last fifteen. All 200
  questions of the Shahzad book are now lessons with text and voice.** Work files `batch-0186-0195/`,
  `batch-0196-0200/` (no figures needed). Checkers: 0 errors, 6 warnings, all fixed before the voice: 196 (Masha
  now died last night and lies at home, so the quotation about a body carried out tomorrow fits), 197 (DOORS
  mortality "no significant difference", not which arm was lower), 190 and 195 (quotation lead-ins), 191 (an
  invented "stapled closure" sentence removed; Lavrenty now says "fruit of one field" before the quotation
  recalls it), 192 (salt "settled", not "peeled"). `voice.py check`: all heard; 196's whispered line was
  missed by the whole-sentence check but heard when checked alone.
- **Every lesson now has a recorded voice (2026-11-18, ~11:00 UTC); the phone voice is never used.** The owner
  asked "جميع الاصوات انت تصنعها احذف الالي" (all voices, you make them; remove the machine/phone voice). So
  lessons 1-40 got a story voice and an English explanation voice made by `voice.py`, **replacing the owner's own
  recordings of 1-10 and 31-40** (their files stay on `content` under the old names; the new ones are `-v2`).
  The story text was not rewritten: two agents only vowelled it (`work/shahzad-2015/voice-0001-0040/`), two
  checkers found 0 errors; the published text only gained the voice file's marks (shadda, tanwin fath) and, in
  ~55 sentences, a full stop or comma moved inside the closing ». Three speeches that the narrator read (2.10,
  13.9, 15.9) now have a character's voice and « ». `voice.py` now says symbols in English explanations as
  words (5-10, 4 x 3, =, /, +, parentheses). `voice.py check`: all heard (40.3 "A و B و C" is read letter by
  letter, poorly recognised). `batch.py status`: no lesson without story or explanation voice. The app's
  phone-voice fallback was NOT removed from the code (it now only plays if an audio file cannot be downloaded).
- **Next rounds: no new lessons (the book is finished; do not invent a new book).** Each round only checks the
  pictures folder and, for pictures that arrived, does pictures, spots and marks and publishes them.
- **2026-11-19: every picture that had arrived is published with spots and marks**, done alone in batches of
  about ten, each grid, spots drawing and marks drawing looked at before publishing (the owner asked: follow the
  quality rules, no extra agents). Work folders `work/shahzad-2015/pictures-0023-0030/` ... `pictures-0199-0200/`.
  Picture 60 is published as `shahzad-q0060-b.webp` (an interrupted run had left an empty `shahzad-q0060.webp`,
  which stays unchanged). For 198 the newest of three uploads was used.
- **Later on 2026-11-19: 69, 141, 147, 148, 150, 158, 168, 169, 179, 181, 193, 194, 197 arrived and are published**
  (`pictures-0069-0168/`, `pictures-0169-0197/`). **Lesson 40 has a new picture** (`shahzad-q0040-b.webp`,
  `pictures-0040-b/`): the owner found the three identical towers easy to forget, so a new prompt made them
  different and numbered (1 broad, road splitting in two = brachiocephalic; 2 tallest, road straight up = left
  carotid; 3 low and round, road sideways = left subclavian); the story was not changed.
- **Pictures still missing: 133, 154 only.** (Superseded list below kept for history.)
- Earlier list, pictures missing at midday 2026-11-19: 69, 133, 141, 147, 148, 150, 154, 158, 168, 169, 179, 181, 193, 194, 197.
  Those lessons show their book figure (if any) or no picture. When one arrives: `batch.py pictures`, spots,
  marks, look, publish (skill steps 4, 5, 7).
- Lesson learned this round: never run `voice.py make` and `batch.py build` on the same chapter at the same
  time; the second one to write the chapter file overwrites the other's changes.

## Lessons 46-75 (night of 2026-11-16 to 17) — done except pictures

The owner asked for "the next 30 lessons", with symbols and stories "creative to a very great degree",
then: finish their voices and everything they need, and **five hours after that message (it came at
about 21:40 UTC on 2026-11-16) start the following thirty (76-105)**, automatically, without mistakes.
A scheduled message fires in the session that did this work at 02:40 UTC on 2026-11-17.

- **Published, the standard way** (table first, prompts first): lessons 46-75, text complete (story,
  quotation, explanation, tags, question, figure of question 48). Work files on `content`:
  `work/shahzad-2015/batch-0046-0055/`, `batch-0056-0065/`, `batch-0066-0075/` (`batch.txt` with the
  tables, `voice.txt`, `image-prompts-*.json`).
- **Image prompts 46-75 were handed to the owner** as files (json and plain text) before the stories
  were written. **No picture 46-75 exists yet**; when they arrive: skill steps 4, 5 and 7 (look at each,
  spots, marks, second agent).
- **Voice: all of 46-75 is made, checked and published** (2026-11-17, about 03:30 UTC). `voice.py check`
  heard every sentence; its only flags were false alarms (the short quotation of 46, re-listened by
  itself and spoken in full; "mmHg" and "Ivor-Lewis lymphadenectomy" spelled differently by the
  recogniser). Nobody has heard the files: ask the owner how they sound.
- **A second agent checked each batch** (medicine, consistency, Arabic, quotations; it recognised all
  thirty quotations as genuine, from memory). Fixed from its findings, then voice remade: a wrong verb
  vowel (63 "نخرها", 48 "اعقد", 52 "ليسند"), story lines that contradicted the picture's scene or the
  numbers (52, 57, 61, 67, 69, 70, 74, 75), the translation of 53's quotation, explanation wording
  (46, 61, 65, 67, 68) and notes where the book differs from current teaching (55 Ghent criteria, 60
  seminoma treatment, 65 platelets in HIT, 68 option C). Left as they are, on purpose: characters who
  speak in a story but are not in the scene (a narrator's device; when the pictures come, the story
  follows the picture); 59's scene has the middle carter going down the back gully though the vein
  runs up (the prompt was already handed over; decide when the picture arrives); wrong options that
  the book itself does not discuss are not all explained.
- Because of the remake, the audio of 46-55 is published as `...-v2.m4a` (the first files stay on
  `content`, unused).
- Decisions taken without the owner (they were asleep): quotations are well-known lines from memory,
  as before (never checked against a printed Arabic translation); key notes were added where the
  book's key is debatable (47, 51, 65, 66, 68, 72) and 74 uses the corrected key D; question 38's
  kind of problem did not recur.

## Last task: circles in the question (app 2.2), done 2026-11-16, NOT YET SEEN BY THE OWNER ON THEIR PHONE

The owner asked for the picture's circles to be used in the question. Built as **2.2 (versionCode 13)**,
APK handed over on 2026-11-16, signed with the Drive key. Nobody has run it on a phone; wait for what
the owner says and for screenshots.

- **Question over the picture** (`QuizOverlay.kt`): the stem in a small translucent panel at the top
  (with "All circles", listen, close), the options small at the bottom, the picture free in between.
  After an answer the long explanation stays, small, in its own scrolling window (about six lines),
  with "Watch", "Next review" and "Next". Nothing moves on by itself after an answer any more
  (`autoAdvance` now only concerns lessons without a question).
- **Marks** (new content, optional): `Lesson.marks` = numbered circles `{spot, what, means}` (English);
  `Question.marks` = numbers shown while the question is asked, `Question.answerMarks` = numbers that
  appear once it is answered. Colours by number: `MarkColors` in `ui/Marks.kt`, same list in `batch.py`.
- **"All circles"**: button on the lesson's rail ("Circles") and in the question. Shows every numbered
  circle and an English table (# | in the picture | stands for; since 2.3 fixed under the picture,
  see below); tapping a row singles out its circle. It pauses the narration.
- **No lesson left unanswered** (`FeedScreen.kt`, `MainViewModel.reachable/holds/pass/heldBack`): the
  pager ends at the first lesson whose question is unanswered; a swipe there pulls the page a little,
  it springs back and the question opens. A lesson with several questions holds until the last is
  answered. Going back to earlier lessons, the library, and a lesson picked in the library stay free.
- Defaults used because the owner did not answer: a wrong answer comes back the same day as before;
  the question's circles show before the answer, the answer's after; "All circles" at any time.
- **Content**: lessons 1-20 and 31-40 have marks (5 to 8 each), written after looking at each picture;
  no story or explanation text was touched. Work files: `work/shahzad-2015/marks/` on `content`.
  Things a later builder may want to know: lesson 5's explanation says an extralobar sequestration
  "more often drains to systemic veins" while the book marks "venous return is usually systemic" as
  wrong (both are true: the usual, intralobar, type drains to pulmonary veins; text left as recorded);
  lesson 20's answer circle is the lodger at the window (nothing in the picture shows "distant
  metastases are rare"); lesson 36's answer circle is the cellar owner (normal coagulation is really
  all five cards); lesson 12's and 14's answers rest on the story more than on something visible.
- Seen only in the test pictures (`5-quiz`, `5b`, `5c`, `5d`, `5e`, `9a`, `9b`), plus lessons 5 and 36
  seeded for a moment. Not checked: the table on a small or a very tall phone, the feel of the
  spring-back, Arabic phone layout of the question (the table itself is always left-to-right English).
- New lessons need marks too: `batch.py marks` (see the skill, step 5). Lessons 21-30 have none (no pictures).

### 2.3 and 2.4, same day: what the owner found on their phone in 2.2, fixed

The owner sent two screenshots of 2.2: the floating table covered half the picture while the top of
the screen stood empty; after an answer a long stem, five options and the explanation covered the
picture and its circles. They asked for: on "Circles" the picture goes up, the texts above it go, the
table sits **under** the picture, **fixed**, its rows scrolling. Built, APK handed over 2026-11-16:

- **Docked picture** (`SpotlightImage(docked = …)`, `DockShare` = 43 % of the height): with the
  table open, or once a question is answered, the picture moves up under the status bar and
  shrinks, whole, to sit above a fixed panel (`DockPanel` in `Marks.kt`). Nothing lies over it.
- The table is that panel (no longer dragged); its rows scroll. Opened from a question it replaces
  the question until closed.
- After an answer the panel holds: the stem as one line (tap = all of it), the right option, the
  wrong pick if any, the whole explanation (scrolls), and "Watch / Next review / Next" fixed at the
  bottom. The other options are not shown again.
- **2.4 (versionCode 15), same day:** the owner then said the question itself hides the picture
  when it appears. So the picture is docked for the whole question (`docked = showAll || showQuiz`,
  `DockShare` now 46 %): stem (three lines, "More" / "Less") and options are in the panel under it,
  then the answer. When the panel holds more than fits (a fifth long option, the rest of the
  explanation) a fade and a small arrow at its bottom say so. This replaces the owner's first
  wording "question at the top, options at the bottom, over the picture": do not go back to it.
- Lesson learned: the owner's phone shows long stems and bigger type than the starter book; look at
  real long lessons (1, 36) seeded for a moment before handing an APK over. Done for 2.3; still not
  run on a real phone.

## Standard way of making lessons — the owner said "make this the standard" (2026-11-16, night)

After seeing lessons 41-45 complete, the owner made their method the standard and added one rule:
**the agent gives the image prompts first** (`batch.py prompts`), so the owner makes the pictures
while the agent writes stories, explanations and voice. It is written in the skill ("The standard
order") and in `CLAUDE.md`. Next batch: questions 46 onwards. The owner has still not said how
the voices sound; ask when they have listened.

The same night the owner asked to **lower the risk of mistakes in future work — and to correct
nothing in what is published** (lesson 44's "two fingers" stays as it is). Added for new batches
only: `must:` in `batch.txt` (details the prompt repeats as exact), `voice.py check` (a local
speech recogniser listens to the audio and compares each sentence with its text and its time
window), and the skill's step 7 with every check, including a second agent that only looks for
errors. `voice.py check` was run, read-only, on lessons 41-45 (2026-11-16): every story and explanation
sentence was heard as written and inside its own time window (so the four narrators, the French
and Portuguese ones included, do read the Arabic, and the timings hold), **except one**: lesson 44,
story sentence 8, where the one-word shout "واحدة!" was not heard. It may be swallowed or garbled
in the audio; **left as it is** on the owner's word. If they complain about that sentence, make it
again with a longer shout. Lesson drawn (in the skill): a spoken part needs at least three words.

## Lessons 41-45 and the machine voice (2026-11-16, evening) — WAITING FOR THE OWNER'S EAR AND PICTURES

- The owner gave up recording ChatGPT's voice and asked for the best Arabic voice a session can
  make. Tried with their permission: **edge-tts** (Microsoft neural voices, free, no key, unofficial;
  it sends the text to Microsoft). They liked the multilingual voices ("like Brian") and asked for:
  **women narrators only**, varied; **characters' voices that fit the picture's characters**; and
  the voice **in step with the circles**, with no audible joins. Built as `tools/content/voice.py`
  with `content/voices.json` (see the skill, step 6): one audio file per track, parts made one by
  one, joined with chosen pauses, each sentence's start written as `t`.
- **Lessons 41-45 are published** this way (story: narrator + characters; explanation: one English
  voice), written "table first" (elements = facts as `#` lines in `batch.txt`). The owner made the pictures from `image-prompts-41-45.json` (see below). Work files: `work/shahzad-2015/batch-0041-0045/`.
- **Nobody has heard these files.** A session cannot listen. Not known: whether the vowelling is
  right everywhere, whether "old" voices (slower, lower pitch; the service has no aged voices)
  convince, whether the pauses feel natural, whether Vivienne and Thalita (French and Portuguese
  voices) read Arabic and are acceptable narrators. Ask the owner; change `voices.json` or the
  vowelled line and run `make` again (a remade file gets a `-v2` name).
- The five quotations are from memory of well-known lines (Notes from Underground twice, Crime and
  Punishment twice, The Idiot); **not checked against a printed Arabic translation**. The owner was
  told that no quotation in the library has been checked that way and that a verified quotation
  bank would fix it; they have not asked for it yet.
- Not done: the automatic check of the audio by speech recognition (planned, not built); voice for
  lessons 11-30 (phone voice) and the English explanations of 1-40; whether to replace the owner's
  own recordings of 1-10 and 31-40 (they did not say).
- **Pictures 41-45 arrived and are published** (2026-11-16) with spots and marks (6 to 8 each;
  `spots.txt`, `marks.txt` in the batch's work folder). All four match their stories; in 44 the
  clerk points one finger at the tinsmith where the story says he raises two fingers (left as is).
  Picture 41 arrived a little later and is published the same way (6 marks).
- Ideas discussed and not built, for quality at low cost: a fixed cast of characters per concept, a
  symbol dictionary (same fact, same symbol), a style sheet from sentences the owner likes, a cheap
  reviewing agent, a verified quotation bank. The owner listened and moved on to the voice.

## App

- **2.4 (versionCode 15)** is on `main` (see above); before it 2.3, 2.2 and 2.1 (versionCode 12), handed to the
  owner on 2026-11-16 (the third APK that day, after 1.9 and 2.0). A screenshot they sent later that day shows 2.0 or 2.1 running on
  their phone with a real lesson (buttons with names, "Home" at the top right).
- New in 2.1, asked for by the owner: **progress by topic across books.** On the Topics page every
  specialty and subtopic is a cover (a picture from the web, built into the app) with the same
  six-colour bar and numbers as a book (new, studied 1×, 2×, 3×, 4×, 5×+); the other tag groups are
  rows with the bar. The 34 covers are public domain or CC0 (sources in
  `app/src/main/assets/licenses/topic-covers.txt`), tinted per specialty by `tools/covers/process.py`.
  Wikimedia's search API answers "too many requests" from cloud sessions; `Special:FilePath/<name>?width=640`
  and the Openverse API (200 searches a day) work. The page was looked at with the three example
  lessons tagged for a moment; with the owner's real 40 lessons it was not seen.
  **The owner has not yet said what they think of 2.0 or 2.1.**
- New in 2.0, after the owner said of 1.9 "I find it hard to use" and asked for books studied one
  at a time in order "like Anki", and for each book's cover to show how many lessons were studied
  once, twice, three times…:
  - The app **opens on Home** with one "Start studying" button; closing the library plays the lesson.
  - **Each book is a card**: cover, a bar in six colours (new, studied 1×, 2×, 3×, 4×, 5×+) with the
    numbers under it, "Study this book" and "Lessons". The same bar is on the covers of the Books
    page and on a book's own page. With more than one book there is also "Study all books together".
  - Studying a book goes **in book order** ("weakest topics first" is now off unless switched on).
    A new choice of book or topics starts the feed on it at once (it used to finish the old lesson first).
  - Every button on a lesson has its name under it; the top-right button is "Home".
  - Fixed from a second review of 1.9: a review done on its due day but before the hour was
    scored as early (shorter gaps than deserved); a quick first answer on a lesson that was
    mid-learning before 1.9 could send it away for two weeks; a quiz shortened by a sync could
    not finish; the press effect moved only the label.
  With only one book published, "Study all
  books together" and switching between books were tested by code reading and unit tests only.
- New in 1.9, after the owner asked to find and fix errors, make spaced repetition "advanced and
  easy", make tags easy and beautiful, and make lesson-making cheaper:
  - **Smart scheduling** (default): the FSRS-4.5 memory model with one dial, "How well to remember"
    (85 / 90 / 94 %). Old progress is taken over at each lesson's next review. The classic rules are
    still there (Settings → Advanced timing → Smart scheduling off).
  - Learned lessons are due **by the day** (04:00 to 04:00), not at the minute they were studied;
    of the due ones the most overdue for its interval comes first; reviewing early earns
    proportionally less (a hard answer given early used to earn more than one given on time).
  - After the last answer the question shows **when the lesson comes back**. Home has a **Memory**
    card (chance of recall now) and lists lessons missed five times or more.
  - **Topics page rebuilt**: three specialty cards with their subtopics, the other tag groups as
    chips, the chosen tags on top with "Study N lessons". Every tag has an Arabic name (shown on
    a phone set to Arabic). Buttons and cards restyled.
  - Fixed: a recording could start by itself behind "question first" or the library, or restart
    behind a paused screen after dragging the seek bar; a sync that started before the phone's
    lessons were read could fall back to the old Drive copy; a question open during a sync could
    crash; a spot with radius 0 could crash; lessons are left out of Android's own backup so the
    learning history always fits in it.
  - `tools/content/batch.py`, `content/books/<book id>.json` and the `youtop-lessons` skill (see below).
- No builder has ever run the app on a real phone. The owner sends screenshots when something
  looks wrong.
- Not done on purpose, because they need a real phone to test: audio focus for the phone's voice,
  switching voice engine when the default one has no Arabic, and a daily reminder notification
  (offered to the owner on 2026-11-15; not asked for yet). The backup's file picker could not be
  tried either (no picker under Robolectric); what it writes and reads is tested.
- In lists, a lesson's small picture is the full picture when it is not yet stored on the phone
  (GitHub has no thumbnails). Fine for now; with thousands of lessons and "download for offline"
  switched off it would cost data. A fix would be small thumbnails written by `publish.py`.

## Content

- Book `shahzad-2015` (200 questions): lessons 41-45 see above. **Lessons 1-20 are published and complete** (Arabic story
  ending in a real Dostoevsky quotation, English explanation, question, tags, picture, spots).
  Chapter id `q0001-0100`, lesson ids `shahzad-q0001` … Never change them.
- **Lessons 31-40 are complete, with recorded story voice** (published 2026-11-15): pictures (the
  owner's, looked at one by one), spots (`work/shahzad-2015/batch04/spots-0031-0040.py`) and the
  owner's ChatGPT recording `story 31 to 40.m4a` (Drive id `1Hg1_2DkvFuTovD0qb9QCA4fjePBn2DR4`),
  cut into `media/shahzad-q0031-story-ar.m4a` … `q0040` with a start time `t` per segment. Scripts
  and alignment: `work/shahzad-2015/voice/` on `content` (`align.py`: character-level difflib
  match of faster-whisper words; `cut_and_set.py`; `edges.py` re-transcribes each file's first and
  last seconds as a check). Only one sentence start was not recognised (story 37, third
  sentence: it starts right after the previous one). **The timings were not checked by ear; the
  owner has not yet said whether they sound right.** The story text of 31-40 must still not
  change (it is what was recorded); if a picture ever disagrees, ask for a new picture.
- **Explanation voice for 31-40 requested** (2026-11-15): the owner asked for the English
  explanations of 31-40 as a reading file for ChatGPT. Sent them
  `work/shahzad-2015/voice/YouTop-explanations-31-40-for-voice.txt` (on `content`; titles
  "Explanation thirty-one" …, one sentence per line). From now on **the explanation text of 31-40
  must not change either.** When the recording arrives: align and cut as for the stories (language
  `en`), name the files `shahzad-q00NN-explanation-en.m4a`, set the explanation track's `audio` and
  each segment's `t` (the app plays `audio` on any track: `MainViewModel` → `Narrator.load`).
- **Lessons 21-30 are published without pictures and without spots.** Image prompts were handed
  to the owner (`work/shahzad-2015/batch03/image-prompts-21-30.json`); no pictures 21-30 had
  arrived by 2026-11-15. The owner chose to do 31-40 first.
- On 2026-11-15 the owner said of lessons 1-20: the stories are not eloquent Arabic and lack
  forceful language, the quotations should be stronger, the pictures should be better. Lessons
  21-30 were written to answer that (see "Style the owner asked for" in `docs/content-guide.md`).
  **They have not said in words whether 21-40 are what they wanted**, but they went on to make the pictures and the recording for 31-40, and they did not ask for 1-20
  to be rewritten. Rewriting the stories of 1-10 would also break their recorded narration.
- Published on `content`: `catalog.json` → `books/shahzad-2015/book-<hash>.json` →
  `chapters/q0001-0100-<hash>.json`, with 20 pictures, the figure of question 10 and twenty story
  recordings in `media/`. It was moved there from Drive unchanged except for the references.
- Recorded voice: the **story** of lessons 1-10 and 31-40 plays a recording the owner made from ChatGPT's
  voice (`media/shahzad-qNNNN-story-ar.m4a`, each segment has a start time `t`). The timings came
  from speech recognition and were never checked by ear by a builder; **the owner has not yet said
  whether they sound right.** Explanations and the stories of 11-30 use the phone's voice.
- Master questions (all 200, word for word), style and earlier work files are in Drive,
  "YouTop private/books/shahzad-2015" (`mcqs-*.json`, `work/README-work.txt`, `work/batch02-v2.py`,
  `work/spots-0011-0020.py`, `work/stories-v3.py`, `work/make_batch.py`). Read them with the Drive
  connector's download tool. New work files go under `work/` on `content`.
- The quotations already used are the last story segment of each published lesson (also listed
  in `status-5.txt` in "YouTop private"). Do not repeat them.
- The owner's original pictures: Drive, "YouTop books/Shahzad 2015/images"
  (`1Rh8ghw3oe5_5yYzaTvH5iFcpJQTnrRxZ`), named by question number, some without ".png".

## What a cloud session can and cannot reach (found 2026-11-15, second session)

- In some sessions the network policy **blocks `drive.google.com`, `drive.usercontent.google.com`
  and `huggingface.co`** (curl answers "CONNECT tunnel failed, 403"). Then the public-link `curl`
  recipes for Drive do not work at all. Only the owner can change that (the cloud environment's
  settings → Network access → allow those two Drive domains, or a broader level).
- The Drive connector still works there: `search_files` with `parentId = '<folder id>'` lists a
  folder, and `download_file_content` **saves a binary file (picture, audio) to disk** and prints
  its path, for private files too. So pictures (about 3 MB) never need the public link. Its limit
  is 10 MB per file: `story 31 to 40.m4a` (10,621,986 bytes) is refused. Recordings should be
  **under 10 MB each** (five stories per recording is about 5 MB) and can then sit in any Drive folder.
- Without Hugging Face, faster-whisper cannot fetch its model. A Whisper "small" model is
  reachable as a GitHub release: `pip install sherpa-onnx` and
  `https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2`
  (download checked; recognition with it not yet tried).
- 2026-11-15: after the owner changed the environment's network access, `curl` on
  `drive.usercontent.google.com` and `huggingface.co` worked (faster-whisper fetched "small"
  itself). `pip install` into the system Python was refused by the session's permission check;
  a virtualenv in the scratchpad worked. If Drive is blocked again, recordings under 10 MB can
  still be read with the connector.
- Still no pictures 21-30 in the images folder.

## How lessons are made since 2026-11-16

`tools/content/batch.py` with the `youtop-lessons` skill (`.claude/skills/youtop-lessons/SKILL.md`).
A session fills in one `batch.txt` and the tool does the rest. It was checked by rebuilding
lessons 31-40 from their published text: identical output, recordings and spots kept, and a changed
recorded story refused. `pictures` and `spots` were tried on a made-up picture only. **No real batch
has been made with it yet**: the first one (questions 41-50) is also its first real test.

## What the owner may ask next

- **The pictures of 21-30** (see above), then **questions 41-50** the same way. Per question: an
  image prompt (one JSON file `{"items":[{"info":"41. …"}]}` handed to the owner), an Arabic
  story, a real Dostoevsky quotation with its work, an English explanation, tags. Publish the
  lessons without pictures first; when the pictures arrive, look at each one, correct the story
  where the picture differs, set a spot per sentence and verify by drawing the circles.
- **Rewriting the stories and quotations of 1-20** in the new style, if they like 21-40.
- **More recorded voice.** What worked: give the owner a text file with reading instructions
  followed by the stories, one sentence per line; they have ChatGPT read it and screen-record with
  "media sounds" (about 170 MB for 12 minutes; they put it in Drive and send the link). Then:
  ffmpeg extracts the audio; faster-whisper ("small", language `ar`, `word_timestamps`; pass the
  audio as a 16 kHz float32 numpy array, its own decoder fails in cloud sessions) gives word times;
  match the recognised words to the story words (normalise Arabic: strip diacritics, unify
  alef/ya/ta marbuta; `difflib.SequenceMatcher`) to get each sentence's start; a sentence whose
  first words were not recognised starts right after the previous one ends; cut one
  loudness-normalised mono AAC file per lesson (drop ChatGPT's preamble and the spoken "story one"
  titles, keep the quotation's source) and write each sentence's start in milliseconds as the
  segment's `t`. ChatGPT ignores requests for pauses, so cutting on silence does not work. An
  audio-only recorder inside the app was discussed and not built.
- **Housekeeping, only if asked:** old catalogs, `book.json` and chapter versions, the webp and
  m4a copies and `permission-test*.txt` are still in Drive. Trashing them is a Drive write, so it
  shows the owner a prompt for each file. The Drive copy of the lessons is also what a phone still
  on 1.6 reads, so leave it until the owner has 1.7.

## The owner's rules, learned the hard way

- The picture is never zoomed or cropped; only a spotlight moves.
- The Arabic story is a real story (people, an event, a turn) with no medical explanation in it;
  all the science goes in the English explanation.
- Keep the answer keys the book prints, but note a debatable one in the explanation.
- No "Allow once" prompts: nothing is written to Drive.
