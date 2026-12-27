// Leoveda procedural 3D models (three.js r170). Every model is built from
// primitives + seeded noise, so renders are deterministic.
import * as THREE from "./three.module.js";

// ---------- helpers ----------
export function hash(n) {
  const s = Math.sin(n * 127.1 + 311.7) * 43758.5453;
  return s - Math.floor(s);
}
function noise3(x, y, z, seed = 0) {
  return (
    Math.sin(x * 1.7 + seed) * Math.cos(y * 2.3 + seed * 0.7) * 0.5 +
    Math.sin(y * 3.1 + z * 1.3 + seed * 1.3) * 0.3 +
    Math.cos(z * 2.7 + x * 1.1 + seed * 2.1) * 0.2
  );
}
const MATS = {};
export function mat(color, o = {}) {
  const key = color + JSON.stringify(o);
  if (MATS[key]) return MATS[key];
  const m = new THREE.MeshPhysicalMaterial({
    color: new THREE.Color(color),
    roughness: o.rough ?? 0.38,
    metalness: o.metal ?? 0.0,
    clearcoat: o.coat ?? 0.6,
    clearcoatRoughness: 0.35,
    sheen: o.sheen ?? 0.4,
    sheenColor: new THREE.Color(o.sheenColor ?? "#ffffff"),
    emissive: new THREE.Color(o.emissive ?? "#000000"),
    emissiveIntensity: o.ei ?? 1,
    transparent: !!o.opacity,
    opacity: o.opacity ?? 1,
    side: o.double ? THREE.DoubleSide : THREE.FrontSide,
    flatShading: !!o.flat,
  });
  MATS[key] = m;
  return m;
}
function mesh(geo, m, pos = [0, 0, 0], rot = [0, 0, 0], scl = [1, 1, 1]) {
  const x = new THREE.Mesh(geo, m);
  x.position.set(...pos);
  x.rotation.set(...rot);
  x.scale.set(...scl);
  return x;
}
export function blob(r = 1, amp = 0.1, seed = 1, freq = 1.6, detail = 64) {
  const g = new THREE.SphereGeometry(r, detail, Math.round(detail * 0.75));
  const p = g.attributes.position;
  const v = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i);
    const n = noise3(v.x * freq, v.y * freq, v.z * freq, seed);
    v.multiplyScalar(1 + amp * n);
    p.setXYZ(i, v.x, v.y, v.z);
  }
  g.computeVertexNormals();
  return g;
}
function folds(r, amp, seed) {
  // brain-like ridges
  const g = new THREE.SphereGeometry(r, 160, 120);
  const p = g.attributes.position;
  const v = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i);
    const n =
      Math.abs(Math.sin(v.x * 9 + Math.sin(v.y * 5 + seed) * 2.2)) +
      Math.abs(Math.sin(v.z * 8 + Math.cos(v.x * 4) * 2.0 + seed));
    v.multiplyScalar(1 + amp * (n * 0.5 - 0.5));
    p.setXYZ(i, v.x, v.y, v.z);
  }
  g.computeVertexNormals();
  return g;
}
function tube(points, r, m, seg = 64, rs = 16) {
  const c = new THREE.CatmullRomCurve3(points.map((q) => new THREE.Vector3(...q)));
  return new THREE.Mesh(new THREE.TubeGeometry(c, seg, r, rs, false), m);
}
function lathe(profile, m, seg = 64) {
  return new THREE.Mesh(
    new THREE.LatheGeometry(profile.map(([x, y]) => new THREE.Vector2(x, y)), seg),
    m
  );
}
function rbox(w, h, d, r, m) {
  const s = new THREE.Shape();
  const x = -w / 2, y = -h / 2;
  s.moveTo(x + r, y);
  s.lineTo(x + w - r, y);
  s.quadraticCurveTo(x + w, y, x + w, y + r);
  s.lineTo(x + w, y + h - r);
  s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  s.lineTo(x + r, y + h);
  s.quadraticCurveTo(x, y + h, x, y + h - r);
  s.lineTo(x, y + r);
  s.quadraticCurveTo(x, y, x + r, y);
  const g = new THREE.ExtrudeGeometry(s, {
    depth: d, bevelEnabled: true, bevelThickness: Math.min(0.04, d / 4),
    bevelSize: Math.min(0.04, r / 2), bevelSegments: 4, curveSegments: 12,
  });
  g.translate(0, 0, -d / 2);
  return new THREE.Mesh(g, m);
}
function capsule(r, len, m) {
  return new THREE.Mesh(new THREE.CapsuleGeometry(r, len, 12, 32), m);
}
function chain(points, radii, m, n = 40) {
  // metaball-like organ made of overlapping blobs along a curve
  const c = new THREE.CatmullRomCurve3(points.map((q) => new THREE.Vector3(...q)));
  const g = new THREE.Group();
  for (let i = 0; i <= n; i++) {
    const t = i / n;
    const r = radii[0] + (radii[1] - radii[0]) * Math.sin(Math.PI * Math.min(1, t * 1.1)) ** 0.6 * (1 - t * 0.35) + radii[2] * t;
    const s = new THREE.Mesh(blob(r, 0.04, i, 2, 32), m);
    s.position.copy(c.getPoint(t));
    g.add(s);
  }
  return g;
}

// ---------- models ----------
const B = {};

