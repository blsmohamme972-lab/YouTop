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
  const out = [];
  const seen = e => { let o = 1; for (let n = e; n && n.nodeType === 1; n = n.parentNode) { const cs = getComputedStyle(n); if (cs.visibility === "hidden" || cs.display === "none") return false; o *= +cs.opacity; } return o > 0.25; };
  for (const art of document.querySelectorAll("svg.art")) {
    const ts = [...art.querySelectorAll("text")].filter(seen).map(e => ({ s: e.textContent.replace(/\s+/g, " ").trim(), r: e.getBoundingClientRect() })).filter(x => x.s && x.r.width > 0);
    for (let i = 0; i < ts.length; i++) {
      const a = ts[i].r;
      if (a.left < 8 || a.right > innerWidth - 8) out.push(`the label "${ts[i].s}" runs off the screen`);
      for (let j = i + 1; j < ts.length; j++) {
        const b = ts[j].r, w = Math.min(a.right, b.right) - Math.max(a.left, b.left), h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
        if (w > 3 && h > 0.35 * Math.min(a.height, b.height)) out.push(`the labels "${ts[i].s}" and "${ts[j].s}" overlap`);
      }
    }
  }
  return out;
};

(async () => {
  const exe = fs.existsSync("/opt/pw-browsers/chromium") ? undefined : undefined;
  const browser = await chromium.launch({ executablePath: exe, args: ["--font-render-hinting=none", "--disable-lcd-text", "--allow-file-access-from-files"] });
  try {
    if (preview) {
      const out = path.join(dir, "preview"); fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
      const { page, issues } = await open(browser, 0.5);
      const keys = await page.evaluate("window.KEYS");
      const layout = [], told = new Set();
      for (let i = 0; i < keys.length; i++) {
        await page.evaluate(t => window.seek(t), keys[i].t);
        keys[i].file = String(i + 1).padStart(2, "0") + ".png";
        await page.screenshot({ path: path.join(out, keys[i].file) });
        for (const f of await page.evaluate(LABELS)) if (!told.has(f)) { told.add(f); layout.push(`moment ${i + 1}: ${f}`); }
      }
      fs.writeFileSync(path.join(dir, "keys.json"), JSON.stringify({ keys, issues, layout }, null, 1));
      console.log(JSON.stringify({ frames: keys.length, issues, layout }));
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
