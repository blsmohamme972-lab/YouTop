// Turns one built storyboard into pictures: either a few key moments (--preview) or every frame.
// Called by anim.py, which then joins the frames and the voice into the film.
//   node render.js <build dir> --preview            -> <build dir>/preview/NN.png + keys.json
//   node render.js <build dir> --frames <dir> [--fps 30] [--workers 3]
const fs = require("fs"), path = require("path");
let chromium;
try { ({ chromium } = require("playwright")); } catch (e) { ({ chromium } = require("/opt/node-tools/node_modules/playwright")); }

const args = process.argv.slice(2), dir = path.resolve(args[0]);
const opt = (name, d) => { const i = args.indexOf("--" + name); return i < 0 ? d : (args[i + 1] && !args[i + 1].startsWith("--") ? args[i + 1] : true); };
const fps = +opt("fps", 30), workers = +opt("workers", 3), preview = !!opt("preview", false);
const data = { board: JSON.parse(fs.readFileSync(path.join(dir, "board.json"), "utf8")), timing: JSON.parse(fs.readFileSync(path.join(dir, "timing.json"), "utf8")) };
const page_url = "file://" + path.join(__dirname, "player", "index.html");

async function open(browser, scale) {
  const ctx = await browser.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: scale });
  const page = await ctx.newPage();
  const errors = [];
  page.on("pageerror", e => errors.push(String(e)));
  await page.addInitScript(d => { window.DATA = d; }, data);
  await page.goto(page_url);
  await page.waitForFunction("window.READY === true", null, { timeout: 60000 });
  const issues = (await page.evaluate("window.ISSUES")).concat(errors.map(e => "player error: " + e));
  return { page, issues };
}

// Labels of a drawing that sit on each other or run off the screen, at the moment now shown.
const LABELS = () => {
  const out = [], small = [];
  const seen = e => { let o = 1; for (let n = e; n && n.nodeType === 1; n = n.parentNode) { const cs = getComputedStyle(n); if (cs.visibility === "hidden" || cs.display === "none") return false; o *= +cs.opacity; } return o > 0.25; };
  for (const art of document.querySelectorAll("svg.art")) {
    const frame = art.getBoundingClientRect(), k = frame.width / (art.viewBox.baseVal.width || 1), cut = !!art.closest(".dwrap.cam");
    let ts = [...art.querySelectorAll("text")].filter(seen).map(e => { const r = e.getBoundingClientRect(), m = e.getCTM(), z = m ? Math.hypot(m.a, m.b) / k : 1; return { s: e.textContent.replace(/\s+/g, " ").trim(), r, px: parseFloat(getComputedStyle(e).fontSize) * k * z }; }).filter(x => x.s && x.r.width > 0);
    if (cut) {      // under the camera the drawing is cut at its frame: what lies outside is not seen at all
      ts = ts.filter(x => x.r.right > frame.left + 2 && x.r.left < frame.right - 2 && x.r.bottom > frame.top + 2 && x.r.top < frame.bottom - 2);
      for (const x of ts) if (x.r.left < frame.left - 3 || x.r.right > frame.right + 3 || x.r.top < frame.top - 3 || x.r.bottom > frame.bottom + 3) out.push(`the label "${x.s}" is cut by the edge of the frame while the camera is close: hide it first, or give the camera more room ("pad")`);
    }
    for (let i = 0; i < ts.length; i++) {
      const a = ts[i].r;
      if (ts[i].px < 27.5) small.push(`the label "${ts[i].s}" is ${ts[i].px.toFixed(0)} px high on the screen (28 at least): fewer or larger labels (class "big"), or a closer frame`);
      if (!cut && (a.left < 8 || a.right > innerWidth - 8)) out.push(`the label "${ts[i].s}" runs off the screen`);
      for (let j = i + 1; j < ts.length; j++) {
        const b = ts[j].r, w = Math.min(a.right, b.right) - Math.max(a.left, b.left), h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
        if (w > 3 && h > 0.35 * Math.min(a.height, b.height)) out.push(`the labels "${ts[i].s}" and "${ts[j].s}" overlap`);
      }
    }
  }
  return { out, small };
};

(async () => {
  const exe = fs.existsSync("/opt/pw-browsers/chromium") ? undefined : undefined;
  const browser = await chromium.launch({ executablePath: exe, args: ["--font-render-hinting=none", "--disable-lcd-text", "--allow-file-access-from-files"] });
  try {
    if (preview) {
      const out = path.join(dir, "preview"); fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
      const { page, issues } = await open(browser, 0.5);
      const keys = await page.evaluate("window.KEYS");
      const layout = [], small = [], told = new Set();
      for (let i = 0; i < keys.length; i++) {
        await page.evaluate(t => window.seek(t), keys[i].t);
        keys[i].file = String(i + 1).padStart(2, "0") + ".png";
        await page.screenshot({ path: path.join(out, keys[i].file) });
        const seen = await page.evaluate(LABELS);
        for (const f of seen.out) if (!told.has(f)) { told.add(f); layout.push(`moment ${i + 1}: ${f}`); }
        for (const f of seen.small) if (!told.has(f)) { told.add(f); small.push(`moment ${i + 1}: ${f}`); }
      }
      const fits = await page.evaluate("window.FITS || []");
      fs.writeFileSync(path.join(dir, "keys.json"), JSON.stringify({ keys, issues, layout, small, fits }, null, 1));
      console.log(JSON.stringify({ frames: keys.length, issues, layout, small, fits }));
    } else {
      const out = path.resolve(opt("frames")); fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
      const total = Math.ceil(data.timing.duration * fps);
      let issues = [];
      await Promise.all([...Array(workers).keys()].map(async w => {
        const { page, issues: is } = await open(browser, 1); if (w === 0) issues = is;
        const a = Math.floor(total * w / workers), b = Math.floor(total * (w + 1) / workers);
        for (let f = a; f < b; f++) {
          await page.evaluate(t => window.seek(t), f / fps);
          await page.screenshot({ path: path.join(out, "f" + String(f).padStart(5, "0") + ".jpg"), type: "jpeg", quality: 96 });
        }
      }));
      console.log(JSON.stringify({ frames: total, issues }));
    }
  } finally { await browser.close(); }
})().catch(e => { console.error(e); process.exit(1); });