B.heart = (o) => {
  const g = new THREE.Group();
  const red = mat(o.color ?? "#c4243b", { coat: 0.9, sheen: 0.6, sheenColor: "#ff9aa8" });
  const body = mesh(blob(1, 0.07, 3, 1.4), red, [0, -0.1, 0], [0, 0, 0.35], [1.0, 1.15, 0.9]);
  const tip = mesh(new THREE.ConeGeometry(0.75, 1.1, 48), red, [0.32, -1.0, 0], [0, 0, 0.6 + Math.PI], [1, 1, 0.85]);
  const la = mesh(blob(0.55, 0.08, 5), red, [-0.55, 0.55, -0.1]);
  const ra = mesh(blob(0.6, 0.08, 7), mat("#a51d32", { coat: 0.8 }), [0.55, 0.55, 0.05]);
  const aorta = tube([[0.0, 0.5, 0], [0.05, 1.35, 0], [-0.45, 1.75, 0], [-0.95, 1.35, 0], [-1.0, 0.8, -0.1]], 0.26, mat("#d9405a", { coat: 0.9 }));
  const pulm = tube([[0.3, 0.6, 0.3], [0.45, 1.35, 0.35], [0.95, 1.55, 0.2]], 0.22, mat("#4a68c9", { coat: 0.8 }));
  const vc = tube([[0.85, 0.3, -0.2], [0.95, 1.2, -0.25], [0.9, 1.8, -0.3]], 0.2, mat("#3753ad", { coat: 0.8 }));
  g.add(body, tip, la, ra, aorta, pulm, vc);
  // coronary vessels
  const cv = mat("#f5d36b", { coat: 0.5, emissive: "#3a2a00" });
  g.add(tube([[-0.2, 0.4, 0.85], [-0.05, -0.2, 0.95], [0.25, -0.9, 0.7]], 0.045, cv));
  g.add(tube([[0.3, 0.35, 0.8], [0.6, -0.1, 0.75], [0.75, -0.6, 0.45]], 0.04, cv));
  g.userData.anim = (m, t) => {
    const b = 1 + 0.06 * Math.max(0, Math.sin(t * 7.5)) ** 4;
    m.scale.setScalar(b);
  };
  g.scale.setScalar(0.95);
  return g;
};

B.brain = (o) => {
  const g = new THREE.Group();
  const pink = mat(o.color ?? "#e99aa8", { rough: 0.5, coat: 0.5, sheen: 0.8, sheenColor: "#ffd0d8" });
  g.add(mesh(folds(1, 0.07, 1), pink, [-0.52, 0.1, 0], [0, 0, 0], [0.62, 0.82, 1.15]));
  g.add(mesh(folds(1, 0.07, 4), pink, [0.52, 0.1, 0], [0, 0, 0], [0.62, 0.82, 1.15]));
  g.add(mesh(folds(0.55, 0.06, 7), mat("#d98494", { rough: 0.5 }), [0, -0.55, -0.75], [0.3, 0, 0], [1.1, 0.6, 0.8]));
  g.add(tube([[0, -0.4, -0.3], [0, -1.0, -0.45], [0, -1.5, -0.5]], 0.17, mat("#d47e8e")));
  g.userData.anim = (m, t) => { m.rotation.x = Math.sin(t * 0.8) * 0.06; };
  return g;
};

B.stomach = (o) => {
  const m = mat(o.color ?? "#e4877a", { coat: 0.8, sheen: 0.7, sheenColor: "#ffc6b8" });
  const g = chain([[-0.9, 1.3, 0], [-0.6, 0.6, 0.1], [-0.2, -0.3, 0.1], [0.5, -0.65, 0], [1.1, -0.2, 0], [1.25, 0.3, 0]], [0.32, 0.92, -0.2], m);
  g.add(tube([[-1.05, 1.25, 0], [-1.2, 1.9, -0.1]], 0.2, m));
  if (o.fx === "reflux" || o.fx === "warn") {
    const acid = mat("#c8ff3a", { emissive: "#6a9a00", ei: 0.9, opacity: 0.75 });
    g.add(mesh(blob(0.6, 0.15, 9), acid, [-0.2, -0.35, 0.25], [0, 0, 0], [1.2, 0.6, 0.6]));
  }
  g.position.x = -0.1;
  g.userData.anim = (m2, t) => { m2.scale.y = 1 + Math.sin(t * 2) * 0.02; };
  return g;
};

B.liver = (o) => {
  const g = new THREE.Group();
  const m = mat(o.color ?? (o.fat ? "#c98a4a" : "#7d2226"), { coat: 0.9, sheen: 0.4 });
  g.add(mesh(blob(1, 0.08, 2, 1.2), m, [-0.3, 0, 0], [0, 0, -0.25], [1.55, 0.75, 0.75]));
  g.add(mesh(blob(0.75, 0.08, 6, 1.2), m, [0.95, -0.15, 0.1], [0, 0, 0.4], [1.0, 0.6, 0.6]));
  g.add(mesh(blob(0.28, 0.05, 8), mat("#4f8a3a", { coat: 0.9 }), [0.1, -0.7, 0.35], [0, 0, 0], [0.7, 1.1, 0.7]));
  if (o.fat) for (let i = 0; i < 18; i++) g.add(mesh(blob(0.13 + hash(i) * 0.1, 0.1, i), mat("#f4cf52", { coat: 0.9 }), [(hash(i + 1) - 0.5) * 2.6, (hash(i + 2) - 0.5) * 0.9, 0.55 + hash(i + 3) * 0.2]));
  return g;
};

