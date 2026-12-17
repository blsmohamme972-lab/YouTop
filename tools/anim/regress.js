// Plays published films (.anim files) or built storyboards through the player without their voice and reports
// what the player says about each: its ISSUES, how it framed each drawing, labels that collide, the smallest
// letters. For checking a change to the player against everything already published.
//   node regress.js <out.json> [--player <dir with index.html>] [--shots <dir>] [--jobs 3] <file.anim | build dir> ...
const fs = require("fs"), path = require("path");
let chromium;
try { ({ chromium } = require("playwright")); } catch (e) { ({ chromium } = require("/opt/node-tools/node_modules/playwright")); }
const args = process.argv.slice(2), out = args.shift();
const take = name => { const i = args.indexOf("--" + name); if (i < 0) return null; const v = args[i + 1]; args.splice(i, 2); return v; };
const player = path.resolve(take("player") || path.join(__dirname, "player")), shots = take("shots"), jobs = +(take("jobs") || 3), only = take("only");
const files = args;
if (shots) fs.mkdirSync(shots, { recursive: true });

const load = f => {
  if (fs.statSync(f).isDirectory()) return { board: JSON.parse(fs.readFileSync(path.join(f, "board.json"), "utf8")), timing: JSON.parse(fs.readFileSync(path.join(f, "timing.json"), "utf8")) };
  const d = JSON.parse(fs.readFileSync(f, "utf8")); return { board: d.board, timing: d.timing };
};
const LOOK = () => {
  const seen = e => { let o = 1; for (let n = e; n && n.nodeType === 1; n = n.parentNode) { const cs = getComputedStyle(n); if (cs.visibility === "hidden" || cs.display === "none") return false; o *= +cs.opacity; } return o > 0.25; };
  const r = { overlap: [], off: [], small: null, art: [] };
  for (const art of document.querySelectorAll("#scenes svg.art")) {
    if (!seen(art)) continue;
    const box = art.getBoundingClientRect(), vb = art.viewBox.baseVal, k = box.width / vb.width;
    r.art.push([Math.round(box.width), Math.round(box.height)]);
    const ts = [...art.querySelectorAll("text")].filter(seen).map(e => ({ s: e.textContent.replace(/\s+/g, " ").trim(), r: e.getBoundingClientRect(), px: parseFloat(getComputedStyle(e).fontSize) * k })).filter(x => x.s && x.r.width > 0);
    for (let i = 0; i < ts.length; i++) {
      const a = ts[i].r;
      if (r.small == null || ts[i].px < r.small) r.small = Math.round(ts[i].px * 10) / 10;
      if (a.left < 8 || a.right > innerWidth - 8) r.off.push(ts[i].s);
      for (let j = i + 1; j < ts.length; j++) { const b = ts[j].r, w = Math.min(a.right, b.right) - Math.max(a.left, b.left), h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top); if (w > 3 && h > 0.35 * Math.min(a.height, b.height)) r.overlap.push(ts[i].s + " | " + ts[j].s); }
    }
  }
  return r;
};

(async () => {
  const browser = await chromium.launch({ args: ["--font-render-hinting=none", "--disable-lcd-text", "--allow-file-access-from-files"] });
  const res = {}; let next = 0;
  await Promise.all([...Array(jobs).keys()].map(async () => {
    const ctx = await browser.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 0.5 });
    while (next < files.length) {
      const f = files[next++], id = path.basename(f).replace(/\.anim$/, "");
      const page = await ctx.newPage(), errors = [];
      try {
        const data = load(f);
        page.on("pageerror", e => errors.push(String(e)));
        await page.addInitScript(d => { window.DATA = d; }, data);
        const t0 = Date.now();
        await page.goto("file://" + path.join(player, "index.html"));
        await page.waitForFunction("window.READY === true", null, { timeout: 90000 });
        const r = { ms: Date.now() - t0, issues: (await page.evaluate("window.ISSUES")).concat(errors), fits: await page.evaluate("window.FITS || []"), overlap: [], off: [], small: null, art: [] };
        const keys = await page.evaluate("window.KEYS");
        for (let i = 0; i < keys.length; i++) {
          await page.evaluate(t => window.seek(t), keys[i].t);
          const l = await page.evaluate(LOOK);
          for (const o of l.overlap) if (!r.overlap.includes(o)) r.overlap.push(o);
          for (const o of l.off) if (!r.off.includes(o)) r.off.push(o);
          if (l.small != null && (r.small == null || l.small < r.small)) r.small = l.small;
          for (const a of l.art) r.art.push(a);
          if (shots && (!only || new RegExp(only).test(keys[i].label))) await page.screenshot({ path: path.join(shots, id + "-" + String(i + 1).padStart(2, "0") + ".png") });
        }
        r.keys = keys.length;
        res[id] = r;
      } catch (e) { res[id] = { issues: ["could not be played: " + String(e).slice(0, 300)] }; }
      await page.close();
    }
    await ctx.close();
  }));
  await browser.close();
  fs.writeFileSync(out, JSON.stringify(res, null, 1));
  const bad = Object.entries(res).filter(([, r]) => r.issues.length);
  console.log(`${Object.keys(res).length} films, ${bad.length} with issues`);
})().catch(e => { console.error(e); process.exit(1); });
