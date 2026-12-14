// YouTop animation player.
// Builds every scene of a storyboard as DOM, then one paused GSAP timeline in which each motion
// sits at the moment the voice says it (times come from timing.json, made by anim.py from the
// voice's own word timings). render.js moves the timeline frame by frame with window.seek(t).
(function () {
  "use strict";
  const D = window.DATA, B = D.board, T = D.timing;
  const ISSUES = [], KEYS = [];
  // The stage is 1080 wide. A film is checked at 1920 high; played on a taller phone it grows to fill the screen.
  let STAGE_H = 1920;
  // The room the film has. Some web views report no height at first: the window's is used then.
  const room = () => { const box = document.getElementById("stage").parentNode; return [box.clientWidth || window.innerWidth || 0, box.clientHeight || window.innerHeight || 0]; };
  if (D.audio) { const [w, h] = room(); if (w && h) STAGE_H = Math.round(Math.min(2400, Math.max(1920, 1080 * h / w))); document.documentElement.style.setProperty("--H", STAGE_H + "px"); }
  if (D.app) document.body.classList.add("app");
  // "look": "plate" in a storyboard chooses the pale anatomy-plate look; its colours come from style.css.
  const LOOK = /^[a-z]+$/.test(B.look || "") ? B.look : "";
  if (LOOK) document.documentElement.classList.add("look-" + LOOK);
  const CSSV = getComputedStyle(document.documentElement), cv = (n, d) => (CSSV.getPropertyValue(n) || "").trim() || d;
  const SCENE_H = STAGE_H - (D.app ? 260 : 480), SCENE_W = 936;
  const AMBER = cv("--amber", "#FFD166"), GOOD = cv("--good", "#4ADE80"), BAD = cv("--bad", "#F87171"), SKY = cv("--sky", "#7DD3FC"), INK = cv("--ink", "#0C0B0A");
  const FG = cv("--fg", "255, 255, 255"), AMBER_C = cv("--amber-c", "255, 209, 102"), MARK = cv("--mark", "#FFD166"), ON = cv("--on", "#0C0B0A");
  // Hatching for a cut face: fill="url(#hatch)" (also #hatch-accent) in a drawing.
  { const h = document.createElement("div"); h.style.cssText = "position:absolute;width:0;height:0;overflow:hidden";
    const pat = (id, col) => `<pattern id="${id}" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="14" stroke="${col}" stroke-width="3.2"/></pattern>`;
    h.innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0"><defs>${pat("hatch", "rgba(" + FG + ",.42)")}${pat("hatch-accent", "#E8472A")}</defs></svg>`; document.body.append(h); }
  const TONE = { amber: AMBER, hl: AMBER, good: GOOD, bad: BAD, sky: SKY };

  const $ = (s, r) => (r || document).querySelector(s);
  function el(tag, cls, html) { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function svg(tag, attrs) { const e = document.createElementNS("http://www.w3.org/2000/svg", tag); for (const k in attrs || {}) e.setAttribute(k, attrs[k]); return e; }
  const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  // **amber**, {+green+}, {-red-}
  const rich = s => esc(s).replace(/\*\*(.+?)\*\*/g, '<em class="hl">$1</em>').replace(/\{\+(.+?)\+\}/g, '<em class="good">$1</em>').replace(/\{-(.+?)-\}/g, '<em class="bad">$1</em>');
  const plain = s => String(s).replace(/\*\*|\{\+|\+\}|\{-|-\}/g, "");
  const ICON = {
    check: '<svg viewBox="0 0 24 24" fill="none" stroke="' + ON + '" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
    cross: '<svg viewBox="0 0 24 24" fill="none" stroke="' + ON + '" stroke-width="3.4" stroke-linecap="round"><path d="M6.5 6.5l11 11M17.5 6.5l-11 11"/></svg>',
    plus: '<svg viewBox="0 0 24 24" fill="none" stroke="' + MARK + '" stroke-width="2.6" stroke-linecap="round"><path d="M12 4v16M4 12h16"/></svg>',
    dot: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="5" fill="' + ON + '"/></svg>',
    alert: '<svg viewBox="0 0 24 24" fill="none" stroke="' + ON + '" stroke-width="3.2" stroke-linecap="round"><path d="M12 5v9M12 18.6v.2"/></svg>',
  };

  /** Wraps every word of an element in a span.w, keeping the <em> marks. */
  function splitWords(node) {
    const out = [];
    (function walk(n) {
      for (const c of [...n.childNodes]) {
        if (c.nodeType === 3) {
          const frag = document.createDocumentFragment();
          for (const part of c.textContent.split(/(\s+)/)) {
            if (!part) continue;
            if (/^\s+$/.test(part)) frag.append(document.createTextNode(" "));
            else { const w = el("span", "w"); w.textContent = part; frag.append(w); out.push(w); }
          }
          c.replaceWith(frag);
        } else if (c.nodeType === 1) walk(c);
      }
    })(node);
    return out;
  }

  for (const p of ["MotionPathPlugin", "MorphSVGPlugin", "DrawSVGPlugin"]) if (window[p]) gsap.registerPlugin(window[p]);
  const tl = gsap.timeline({ paused: true, defaults: { ease: "power3.out" } });
  const norm = w => w.toLowerCase().replace(/[^a-z0-9]/g, "");

  /** When the voice says a named cue; null when the scene has no such cue. */
  function cueTime(s, name, where) {
    if (name == null) return null;
    if (s.cues && s.cues[name] != null) return s.cues[name];
    ISSUES.push(`${where}: cue {${name}} is not in the scene's "say"`);
    return null;
  }
  /** Without a cue, things arrive with the sentences, in order. */
  function auto(s, i, n) {
    const st = s.sentences || [];
    if (n > 0 && st.length >= n) return st[Math.floor(i * st.length / n)].t0;
    return s.a0 + (s.a1 - s.a0) * (i / Math.max(n, 1)) * 0.9;
  }
  function when(s, item, i, n, where) {
    const c = cueTime(s, item && item.cue, where);
    return Math.max(s.start + 0.15, (c != null ? c : auto(s, i, n)) - 0.12);
  }
  /** The moment the voice first says a word (after `from`), for highlights that have no cue. */
  function wordTime(s, text, from) {
    const first = norm(String(text).trim().split(/\s+/)[0] || "");
    if (!first) return null;
    for (const w of s.words || []) if (w.t >= (from || 0) && norm(w.text.split(/\s+/)[0]) === first) return w.t;
    return null;
  }
  function draw(path, t, dur) {
    const L = path.getTotalLength();
    // hidden until its moment: a round line end would otherwise show as a dot before the line is drawn
    gsap.set(path, { strokeDasharray: L, strokeDashoffset: L, opacity: 0 });
    tl.set(path, { opacity: 1 }, t);
    tl.to(path, { strokeDashoffset: 0, duration: dur || 0.6, ease: "power2.inOut" }, t);
  }
  // The line above a scene. In the plate look a drawing or a book picture is a numbered figure, and the
  // plain scenes carry no line (the voice has already said "Additional info").
  let FIGN = 0;
  const addInfo = fig => LOOK === "plate" ? (fig ? "Fig. " + (++FIGN) : "") : "Additional info";
  function kicker(text, extra) {
    if (!text) { const k = el("div", "kicker none", "<span></span><span class=\"rule\"></span>"); k.style.display = "none"; return k; }
    const k = el("div", "kicker", `<span>${esc(text)}</span>${extra ? `<span class="n">${esc(extra)}</span>` : ""}<span class="rule"></span>`);
    return k;
  }
  function kickerIn(k, t) {
    tl.from(k.children[0], { autoAlpha: 0, x: -24, duration: 0.5 }, t);
    if (k.children.length > 2) tl.from(k.children[1], { autoAlpha: 0, duration: 0.5 }, t + 0.1);
    tl.from(k.lastChild, { scaleX: 0, duration: 0.9, ease: "power2.out" }, t + 0.1);
  }
  function titleIn(node, t) {
    const ws = splitWords(node);
    tl.from(ws, { autoAlpha: 0, y: 30, duration: 0.55, stagger: Math.min(0.05, 0.5 / Math.max(ws.length, 1)) }, t);
  }

  // ---------------------------------------------------------------- scenes

  const BUILD = {};
  let lastQuestion = null, lastOptions = null, lastRight = new Set();
  const LETTERS = "ABCDEFGH";
  const keyOf = s => plain(String(s)).toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();
  /** How surely a piece of text names option `o`: 3 the same words, 2 one holds the other, below that the share of its words found there. */
  function likeness(text, o) {
    const k = keyOf(text), ok = keyOf(o);
    if (!k || !ok) return 0;
    if (k === ok) return 3;
    if ((ok.length > 3 && k.includes(ok)) || (k.length > 3 && ok.includes(k))) return 2;
    const kw = k.split(" ").filter(w => w.length > 2), ow = new Set(ok.split(" "));
    const share = kw.length ? kw.filter(w => ow.has(w)).length / kw.length : 0;
    return share >= 0.6 ? share : 0;
  }
  /** Which wrong option each item of a "why not" list is about. Older films give the option's words, not its
      number: the option is found by those words, and where none is clearly meant the item carries a cross. */
  function optionsOf(items) {
    const opts = lastOptions || [], out = items.map(it => Number.isInteger(it.option) && it.option >= 0 && it.option < opts.length ? it.option : -1);
    const taken = new Set(out.filter(i => i >= 0));
    for (const strong of [true, false]) items.forEach((it, n) => {
      if (out[n] >= 0 || typeof it.option !== "string") return;
      let best = -1, top = 0, next = 0;
      opts.forEach((o, i) => {
        if (lastRight.has(i) || taken.has(i)) return;
        const v = likeness(it.option, o);
        if (v > top) { next = top; top = v; best = i; } else if (v > next) next = v;
      });
      if (best >= 0 && top > next && (strong ? top >= 2 : top > 0)) { out[n] = best; taken.add(best); }
    });
    return out;
  }
  /** A letter alone ("D.") says nothing on the screen: the option it stands for is shown with it. */
  const bareLetter = s => /^\(?[A-H]\)?[.:)]?$/i.test(plain(String(s == null ? "" : s)).trim());
  const rightText = (opts, right, mark) => [...right].sort((a, b) => a - b).filter(i => opts && opts[i] != null).map(i => (mark ? "**" + LETTERS[i] + ".** " : LETTERS[i] + ". ") + opts[i]).join(mark ? " " : "; ");

  BUILD.question = function (sc, s, root, inner) {
    root.classList.add("q");
    lastQuestion = sc;
    const k = kicker("Question"); inner.append(k);
    const q = el("div", "qtext", rich(sc.text)); inner.append(q);
    const ws = splitWords(q);
    const chips = (sc.facts || []).map(f => el("div", "chip", rich(typeof f === "string" ? f : f.text)));
    let facts = null;
    if (chips.length) { facts = el("div", "facts"); chips.forEach(c => facts.append(c)); inner.append(facts); }
    let ask = null;
    if (sc.ask) { ask = el("div", "ask", rich(sc.ask)); inner.append(ask); }
    root.append(el("div", "mark", "?"));
    return function () {
      kickerIn(k, s.start + 0.1);
      const span = Math.min((s.a1 - s.a0) * 0.5, ws.length * 0.075);
      const t0 = s.start + 0.3;
      tl.from(ws, { autoAlpha: 0, y: 24, duration: 0.5, stagger: span / Math.max(ws.length, 1) }, t0);
      tl.from($(".mark", root), { autoAlpha: 0, scale: 0.8, duration: 1.4, ease: "power2.out" }, s.start + 0.2);
      for (const em of q.querySelectorAll("em.hl")) {
        const firstW = ws.indexOf(em.querySelector(".w"));
        const shown = t0 + span * (firstW / Math.max(ws.length, 1)) + 0.45;
        const said = wordTime(s, em.textContent, s.a0);
        tl.to(em, { backgroundSize: "100% 100%", duration: 0.65, ease: "power2.out" }, Math.max(shown, said != null ? said - 0.05 : 0));
      }
      chips.forEach((c, i) => {
        const f = sc.facts[i], t = when(s, typeof f === "string" ? null : f, i, chips.length, "question fact");
        tl.from(c, { autoAlpha: 0, y: 26, scale: 0.9, duration: 0.5, ease: "back.out(1.6)" }, Math.max(t, t0 + span * 0.6 + i * 0.12));
      });
      if (ask) {
        const c = cueTime(s, sc.askCue || (s.cues && s.cues.ask != null ? "ask" : null), "question");
        const t = c != null ? c - 0.15 : s.a0 + (s.a1 - s.a0) * 0.72;
        tl.from(ask, { autoAlpha: 0, x: -30, duration: 0.6 }, t);
      }
      KEYS.push({ t: s.end - 0.45, label: "question" });
    };
  };

  BUILD.answer = function (sc, s, root, inner) {
    root.classList.add("a");
    lastOptions = sc.options;
    lastRight = new Set(Array.isArray(sc.correct) ? sc.correct : [sc.correct]);
    const statement = bareLetter(sc.statement) ? rightText(sc.options, lastRight, true) : sc.statement;
    const k = kicker("Answer"); inner.append(k);
    const mini = el("div", "qmini", esc(plain(lastQuestion ? (lastQuestion.ask ? lastQuestion.text + " " + lastQuestion.ask : lastQuestion.text) : ""))); inner.append(mini);
    const right = new Set(Array.isArray(sc.correct) ? sc.correct : [sc.correct]);
    const opts = el("div", "opts");
    const rows = sc.options.map((o, i) => {
      const r = el("div", "opt", `<div class="glow"></div><div class="badge"><span>${LETTERS[i]}</span></div><div class="otext">${rich(o)}</div>`);
      opts.append(r); return r;
    });
    inner.append(opts);
    const st = el("div", "statement", `<div class="sin"><div class="slabel"><span>Correct answer</span><i></i></div><div class="stext">${rich(statement)}</div></div>`);
    inner.append(st);
    const sws = splitWords($(".stext", st));
    gsap.set(st, { height: 0 });
    const wrong = rows.filter((r, i) => !right.has(i)), good = rows.filter((r, i) => right.has(i));
    const outer = r => r.offsetHeight + parseFloat(getComputedStyle(r).marginBottom);
    const measure = () => {
      const a = inner.offsetHeight;
      const b = a - wrong.reduce((n, r) => n + outer(r), 0) + $(".sin", st).offsetHeight;
      return Math.max(a, b);
    };
    const animate = function () {
      kickerIn(k, s.start + 0.1);
      tl.from(mini, { autoAlpha: 0, duration: 0.5 }, s.start + 0.15);
      tl.from(rows, { autoAlpha: 0, x: -44, duration: 0.5, stagger: 0.08 }, s.start + 0.3);
      const st0 = (s.sentences || [])[0];
      let tr = cueTime(s, "reveal", "answer"); if (tr == null) tr = st0 ? st0.t0 + (st0.t1 - st0.t0) * 0.5 : s.a0 + 1;
      tr = Math.max(tr - 0.1, s.start + 0.9);
      let ts = cueTime(s, "state", "answer"); if (ts == null) ts = Math.max(tr + 1.8, s.a0 + (s.a1 - s.a0) * 0.5);
      ts = Math.max(ts - 0.2, tr + 0.9);
      tl.to(wrong, { opacity: 0.3, duration: 0.5, ease: "power2.out" }, tr);
      for (const g of good) {
        tl.to(g, { borderColor: GOOD, duration: 0.4 }, tr);
        tl.to($(".glow", g), { opacity: 1, duration: 0.5 }, tr);
        tl.to($(".badge", g), { backgroundColor: GOOD, borderColor: GOOD, color: ON, duration: 0.35 }, tr);
        tl.fromTo(g, { scale: 1 }, { scale: 1.035, duration: 0.22, ease: "power2.out", yoyo: true, repeat: 1 }, tr);
      }
      const hs = wrong.map(r => r.offsetHeight);
      tl.to(wrong, { height: 0, paddingTop: 0, paddingBottom: 0, marginBottom: 0, borderWidth: 0, opacity: 0, duration: 0.65, ease: "power3.inOut" }, ts);
      tl.fromTo(st, { height: 0 }, { height: $(".sin", st).offsetHeight, duration: 0.65, ease: "power3.inOut" }, ts);
      tl.from($(".slabel", st), { autoAlpha: 0, duration: 0.4 }, ts + 0.35);
      tl.from($(".slabel i", st), { scaleX: 0, transformOrigin: "left center", duration: 0.8 }, ts + 0.4);
      tl.from(sws, { autoAlpha: 0, y: 34, duration: 0.6, stagger: Math.min(0.09, 0.9 / sws.length) }, ts + 0.4);
      void hs;
      KEYS.push({ t: Math.min(tr + 0.8, ts - 0.05), label: "answer: options, right one lit" });
      KEYS.push({ t: s.end - 0.45, label: "answer: statement" });
    };
    animate.measure = measure;
    return animate;
  };

  BUILD.divider = function (sc, s, root, inner) {
    root.classList.add("d");
    const plus = el("div", "plus", ICON.plus), small = el("div", "small", esc(sc.small || "Beyond the question"));
    const words = String(sc.title || "Additional info").split(" ");
    const big = el("div", "big", words.map((w, i) => i === words.length - 1 ? `<b>${esc(w)}</b>` : esc(w)).join(" "));
    const line = el("div", "line");
    inner.append(plus, small, big, line);
    const bw = splitWords(big);
    return function () {
      const t = s.start + 0.05;
      tl.from(plus, { autoAlpha: 0, scale: 0.3, rotation: -90, duration: 0.7, ease: "back.out(1.8)" }, t);
      tl.from(small, { autoAlpha: 0, letterSpacing: "0.7em", duration: 0.8 }, t + 0.1);
      tl.from(bw, { autoAlpha: 0, y: 70, duration: 0.7, stagger: 0.12 }, t + 0.15);
      tl.from(line, { scaleX: 0, duration: 0.9, ease: "power2.inOut" }, t + 0.35);
      tl.fromTo("#bg .g3", { opacity: 0 }, { opacity: 1, duration: 0.6, yoyo: true, repeat: 1, repeatDelay: Math.max(0.1, s.end - s.start - 1.4) }, t);
      KEYS.push({ t: s.end - 0.4, label: "divider" });
    };
  };

  BUILD.figure = function (sc, s, root, inner, n) {
    root.classList.add("f");
    const k = kicker(addInfo(true)); inner.append(k);
    let title = null;
    if (sc.title) { title = el("div", "title", rich(sc.title)); inner.append(title); }
    const wrap = el("div", "fwrap"), frame = el("div", "frame"), img = el("img"), shade = el("div", "shade");
    img.src = sc.image;
    frame.append(img, shade); wrap.append(frame);
    const over = el("div", "over"), art = svg("svg", { class: "over" }); over.append(art);
    wrap.append(over); inner.append(wrap);
    const marks = sc.marks || [];
    const notes = el("div", "notes"), noteEls = [];
    for (const m of marks) if (m.note) { const e = el("div", "note", rich(m.note)); notes.append(e); noteEls.push([m, e]); }
    if (sc.note) { const e = el("div", "note", rich(sc.note)); notes.prepend(e); noteEls.unshift([null, e]); }
    if (noteEls.length) inner.append(notes);
    const cite = el("div", "cite", esc(sc.cite || "")); inner.append(cite);
    // "draw": an animated drawing under the picture, moved by the same voice
    let under = null, underHost = null;
    if (sc.draw) { underHost = el("div", "dwrap under"); inner.append(underHost); under = drawing(sc.draw, underHost, null); }
    const base = sc.crop || { x: 0, y: 0, w: 1, h: 1 };
    let FW = 0, FH = 0;
    const measure = () => {
      if (noteEls.length) notes.style.height = Math.max(...noteEls.map(([, e]) => e.offsetHeight)) + "px";
      frame.style.width = frame.style.height = wrap.style.width = wrap.style.height = "0px";
      if (under) under.fit(0, 0);
      let avail = SCENE_H - inner.offsetHeight;
      if (under) avail -= under.fit(SCENE_W, avail * 0.5);
      const aspect = (img.naturalWidth * base.w) / (img.naturalHeight * base.h);
      FW = Math.min(SCENE_W, avail * aspect); FH = FW / aspect;
      if (FH < 380) ISSUES.push(`scene ${n} figure: the picture is only ${Math.round(FH)} px high; shorten the title or notes, or crop it`);
      for (const e of [frame, wrap, over]) { e.style.width = FW + "px"; e.style.height = FH + "px"; }
      art.setAttribute("width", FW); art.setAttribute("height", FH); art.setAttribute("viewBox", `0 0 ${FW} ${FH}`);
      place(base);
      return inner.offsetHeight;
    };
    const rectCss = v => ({ width: FW / v.w, height: FH / v.h, left: -v.x / v.w * FW, top: -v.y / v.h * FH });
    function place(v) { const c = rectCss(v); for (const p in c) img.style[p] = c[p] + "px"; }
    const animate = function () {
      kickerIn(k, s.start + 0.1);
      if (title) titleIn(title, s.start + 0.2);
      tl.from(wrap, { autoAlpha: 0, scale: 0.94, y: 40, duration: 0.8, ease: "power3.out" }, s.start + 0.3);
      tl.from(cite, { autoAlpha: 0, duration: 0.6 }, s.start + 0.7);
      let V = base;
      const map = (x, y) => [(x - V.x) / V.w * FW, (y - V.y) / V.h * FH];
      const scale = () => FW / V.w;       // image pixels per unit of normalised width
      // the pointer: one glowing dot that travels from mark to mark
      const ptr = svg("g", { opacity: 0 }), ripples = [0, 1].map(() => svg("circle", { r: 16, fill: "none", stroke: MARK, "stroke-width": 4, opacity: 0 }));
      ripples.forEach(r => ptr.append(r));
      ptr.append(svg("circle", { r: 26, fill: MARK, opacity: 0.28 }), svg("circle", { r: 13, fill: MARK, stroke: "#fff", "stroke-width": 4 }));
      let ptrAt = null;
      const spot = { x: 0.5, y: 0.5, r: 2, a: 0 };
      const paint = () => { const [px, py] = map(spot.x, spot.y), R = spot.r * scale(); shade.style.background = `radial-gradient(circle at ${px}px ${py}px, rgba(0,0,0,0) ${R}px, rgba(0,0,0,${spot.a}) ${R + 46}px)`; };
      // marks that share a moment arrive together and leave together
      const times = marks.map((m, i) => when(s, m, i, marks.length, `scene ${n} figure mark ${i + 1}`));
      const live = [], placed = [];
      let noteNow = null;
      if (sc.note) { noteNow = noteEls[0][1]; tl.fromTo(noteNow, { autoAlpha: 0, y: 16 }, { autoAlpha: 1, y: 0, duration: 0.5 }, s.start + 0.8); }
      marks.forEach((m, i) => {
        const t = times[i], col = TONE[m.tone] || MARK, nodes = [];
        const fresh = i === 0 || Math.abs(times[i] - times[i - 1]) > 0.05;
        if (fresh) { // older marks leave unless they asked to stay
          for (const l of live.splice(0)) if (!l.keep) tl.to(l.nodes, { autoAlpha: 0, duration: 0.35, ease: "power2.in" }, t - 0.1); else live.push(l);
          for (let j = placed.length - 1; j >= 0; j--) if (!placed[j].keep) placed.splice(j, 1);
        }
        let anchor = null, reach = 30;
        if (m.kind === "zoom") {
          const z = Math.max(1, m.scale || 1.8), w = base.w / z, h = base.h / z;
          const nv = { x: Math.min(Math.max(m.x - w / 2, base.x), base.x + base.w - w), y: Math.min(Math.max(m.y - h / 2, base.y), base.y + base.h - h), w, h };
          for (const l of live.splice(0)) tl.to(l.nodes, { autoAlpha: 0, duration: 0.3 }, t - 0.15);
          placed.length = 0;
          if (ptrAt) { tl.to(ptr, { opacity: 0, duration: 0.25 }, t - 0.15); ptrAt = null; }
          if (spot.a > 0) tl.to(spot, { a: 0, duration: 0.3, onUpdate: paint }, t - 0.15);
          tl.to(img, Object.assign(rectCss(nv), { duration: 1.1, ease: "power2.inOut" }), t);
          V = nv;
        } else if (m.kind === "spot") {
          const first = spot.a === 0;
          if (first) { spot.x = m.x; spot.y = m.y; spot.r = Math.max(V.w, V.h) * 1.2; }
          tl.to(spot, { x: m.x, y: m.y, r: m.r || 0.12, a: 0.62, duration: first ? 0.8 : 0.9, ease: "power2.inOut", onUpdate: paint }, t);
          spot.a = 0.62; spot.x = m.x; spot.y = m.y; spot.r = m.r || 0.12;
          anchor = map(m.x, m.y); reach = (m.r || 0.12) * scale() + 26;
        } else if (m.kind === "ring") {
          const [cx, cy] = map(m.x, m.y), r = (m.r || 0.06) * scale();
          const c = svg("circle", { cx, cy, r, fill: "none", stroke: col, "stroke-width": 6, "stroke-linecap": "round", transform: `rotate(-90 ${cx} ${cy})` });
          const halo = svg("circle", { cx, cy, r, fill: "none", stroke: col, "stroke-width": 6, opacity: 0 });
          art.append(halo, c); draw(c, t, 0.7);
          tl.fromTo(halo, { opacity: 0.7, attr: { r } }, { opacity: 0, attr: { r: r + 34 }, duration: 0.9, ease: "power2.out", immediateRender: false }, t + 0.55);
          nodes.push(c, halo); anchor = [cx, cy]; reach = r + 18;
        } else if (m.kind === "box") {
          const [x0, y0] = map(m.x, m.y), w = m.w * scale(), h = m.h * (FH / V.h);
          const b = svg("rect", { x: x0, y: y0, width: w, height: h, rx: 14, fill: "none", stroke: col, "stroke-width": 6, "stroke-linejoin": "round" });
          art.append(b); draw(b, t, 0.8);
          nodes.push(b); anchor = [x0 + w / 2, y0 + h / 2]; reach = Math.max(w, h) / 2 + 18;
          m._box = [x0, y0, w, h];
        } else if (m.kind === "arrow") {
          const [x1, y1] = map(m.x1, m.y1), [x2, y2] = map(m.x2, m.y2), a = Math.atan2(y2 - y1, x2 - x1);
          const line = svg("path", { d: `M${x1} ${y1} L${x2} ${y2}`, fill: "none", stroke: col, "stroke-width": 7, "stroke-linecap": "round" });
          const hd = 26, head = svg("path", { d: `M${x2 - hd * Math.cos(a - 0.5)} ${y2 - hd * Math.sin(a - 0.5)} L${x2} ${y2} L${x2 - hd * Math.cos(a + 0.5)} ${y2 - hd * Math.sin(a + 0.5)}`, fill: "none", stroke: col, "stroke-width": 7, "stroke-linecap": "round", "stroke-linejoin": "round" });
          art.append(line, head); draw(line, t, 0.6); tl.from(head, { opacity: 0, duration: 0.25 }, t + 0.5);
          nodes.push(line, head); anchor = [x1, y1]; reach = 20;
        } else if (m.kind === "trace" || m.kind === "area" || m.kind === "flow") {
          // a line drawn along a structure of the picture, a tinted region, or drops that travel along a course
          const pts = (Array.isArray(m.pts) ? m.pts : []).filter(p => Array.isArray(p) && p.length >= 2).map(p => map(+p[0], +p[1]));
          if (pts.length < 2) ISSUES.push(`scene ${n} figure mark ${i + 1}: "${m.kind}" needs "pts": [[x, y], ...], two points at least`);
          else {
            const d = smooth(pts, m.kind === "area");
            if (m.kind === "area") {
              const a = svg("path", { d, fill: col, "fill-opacity": 0.26, stroke: col, "stroke-width": 5, "stroke-linejoin": "round" });
              art.append(a); tl.fromTo(a, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.6, ease: "power2.out" }, t); nodes.push(a);
              const cx = pts.reduce((q, p) => q + p[0], 0) / pts.length, cy = pts.reduce((q, p) => q + p[1], 0) / pts.length;
              anchor = [cx, cy]; reach = Math.max(...pts.map(p => Math.hypot(p[0] - cx, p[1] - cy))) * 0.7 + 8;
            } else if (m.kind === "trace") {
              const casing = svg("path", { d, fill: "none", stroke: "#fff", "stroke-opacity": 0.9, "stroke-width": 14, "stroke-linecap": "round", "stroke-linejoin": "round" });
              const line = svg("path", { d, fill: "none", stroke: col, "stroke-width": 7, "stroke-linecap": "round", "stroke-linejoin": "round" });
              art.append(casing, line); draw(casing, t, m.dur || 1.2); draw(line, t, m.dur || 1.2); nodes.push(casing, line);
              anchor = pts[Math.floor(pts.length / 2)]; reach = 20;
            } else {
              const g = svg("g", {}), path = svg("path", { d, fill: "none", stroke: "none" }); g.append(path); art.append(g);
              const later = times.slice(i + 1).find(x => x - t > 0.05), u = m.until != null ? cueTime(s, m.until, `scene ${n} figure mark ${i + 1}`) : null;
              const t1 = u != null ? u : (m.keep || later == null ? s.end - 0.5 : later - 0.2), trip = m.dur || 1.5, count = m.count || 5;
              for (let j = 0; j < count; j++) {
                const c = svg("circle", { r: m.r || 11, fill: col, stroke: "#fff", "stroke-width": 3, opacity: 0 }); g.append(c);
                const t0 = t + j * trip / count, reps = Math.max(0, Math.floor((t1 - t0) / trip) - 1);
                if (t0 + trip > t1 + 0.01) continue;
                tl.to(c, { motionPath: { path, align: path, alignOrigin: [0.5, 0.5] }, duration: trip, ease: "none", repeat: reps }, t0);
                tl.to(c, { keyframes: { "0%": { opacity: 0 }, "15%": { opacity: 1 }, "80%": { opacity: 1 }, "100%": { opacity: 0 } }, duration: trip, ease: "none", repeat: reps }, t0);
              }
              nodes.push(g); anchor = pts[0]; reach = 22;
            }
          }
        } else { // pointer
          const [px, py] = map(m.x, m.y);
          if (!ptr.parentNode) art.append(ptr);
          if (!ptrAt) {
            const from = [px > FW / 2 ? FW + 70 : -70, Math.min(FH + 60, py + 260)];
            tl.fromTo(ptr, { x: from[0], y: from[1], opacity: 0 }, { x: px, y: py, opacity: 1, duration: 0.75, ease: "power3.out" }, t - 0.5);
          } else {
            tl.to(ptr, { x: px, duration: 0.7, ease: "power2.inOut" }, t - 0.5);
            tl.to(ptr, { y: py, duration: 0.7, ease: "sine.inOut" }, t - 0.5);
          }
          ripples.forEach((r, j) => tl.fromTo(r, { attr: { r: 16 }, opacity: 0.9 }, { attr: { r: 74 }, opacity: 0, duration: 1.0, ease: "power2.out", immediateRender: false }, t + 0.2 + j * 0.32));
          ptrAt = [px, py]; anchor = [px, py]; reach = 36;
        }
        if (m.label && anchor) {
          const lab = el("div", "flabel" + (m.tone && m.tone !== "amber" ? " " + m.tone : ""), rich(m.label)); over.append(lab);
          const lw = lab.offsetWidth, lh = lab.offsetHeight, padX = (SCENE_W - FW) / 2;
          const bounds = { x0: -padX, x1: FW + padX, y0: 6, y1: FH - 6 };
          const cands = { right: [anchor[0] + reach + 14, anchor[1] - lh / 2], left: [anchor[0] - reach - 14 - lw, anchor[1] - lh / 2], top: [anchor[0] - lw / 2, anchor[1] - reach - 14 - lh], bottom: [anchor[0] - lw / 2, anchor[1] + reach + 14] };
          const order = m.side ? [m.side] : (anchor[0] < FW / 2 ? ["right", "left"] : ["left", "right"]).concat(anchor[1] < FH / 2 ? ["bottom", "top"] : ["top", "bottom"]);
          const clamp = p => [Math.min(Math.max(p[0], bounds.x0), bounds.x1 - lw), Math.min(Math.max(p[1], bounds.y0), bounds.y1 - lh)];
          const bad = p => { const c = clamp(p); return Math.hypot(c[0] - p[0], c[1] - p[1]) + placed.reduce((sum, q) => sum + (c[0] < q.x + q.w + 8 && c[0] + lw + 8 > q.x && c[1] < q.y + q.h + 8 && c[1] + lh + 8 > q.y ? 400 : 0), 0); };
          let side = order[0]; for (const o of order) if (bad(cands[o]) < bad(cands[side]) - 1) side = o;
          const pos = clamp(cands[side]);
          if (bad(cands[side]) >= 400) ISSUES.push(`scene ${n} figure: label "${m.label}" covers another label; give one of them a "side"`);
          // do not let the label sit on the very thing it names
          const hit = pos[0] < anchor[0] + 8 && pos[0] + lw > anchor[0] - 8 && pos[1] < anchor[1] + 8 && pos[1] + lh > anchor[1] - 8;
          if (hit) ISSUES.push(`scene ${n} figure: label "${m.label}" covers its own target; choose a "side" or a shorter label`);
          gsap.set(lab, { x: pos[0], y: pos[1] });
          const edge = [Math.min(Math.max(anchor[0], pos[0]), pos[0] + lw), Math.min(Math.max(anchor[1], pos[1]), pos[1] + lh)];
          const dx = edge[0] - anchor[0], dy = edge[1] - anchor[1], dist = Math.hypot(dx, dy) || 1, r0 = Math.min(reach - 8, dist);
          if (dist > reach) {
            const lead = svg("path", { d: `M${anchor[0] + dx / dist * r0} ${anchor[1] + dy / dist * r0} L${edge[0]} ${edge[1]}`, stroke: col, "stroke-width": 3.5, fill: "none", "stroke-linecap": "round" });
            art.append(lead); draw(lead, t + 0.25, 0.35); nodes.push(lead);
          }
          const sx = side === "left" ? 24 : side === "right" ? -24 : 0, sy = side === "top" ? 20 : side === "bottom" ? -20 : 0;
          tl.fromTo(lab, { autoAlpha: 0, x: pos[0] + sx, y: pos[1] + sy, scale: 0.9 }, { autoAlpha: 1, x: pos[0], y: pos[1], scale: 1, duration: 0.5, ease: "back.out(1.5)" }, t + 0.3);
          nodes.push(lab); placed.push({ x: pos[0], y: pos[1], w: lw, h: lh, keep: !!m.keep });
        }
        if (nodes.length) live.push({ nodes, keep: !!m.keep });
        if (m.note) {
          const e = noteEls.find(([mm]) => mm === m)[1];
          if (noteNow) tl.to(noteNow, { autoAlpha: 0, y: -14, duration: 0.3, ease: "power2.in" }, t - 0.05);
          tl.fromTo(e, { autoAlpha: 0, y: 18 }, { autoAlpha: 1, y: 0, duration: 0.5 }, t + 0.25);
          noteNow = e;
        }
        const next = times.slice(i + 1).find(x => x - t > 0.05);
        KEYS.push({ t: Math.min(t + 1.5, (next != null ? next : s.end) - 0.35), label: `figure mark ${i + 1}: ${m.kind || "pointer"} ${m.label || ""}` });
      });
      if (!marks.length) KEYS.push({ t: s.end - 0.45, label: "figure" });
      if (under) { tl.from(underHost, { autoAlpha: 0, y: 30, duration: 0.7 }, s.start + 0.5); under.animate(s, `scene ${n} figure drawing`); }
    };
    animate.measure = measure; if (under) animate.prepare = () => under.autofit(s);
    return animate;
  };


  /** A smooth line through points (closed for a region). */
  function smooth(p, closed) {
    const n = p.length, f = v => v.toFixed(1);
    if (n < 3) return "M" + p.map(q => f(q[0]) + " " + f(q[1])).join(" L") + (closed ? " Z" : "");
    const at = i => closed ? p[(i + n) % n] : p[Math.max(0, Math.min(n - 1, i))];
    let d = `M${f(p[0][0])} ${f(p[0][1])}`;
    for (let i = 0; i < (closed ? n : n - 1); i++) {
      const a = at(i - 1), b = at(i), c = at(i + 1), e = at(i + 2);
      d += ` C${f(b[0] + (c[0] - a[0]) / 6)} ${f(b[1] + (c[1] - a[1]) / 6)} ${f(c[0] - (e[0] - b[0]) / 6)} ${f(c[1] - (e[1] - b[1]) / 6)} ${f(c[0])} ${f(c[1])}`;
    }
    return d + (closed ? " Z" : "");
  }

  // ---- animated drawings: an SVG whose parts appear, draw themselves, move and change as the voice speaks

  const SKIP = new Set(["defs", "mask", "clippath", "pattern", "marker", "symbol", "lineargradient", "radialgradient", "filter", "style", "title", "desc", "metadata"]);
  const LEAF = new Set(["path", "circle", "ellipse", "rect", "line", "polyline", "polygon", "text", "image", "use", "foreignobject"]);
  const unseen = c => !c || c === "none" || c === "transparent" || /,\s*0\)$/.test(c);
  const FITS = [];
  let FIGV = 0;
  /** The box, in the drawing's own units, of everything painted at this moment; or, given `only`, of those
      parts whether they are painted or not. */
  function paintedBox(art, only) {
    let inv; try { inv = art.getScreenCTM().inverse(); } catch (e) { return null; }
    let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
    const add = (n, cs, all) => {
      let b, m; try { b = n.getBBox(); m = inv.multiply(n.getScreenCTM()); } catch (e) { return; }
      const stroked = !unseen(cs.stroke) && parseFloat(cs.strokeOpacity) > 0.03 && parseFloat(cs.strokeWidth) > 0;
      if (!all) {
        const filled = !unseen(cs.fill) && parseFloat(cs.fillOpacity) > 0.03;
        if (!stroked && !filled && n.tagName.toLowerCase() !== "image") return;
        if (!b.width && !b.height) return;
      }
      // a line clipped to its own shape (the rim of a solid) paints nothing beyond that shape
      const p = stroked && (cs.clipPath || "none") === "none" ? parseFloat(cs.strokeWidth) / 2 : 0;
      for (const [px, py] of [[b.x - p, b.y - p], [b.x + b.width + p, b.y - p], [b.x - p, b.y + b.height + p], [b.x + b.width + p, b.y + b.height + p]]) {
        const X = m.a * px + m.c * py + m.e, Y = m.b * px + m.d * py + m.f;
        if (X < x0) x0 = X; if (X > x1) x1 = X; if (Y < y0) y0 = Y; if (Y > y1) y1 = Y;
      }
    };
    const walk = (n, o, all) => {
      const tag = n.tagName.toLowerCase();
      if (SKIP.has(tag) || n.classList.contains("yt-veil")) return;
      const cs = getComputedStyle(n);
      if (cs.display === "none") return;
      if (!all) { o *= parseFloat(cs.opacity); if (!(o > 0.04)) return; }
      if (LEAF.has(tag)) { if (all || cs.visibility !== "hidden") add(n, cs, all); return; }
      for (const c of n.children) walk(c, o, all);
    };
    if (only) for (const n of only) walk(n, 1, true); else walk(art, 1, false);
    return x1 > x0 || y1 > y0 ? [x0, y0, x1 - x0, y1 - y0] : null;
  }
  const join = (a, b) => !a ? b : !b ? a : [Math.min(a[0], b[0]), Math.min(a[1], b[1]), Math.max(a[0] + a[2], b[0] + b[2]) - Math.min(a[0], b[0]), Math.max(a[1] + a[3], b[1] + b[3]) - Math.min(a[1], b[1])];
  /** Everything a drawing shows from the first moment of its scene to the last: a copy of it is played, unseen,
      on a line of its own, and measured after every step. */
  function everShown(spec, s) {
    const host = el("div"); host.style.cssText = "position:absolute;left:-30000px;top:0;width:1000px;height:1000px;overflow:hidden;pointer-events:none";
    document.body.append(host);
    const line = gsap.timeline({ paused: true, defaults: { ease: "power3.out" } });
    let box = null;
    try {
      const d = drawing(spec, host, null, line, true), art = host.querySelector("svg");
      if (!art) return null;
      const r = d.animate(s, "");
      const times = [...new Set(r.times.map(t => Math.round(Math.max(s.start, Math.min(t, s.end)) * 20) / 20))].sort((x, y) => x - y);
      for (const t of times) { line.time(t, false); box = join(box, paintedBox(art)); }
      for (const p of r.paths) box = join(box, paintedBox(art, [p]));
    } finally { line.kill(); gsap.killTweensOf(host.querySelectorAll("*")); host.remove(); }
    return box;
  }
  /** The frame for a drawing that paints the box `b`, given the frame `v` its author wrote: a margin round the
      paint, never a sliver, never a detail blown up; null where the author's frame stays. A film made to the
      present standard ("std": 3) is framed freely, and checked as framed. An older film was checked in its
      author's frame: that frame only ever closes in, and only when nothing the film shows lies outside it, so
      no letter of an old film becomes smaller and nothing that hung over an edge hangs further. */
  function frameFor(b, v, free) {
    if (!b) return null;
    if (free ? (b[2] > v[2] * 1.6 || b[3] > v[3] * 1.6) : (b[0] < v[0] - 2 || b[1] < v[1] - 2 || b[0] + b[2] > v[0] + v[2] + 2 || b[1] + b[3] > v[1] + v[3] + 2)) return null;
    const m = Math.max(16, 0.035 * Math.max(b[2], b[3]));
    let x = b[0] - m, y = b[1] - m, w = b[2] + 2 * m, h = b[3] + 2 * m;
    const widen = W => { x -= (W - w) / 2; w = W; }, heighten = H => { y -= (H - h) / 2; h = H; };
    if (w < 0.55 * v[2]) widen(0.55 * v[2]);
    if (h < 0.4 * v[3]) heighten(0.4 * v[3]);
    if (w / h > 2.1) heighten(w / 2.1);
    if (!free) { const x1 = Math.min(x + w, v[0] + v[2]), y1 = Math.min(y + h, v[1] + v[3]); x = Math.max(x, v[0]); y = Math.max(y, v[1]); w = x1 - x; h = y1 - y; }
    const inside = x >= v[0] - 1 && y >= v[1] - 1 && x + w <= v[0] + v[2] + 1 && y + h <= v[1] + v[3] + 1;
    if (inside && w * h > 0.92 * v[2] * v[3]) return null;
    return [x, y, w, h].map(n => Math.round(n * 10) / 10);
  }
  const four = v => { const a = (Array.isArray(v) ? v : String(v == null ? "" : v).trim().split(/[\s,]+/)).map(Number); return a.length === 4 && a.every(isFinite) && a[2] > 0 && a[3] > 0 ? a : null; };

  /** Puts a drawing into `host` and returns {fit(maxW, maxH), autofit(s), animate(s, where)}. `line` is the
      timeline its motions go on (the film's own unless a copy is being measured: then `dry`). */
  function drawing(spec, host, noteBox, line, dry) {
    line = line || tl;
    host.innerHTML = spec.svg || "";
    const art = host.querySelector("svg");
    if (!art) { if (!dry) ISSUES.push("a drawing has no <svg>"); return { aspect: 1, fit() { return 0; }, autofit() {}, animate() { return { times: [], paths: [] }; } }; }
    art.classList.add("art");
    const vb0 = four(art.getAttribute("viewBox")) || [0, 0, 1000, 800];
    let vb = vb0.slice();
    art.setAttribute("viewBox", vb.join(" "));
    art.removeAttribute("width"); art.removeAttribute("height");
    const steps = spec.steps || [], notes = [];
    if (!dry && steps.some(st => st.do === "cam")) host.classList.add("cam");      // a drawing the camera moves over is cut at its frame
    for (const st of steps) if (st.note && noteBox) { const e = el("div", "note", rich(st.note)); noteBox.append(e); notes.push([st, e]); }
    const find = (sel, where) => { let r = []; try { r = [...art.querySelectorAll(sel)]; } catch (e) { /* bad selector */ } if (!r.length && !dry) ISSUES.push(`${where}: nothing in the drawing matches "${sel}"`); return r; };
    const cue = (s, name, where) => dry ? (name != null && s.cues && s.cues[name] != null ? s.cues[name] : null) : cueTime(s, name, where);
    return {
      get aspect() { return vb[2] / vb[3]; },
      fit(maxW, maxH) { const a = vb[2] / vb[3], w = Math.max(0, Math.min(maxW, maxH * a)); host.style.width = w + "px"; host.style.height = (w / a) + "px"; return w / a; },
      /** Frames the drawing on what it shows, so its subject fills the screen ("fit": false keeps the frame as
          written; "view": "x y w h" names one). Called once the typefaces are in, before anything is measured. */
      autofit(s) {
        if (dry) return;
        if (spec.fit === false) { FITS.push({ from: vb0, to: null, ms: 0 }); return; }
        const t0 = performance.now();
        let box = four(spec.view);
        if (!box) { try { box = frameFor(everShown(spec, s), vb0, (B.std || 0) >= 3); } catch (e) { box = null; } }
        if (box) { vb = box; art.setAttribute("viewBox", vb.join(" ")); }
        FITS.push({ from: vb0, to: box, ms: Math.round(performance.now() - t0) });
      },
      animate(s, where) {
        // whatever is first shown or drawn by a step starts out hidden
        const seen = new Set(), samples = [s.start + 0.45, s.end - 0.05], paths = [];
        steps.forEach((st, i) => { for (const e of st.target && st.do !== "cam" && st.do !== "spot" ? find(st.target, `${where} step ${i + 1}`) : []) { if (!seen.has(e) && (st.do === "show" || st.do === "draw")) gsap.set(e, { autoAlpha: 0 }); seen.add(e); } });
        for (const sel of spec.hidden || []) gsap.set(find(sel, where), { autoAlpha: 0 });
        // the spotlight: a veil of the page's colour over the drawing, with a soft hole over the part being spoken of
        let veil = null;
        if (!dry && steps.some(st => st.do === "spot")) {
          const id = "ytv" + (++FIGV), big = [vb[0] - vb[2], vb[1] - vb[3], vb[2] * 3, vb[3] * 3];
          veil = svg("g", { class: "yt-veil" });
          veil.innerHTML = `<defs><radialGradient id="${id}g"><stop offset="0.72" stop-color="#000"/><stop offset="1" stop-color="#fff"/></radialGradient>` +
            `<mask id="${id}" maskUnits="userSpaceOnUse" x="${big[0]}" y="${big[1]}" width="${big[2]}" height="${big[3]}"><rect x="${big[0]}" y="${big[1]}" width="${big[2]}" height="${big[3]}" fill="#fff"/><ellipse cx="${vb[0] + vb[2] / 2}" cy="${vb[1] + vb[3] / 2}" rx="${vb[2]}" ry="${vb[3]}" fill="url(#${id}g)"/></mask></defs>` +
            `<rect x="${big[0]}" y="${big[1]}" width="${big[2]}" height="${big[3]}" fill="${cv("--ink", "#0C0B0A")}" opacity="0" mask="url(#${id})"/>`;
          art.append(veil);
        }
        // labels keep their size on the screen while the camera is close: each shrinks about the point it names
        // (the dot of its leader), so the leader shortens and the words stay beside their part
        const labels = [];
        if (!dry && steps.some(st => st.do === "cam")) {
          const done = new Set(), mid = n => { const b = paintedBox(art, [n]); return b ? (b[0] + b[2] / 2) + " " + (b[1] + b[3] / 2) : null; };
          for (const lead of art.querySelectorAll("g > .lead")) {
            const g = lead.parentNode; if (done.has(g)) continue; done.add(g);
            const o = mid(g.querySelector(".dot") || lead);
            if (o) labels.push({ nodes: [...g.children], origin: o });
            for (const t of g.querySelectorAll("text")) done.add(t);
          }
          for (const t of art.querySelectorAll("text")) if (!done.has(t) && !t.closest("defs")) { const o = mid(t); if (o) labels.push({ nodes: [t], origin: o }); }
        }
        let last = s.start + 0.5, noteNow = null, spotOn = false;
        steps.forEach((st, i) => {
          const w = `${where} step ${i + 1}`;
          let t = last;
          if (st.cue != null) { const c = cue(s, st.cue, w); t = c != null ? Math.max(s.start + 0.2, c - 0.1) : last; last = t; }
          t += st.at || 0;
          const els = st.target ? find(st.target, w) : [], dur = st.dur, lag = (st.stagger || 0) * Math.max(0, els.length - 1);
          const untilOf = () => { const u = st.until != null ? cue(s, st.until, w) : null; return u != null ? u : s.end - 0.4; };
          samples.push(t);
          if (st.do === "show") {
            line.fromTo(els, { autoAlpha: 0, scale: st.pop ? 0.6 : 1, transformOrigin: "50% 50%" }, { autoAlpha: st.opacity != null ? st.opacity : 1, scale: 1, duration: dur || 0.5, stagger: st.stagger || 0, ease: st.pop ? "back.out(1.8)" : "power2.out" }, t);
            samples.push(t + (dur || 0.5) + lag + 0.02);
          } else if (st.do === "hide") {
            line.to(els, { autoAlpha: 0, duration: dur || 0.4, ease: "power2.in" }, t);
          } else if (st.do === "draw") {
            els.forEach((e, j) => {
              const L = e.getTotalLength ? e.getTotalLength() : 0, tt = t + j * (st.stagger || 0);
              if (!L) { line.fromTo(e, { autoAlpha: 0 }, { autoAlpha: 1, duration: dur || 0.5 }, tt); return; }
              const fill = getComputedStyle(e).fillOpacity;
              gsap.set(e, { strokeDasharray: L, strokeDashoffset: L, fillOpacity: 0 });
              line.set(e, { autoAlpha: 1 }, tt);
              line.to(e, { strokeDashoffset: 0, duration: dur || 0.8, ease: "power2.inOut" }, tt);
              line.to(e, { fillOpacity: fill, duration: 0.4 }, tt + (dur || 0.8) * 0.7);
              line.set(e, { strokeDasharray: "none" }, tt + (dur || 0.8) + 0.01);
            });
            samples.push(t + Math.max(dur || 0.8, (dur || 0.8) * 0.7 + 0.4) + lag + 0.05);
          } else if (st.do === "to") {
            const o = Object.assign({ duration: dur || 0.9, ease: st.ease || "power2.inOut" }, st.to || {});
            if (st.until != null || st.loop) {      // there and back, again and again, until the cue named in "until"
              let legs = Math.max(2, Math.floor((untilOf() - t) / o.duration)); if (st.yoyo !== false && legs % 2) legs -= 1;
              o.repeat = Math.max(1, legs - 1); o.yoyo = st.yoyo !== false;
            } else if (st.repeat) { o.repeat = st.repeat; o.yoyo = !!st.yoyo; }
            line.to(els, o, t);
            samples.push(t + o.duration + 0.02, t + o.duration * ((o.repeat || 0) + 1) + 0.02);
          } else if (st.do === "pulse") {
            line.fromTo(els, { scale: 1, transformOrigin: "50% 50%" }, { scale: st.scale || 1.18, duration: dur || 0.32, ease: "sine.inOut", yoyo: true, repeat: 2 * (st.times || 2) - 1, immediateRender: false }, t);
            samples.push(t + (dur || 0.32));
          } else if (st.do === "beat") {
            // a heart at work: a quick squeeze and a slower release, again and again, until the cue named in "until"
            const period = 60 / (st.bpm || 66), n = Math.max(1, Math.floor((untilOf() - t) / period));
            line.to(els, { keyframes: { "0%": { scale: 1 }, "24%": { scale: st.scale || 0.955 }, "100%": { scale: 1 }, easeEach: "sine.inOut" }, transformOrigin: st.origin || "50% 50%", duration: period, repeat: n - 1, ease: "none" }, t);
            samples.push(t + period * 0.24);
          } else if (st.do === "flow") {
            // small drops that travel along a path, again and again, until the cue named in "until"
            const path = find(st.path || st.target, w)[0];
            if (path) {
              const t1 = untilOf() - (st.until != null ? 0 : 0.1), trip = dur || 1.4, count = st.count || 6;
              paths.push(path);
              for (let j = 0; j < count; j++) {
                const c = svg("circle", { r: st.r || 9, fill: st.color || "#EF4444", opacity: 0 });
                if (st.ring) { c.setAttribute("stroke", st.ring); c.setAttribute("stroke-width", 2.5); }   // a bubble: a pale drop with an outline
                path.parentNode.insertBefore(c, path.nextSibling);
                const t0 = t + j * trip / count, reps = Math.max(0, Math.floor((t1 - t0) / trip) - 1);
                if (t0 + trip > t1 + 0.01) continue;
                line.to(c, { motionPath: { path, align: path, alignOrigin: [0.5, 0.5] }, duration: trip, ease: "none", repeat: reps }, t0);
                line.to(c, { keyframes: { "0%": { opacity: 0 }, "18%": { opacity: 1 }, "78%": { opacity: 1 }, "100%": { opacity: 0 } }, duration: trip, ease: "none", repeat: reps }, t0);
              }
            }
          } else if (st.do === "cam") {
            // the camera: the frame closes on a part ("target", with "pad" round it) or on a box ("view"), or, given neither, opens on the whole drawing again
            if (!dry) {
              let v = st.view != null ? four(st.view) : st.target ? paintedBox(art, els) : vb.slice();
              if (v && st.target && st.view == null) { const p = st.pad != null ? st.pad : 0.12 * Math.max(v[2], v[3]) + 24; v = [v[0] - p, v[1] - p, v[2] + 2 * p, v[3] + 2 * p]; }
              if (!v) ISSUES.push(`${w}: the camera has nowhere to go ("view": "x y w h", or a "target" that exists)`);
              else {
                const a = vb[2] / vb[3];      // the shape of the frame, so the view fills it
                if (v[2] / v[3] > a) { const h = v[2] / a; v[1] -= (h - v[3]) / 2; v[3] = h; } else { const ww = v[3] * a; v[0] -= (ww - v[2]) / 2; v[2] = ww; }
                if (v[2] >= vb[2]) v = vb.slice();
                else { v[0] = Math.min(Math.max(v[0], vb[0]), vb[0] + vb[2] - v[2]); v[1] = Math.min(Math.max(v[1], vb[1]), vb[1] + vb[3] - v[3]); }
                if (vb[2] / v[2] > 3.2) ISSUES.push(`${w}: the camera closes in ${(vb[2] / v[2]).toFixed(1)} times; lines and letters become huge beyond 3 (use a larger "pad" or "view")`);
                line.to(art, { attr: { viewBox: v.map(n => Math.round(n * 10) / 10).join(" ") }, duration: dur || 1.2, ease: st.ease || "power2.inOut" }, t);
                for (const L of labels) line.to(L.nodes, { scale: Math.min(1, (v[2] / vb[2]) * 1.15), svgOrigin: L.origin, duration: dur || 1.2, ease: st.ease || "power2.inOut" }, t);
                KEYS.push({ t: Math.min(t + (dur || 1.2) + 0.5, s.end - 0.4), label: `${where}: camera ${st.target || st.view || "back"}` });
              }
            }
          } else if (st.do === "spot") {
            // the spotlight: everything but one part dims; given no target, the light comes back everywhere
            if (!dry && veil) {
              const hole = veil.querySelector("ellipse"), shade = veil.lastChild, b = st.target ? paintedBox(art, els) : null;
              if (st.target && b) {
                const p = st.pad != null ? st.pad : 26, to = { cx: b[0] + b[2] / 2, cy: b[1] + b[3] / 2, rx: (b[2] / 2 + p) * 1.8, ry: (b[3] / 2 + p) * 1.8 };
                if (!spotOn) line.set(hole, { attr: to }, t); else line.to(hole, { attr: to, duration: dur || 0.8, ease: "power2.inOut" }, t);
                if (!spotOn) line.to(shade, { opacity: st.dim != null ? st.dim : 0.62, duration: dur || 0.6, ease: "power2.out" }, t);
                spotOn = true;
                KEYS.push({ t: Math.min(t + (dur || 0.8) + 0.4, s.end - 0.4), label: `${where}: spotlight ${st.target}` });
              } else { if (st.target) ISSUES.push(`${w}: nothing to light`); line.to(shade, { opacity: 0, duration: dur || 0.5, ease: "power2.in" }, t); spotOn = false; }
            }
          } else if (st.do === "note") {      // nothing moves: the step only carries its note
          } else if (st.do) { if (!dry) ISSUES.push(`${w}: unknown "do": "${st.do}"`); }
          const hit = st.note && !dry ? notes.find(([x]) => x === st) : null;
          if (hit) {
            if (noteNow) line.to(noteNow, { autoAlpha: 0, y: -14, duration: 0.3, ease: "power2.in" }, t - 0.05);
            line.fromTo(hit[1], { autoAlpha: 0, y: 18 }, { autoAlpha: 1, y: 0, duration: 0.5 }, t + 0.2);
            noteNow = hit[1];
          }
        });
        if (dry) return { times: samples, paths };
        // one moment to look at for each stage of the drawing: just before the next stage begins
        const marks = [...new Set(steps.map(st => st.cue).filter(c => c != null && s.cues && s.cues[c] != null))].map(c => s.cues[c]).sort((a, b) => a - b);
        marks.forEach((m, i) => { if (i) KEYS.push({ t: m - 0.25, label: `${where}: before cue ${i + 1}` }); });
        KEYS.push({ t: s.end - 0.45, label: `${where}: end` });
        return { times: samples, paths };
      },
    };
  }

  BUILD.draw = function (sc, s, root, inner, n) {
    root.classList.add("dr");
    const k = kicker(sc.kicker || addInfo(true)); inner.append(k);
    let title = null;
    if (sc.title) { title = el("div", "title", rich(sc.title)); inner.append(title); }
    const host = el("div", "dwrap"), notes = el("div", "notes"); inner.append(host);
    const dw = drawing(sc, host, notes);
    if (notes.children.length) inner.append(notes);
    if (sc.cite) inner.append(el("div", "cite", esc(sc.cite)));
    const measure = () => {
      if (notes.children.length) notes.style.height = Math.max(...[...notes.children].map(e => e.offsetHeight)) + "px";
      dw.fit(0, 0);
      const h = dw.fit(SCENE_W, SCENE_H - inner.offsetHeight);
      const least = (B.std || 0) >= 3 ? 540 : 420;
      if (h < least) ISSUES.push(`scene ${n} draw: the drawing is only ${Math.round(h)} px high (${least} at least); shorten the title or notes, or compose it taller (labels above and below a part, not beside it)`);
      return inner.offsetHeight;
    };
    const animate = function () {
      kickerIn(k, s.start + 0.1);
      if (title) titleIn(title, s.start + 0.2);
      tl.from(host, { autoAlpha: 0, y: 30, duration: 0.7 }, s.start + 0.3);
      dw.animate(s, `scene ${n} draw`);
    };
    animate.measure = measure; animate.noGrow = true; animate.prepare = () => dw.autofit(s);
    return animate;
  };

  BUILD.points = function (sc, s, root, inner, n) {
    const k = kicker(sc.kicker || addInfo(false)); inner.append(k);
    let title = null;
    if (sc.title) { title = el("div", "title", rich(sc.title)); inner.append(title); }
    const list = el("div", "plist");
    const items = sc.items.map((it, i) => {
      it = typeof it === "string" ? { text: it } : it;
      const mark = it.icon && ICON[it.icon] ? ICON[it.icon] : String(i + 1);
      const e = el("div", "pitem" + (it.tone ? " " + it.tone : ""), `<div class="num">${mark}</div><div><div class="ptext">${rich(it.text)}</div>${it.sub ? `<div class="psub">${rich(it.sub)}</div>` : ""}</div>`);
      list.append(e); return [it, e];
    });
    inner.append(list);
    return function () {
      kickerIn(k, s.start + 0.1);
      if (title) titleIn(title, s.start + 0.2);
      const ts = items.map(([it], i) => Math.max(when(s, it, i, items.length, `scene ${n} point ${i + 1}`), s.start + 0.5 + i * 0.15));
      items.forEach(([it, e], i) => {
        tl.fromTo(e, { autoAlpha: 0, y: 50 }, { autoAlpha: 1, y: 0, duration: 0.6 }, ts[i]);
        tl.from($(".num", e), { scale: 0, rotation: -40, duration: 0.6, ease: "back.out(2)" }, ts[i] + 0.1);
        if (i + 1 < items.length) tl.to(e, { opacity: 0.5, duration: 0.5, ease: "power2.out" }, ts[i + 1]);
      });
      tl.to(items.slice(0, -1).map(x => x[1]), { opacity: 1, duration: 0.5 }, Math.max(ts[ts.length - 1] + 1.2, s.end - 1.1));
      KEYS.push({ t: s.end - 0.45, label: "points" });
    };
  };

  BUILD.chain = function (sc, s, root, inner, n) {
    const k = kicker(sc.kicker || addInfo(false)); inner.append(k);
    let title = null;
    if (sc.title) { title = el("div", "title", rich(sc.title)); inner.append(title); }
    const box = el("div", "chain"), nodes = [], links = [];
    sc.steps.forEach((st, i) => {
      st = typeof st === "string" ? { text: st } : st;
      if (i) { const l = el("div", "link", '<svg viewBox="0 0 40 64" fill="none" stroke="rgba(' + FG + ',.6)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 3V56"/><path d="M8 44L20 58L32 44"/></svg>'); box.append(l); links.push(l); }
      const e = el("div", "node" + (st.tone ? " " + st.tone : ""), `<div class="ntext">${rich(st.text)}</div>${st.sub ? `<div class="nsub">${rich(st.sub)}</div>` : ""}`);
      box.append(e); nodes.push([st, e]);
    });
    inner.append(box);
    return function () {
      kickerIn(k, s.start + 0.1);
      if (title) titleIn(title, s.start + 0.2);
      nodes.forEach(([st, e], i) => {
        const t = Math.max(when(s, st, i, nodes.length, `scene ${n} step ${i + 1}`), s.start + 0.5 + i * 0.3);
        if (i) { const ps = links[i - 1].querySelectorAll("path"); draw(ps[0], t - 0.3, 0.35); tl.from(ps[1], { opacity: 0, duration: 0.2 }, t); }
        tl.fromTo(e, { autoAlpha: 0, y: 36, scale: 0.94 }, { autoAlpha: 1, y: 0, scale: 1, duration: 0.6, ease: "back.out(1.4)" }, t);
      });
      KEYS.push({ t: s.end - 0.45, label: "chain" });
    };
  };

  BUILD.compare = function (sc, s, root, inner, n) {
    const k = kicker(sc.kicker || addInfo(false)); inner.append(k);
    let title = null;
    if (sc.title) { title = el("div", "title", rich(sc.title)); inner.append(title); }
    const box = el("div", "cmp"), sides = [];
    sc.sides.forEach((sd, i) => {
      if (i) box.append(el("div", "vs", esc(sc.vs || "versus")));
      const ico = sd.tone === "bad" ? ICON.cross : sd.tone === "good" ? ICON.check : ICON.dot;
      const e = el("div", "side " + (sd.tone || ""), `<div class="shead"><span class="ico">${ico}</span><span>${rich(sd.title)}</span></div>` + (sd.lines || []).map(l => `<div class="sline"><span>${rich(l)}</span></div>`).join(""));
      box.append(e); sides.push([sd, e]);
    });
    inner.append(box);
    return function () {
      kickerIn(k, s.start + 0.1);
      if (title) titleIn(title, s.start + 0.2);
      sides.forEach(([sd, e], i) => {
        const t = Math.max(when(s, sd, i, sides.length, `scene ${n} side ${i + 1}`), s.start + 0.5 + i * 0.3);
        tl.fromTo(e, { autoAlpha: 0, x: i % 2 ? 70 : -70 }, { autoAlpha: 1, x: 0, duration: 0.7 }, t);
        tl.from($(".ico", e), { scale: 0, duration: 0.5, ease: "back.out(2.2)" }, t + 0.2);
        tl.from(e.querySelectorAll(".sline"), { autoAlpha: 0, y: 20, duration: 0.45, stagger: 0.22 }, t + 0.35);
        const vs = e.previousElementSibling; if (vs) tl.from(vs, { autoAlpha: 0, duration: 0.4 }, t - 0.1);
      });
      KEYS.push({ t: s.end - 0.45, label: "compare" });
    };
  };

  BUILD.whynot = function (sc, s, root, inner, n) {
    const k = kicker(sc.kicker || "Why not the others"); inner.append(k);
    let title = null;
    if (sc.title) { title = el("div", "title", rich(sc.title)); inner.append(title); }
    const list = el("div", "wlist");
    const which = optionsOf(sc.items);
    const items = sc.items.map((it, j) => {
      const i = which[j], text = it.text || (typeof it.option === "string" ? it.option : "") || (i >= 0 && lastOptions ? lastOptions[i] : "") || "";
      const e = el("div", "witem", `<div class="badge">${i >= 0 ? LETTERS[i] : "×"}</div><div><span class="wopt">${rich(text)}</span><div class="wwhy">${rich(it.why || "")}</div></div>`);
      list.append(e); return [it, e];
    });
    inner.append(list);
    return function () {
      kickerIn(k, s.start + 0.1);
      if (title) titleIn(title, s.start + 0.2);
      items.forEach(([it, e], i) => {
        const t = Math.max(when(s, it, i, items.length, `scene ${n} item ${i + 1}`), s.start + 0.45 + i * 0.15);
        tl.fromTo(e, { autoAlpha: 0, y: 40 }, { autoAlpha: 1, y: 0, duration: 0.55 }, t);
        tl.from($(".wwhy", e), { autoAlpha: 0, y: 14, duration: 0.5 }, t + 0.45);
        tl.to($(".wopt", e), { color: "rgba(" + FG + ",.45)", duration: 0.4 }, t + 0.4);
      });
      KEYS.push({ t: s.end - 0.45, label: "why not" });
    };
  };

  BUILD.number = function (sc, s, root, inner, n) {
    root.classList.add("n");
    const k = kicker(sc.kicker || addInfo(false)); inner.append(k);
    let title = null;
    if (sc.title) { title = el("div", "title", rich(sc.title)); inner.append(title); }
    const big = el("div", "big-n", `${sc.prefix ? `<span class="pre">${esc(sc.prefix)}</span>` : ""}<span class="val">${esc(sc.value)}</span>${sc.unit ? `<span class="unit">${esc(sc.unit)}</span>` : ""}`);
    const cap = el("div", "cap2", rich(sc.caption || "")), sub = sc.sub ? el("div", "sub2", rich(sc.sub)) : null;
    inner.append(big, cap); if (sub) inner.append(sub);
    return function () {
      kickerIn(k, s.start + 0.1);
      if (title) titleIn(title, s.start + 0.2);
      const t = Math.max(when(s, sc, 0, 1, `scene ${n} number`), s.start + 0.4);
      tl.fromTo(big, { autoAlpha: 0, scale: 0.7, y: 30 }, { autoAlpha: 1, scale: 1, y: 0, duration: 0.8, ease: "back.out(1.5)" }, t);
      const v = String(sc.value), num = parseFloat(v);
      if (/^\d+(\.\d+)?$/.test(v)) {
        const dec = (v.split(".")[1] || "").length, p = { v: 0 }, node = $(".val", big);
        tl.to(p, { v: num, duration: 1.0, ease: "power2.out", onUpdate: () => { node.textContent = p.v.toFixed(dec); } }, t);
      }
      tl.from(cap, { autoAlpha: 0, y: 24, duration: 0.6 }, sc.capCue && cueTime(s, sc.capCue, "number") != null ? cueTime(s, sc.capCue, "number") - 0.1 : t + 0.7);
      if (sub) tl.from(sub, { autoAlpha: 0, y: 20, duration: 0.6 }, sc.subCue && cueTime(s, sc.subCue, "number") != null ? cueTime(s, sc.subCue, "number") - 0.1 : t + 1.5);
      KEYS.push({ t: s.end - 0.45, label: "number" });
    };
  };

  BUILD.table = function (sc, s, root, inner, n) {
    const k = kicker(sc.kicker || addInfo(false)); inner.append(k);
    let title = null;
    if (sc.title) { title = el("div", "title", rich(sc.title)); inner.append(title); }
    const t = el("table", "tbl");
    if (sc.head) t.append(el("tr", "", sc.head.map(h => `<th>${esc(h)}</th>`).join("")));
    const rows = sc.rows.map((r, i) => {
      const cells = Array.isArray(r) ? r : r.cells, tr = el("tr", "", cells.map(c => `<td>${rich(c)}</td>`).join(""));
      t.append(tr); return [Array.isArray(r) ? {} : r, tr];
    });
    inner.append(t);
    return function () {
      kickerIn(k, s.start + 0.1);
      if (title) titleIn(title, s.start + 0.2);
      if (sc.head) tl.from(t.rows[0], { autoAlpha: 0, duration: 0.5 }, s.start + 0.4);
      rows.forEach(([r, tr], i) => {
        const tt = Math.max(when(s, r, i, rows.length, `scene ${n} row ${i + 1}`), s.start + 0.5 + i * 0.12);
        tl.fromTo(tr, { autoAlpha: 0, x: -40 }, { autoAlpha: 1, x: 0, duration: 0.55 }, tt);
        if (r.hi) {
          const c = cueTime(s, r.hiCue, "table"), th = (c != null ? c : tt + 0.8);
          tl.to(tr.cells, { backgroundColor: "rgba(" + AMBER_C + (LOOK ? ",.3)" : ",.14)"), borderColor: LOOK ? "#C98A12" : "rgba(255,209,102,.65)", duration: 0.5 }, th);
        }
      });
      KEYS.push({ t: s.end - 0.45, label: "table" });
    };
  };

  BUILD.recap = function (sc, s, root, inner, n) {
    root.classList.add("r");
    const k = kicker(sc.kicker || "Take-home"); inner.append(k);
    const list = el("div", "rlist");
    const items = sc.lines.map(l => {
      l = typeof l === "string" ? { text: l } : l;
      const e = el("div", "ritem", `<div class="tick">${ICON.check}</div><div class="rtext">${rich(l.text)}</div>`);
      list.append(e); return [l, e];
    });
    inner.append(list);
    let fin = null;
    const answer = bareLetter(sc.answer) ? (rightText(lastOptions, lastRight, false) || sc.answer) : sc.answer;
    if (answer) { fin = el("div", "final", `<div class="fl">THE ANSWER</div><div class="ft">${rich(answer)}</div>`); inner.append(fin); }
    return function () {
      kickerIn(k, s.start + 0.1);
      items.forEach(([l, e], i) => {
        const t = Math.max(when(s, l, i, items.length, `scene ${n} line ${i + 1}`), s.start + 0.4 + i * 0.2);
        tl.from($(".tick", e), { scale: 0, duration: 0.55, ease: "back.out(2.2)" }, t);
        tl.from(splitWords($(".rtext", e)), { autoAlpha: 0, y: 26, duration: 0.5, stagger: 0.045 }, t + 0.1);
      });
      if (fin) {
        const c = cueTime(s, sc.answerCue || (s.cues && s.cues.answer != null ? "answer" : null), "recap");
        tl.from(fin, { autoAlpha: 0, y: 50, scale: 0.96, duration: 0.7, ease: "back.out(1.3)" }, c != null ? c - 0.15 : s.a0 + (s.a1 - s.a0) * 0.7);
      }
      KEYS.push({ t: T.duration - 0.3, label: "recap" });
    };
  };

  // ---------------------------------------------------------------- stage

  function chrome() {
    $("#topic .name").textContent = B.topic || "";
    $("#topic .src").textContent = B.source || "";
    tl.from("#topic", { autoAlpha: 0, y: -16, duration: 0.7 }, 0.15);
    tl.fromTo("#progress .bar", { scaleX: 0 }, { scaleX: 1, duration: T.duration, ease: "none" }, 0);
    B.scenes.forEach((sc, i) => {
      if (sc.type !== "divider" && sc.type !== "recap") return;
      const tick = el("div", "tick"); tick.style.left = (T.scenes[i].start / T.duration * 100) + "%"; $("#progress").append(tick);
    });
    tl.fromTo("#bg .g1", { x: 0, y: 0 }, { x: 150, y: 220, duration: T.duration, ease: "sine.inOut" }, 0);
    tl.fromTo("#bg .g2", { x: 0, y: 0 }, { x: -170, y: -240, duration: T.duration, ease: "sine.inOut" }, 0);
  }

  function captions() {
    const box = $("#captions");
    for (const c of T.captions || []) {
      const cap = el("div", "cap"), inner = el("div");
      const spans = c.words.map(w => { const e = el("span", "cw"); e.textContent = w.text; inner.append(e); return e; });
      cap.append(inner); box.append(cap);
      tl.fromTo(cap, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.12, ease: "none" }, Math.max(0, c.t0 - 0.1));
      tl.to(cap, { autoAlpha: 0, duration: 0.1, ease: "none" }, c.t1);
      c.words.forEach((w, i) => {
        tl.to(spans[i], { color: AMBER, duration: 0.08, ease: "none" }, w.t);
        tl.to(spans[i], { color: "rgba(" + FG + ",.95)", duration: 0.14, ease: "none" }, i + 1 < c.words.length ? c.words[i + 1].t : c.t1 - 0.05);
      });
    }
  }

  /** Playing for a person: the voice is the clock and the drawing follows it. */
  function live() {
    const audio = new Audio(D.audio); audio.preload = "auto";
    const veil = el("div", "", '<button id="go" aria-label="Play"><svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z" fill="#1C1505"/></svg></button>'); veil.id = "veil";
    document.body.append(veil);
    const host = window.YouTopHost || null;      // the app's side of the bridge, when there is one
    let t0 = 0, n0 = 0, done = false, told = -1;
    const tell = () => { if (host && host.state) host.state(!audio.paused, done, audio.currentTime || 0); };
    const now = () => performance.now() / 1000;
    const sync = () => { t0 = audio.currentTime; n0 = now(); };
    function frame() {
      if (!audio.paused) {
        let t = t0 + (now() - n0) * audio.playbackRate;
        if (Math.abs(t - audio.currentTime) > 0.12) { sync(); t = t0; }
        window.seek(t);
        if (Math.abs(t - told) > 0.2) { told = t; tell(); }
      }
      requestAnimationFrame(frame);
    }
    const api = window.YouTopAnim = {
      play() { if (done) { audio.currentTime = 0; done = false; } const p = audio.play(); if (p) p.then(() => { veil.className = "off"; sync(); tell(); }).catch(() => { veil.className = ""; tell(); }); },
      pause() { audio.pause(); veil.className = ""; tell(); },
      toggle() { audio.paused ? api.play() : api.pause(); },
      seek(t) { done = false; audio.currentTime = Math.max(0, Math.min(t, T.duration - 0.05)); sync(); window.seek(audio.currentTime); tell(); },
      replay() { api.seek(0); api.play(); },
      rate(r) { audio.playbackRate = r; sync(); },
      mute(m) { audio.muted = !!m; },
      duration: T.duration,
    };
    audio.addEventListener("playing", sync); audio.addEventListener("seeked", sync); audio.addEventListener("ratechange", sync);
    audio.addEventListener("ended", () => { done = true; window.seek(T.duration); veil.className = ""; tell(); if (host && host.ended) host.ended(); });
    if (!D.app) document.addEventListener("click", () => api.toggle());
    // Never scaled to nothing: with no height known the film fits the width, from the top.
    const size = () => {
      const [w, h] = room(), stage = $("#stage");
      if (!w) return;
      if (h) { stage.style.top = "50%"; stage.style.transform = `translate(-50%, -50%) scale(${Math.min(w / 1080, h / STAGE_H)})`; }
      else { stage.style.top = "0"; stage.style.transformOrigin = "center top"; stage.style.transform = `translate(-50%, 0) scale(${w / 1080})`; }
    };
    document.body.classList.add("live"); size(); addEventListener("resize", size);
    if (window.ResizeObserver) new ResizeObserver(size).observe(document.documentElement);
    setTimeout(size, 300); setTimeout(size, 1500);
    requestAnimationFrame(frame);
    if (D.autoplay) api.play();
    if (host && host.ready) host.ready(T.duration);
  }

  async function main() {
    await document.fonts.ready;
    const stage = $("#scenes"), builders = [];
    B.scenes.forEach((sc, i) => {
      const root = el("div", "scene " + sc.type), inner = el("div", "inner");
      root.append(inner); stage.append(root);
      const make = BUILD[sc.type];
      if (!make) { ISSUES.push(`scene ${i + 1}: unknown type "${sc.type}"`); return; }
      builders.push([i, sc, root, inner, make(sc, T.scenes[i], root, inner, i + 1)]);
    });
    await Promise.all([...document.images].map(im => im.decode ? im.decode().catch(() => ISSUES.push(`picture ${im.src} could not be read`)) : null));
    await Promise.all(["400 40px 'Plex Sans'", "500 40px 'Plex Sans'", "600 40px 'Plex Sans'", "700 40px 'Plex Sans'", "500 40px 'Plex Serif'", "italic 500 40px 'Plex Serif'", "600 40px 'Plex Serif'", "600 26px 'Plex Mono'", "500 26px 'Plex Mono'",
      "400 40px 'IBM Plex Sans'", "500 40px 'IBM Plex Sans'", "600 40px 'IBM Plex Sans'", "700 40px 'IBM Plex Sans'", "500 40px 'IBM Plex Serif'", "italic 500 40px 'IBM Plex Serif'", "600 40px 'IBM Plex Serif'", "600 26px 'IBM Plex Mono'", "500 26px 'IBM Plex Mono'"].map(f => document.fonts.load(f).catch(() => null)));
    for (const b of builders) if (b[4].prepare) b[4].prepare();
    for (const [i, sc, root, inner, animate] of builders) {
      const measure = animate.measure || (() => inner.offsetHeight);
      let kf = 1;
      // a screen with little on it is set larger, a full one smaller
      if (sc.type !== "divider" && !animate.noGrow) while (measure() < SCENE_H * 0.8 && kf < 1.3) { kf += 0.02; root.style.setProperty("--k", kf.toFixed(2)); }
      while (measure() > SCENE_H + 1 && kf > 0.68) { kf -= 0.02; root.style.setProperty("--k", kf.toFixed(2)); }
      const h = measure();
      if (h > SCENE_H + 1) ISSUES.push(`scene ${i + 1} (${sc.type}): too much on the screen (${Math.round(h)} px of ${SCENE_H}); cut text or split the scene`);
      else if (kf < 0.8) ISSUES.push(`scene ${i + 1} (${sc.type}): the text had to shrink to ${Math.round(kf * 100)}%; cut some`);
      if (inner.scrollWidth > SCENE_W + 2) ISSUES.push(`scene ${i + 1} (${sc.type}): something is wider than the screen`);
    }
    chrome();
    builders.forEach(([i, sc, root, inner, animate]) => {
      const s = T.scenes[i], last = i === B.scenes.length - 1;
      tl.fromTo(root, { autoAlpha: 0, y: 46 }, { autoAlpha: 1, y: 0, duration: 0.55, ease: "power3.out" }, s.start);
      animate();
      if (!last) tl.to(root, { autoAlpha: 0, y: -36, duration: 0.32, ease: "power2.in" }, s.end - 0.32);
    });
    captions();
    tl.to({}, { duration: 0.01 }, T.duration);   // the timeline is at least as long as the sound
    window.seek = t => { tl.time(Math.max(0, Math.min(t, T.duration)), false); };
    window.ISSUES = ISSUES; window.KEYS = KEYS.sort((a, b) => a.t - b.t); window.FITS = FITS;
    window.seek(0);
    if (D.audio) live();
    else if (D.app) throw new Error("the storyboard has no voice");
    window.READY = true;
  }
  main().catch(e => {
    window.ISSUES = ISSUES.concat(["player error: " + (e && e.stack || e)]); window.KEYS = []; window.READY = true;
    if (window.YouTopHost && window.YouTopHost.failed) window.YouTopHost.failed(String(e));   // the app then moves on
  });
})();