B.kidney = (o) => {
  const g = new THREE.Group();
  const m = mat(o.color ?? "#9a2f33", { coat: 0.9 });
  for (const s of [-1, 1]) {
    const k = mesh(new THREE.TorusGeometry(0.42, 0.42, 32, 64, Math.PI * 1.35), m, [s * 0.95, 0, 0], [0, 0, s > 0 ? Math.PI * 0.82 : Math.PI * 0.18 + Math.PI], [1, 1.45, 0.7]);
    k.scale.set(1, 1.45, 0.7);
    g.add(k);
    g.add(tube([[s * 0.6, -0.1, 0.1], [s * 0.35, -0.9, 0.1], [s * 0.15, -1.7, 0]], 0.06, mat("#f1d36a")));
  }
  g.add(tube([[0, 1.4, -0.2], [0, -1.6, -0.2]], 0.15, mat("#c42e3e", { coat: 0.8 })));
  return g;
};

B.lungs = (o) => {
  const g = new THREE.Group();
  const m = mat(o.color ?? (o.fx === "warn" ? "#7c6466" : "#ea8b97"), { rough: 0.55, sheen: 0.9, sheenColor: "#ffd6dc" });
  g.add(mesh(blob(1, 0.06, 2, 1.3), m, [-0.72, -0.1, 0], [0, 0, 0.12], [0.62, 1.15, 0.55]));
  g.add(mesh(blob(1, 0.06, 5, 1.3), m, [0.72, -0.1, 0], [0, 0, -0.12], [0.66, 1.15, 0.55]));
  const tr = mat("#e8d4c8", { rough: 0.4 });
  g.add(tube([[0, 1.65, 0], [0, 0.65, 0]], 0.15, tr));
  g.add(tube([[0, 0.7, 0], [-0.35, 0.35, 0], [-0.6, 0.0, 0.1]], 0.1, tr));
  g.add(tube([[0, 0.7, 0], [0.35, 0.35, 0], [0.6, 0.0, 0.1]], 0.1, tr));
  g.userData.anim = (mm, t) => { const b = 1 + Math.sin(t * 2.2) * 0.05; mm.scale.set(b, 1 + Math.sin(t * 2.2) * 0.03, b); };
  return g;
};

B.intestine = (o) => {
  const g = new THREE.Group();
  const pts = [];
  for (let i = 0; i < 80; i++) { const a = i * 0.55; pts.push([Math.sin(a) * (0.35 + (i % 9) * 0.07), 0.9 - i * 0.022, Math.cos(a) * 0.35]); }
  g.add(tube(pts, 0.17, mat(o.color ?? "#e7998b", { coat: 0.8, sheen: 0.8 }), 400, 16));
  g.add(tube([[-1.1, -1.0, 0], [-1.2, 0.6, 0.1], [0, 1.2, 0.2], [1.2, 0.6, 0.1], [1.15, -1.1, 0]], 0.26, mat("#cf7d70", { coat: 0.8 }), 120, 20));
  if (o.fx === "good") for (let i = 0; i < 24; i++) g.add(mesh(new THREE.CapsuleGeometry(0.04, 0.12, 6, 12), mat("#5fe08a", { emissive: "#0d5a24" }), [(hash(i) - 0.5) * 2, (hash(i + 7) - 0.5) * 2, 0.6], [0, 0, hash(i + 3) * 3]));
  return g;
};

B.muscle = (o) => {
  const g = new THREE.Group();
  const prof = [];
  for (let i = 0; i <= 20; i++) { const y = -1.6 + i * 0.16; prof.push([0.05 + Math.sin((i / 20) * Math.PI) * 0.75, y]); }
  const m = lathe(prof, mat(o.color ?? "#b8323c", { rough: 0.45, coat: 0.7, sheen: 0.8, sheenColor: "#ff9a9a" }));
  m.rotation.z = 0.35;
  g.add(m);
  for (let i = 0; i < 9; i++) { const f = lathe(prof.map(([x, y]) => [x * 0.18, y * 0.9]), mat("#d8505a", { coat: 0.6 })); const a = (i / 9) * Math.PI * 2; f.position.set(Math.cos(a) * 0.55, 0, Math.sin(a) * 0.55); f.rotation.z = 0.35; g.add(f); }
  g.add(mesh(new THREE.CylinderGeometry(0.1, 0.12, 0.7, 20), mat("#f2ece0"), [0.62, 1.75, 0], [0, 0, 0.35]));
  g.add(mesh(new THREE.CylinderGeometry(0.1, 0.12, 0.7, 20), mat("#f2ece0"), [-0.62, -1.75, 0], [0, 0, 0.35]));
  g.userData.anim = (mm, t) => { const s = 1 + Math.max(0, Math.sin(t * 2.5)) * 0.08; mm.scale.set(s, 1 / s, s); };
  return g;
};

B.nerve = (o) => {
  const g = new THREE.Group();
  const m = mat(o.color ?? "#ffd166", { emissive: "#ff9e1f", ei: 0.9, coat: 0.3 });
  g.add(mesh(blob(0.45, 0.12, 2), m));
  for (let i = 0; i < 9; i++) {
    const a = (i / 9) * Math.PI * 2, r = 1.2 + hash(i) * 0.8;
    g.add(tube([[0, 0, 0], [Math.cos(a) * r * 0.5, Math.sin(a) * r * 0.5, hash(i + 2) - 0.5], [Math.cos(a + 0.4) * r, Math.sin(a + 0.4) * r, (hash(i + 5) - 0.5) * 1.2]], 0.05, m, 32, 8));
  }
  g.add(tube([[0, -0.2, 0], [0.3, -1.2, 0.2], [-0.2, -2.2, 0], [0.2, -3, 0]], 0.09, m));
  return g;
};

