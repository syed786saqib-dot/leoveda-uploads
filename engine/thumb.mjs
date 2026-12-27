// Leoveda thumbnail maker: node thumb.mjs spec.json
// spec: {out, video, at (sec, frame for the 3D art), format: "long"|"short", title: "Line one\nLine *two*", big: "8", sub: "ASLI WAJAH", badge: "3D"}
import { execFileSync, execSync } from "node:child_process";
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
let pw;
try { pw = require("playwright"); } catch { pw = require(execSync("npm root -g").toString().trim() + "/playwright"); }
const { chromium } = pw;
import fs from "node:fs";
import path from "node:path";

const spec = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const root = path.dirname(new URL(import.meta.url).pathname);
const long = spec.format !== "short";
const [W, H] = long ? [1280, 720] : [1080, 1920];
const frame = spec.out.replace(/\.\w+$/, "_frame.png");
// long: keep only the right part of the frame (the 3D subject), never the on-screen text
const crop = long ? ["-vf", "crop=iw*0.48:ih:iw*0.52:0"] : ["-vf", "crop=iw:ih*0.62:0:ih*0.34"];
execFileSync("ffmpeg", ["-v", "error", "-y", "-ss", String(spec.at ?? 5), "-i", spec.video, "-frames:v", "1", ...crop, frame]);
const b64 = (p) => "data:image/png;base64," + fs.readFileSync(p).toString("base64");
const font = (w, f) => `@font-face{font-family:Pop;font-weight:${w};src:url(data:font/ttf;base64,${fs.readFileSync(path.join(root, "fonts", f)).toString("base64")})}`;
const esc = (s) => s.replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" })[c]);
const title = esc(spec.title).split("\n").map((l) => `<div>${l.replace(/\*([^*]+)\*/g, '<span class="hl">$1</span>')}</div>`).join("");

const css = long
  ? `#art{position:absolute;right:-30px;top:0;width:800px;height:720px;background:url(${b64(frame)}) 50% 50%/cover no-repeat;
       -webkit-mask-image:linear-gradient(90deg,transparent 0,#000 35%);}
     #t{position:absolute;left:52px;top:110px;width:720px;font-size:84px;line-height:1.02}
     #big{position:absolute;left:44px;bottom:36px;width:170px;height:170px;font-size:130px}
     #sub{position:absolute;left:236px;bottom:78px;font-size:46px}
     #badge{position:absolute;right:34px;top:30px;font-size:34px}
     #brand{position:absolute;right:38px;bottom:30px;font-size:26px}`
  : `#art{position:absolute;left:0;top:560px;width:1080px;height:1360px;background:url(${b64(frame)}) 50% 50%/cover no-repeat;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 18%)}
     #t{position:absolute;left:60px;right:60px;top:180px;font-size:118px;line-height:1.04;text-align:center}
     #big{position:absolute;left:440px;top:1500px;width:200px;height:200px;font-size:150px}
     #sub{position:absolute;left:0;right:0;top:1730px;text-align:center;font-size:60px}
     #badge{position:absolute;left:60px;top:60px;font-size:44px}
     #brand{position:absolute;left:0;right:0;bottom:40px;text-align:center;font-size:36px}`;

const html = `<!doctype html><html><head><style>
${font(800, "Poppins-ExtraBold.ttf")}${font(700, "Poppins-Bold.ttf")}
*{margin:0;padding:0;box-sizing:border-box}
body{width:${W}px;height:${H}px;overflow:hidden;font-family:Pop;color:#fff;
 background:radial-gradient(ellipse at 70% 55%,#1d2f63 0%,#0a1024 55%,#04060d 100%)}
#t{font-weight:800;text-transform:uppercase;letter-spacing:-.01em;
 text-shadow:0 6px 0 rgba(0,0,0,.55),0 0 40px rgba(0,0,0,.7);-webkit-text-stroke:2px rgba(0,0,0,.35)}
.hl{color:#ffd23f}
#big{display:${spec.big ? "flex" : "none"};align-items:center;justify-content:center;border-radius:50%;background:#e63946;font-weight:800;
 box-shadow:0 0 0 8px #fff,0 18px 50px rgba(230,57,70,.7)}
#sub{font-weight:800;color:#fff;text-shadow:0 4px 0 rgba(0,0,0,.6)}
#badge{display:${spec.badge ? "block" : "none"};background:#ffd23f;color:#111;font-weight:800;padding:6px 18px;border-radius:12px;transform:rotate(3deg)}
#brand{font-weight:800;letter-spacing:.3em;color:#9fe3b0}
${css}
</style></head><body>
<div id="art"></div><div id="t">${title}</div><div id="big">${esc(spec.big || "")}</div><div id="sub">${esc(spec.sub || "")}</div>
<div id="badge">${esc(spec.badge || "")}</div><div id="brand">LEOVEDA</div></body></html>`;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
await page.setContent(html);
await page.evaluate(() => document.fonts.ready);
await page.screenshot({ path: spec.out, type: "jpeg", quality: 90 });
await browser.close();
fs.unlinkSync(frame);
console.log("THUMB ->", spec.out);
