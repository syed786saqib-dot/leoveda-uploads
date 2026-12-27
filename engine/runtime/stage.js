// Leoveda stage: draws every frame from timeline time (hf-seek), so frames can render in any order.
import * as THREE from "./three.module.js";
import { build, hash } from "./organs.js";

const D = window.LEO;
const W = D.W, H = D.H, SHORT = D.format === "short";

// ---------- three.js ----------
const canvas = document.getElementById("gl");
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1);
renderer.setSize(W, H, false);
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.15;
renderer.outputColorSpace = THREE.SRGBColorSpace;

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(SHORT ? 38 : 30, W / H, 0.1, 100);
// shift the 3D subject: lower-middle on shorts, right side on long videos
if (SHORT) camera.setViewOffset(W, H, 0, -170, W, H);
else camera.setViewOffset(W, H, -400, 30, W, H);

scene.add(new THREE.HemisphereLight("#bcd4ff", "#1a0f14", 0.9));
const key = new THREE.DirectionalLight("#fff1dc", 2.6); key.position.set(3, 4, 5); scene.add(key);
const rim = new THREE.DirectionalLight("#6fb7ff", 2.4); rim.position.set(-4, 2, -3); scene.add(rim);
const rim2 = new THREE.DirectionalLight("#ff7aa8", 1.2); rim2.position.set(4, -2, -2); scene.add(rim2);
const fill = new THREE.PointLight("#ffffff", 8, 20); fill.position.set(0, 0, 4); scene.add(fill);

// simple studio environment for reflections
const pm = new THREE.PMREMGenerator(renderer);
const envScene = new THREE.Scene();
envScene.background = new THREE.Color("#0b1020");
const strip = (c, x, y, z, w, h) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: c, side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); envScene.add(m); };
strip("#ffffff", 0, 6, 2, 10, 2); strip("#7fb8ff", -6, 1, -2, 2, 8); strip("#ffd2a8", 6, 0, 3, 2, 6);
scene.environment = pm.fromScene(envScene, 0.04).texture;
scene.environmentIntensity = 0.55;

// dust particles
const PN = 260, pg = new THREE.BufferGeometry(), pp = new Float32Array(PN * 3);
for (let i = 0; i < PN; i++) { pp[i * 3] = (hash(i) - 0.5) * 16; pp[i * 3 + 1] = (hash(i + 99) - 0.5) * 16; pp[i * 3 + 2] = -2 - hash(i + 7) * 8; }
pg.setAttribute("position", new THREE.BufferAttribute(pp, 3));
const dust = new THREE.Points(pg, new THREE.PointsMaterial({ color: D.accent2 ?? "#7fd3ff", size: 0.05, transparent: true, opacity: 0.55 }));
scene.add(dust);

// contact glow disc under subject
const glowTex = (() => { const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d"); const g = x.createRadialGradient(128, 128, 0, 128, 128, 128); g.addColorStop(0, "rgba(255,255,255,0.55)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 256, 256); return new THREE.CanvasTexture(c); })();
const halo = new THREE.Mesh(new THREE.PlaneGeometry(7, 7), new THREE.MeshBasicMaterial({ map: glowTex, transparent: true, depthWrite: false, color: "#4f8cff", opacity: 0.5 }));
halo.position.z = -2.5; scene.add(halo);

const holder = new THREE.Group(); scene.add(holder);

// ---------- models (built once, cached per beat signature) ----------
const cache = new Map();
function modelFor(b) {
  if (!b.m) return null;
  const sig = b.m + JSON.stringify(b.p || {}) + (b.fx || "");
  if (!cache.has(sig)) {
    const g = build(b.m, { ...(b.p || {}), fx: b.fx });
    // normalise size
    const box = new THREE.Box3().setFromObject(g), size = new THREE.Vector3(), c = new THREE.Vector3();
    box.getSize(size); box.getCenter(c);
    const wrap = new THREE.Group(), inner = new THREE.Group();
    inner.add(g); g.position.sub(c);
    const s = 3.1 / Math.max(size.x, size.y, size.z * 0.8);
    inner.scale.setScalar(s * (b.p?.zoom ?? 1));
    wrap.add(inner);
    wrap.userData = { g };
    cache.set(sig, wrap);
  }
  return cache.get(sig);
}
D.beats.forEach(modelFor);
// compile shaders once (buildReady)
window.__hf = window.__hf || {};
window.__hf.buildReady = window.__hf.buildReady || {};
window.__hf.buildReady.leoveda = new Promise((res) => {
  for (const w of cache.values()) holder.add(w);
  renderer.compile(scene, camera);
  holder.clear();
  res();
});