B.glass = (o) => {
  const g = new THREE.Group();
  const gl = new THREE.MeshPhysicalMaterial({ color: "#dff3ff", roughness: 0.05, transparent: true, opacity: 0.22, side: THREE.DoubleSide, clearcoat: 1, depthWrite: false });
  g.add(lathe([[0, -1.2], [0.72, -1.2], [0.85, 1.2], [0.8, 1.2], [0.67, -1.12], [0, -1.12]], gl));
  const lvl = o.level ?? 0.75;
  const water = mat(o.color ?? "#3fa9f5", { opacity: 0.92, emissive: "#0b3a66", ei: 0.6, coat: 1, rough: 0.1 });
  const h = 2.2 * lvl;
  g.add(mesh(new THREE.CylinderGeometry(0.66 + 0.12 * lvl, 0.66, h, 48), water, [0, -1.12 + h / 2, 0]));
  return g;
};

B.chai = (o) => {
  const g = new THREE.Group();
  const cup = mat(o.color ?? "#f4efe6", { coat: 1, rough: 0.2 });
  g.add(lathe([[0, -0.7], [0.55, -0.7], [0.85, 0.6], [0.8, 0.62], [0.5, -0.62], [0, -0.62]], cup));
  g.add(mesh(new THREE.TorusGeometry(0.3, 0.07, 16, 32, Math.PI * 1.2), cup, [0.88, 0.0, 0], [0, 0, -Math.PI * 0.6]));
  g.add(mesh(new THREE.CylinderGeometry(0.78, 0.78, 0.04, 48), mat("#b5713a", { coat: 0.9, rough: 0.15 }), [0, 0.45, 0]));
  g.add(mesh(new THREE.CylinderGeometry(1.3, 1.1, 0.1, 64), cup, [0, -0.78, 0]));
  const steam = mat("#ffffff", { opacity: 0.25, emissive: "#ffffff", ei: 0.3 });
  const st = new THREE.Group();
  for (let i = 0; i < 3; i++) st.add(tube([[-0.3 + i * 0.3, 0.6, 0], [-0.1 + i * 0.3, 1.1, 0.1], [-0.35 + i * 0.3, 1.6, 0], [-0.15 + i * 0.3, 2.1, 0]], 0.05, steam, 40, 8));
  g.add(st);
  g.userData.anim = (m, t) => { st.position.y = (t * 0.3) % 0.4; };
  return g;
};

B.clock = (o) => {
  const g = new THREE.Group();
  g.add(mesh(new THREE.CylinderGeometry(1.3, 1.3, 0.3, 64), mat(o.color ?? "#2b3a55", { metal: 0.3, rough: 0.35 }), [0, 0, 0], [Math.PI / 2, 0, 0]));
  g.add(mesh(new THREE.CylinderGeometry(1.15, 1.15, 0.32, 64), mat("#f7f3ea"), [0, 0, 0.01], [Math.PI / 2, 0, 0]));
  for (let i = 0; i < 12; i++) { const a = (i / 12) * Math.PI * 2; g.add(mesh(new THREE.BoxGeometry(0.06, i % 3 ? 0.12 : 0.22, 0.05), mat("#1c2433"), [Math.sin(a) * 0.95, Math.cos(a) * 0.95, 0.18], [0, 0, -a])); }
  const hh = new THREE.Group(), mh = new THREE.Group();
  hh.add(mesh(new THREE.BoxGeometry(0.09, 0.55, 0.04), mat("#1c2433"), [0, 0.25, 0]));
  mh.add(mesh(new THREE.BoxGeometry(0.06, 0.85, 0.04), mat("#e63946"), [0, 0.4, 0]));
  hh.position.z = mh.position.z = 0.21;
  g.add(hh, mh);
  g.userData.anim = (m, t) => { mh.rotation.z = -t * 2.2; hh.rotation.z = -t * 0.18 - 1; };
  return g;
};

B.phone = (o) => {
  const g = new THREE.Group();
  g.add(rbox(1.3, 2.6, 0.14, 0.18, mat("#111418", { metal: 0.5, rough: 0.3 })));
  const scr = rbox(1.18, 2.46, 0.02, 0.14, mat("#2f7df6", { emissive: o.night ? "#3a6cff" : "#1d4fbf", ei: 1.4, rough: 0.2 }));
  scr.position.z = 0.09;
  g.add(scr);
  g.rotation.set(-0.15, 0.35, 0.08);
  return g;
};

B.pill = (o) => {
  const g = new THREE.Group();
  const n = o.count ?? 3;
  for (let i = 0; i < n; i++) {
    const p = new THREE.Group();
    const a = mesh(new THREE.CapsuleGeometry(0.32, 0.5, 12, 32), mat(o.color ?? "#e63946", { coat: 1, rough: 0.15 }));
    const half = mesh(new THREE.CylinderGeometry(0.325, 0.325, 0.42, 32), mat("#f7f7f2", { coat: 1, rough: 0.15 }), [0, -0.22, 0]);
    p.add(a, half);
    p.position.set((i - (n - 1) / 2) * 1.0, Math.sin(i * 2) * 0.3, 0);
    p.rotation.set(0.4 * i, 0, 0.6 + i * 0.7);
    g.add(p);
  }
  return g;
};

