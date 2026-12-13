// Shows one drawing alone, as the player would draw it (the plate look), so it can be looked at before it is animated.
//   node look.js <file.svg> <out.png> [--width 1080] [--dark] [--grid]
// --grid lays a ruled grid of the drawing's own units over it (to read coordinates for labels, flows and camera boxes).
const fs = require("fs"), path = require("path");
let chromium;
try { ({ chromium } = require("playwright")); } catch (e) { ({ chromium } = require("/opt/node-tools/node_modules/playwright")); }
const args = process.argv.slice(2), opt = n => args.includes("--" + n), val = (n, d) => { const i = args.indexOf("--" + n); return i < 0 ? d : args[i + 1]; };
(async () => {
  const svg = fs.readFileSync(args[0], "utf8"), W = +val("width", 1080);
  const css = "file://" + path.join(__dirname, "player", "style.css");
  const html = `<!doctype html><html class="${opt("dark") ? "" : "look-plate"}"><head><meta charset="utf-8"><link rel="stylesheet" href="${css}">
<style>html,body{width:${W}px;height:auto;overflow:visible}#h{width:${W - 60}px;margin:30px}svg.art{height:auto}</style></head><body><div id="h">${svg}</div></body></html>`;
  const tmp = path.join(require("os").tmpdir(), "look-" + process.pid + ".html"); fs.writeFileSync(tmp, html);
  const browser = await chromium.launch({ args: ["--allow-file-access-from-files", "--font-render-hinting=none"] });
  try {
    const page = await (await browser.newContext({ viewport: { width: W, height: 800 }, deviceScaleFactor: 1 })).newPage();
    await page.goto("file://" + tmp);
    await page.evaluate(async grid => {
      const art = document.querySelector("svg"); art.classList.add("art");
      if (!document.getElementById("hatch")) { const d = document.createElement("div"); d.style.cssText = "position:absolute;width:0;height:0;overflow:hidden";
        d.innerHTML = '<svg width="0" height="0"><defs><pattern id="hatch" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="14" stroke="rgba(37,40,45,.42)" stroke-width="3.2"/></pattern><pattern id="hatch-accent" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="14" stroke="#E8472A" stroke-width="3.2"/></pattern></defs></svg>'; document.body.append(d); }
      if (grid) {
        const [x0, y0, w, h] = art.getAttribute("viewBox").trim().split(/[\s,]+/).map(Number), NS = "http://www.w3.org/2000/svg", g = document.createElementNS(NS, "g");
        const step = w > 1500 ? 200 : 100, mk = (t, a) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); g.append(e); return e; };
        for (let x = Math.ceil(x0 / step) * step; x <= x0 + w; x += step) { mk("line", { x1: x, y1: y0, x2: x, y2: y0 + h, stroke: "#0A84FF", "stroke-width": 1.2, opacity: .55 }); const t = mk("text", { x: x + 3, y: y0 + 22, style: "font-size:20px;fill:#0A84FF;font-weight:700" }); t.textContent = x; }
        for (let y = Math.ceil(y0 / step) * step; y <= y0 + h; y += step) { mk("line", { x1: x0, y1: y, x2: x0 + w, y2: y, stroke: "#0A84FF", "stroke-width": 1.2, opacity: .55 }); const t = mk("text", { x: x0 + 3, y: y - 4, style: "font-size:20px;fill:#0A84FF;font-weight:700" }); t.textContent = y; }
        art.append(g);
      }
      await document.fonts.ready;
    }, opt("grid"));
    await page.waitForTimeout(150);
    await (await page.$("#h")).screenshot({ path: args[1] });
  } finally { await browser.close(); fs.unlinkSync(tmp); }
})().catch(e => { console.error(e); process.exit(1); });