// ---------- DOM ----------
const beatEls = [...document.querySelectorAll(".beat")];
const prog = document.getElementById("prog");
const fxEls = { warn: document.getElementById("fx-warn"), good: document.getElementById("fx-good"), x: document.getElementById("fx-x"), check: document.getElementById("fx-good") };
const glow = document.getElementById("glow");

const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const outBack = (k) => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * (k - 1) ** 3 + c1 * (k - 1) ** 2; };
const outCubic = (k) => 1 - (1 - k) ** 3;

function beatAt(t) {
  let lo = 0, hi = D.beats.length - 1;
  while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (D.beats[mid].start <= t) lo = mid; else hi = mid - 1; }
  return lo;
}

function render(t) {
  const i = beatAt(t), b = D.beats[i], lt = t - b.start;
  const prev = D.beats[i - 1];
  const sameModel = prev && prev.m === b.m && JSON.stringify(prev.p || {}) === JSON.stringify(b.p || {}) && prev.type !== "chapter";

  // ---- DOM beats ----
  beatEls.forEach((el, k) => {
    const on = k === i;
    el.style.display = on ? "flex" : "none";
    if (!on) return;
    const words = el.querySelectorAll(".w");
    words.forEach((w, j) => {
      const k2 = outCubic(clamp((lt - 0.05 - j * 0.055) / 0.28));
      w.style.opacity = k2;
      w.style.transform = `translateY(${(1 - k2) * 28}px) scale(${0.92 + 0.08 * k2})`;
    });
    el.querySelectorAll(".pop").forEach((p, j) => {
      const d = parseFloat(p.dataset.at || 0);
      const k2 = clamp((lt - d) / 0.35);
      p.style.opacity = k2;
      p.style.transform = `scale(${0.6 + 0.4 * outBack(k2)})`;
    });
    const big = el.querySelector(".count");
    if (big) { const v = parseFloat(big.dataset.v), k2 = outCubic(clamp(lt / 1.2)); big.textContent = (Number.isInteger(v) ? Math.round(v * k2) : (v * k2).toFixed(1)) + (big.dataset.suf || ""); }
  });
  prog.style.transform = `scaleX(${clamp(t / D.total)})`;

  // ---- fx overlays ----
  for (const k in fxEls) fxEls[k].style.opacity = 0;
  const fxk = b.fx && fxEls[b.fx] ? b.fx : null;
  const pulse = 0.85 + 0.15 * Math.sin(lt * 6);
  if (fxk) { const k2 = clamp((lt - 0.35) / 0.3); fxEls[fxk].style.opacity = k2; fxEls[fxk].style.transform = `scale(${(0.6 + 0.4 * outBack(k2)) * (fxk === "x" ? 1 : pulse)})`; }
  const gc = b.fx === "warn" || b.fx === "x" ? "255,59,79" : b.fx === "good" || b.fx === "check" ? "61,220,132" : b.fx === "night" ? "90,110,255" : "79,140,255";
  glow.style.background = `radial-gradient(circle at 50% 50%, rgba(${gc},${0.32 * pulse}) 0%, rgba(${gc},0) 62%)`;
  halo.material.color.set(`rgb(${gc})`);

  // ---- 3D ----
  holder.clear();
  const w = b.type === "chapter" || b.type === "follow" || b.type === "list" && !SHORT ? null : modelFor(b);
  if (w) {
    holder.add(w);
    const k = sameModel ? 1 : clamp(lt / 0.5);
    const s = sameModel ? 1 : 0.55 + 0.45 * outBack(k);
    w.scale.setScalar(s);
    const tot = t; // continuous spin across same-model beats
    w.rotation.set(Math.sin(tot * 0.5) * 0.12 + (b.p?.tilt ?? 0), (b.p?.spin === false ? 0 : tot * 0.35) + (sameModel ? 0 : (1 - k) * -1.2), 0);
    w.position.y = Math.sin(tot * 1.3) * 0.08;
    const g = w.userData.g;
    if (g.userData.anim) g.userData.anim(g, lt);
  }
  const push = clamp(lt / Math.max(1, b.dur));
  camera.position.set(Math.sin(t * 0.21) * 0.25, Math.cos(t * 0.17) * 0.15, (SHORT ? 9.2 : 8.4) - push * 0.6);
  camera.lookAt(0, 0, 0);
  dust.rotation.y = t * 0.02; dust.position.y = (t * 0.08) % 2;
  halo.material.opacity = w ? 0.45 * pulse : 0;
  renderer.render(scene, camera);
}

window.addEventListener("hf-seek", (e) => render(e.detail.time));
window.__leoRender = render;
render(0);