function cubes(color, n, size, spread, seed) {
  const g = new THREE.Group();
  const m = mat(color, { rough: 0.6, coat: 0.2 });
  const geo = new THREE.BoxGeometry(size, size, size);
  for (let i = 0; i < n; i++) {
    const r = Math.sqrt(hash(i + seed)) * spread, a = hash(i + seed + 50) * Math.PI * 2;
    const y = -1 + (1 - r / spread) * spread * 0.8 * hash(i + seed + 9);
    g.add(mesh(geo, m, [Math.cos(a) * r, y, Math.sin(a) * r], [hash(i) * 3, hash(i + 1) * 3, hash(i + 2) * 3]));
  }
  return g;
}
B.salt = (o) => {
  const g = cubes("#f8f8f4", 140, 0.09, 1.2, 3);
  const shaker = new THREE.Group();
  shaker.add(mesh(new THREE.CylinderGeometry(0.45, 0.5, 1.3, 48), mat("#dfe9f5", { coat: 1, rough: 0.15, opacity: 0.85 }), [0, 0, 0]));
  shaker.add(mesh(new THREE.SphereGeometry(0.46, 48, 24, 0, Math.PI * 2, 0, Math.PI / 2), mat("#c0c6cf", { metal: 0.8, rough: 0.3 }), [0, 0.65, 0]));
  shaker.position.set(1.1, 0.4, -0.3);
  shaker.rotation.z = 0.6;
  g.add(shaker);
  return g;
};
B.sugar = (o) => {
  const g = new THREE.Group();
  const m = mat("#ffffff", { rough: 0.75, coat: 0.1 });
  const geo = new THREE.BoxGeometry(0.55, 0.55, 0.55);
  const n = o.count ?? 7;
  for (let i = 0; i < n; i++) g.add(mesh(geo, m, [((i % 3) - 1) * 0.62, -0.8 + Math.floor(i / 3) * 0.6, (hash(i) - 0.5) * 0.4], [0, hash(i) * 0.5, 0]));
  g.add(cubes("#ffffff", 60, 0.06, 1.4, 7));
  return g;
};

B.cells = (o) => {
  const g = new THREE.Group();
  // red-blood-cell style: rounded rim (torus) + thinner centre
  const geo = new THREE.TorusGeometry(0.36, 0.15, 24, 48);
  const disc = new THREE.CylinderGeometry(0.38, 0.38, 0.12, 40);
  const m = mat(o.color ?? "#d62839", { coat: 0.9, sheen: 0.8, sheenColor: "#ff8a95", double: true });
  for (let i = 0; i < (o.count ?? 22); i++) {
    const c = new THREE.Group();
    c.add(mesh(geo, m), mesh(disc, m, [0, 0, 0], [Math.PI / 2, 0, 0]));
    c.position.set((hash(i) - 0.5) * 4, (hash(i + 11) - 0.5) * 3.2, (hash(i + 23) - 0.5) * 2);
    c.rotation.set(hash(i + 3) * 3, hash(i + 4) * 3, 0);
    g.add(c);
  }
  g.userData.anim = (mm, t) => { mm.children.forEach((c, i) => { c.rotation.x += 0; c.position.x = ((hash(i) - 0.5) * 4 + t * 0.35 + 2) % 4 - 2; c.rotation.y = t * (0.3 + hash(i) * 0.5); }); };
  return g;
};

B.fat = (o) => {
  const g = new THREE.Group();
  const m = mat(o.color ?? "#f3c64f", { coat: 0.9, sheen: 0.6, rough: 0.3 });
  for (let i = 0; i < 26; i++) g.add(mesh(blob(0.32 + hash(i) * 0.3, 0.12, i), m, [(hash(i + 1) - 0.5) * 2.6, (hash(i + 2) - 0.5) * 2.2, (hash(i + 3) - 0.5) * 1.4]));
  return g;
};

B.bacteria = (o) => {
  const g = new THREE.Group();
  const m = mat(o.color ?? (o.fx === "good" ? "#4fd18b" : "#8bd13f"), { coat: 0.8, emissive: "#173d0a", sheen: 0.8 });
  for (let i = 0; i < 12; i++) {
    const b = new THREE.Group();
    b.add(capsule(0.16, 0.55, m));
    for (let k = 0; k < 6; k++) b.add(tube([[0, -0.3 + k * 0.12, 0.12], [0.25, -0.25 + k * 0.12, 0.3], [0.4, -0.3 + k * 0.12, 0.5]], 0.012, m, 12, 4));
    b.position.set((hash(i) - 0.5) * 3.4, (hash(i + 9) - 0.5) * 2.8, (hash(i + 4) - 0.5) * 1.5);
    b.rotation.set(hash(i + 1) * 3, hash(i + 2) * 3, hash(i + 3) * 3);
    g.add(b);
  }
  g.userData.anim = (mm, t) => mm.children.forEach((c, i) => (c.rotation.z = hash(i) * 3 + t * 0.6));
  return g;
};

B.drop = (o) => {
  const g = new THREE.Group();
  const prof = [];
  for (let i = 0; i <= 30; i++) { const a = (i / 30) * Math.PI; const y = -Math.cos(a); const r = Math.sin(a) * (1 - 0.55 * Math.max(0, y)) ** 1.6; prof.push([Math.max(0.001, r), y * 1.15]); }
  g.add(lathe(prof, new THREE.MeshPhysicalMaterial({ color: o.color ?? "#3fb2ff", roughness: 0.05, transparent: true, opacity: 0.9, clearcoat: 1, emissive: "#0a3a6e", emissiveIntensity: 0.5 })));
  if (o.level !== undefined) g.scale.setScalar(0.6 + 0.4 * o.level);
  return g;
};

B.bed = () => {
  const g = new THREE.Group();
  g.add(rbox(3.2, 0.35, 1.8, 0.08, mat("#6b4a33", { rough: 0.6 })));
  g.children[0].rotation.x = Math.PI / 2;
  g.add(mesh(new THREE.BoxGeometry(3.0, 0.3, 1.7), mat("#e9eef7", { rough: 0.8 }), [0, 0.3, 0]));
  g.add(mesh(blob(0.45, 0.05, 2), mat("#ffffff", { rough: 0.8 }), [-1.1, 0.6, 0], [0, 0, 0], [1, 0.4, 1.4]));
  g.add(mesh(new THREE.BoxGeometry(1.9, 0.12, 1.75), mat("#3d5a99", { rough: 0.8 }), [0.5, 0.5, 0]));
  g.add(mesh(new THREE.BoxGeometry(0.2, 1.2, 1.8), mat("#6b4a33"), [-1.6, 0.5, 0]));
  g.rotation.set(0.35, -0.5, 0);
  return g;
};

