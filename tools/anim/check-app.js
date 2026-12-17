// Exercise a bundled lesson with the assets shipped in the Android app.
// node tools/anim/check-app.js /path/to/media/*.anim
// Requires Playwright with an AAC-capable Chromium build. No network or Android SDK.
const assert = require("node:assert/strict");
const path = require("node:path");
const { chromium } = require("playwright");
const assets = path.resolve(__dirname, "../../app/src/main/assets/anim");

async function check(browser, file, width, height) {
  const page = await browser.newPage({ viewport: { width, height }, isMobile: true, hasTouch: true });
  const errors = [];
  page.on("pageerror", e => errors.push(e.message));
  page.setDefaultTimeout(12000);
  try {
    await page.addInitScript(() => {
      window.YouTopHost = {
        ready(d) { window.lengthInSeconds = d; },
        state(playing, done, t) { window.state = { playing, done, t }; },
        ended() { window.finished = true; },
        failed(msg) { window.failure = msg; },
      };
      const NativeAudio = window.Audio;
      window.Audio = class extends NativeAudio {
        constructor(...args) { super(...args); window.narration = this; }
      };
    });
    await page.route("**/*", route => {
      const url = new URL(route.request().url());
      if (url.origin !== "https://youtop.invalid") {
        errors.push("Unexpected request to " + url.host);
        return route.abort();
      }
      if (url.pathname === "/data.json") return route.fulfill({ path: file, contentType: "application/json" });
      return route.fulfill({ path: path.join(assets, url.pathname.replace(/^\/player\//, "")) });
    });
    await page.goto("https://youtop.invalid/player/app.html");
    await page.waitForFunction(() => window.READY || window.failure);
    assert.deepEqual(await page.evaluate(() => [window.failure, ...(window.ISSUES || [])].filter(Boolean)), []);
    await page.waitForFunction(() => window.narration?.error || (window.state?.playing && narration.currentTime > .1));
    const result = await page.evaluate(() => {
      YouTopAnim.pause();
      const warnings = [];
      if (narration.error || !Number.isFinite(narration.duration)) warnings.push("Cannot decode narration");
      if (Math.abs(narration.duration - lengthInSeconds) > .1) warnings.push("Audio duration differs by over 100 ms");
      const outside = rect => rect.left < -1 || rect.top < -1 || rect.right > innerWidth + 1 || rect.bottom > innerHeight + 1;
      const visible = el => {
        for (; el && el !== document; el = el.parentElement) {
          const style = getComputedStyle(el);
          if (style.visibility === "hidden" || +style.opacity < .5) return false;
        }
        return true;
      };
      for (const caption of document.querySelectorAll("#captions .cap > div")) {
        if (outside(caption.getBoundingClientRect())) warnings.push("Offscreen caption " + caption.textContent);
      }
      // Sample during motion as well as at the preview's resting positions.
      const times = new Set(KEYS.map(k => k.t));
      for (const scene of DATA.timing.scenes) {
        for (const cue of Object.values(scene.cues)) {
          for (const dt of [.33, .9, 1.45]) if (cue + dt < scene.end - .25) times.add(cue + dt);
        }
      }
      for (const t of [...times].sort((a, b) => a - b)) {
        window.seek(t);
        for (const scene of document.querySelectorAll(".scene")) {
          if (!visible(scene)) continue;
          for (const label of scene.querySelectorAll("svg text")) {
            if (visible(label) && outside(label.getBoundingClientRect())) {
              warnings.push(t + "s offscreen label " + label.textContent);
            }
          }
        }
      }
      YouTopAnim.rate(1.25);
      YouTopAnim.mute(true);
      YouTopAnim.seek(lengthInSeconds / 2);
      if (Math.abs(narration.currentTime - lengthInSeconds / 2) > .1 ||
          !narration.muted || narration.playbackRate !== 1.25) warnings.push("Player controls failed");
      YouTopAnim.mute(false);
      return { warnings, frames: times.size };
    });
    assert.deepEqual(result.warnings, []);
    await page.evaluate(() => { YouTopAnim.seek(lengthInSeconds - .3); YouTopAnim.play(); });
    await page.waitForFunction(() => window.finished && state.done);
    await page.evaluate(() => YouTopAnim.replay());
    await page.waitForFunction(() => state.playing && !state.done && narration.currentTime > .1 && narration.currentTime < 2);
    assert.deepEqual(errors, []);
    console.log(path.basename(file), width + "x" + height, result.frames, "samples OK");
  } finally {
    await page.close();
  }
}

async function main(files) {
  if (!files.length) throw Error("Pass at least one .anim file");
  const browser = await chromium.launch({ args: ["--autoplay-policy=no-user-gesture-required"] });
  try {
    for (const file of files) {
      for (const [width, height] of [[360, 640], [412, 860]]) {
        await check(browser, path.resolve(file), width, height);
      }
    }
  } finally {
    await browser.close();
  }
}

main(process.argv.slice(2)).catch(e => { console.error(e); process.exitCode = 1; });