B.bone = (o) => {
  const g = new THREE.Group();
  const m = mat(o.color ?? "#f1e9d8", { rough: 0.55, coat: 0.3 });
  g.add(mesh(new THREE.CylinderGeometry(0.25, 0.25, 2.4, 32), m));
  for (const s of [-1, 1]) for (const d of [-1, 1]) g.add(mesh(blob(0.38, 0.05, s + d * 3), m, [d * 0.25, s * 1.25, 0]));
  if (o.weak) for (let i = 0; i < 40; i++) g.add(mesh(new THREE.SphereGeometry(0.04, 8, 6), mat("#7a6a55"), [(hash(i) - 0.5) * 0.5, (hash(i + 3) - 0.5) * 2.2, 0.24]));
  g.rotation.z = 0.7;
  return g;
};

B.joint = (o) => {
  const g = new THREE.Group();
  const m = mat("#f1e9d8", { rough: 0.5, coat: 0.3 });
  g.add(mesh(new THREE.CylinderGeometry(0.3, 0.42, 1.6, 40), m, [0, 1.05, 0]));
  g.add(mesh(blob(0.48, 0.05, 2), m, [-0.2, 0.25, 0], [0, 0, 0], [1, 0.7, 1]));
  g.add(mesh(blob(0.48, 0.05, 4), m, [0.2, 0.25, 0], [0, 0, 0], [1, 0.7, 1]));
  g.add(mesh(new THREE.CylinderGeometry(0.4, 0.28, 1.6, 40), m, [0, -1.05, 0]));
  const cart = mat(o.fx === "warn" ? "#c96b5b" : "#8fd3ff", { coat: 1, rough: 0.15, emissive: o.fx === "warn" ? "#4a0e08" : "#0b3a55", opacity: 0.85 });
  g.add(mesh(new THREE.CylinderGeometry(0.62, 0.62, o.fx === "warn" ? 0.05 : 0.14, 48), cart, [0, -0.15, 0]));
  g.add(mesh(blob(0.28, 0.05, 6), m, [0, 0.2, 0.55], [0, 0, 0], [1, 1, 0.5]));
  g.add(mesh(new THREE.CylinderGeometry(0.13, 0.16, 1.5, 24), m, [0.42, -1.0, -0.1]));
  return g;
};

B.eye = () => {
  const g = new THREE.Group();
  g.add(mesh(new THREE.SphereGeometry(1, 64, 48), mat("#f8f6f2", { coat: 1, rough: 0.15 })));
  g.add(mesh(new THREE.CircleGeometry(0.48, 64), mat("#3a7d5c", { rough: 0.3 }), [0, 0, 1.001]));
  g.add(mesh(new THREE.CircleGeometry(0.2, 48), mat("#05070a", { rough: 0.1 }), [0, 0, 1.003]));
  for (let i = 0; i < 6; i++) g.add(tube([[Math.cos(i) * 0.98, Math.sin(i) * 0.98, 0], [Math.cos(i) * 0.8, Math.sin(i) * 0.75, 0.55], [Math.cos(i) * 0.6, Math.sin(i) * 0.6, 0.8]], 0.012, mat("#e0454f"), 16, 4));
  g.userData.anim = (m, t) => { m.rotation.y = Math.sin(t * 0.9) * 0.35; };
  return g;
};

B.hair = (o) => {
  const g = new THREE.Group();
  g.add(mesh(new THREE.SphereGeometry(1.4, 64, 32, 0, Math.PI * 2, 0, Math.PI / 2.4), mat("#e0b394", { rough: 0.5 }), [0, -1.1, 0]));
  const hm = mat(o.color ?? "#1d1410", { rough: 0.35, coat: 0.6, sheen: 0.6 });
  const n = o.count ?? 120;
  for (let i = 0; i < n; i++) {
    const a = hash(i) * Math.PI * 2, r = Math.sqrt(hash(i + 7)) * 1.1;
    const x = Math.cos(a) * r, z = Math.sin(a) * r, y = -1.1 + Math.sqrt(Math.max(0, 1.96 - r * r));
    const len = 0.7 + hash(i + 2) * 0.5;
    g.add(tube([[x, y, z], [x * 1.15, y + len * 0.5, z * 1.15], [x * 1.4 + 0.1, y + len, z * 1.4]], 0.018, hm, 10, 4));
  }
  g.userData.anim = (m, t) => { m.rotation.y = t * 0.3; };
  return g;
};

B.dumbbell = () => {
  const g = new THREE.Group();
  const m = mat("#2a2f38", { metal: 0.7, rough: 0.35 });
  g.add(mesh(new THREE.CylinderGeometry(0.12, 0.12, 2.6, 24), mat("#b8c0cc", { metal: 0.9, rough: 0.25 }), [0, 0, 0], [0, 0, Math.PI / 2]));
  for (const s of [-1, 1]) for (const k of [0, 1]) g.add(mesh(new THREE.CylinderGeometry(0.75 - k * 0.12, 0.75 - k * 0.12, 0.22, 48), m, [s * (0.95 + k * 0.24), 0, 0], [0, 0, Math.PI / 2]));
  g.rotation.set(0.3, 0.4, 0.2);
  return g;
};

B.waist = (o) => {
  const g = new THREE.Group();
  g.add(mesh(blob(1, 0.03, 2), mat("#d8a27e", { rough: 0.5, sheen: 0.4 }), [0, 0, 0], [0, 0, 0], [1.25 * (o.big ? 1.25 : 1), 1.3, 1.0 * (o.big ? 1.25 : 1)]));
  g.add(mesh(new THREE.TorusGeometry(1.29 * (o.big ? 1.25 : 1), 0.045, 12, 96), mat("#ffd23f", { emissive: "#5a4100" }), [0, -0.1, 0], [Math.PI / 2, 0, 0], [1, 0.8, 1]));
  return g;
};

B.scale = (o) => {
  const g = new THREE.Group();
  g.add(rbox(2.4, 2.4, 0.25, 0.3, mat("#e9edf2", { coat: 1, rough: 0.2 })));
  g.children[0].rotation.x = -Math.PI / 2.4;
  const d = mesh(new THREE.CylinderGeometry(0.45, 0.45, 0.05, 48), mat("#111820", { emissive: "#0b2033" }), [0, 0.35, 0.55], [Math.PI / 2 - Math.PI / 2.4 + Math.PI / 2, 0, 0]);
  g.add(d);
  return g;
};

B.hormone = (o) => {
  const g = new THREE.Group();
  const atoms = [[0, 0, 0], [0.9, 0.5, 0], [1.8, 0, 0], [1.8, -1, 0], [0.9, -1.5, 0], [0, -1, 0], [-0.9, 0.5, 0.2], [2.7, 0.5, 0], [0.9, 1.4, 0.3], [-1.6, 0, 0.4]];
  const bonds = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0], [0, 6], [2, 7], [1, 8], [6, 9]];
  const c = o.color ?? "#7c5cff";
  atoms.forEach((p, i) => g.add(mesh(new THREE.SphereGeometry(i % 3 ? 0.28 : 0.36, 32, 24), mat(i % 4 === 3 ? "#ff5d73" : c, { coat: 1, rough: 0.2, emissive: "#140a40" }), p)));
  bonds.forEach(([a, b]) => g.add(tube([atoms[a], atoms[b]], 0.08, mat("#d8dcef", { coat: 0.8 }), 2, 12)));
  g.position.set(-0.5, 0.4, 0);
  return g;
};

B.battery = (o) => {
  const g = new THREE.Group();
  const shell = new THREE.MeshPhysicalMaterial({ color: "#cfe6ff", roughness: 0.08, transparent: true, opacity: 0.25, clearcoat: 1, side: THREE.DoubleSide, depthWrite: false });
  g.add(rbox(1.5, 2.8, 1.5, 0.25, shell));
  g.add(mesh(new THREE.BoxGeometry(0.6, 0.25, 0.6), mat("#c0c6cf", { metal: 0.8, rough: 0.3 }), [0, 1.55, 0]));
  const fill = mesh(new THREE.BoxGeometry(1.28, 2.56, 1.28), mat("#3ddc84", { emissive: "#0d5a2a", ei: 1 }), [0, 0, 0]);
  g.add(fill);
  const from = o.from ?? 0.9, to = o.to ?? 0.15;
  const cA = new THREE.Color("#3ddc84"), cB = new THREE.Color("#ff3b3b"), cM = new THREE.Color("#ffc53d");
  g.userData.anim = (m, t) => {
    const k = Math.min(1, t / 2.2), e = 1 - (1 - k) ** 3;
    const lv = Math.max(0.03, from + (to - from) * e);
    fill.scale.y = lv; fill.position.y = -1.28 + 1.28 * lv;
    const c = lv > 0.5 ? cM.clone().lerp(cA, (lv - 0.5) * 2) : cB.clone().lerp(cM, lv * 2);
    fill.material = mat("#" + c.getHexString(), { emissive: "#" + c.clone().multiplyScalar(0.35).getHexString(), ei: 1 });
  };
  return g;
};

B.bust = (o) => {
  const g = new THREE.Group();
  const m = mat(o.color ?? "#8fb4ff", { rough: 0.35, coat: 0.8, emissive: "#14244a", opacity: 0.92 });
  g.add(mesh(blob(0.62, 0.02, 2), m, [0, 1.25, 0], [0, 0, 0], [0.85, 1.05, 0.95]));
  g.add(mesh(new THREE.CylinderGeometry(0.24, 0.3, 0.5, 32), m, [0, 0.55, 0]));
  g.add(mesh(blob(1, 0.02, 4), m, [0, -0.55, 0], [0, 0, 0], [1.35, 0.95, 0.6]));
  if (o.organ) { const x = build(o.organ, {}); x.scale.setScalar(0.28); x.position.set(o.organ === "heart" ? 0.25 : 0, o.organ === "brain" ? 1.3 : o.organ === "stomach" || o.organ === "liver" ? -0.85 : -0.25, 0.7); g.add(x); }
  return g;
};

B.herb = (o) => {
  const g = new THREE.Group();
  const kind = o.herb ?? "leaf";
  const c = o.color ?? (kind === "seeds" ? "#a66a3a" : kind === "roots" ? "#d79a3a" : kind === "resin" ? "#5a3a22" : "#3fae5a");
  if (kind === "leaf") {
    const s = new THREE.Shape();
    s.moveTo(0, 0); s.bezierCurveTo(0.5, 0.3, 0.55, 1.0, 0, 1.6); s.bezierCurveTo(-0.55, 1.0, -0.5, 0.3, 0, 0);
    const geo = new THREE.ExtrudeGeometry(s, { depth: 0.03, bevelEnabled: true, bevelThickness: 0.02, bevelSize: 0.02, bevelSegments: 2 });
    for (let i = 0; i < 9; i++) { const a = (i / 9) * Math.PI * 2; g.add(mesh(geo, mat(c, { coat: 0.8, rough: 0.3, sheen: 0.5, double: true }), [0, -0.6, 0], [0.5 + hash(i) * 0.3, a, 0.9 + hash(i + 2) * 0.3])); }
    g.add(mesh(new THREE.CylinderGeometry(0.05, 0.08, 1.2, 12), mat("#5b8a3a"), [0, -1.1, 0]));
  } else if (kind === "seeds") {
    for (let i = 0; i < 14; i++) g.add(mesh(blob(0.32, 0.05, i), mat(c, { rough: 0.6, coat: 0.3 }), [(hash(i) - 0.5) * 2.4, (hash(i + 5) - 0.5) * 1.6, (hash(i + 9) - 0.5) * 1.2], [hash(i) * 3, hash(i + 1) * 3, 0], [0.6, 1.0, 0.4]));
  } else if (kind === "resin") {
    for (let i = 0; i < 7; i++) g.add(mesh(blob(0.35 + hash(i) * 0.25, 0.25, i), mat(c, { rough: 0.25, coat: 1 }), [(hash(i) - 0.5) * 2, (hash(i + 5) - 0.5) * 1.4, 0]));
  } else if (kind === "powder") {
    g.add(mesh(new THREE.CylinderGeometry(1.4, 1.0, 0.5, 64, 1, true), mat("#6b4a33", { double: true }), [0, -0.8, 0]));
    g.add(mesh(blob(1.1, 0.05, 3), mat(c, { rough: 0.9, coat: 0 }), [0, -0.6, 0], [0, 0, 0], [1, 0.45, 1]));
  } else {
    for (let i = 0; i < 6; i++) g.add(tube([[0, 0.8, 0], [(hash(i) - 0.5) * 0.8, 0, (hash(i + 3) - 0.5) * 0.8], [(hash(i + 1) - 0.5) * 1.8, -1.2, (hash(i + 4) - 0.5) * 1.2]], 0.12 - i * 0.01, mat(c, { rough: 0.6 }), 32, 10));
  }
  return g;
};

B.gauge = (o) => {
  const g = new THREE.Group();
  g.add(mesh(new THREE.CylinderGeometry(1.35, 1.35, 0.25, 64), mat("#20283a", { metal: 0.5, rough: 0.3 }), [0, 0, 0], [Math.PI / 2, 0, 0]));
  g.add(mesh(new THREE.CylinderGeometry(1.2, 1.2, 0.27, 64), mat("#f5f3ee"), [0, 0, 0], [Math.PI / 2, 0, 0]));
  const zones = [["#2ecc71", 0], ["#f1c40f", 1], ["#e74c3c", 2]];
  zones.forEach(([c, i]) => g.add(mesh(new THREE.TorusGeometry(0.95, 0.07, 8, 48, Math.PI / 2), mat(c, { emissive: c, ei: 0.3 }), [0, 0, 0.15], [0, 0, Math.PI * 1.25 - (i + 1) * (Math.PI / 2) + Math.PI / 4 - Math.PI / 4 * 0])));
  const needle = new THREE.Group();
  needle.add(mesh(new THREE.BoxGeometry(0.06, 0.95, 0.04), mat("#e63946"), [0, 0.45, 0]));
  needle.add(mesh(new THREE.CylinderGeometry(0.1, 0.1, 0.06, 24), mat("#1c2433"), [0, 0, 0], [Math.PI / 2, 0, 0]));
  needle.position.z = 0.18;
  g.add(needle);
  const to = o.to ?? 0.85;
  g.userData.anim = (m, t) => { const k = Math.min(1, t / 1.8); const e = 1 - (1 - k) ** 3; const v = 0.1 + (to - 0.1) * e + Math.sin(t * 9) * 0.01; needle.rotation.z = Math.PI * 0.75 - v * Math.PI * 1.5; };
  return g;
};

B.sun = () => {
  const g = new THREE.Group();
  g.add(mesh(new THREE.SphereGeometry(0.9, 64, 48), mat("#ffcf3f", { emissive: "#ff9d00", ei: 1.2 })));
  for (let i = 0; i < 12; i++) { const a = (i / 12) * Math.PI * 2; g.add(mesh(new THREE.ConeGeometry(0.14, 0.55, 16), mat("#ffb703", { emissive: "#ff8800", ei: 1 }), [Math.cos(a) * 1.3, Math.sin(a) * 1.3, 0], [0, 0, a - Math.PI / 2])); }
  g.userData.anim = (m, t) => { m.rotation.z = t * 0.3; };
  return g;
};

B.plate = (o) => {
  const g = new THREE.Group();
  g.add(lathe([[0, -0.1], [1.6, -0.1], [1.9, 0.12], [1.85, 0.14], [1.5, 0], [0, 0]], mat("#f7f5f0", { coat: 1, rough: 0.2 })));
  const foods = o.foods ?? ["#3fae5a", "#f4b942", "#c0392b", "#f5e6c8"];
  foods.forEach((c, i) => { const a = (i / foods.length) * Math.PI * 2; g.add(mesh(blob(0.45, 0.2, i), mat(c, { rough: 0.6 }), [Math.cos(a) * 0.8, 0.15, Math.sin(a) * 0.8], [0, 0, 0], [1, 0.45, 1])); });
  g.rotation.x = 0.55;
  return g;
};

export function build(name, o = {}) {
  const f = B[name] ?? B.heart;
  const g = f(o);
  g.userData.name = name;
  return g;
}
export const MODEL_NAMES = Object.keys(B);
