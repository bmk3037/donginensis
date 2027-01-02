// 제어반 3D: panel-core.js 가 낸 배치(mm)를 그대로 세운다. 그리는 것은 바뀔 때만(가만히 있으면 쉰다).
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

const PI = Math.PI, V3 = THREE.Vector3, SKY = 0xE9F0F9, IMG = new URL('../img/panel/sim/', import.meta.url).href, VER = '?v=4';
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), ease = k => { k = clamp(k); return 1 - (1 - k) ** 3; }, io = k => { k = clamp(k); return k * k * (3 - 2 * k); };
const FONT = '"Pretendard Variable",Pretendard,"Noto Sans KR",sans-serif';
const std = (color, roughness = 0.6, metalness = 0, more) => new THREE.MeshStandardMaterial({ color, roughness, metalness, ...more });
const M = {
  body: std(0xDADEE2, 0.48), inner: std(0xCDD3D9, 0.6), plate: std(0xE4E3DC, 0.5, 0.15), plinth: std(0x4A525D, 0.6), rubber: std(0x2A3038, 0.85), steel: std(0xC4CBD3, 0.34, 0.8), zinc: std(0xD2D7DC, 0.42, 0.6),
  sup: std(0x8E99A6, 0.5, 0.45), duct: std(0xC9CFD6, 0.7), nav: std(0x2C3644, 0.55), navs: std(0x252E3A, 0.6), green: std(0x39CF21, 0.45), black: std(0x20262D, 0.6), chrome: std(0xD7DCE1, 0.22, 0.9), copper: std(0xC9763F, 0.34, 0.85), light: std(0xEFF2F5, 0.5), hole: std(0x12161B, 0.9),
  blue: std(0x1857A5, 0.45), lw: std(0xFFFFFF, 0.25, 0, { emissive: 0xFFFFFF, emissiveIntensity: 0.25 }), lg: std(0x23B35A, 0.25, 0, { emissive: 0x1FD464, emissiveIntensity: 0.7 }), lr: std(0xB93226, 0.3), red: std(0xD8261B, 0.35), yel: std(0xF2C021, 0.5), 
};
const SIDE = { atv: M.navs, m262: M.nav, tm3: M.nav, mccb: std(0x3A4149, 0.6), mcb: std(0xE3E7EB, 0.5), smps: std(0xBFC6CE, 0.45, 0.4), nf: std(0xC6CCD3, 0.45, 0.4), sw: std(0x1F7E85, 0.5), rb: std(0x262C34, 0.6), ry: std(0x262C34, 0.6), spd: std(0xE3E7EB, 0.5), sr: std(0x262C34, 0.6), blue: std(0x1857A5, 0.5), safe: std(0xF4C20D, 0.5), tr: std(0x343A43, 0.6), apm: M.zinc, apmlh: M.zinc, bm: M.zinc };
/** 앞면에서 더 튀어나온 곳 [x, y, 너비, 높이, 더 나온 깊이] (부품 왼쪽 위 기준 mm) */
const pic = i => i.k === 'atv' ? 'atv' + i.f : i.k === 'spd' && i.w < 50 ? 'spd2' : i.k;
const POP = { m262: [[28, 9, 30, 47, 5], [99, 7, 17, 47, 9], [83, 63, 17, 27, 9]], tm3: [[5, 34, 17, 63, 8]], mccb: [[27, 37, 21.5, 58, 7], [30.5, 46, 14.5, 28, 16]], mcb: [[4.5, 42, 9, 17, 9], [22.4, 42, 9, 17, 9]], smps: [[14, 1, 36, 11, 4], [14, 113, 36, 11, 4]], rb: [[2, 33, 27.3, 25, 34]], ry: [[4.5, 21, 21.5, 27, 34]], spd: [[0, 22, 72, 46, 20]], sr: [[1.6, 23, 19.3, 53, 8]], tr: [[34, 26, 92, 98, 26]] };
const BACK = { rb: 35, ry: 35, tr: 120 };
const m4 = (x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) => new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(rx, ry, rz)).setPosition(x, y, z);
class Bag {                                            // 같은 재질은 한 덩어리로
  constructor() { this.m = new Map(); }
  add(mat, geo, mtx) { let g = geo.index ? geo.toNonIndexed() : geo.clone(); for (const k of Object.keys(g.attributes)) if (!['position', 'normal', 'uv'].includes(k)) g.deleteAttribute(k); g.clearGroups(); if (mtx) g.applyMatrix4(mtx); (this.m.get(mat) || this.m.set(mat, []).get(mat)).push(g); return this; }
  box(mat, w, h, d, x, y, z, rx = 0, ry = 0, rz = 0) { return this.add(mat, new THREE.BoxGeometry(w, h, d), m4(x, y, z, rx, ry, rz)); }
  rbox(mat, w, h, d, x, y, z, r = 0.004) { return this.add(mat, new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2.01, h / 2.01, d / 2.01)), m4(x, y, z)); }
  cyl(mat, r, h, x, y, z, ax = 'y', n = 24, r2 = r) { return this.add(mat, new THREE.CylinderGeometry(r2, r, h, n), m4(x, y, z, ax === 'z' ? PI / 2 : 0, 0, ax === 'x' ? PI / 2 : 0)); }
  build(shadow = true) { const g = new THREE.Group(); for (const [mat, l] of this.m) { const o = new THREE.Mesh(mergeGeometries(l), mat); o.castShadow = shadow; o.receiveShadow = true; g.add(o); } return g; }
}
const canvas = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return c; };
const ctex = c => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const mm = v => v / 1000;
const slotTex = ctex(canvas(64, 64, (g, W, H) => { g.fillStyle = '#C9CFD6'; g.fillRect(0, 0, W, H); g.fillStyle = '#707A86'; g.fillRect(20, 18, 24, 46); }));
slotTex.wrapS = slotTex.wrapT = THREE.RepeatWrapping;
const railTex = ctex(canvas(128, 64, (g, W, H) => { const l = g.createLinearGradient(0, 0, 0, H); l.addColorStop(0, '#E6EAEE'); l.addColorStop(0.22, '#AEB6BF'); l.addColorStop(0.28, '#D9DEE3'); l.addColorStop(0.72, '#CFD5DB'); l.addColorStop(0.78, '#98A1AB'); l.addColorStop(1, '#DDE2E7'); g.fillStyle = l; g.fillRect(0, 0, W, H); g.fillStyle = '#5E6873'; g.beginPath(); g.roundRect(34, 24, 60, 16, 8); g.fill(); }));
railTex.wrapS = THREE.RepeatWrapping;

const LCD = { 1: [42.5, 62.8, 64.7, 38.7], 2: [50.5, 74.6, 76.9, 45.9], 3: [62.3, 92, 94.8, 56.7], 4: [66.7, 98.6, 101.6, 60.7], 5: [88.5, 136.7, 111.7, 66.7], 6: [103.5, 136.7, 111.7, 66.7], 7: [163.5, 136.7, 111.7, 66.7], 8: [242.5, 136.7, 111.7, 66.7], cu: [68.3, 194.6, 92.3, 55.1] };
const num = (v, d = 1) => v.toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
/** 표시창: 고른 모터 용량에 맞는 운전 값 */
function lcd(kw, volt) {
  return ctex(canvas(640, 400, (g, w, h) => {
    const k = '#15202B', f = (b, s) => `${b} ${s}px ${FONT}`; g.fillStyle = '#DCE3DF'; g.fillRect(0, 0, w, h); g.fillStyle = k; g.fillRect(0, 0, w, 62); g.textBaseline = 'middle'; g.fillStyle = '#F2F6F4'; g.font = f(700, 42); g.fillText('RUN', 20, 33); g.textAlign = 'right'; g.fillText('Term', w - 20, 33);
    g.fillStyle = k; g.textAlign = 'center'; g.font = f(800, 168); g.fillText('50.0', w / 2 - 62, 164); g.textAlign = 'left'; g.font = f(700, 66); g.fillText('Hz', w / 2 + 150, 196); g.fillStyle = '#7E8A88'; g.fillRect(20, 250, w - 40, 4);
    g.fillStyle = k; const s = kw >= 300 ? 44 : 50; g.font = f(700, s); const a = kw * 1000 / (1.732 * volt * 0.8), d = kw >= 100 ? 0 : 1; g.fillText(`${num(a * 0.84, d)} A`, 24, 294); g.fillText('1,482 rpm', 24, 360); g.textAlign = 'right'; g.fillText(`${volt} V`, w - 24, 294); g.fillText(`${num(kw * 0.79, d)} kW`, w - 24, 360);
  }));
}
/** 문에 달린 화면: 고른 구성대로 그린다 */
function hmi(c, P, en, W = 1024, H = 614) {
  return ctex(canvas(W, H, (g) => {
    const f = (b, s) => `${b} ${s}px ${FONT}`, t = (x, y, s, sz, col, b = 700, al = 'left') => { g.font = f(b, sz); g.fillStyle = col; g.textAlign = al; g.fillText(s, x, y); }; g.textBaseline = 'middle';
    g.fillStyle = '#EEF3F9'; g.fillRect(0, 0, W, H); g.fillStyle = '#1857A5'; g.fillRect(0, 0, W, 78); t(28, 41, P.drives.length ? (en ? 'MOTOR CONTROL' : '모터 운전 현황') : (en ? 'PROCESS MONITOR' : '설비 운전 현황'), 36, '#fff', 800); g.fillStyle = '#fff'; g.beginPath(); g.roundRect(W - 306, 20, 138, 40, 20); g.fill(); g.fillStyle = '#1B7F46'; g.beginPath(); g.arc(W - 282, 40, 8, 0, 7); g.fill(); t(W - 264, 41, en ? 'RUN' : '운전 중', 24, '#1B7F46', 800); t(W - 28, 41, '14:28', 30, '#fff', 700, 'right');
    const card = (x, y, w, h) => { g.fillStyle = '#fff'; g.strokeStyle = '#C9D6E6'; g.lineWidth = 2; g.beginPath(); g.roundRect(x, y, w, h, 10); g.fill(); g.stroke(); };
    const L = P.drives.length ? P.drives.slice(0, 6).map((d, i) => [d.tag, num(50 - i * 1.3) + ' Hz', num(d.motor * 1000 / (1.732 * c.volt * 0.8) * (0.84 - i * 0.03), d.motor >= 100 ? 0 : 1) + ' A', d.motor + ' kW']) : [['TT-101', '58.7 ℃', en ? 'Tank temp.' : '탱크 온도', ''], ['PT-101', '4.2 bar', en ? 'Pressure' : '토출 압력', ''], ['FT-101', '128 m³/h', en ? 'Flow' : '유량', ''], ['LT-101', '72 %', en ? 'Level' : '수위', '']];
    const n = L.length, cols = n > 4 ? 3 : n > 1 ? 2 : 1, rows = Math.ceil(n / cols), cw = (W - 56 - (cols - 1) * 16) / cols, top = 98, ah = rows > 1 ? 292 : 176, ch = (ah - (rows - 1) * 14) / rows;
    L.forEach((r, i) => { const x = 28 + (i % cols) * (cw + 16), y = top + Math.floor(i / cols) * (ch + 14); card(x, y, cw, ch); g.fillStyle = '#1B9E55'; g.beginPath(); g.arc(x + 26, y + 30, 9, 0, 7); g.fill(); t(x + 46, y + 31, r[0], 27, '#0A2A55', 800); t(x + cw - 18, y + 31, r[3], 22, '#43506A', 600, 'right'); t(x + 20, y + ch * 0.66, r[1], cols > 2 ? 38 : 46, '#0A2A55', 800); t(x + cw - 18, y + ch * 0.68, r[2], cols > 2 ? 24 : 28, '#43506A', 700, 'right'); });
    const y0 = top + ah + 16, h0 = H - y0 - 84; card(28, y0, W - 56, h0); g.strokeStyle = '#E2E9F2'; g.lineWidth = 2; for (let i = 1; i < 4; i++) { g.beginPath(); g.moveTo(40, y0 + h0 * i / 4); g.lineTo(W - 40, y0 + h0 * i / 4); g.stroke(); }
    [['#1857A5', 0.34, 1, 5], ['#E8820C', 0.68, 2.4, 4]].forEach(([col, b, ph, lw]) => { g.strokeStyle = col; g.lineWidth = lw; g.beginPath(); for (let i = 0; i <= 150; i++) { const v = b + 0.08 * Math.sin(i * 0.11 + ph) + 0.035 * Math.sin(i * 0.37 + ph * 2) + 0.02 * Math.sin(i * 0.9), x = 40 + (W - 80) * i / 150, y = y0 + h0 * v; i ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke(); });
    (en ? ['OVERVIEW', 'TREND', 'ALARM', 'SETUP'] : ['전체 보기', '추세', '알람', '설정']).forEach((s, i) => { const w = (W - 56 - 36) / 4, x = 28 + i * (w + 12); g.fillStyle = i ? '#fff' : '#1857A5'; g.strokeStyle = '#1857A5'; g.lineWidth = 2; g.beginPath(); g.roundRect(x, H - 68, w, 52, 8); g.fill(); g.stroke(); t(x + w / 2, H - 41, s, 25, i ? '#1857A5' : '#fff', 800, 'center'); });
  }));
}

export class Panel3D {
  constructor(el, { en = false, phone = false, onPick = () => {}, onState = () => {} } = {}) {
    Object.assign(this, { el, en, phone, onPick, onState, open: true, tex: {}, ld: new THREE.TextureLoader(), run: 0 });
    const r = this.r = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'high-performance', preserveDrawingBuffer: false });
    r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.toneMapping = THREE.NeutralToneMapping; r.toneMappingExposure = 1.02; el.prepend(r.domElement); r.domElement.setAttribute('aria-hidden', 'true'); r.domElement.style.touchAction = 'pan-y';
    const s = this.s = new THREE.Scene(); s.background = new THREE.Color(SKY); const pm = new THREE.PMREMGenerator(r); s.environment = pm.fromScene(new RoomEnvironment(), 0.03).texture; s.environmentIntensity = 0.5;
    s.add(new THREE.HemisphereLight(0xFFFFFF, 0xC3CEDB, 0.55)); const sun = this.sun = new THREE.DirectionalLight(0xFFFAF2, 2.1); sun.castShadow = true; sun.shadow.mapSize.setScalar(phone ? 1024 : 2048); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.012; sun.shadow.radius = 5; s.add(sun, sun.target);
    const ft = ctex(canvas(512, 512, (g, W) => { const a = g.createRadialGradient(W / 2, W / 2, 0, W / 2, W / 2, W / 2); a.addColorStop(0, 'rgba(196,208,224,.95)'); a.addColorStop(0.45, 'rgba(208,219,233,.7)'); a.addColorStop(1, 'rgba(233,240,249,0)'); g.fillStyle = a; g.fillRect(0, 0, W, W); })), fg = new THREE.PlaneGeometry(2, 2), fl = this.fl = new THREE.Group(), f1 = new THREE.Mesh(fg, new THREE.MeshBasicMaterial({ map: ft, transparent: true, depthWrite: false, toneMapped: false })), f2 = new THREE.Mesh(fg, new THREE.ShadowMaterial({ opacity: 0.16, color: 0x0A2A55 })); f2.receiveShadow = true; f2.position.z = 0.001; fl.add(f1, f2); fl.rotation.x = -PI / 2; s.add(fl);
    this.cam = new THREE.PerspectiveCamera(26, 1.5, 0.1, 80); const c = this.ctl = new OrbitControls(this.cam, r.domElement); Object.assign(c, { enableDamping: true, dampingFactor: 0.09, enablePan: false, enableZoom: false, maxPolarAngle: PI * 0.53, minPolarAngle: PI * 0.18 });
    c.addEventListener('change', () => this.wake()); c.addEventListener('start', () => { this.fly = null; this.wake(); });
    this.lab = document.createElement('div'); this.lab.className = 'ps-lab'; this.lab.setAttribute('aria-hidden', 'true'); el.append(this.lab);
    this.still = matchMedia('(prefers-reduced-motion: reduce)').matches; this.t0 = 0; new ResizeObserver(() => this.resize()).observe(el); this.pickSetup(); this.resize();
  }
  load(n) { return this.tex[n] || (this.tex[n] = new Promise(ok => this.ld.load(IMG + n + '.webp' + VER, t => { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.wrapS = THREE.RepeatWrapping; ok(t); }, undefined, () => ok(null)))); }
  async set(L, { play = true } = {}) {
    const id = ++this.run, need = new Set(); for (const i of L.items) if (i.k === 'term') { need.add('t25'); need.add('tpe'); } else if (i.k !== 'pe') need.add(pic(i));
    const T = {}; await Promise.all([...need].map(async n => { T[n] = await this.load(n); })); await document.fonts.ready; if (id !== this.run) return;
    if (this.g) { this.s.remove(this.g); this.g.traverse(o => { if (o.geometry) o.geometry.dispose(); if (o.userData.own) o.material.map?.dispose(); }); }
    this.T = T; this.L = L; const g = this.g = new THREE.Group(); this.s.add(g); this.parts = []; this.doors = []; this.mats = {};
    const X = this.X = x => mm(x - L.W / 2), Y = this.Y = y => mm(L.base + L.H - y); this.Zp = mm(-L.D / 2 + 30);    // 취부판 앞면
    g.add(this.shell(L)); g.add(this.inside(L)); for (const i of L.items) { const o = this.item(i, L); o.position.set(X(i.x + i.w / 2), Y(i.y + i.h / 2), this.Zp + (i.zone || i.k === 'atv' || i.k[0] === 'a' && i.k !== 'atv' || i.k === 'bm' || i.k === 'mccb' || i.k === 'tr' ? 0.002 : 0.012)); o.userData = { i, z: o.position.z }; g.add(o); this.parts.push(o); }
    this.doorset(L); this.dims(L); this.fl.scale.set(mm(L.W) * 0.5 + 1.7, 2.3, 1);
    const q = Math.max(mm(L.W), mm(L.H + L.base)); this.sun.position.set(-q * 0.9, q * 1.7, q * 1.9); this.sun.target.position.set(0, mm(L.H) / 2, 0); const sc = this.sun.shadow.camera; Object.assign(sc, { left: -q * 1.15, right: q * 1.15, top: q * 1.05, bottom: -q * 1.05, near: 0.1, far: q * 6 }); sc.updateProjectionMatrix();
    this.swing = this.open ? 1 : 0; this.view(this.vw || 'iso', true); if (play && !this.still) this.build(0.9); else this.place(1); this.wake(400);
  }
  /* ---- 외함 ---- */
  shell(L) {
    const b = new Bag(), W = mm(L.W), H = mm(L.H), D = mm(L.D), B = mm(L.base), t = 0.018, cy = B + H / 2, fz = D / 2;
    b.box(M.body, W, H, 0.004, 0, cy, -D / 2 + 0.002); b.box(M.inner, W - 0.01, H - 0.01, 0.002, 0, cy, -D / 2 + 0.006);
    for (const s of [-1, 1]) b.rbox(M.body, t, H, D, s * (W / 2 - t / 2), cy, 0, 0.005); b.rbox(M.body, W, t, D, 0, B + H - t / 2, 0, 0.005); b.rbox(M.body, W, t, D, 0, B + t / 2, 0, 0.005);
    const e = mm(Math.min(L.edge, 44));
    L.bays.forEach((q, i) => { const x0 = this.X(q.x), x1 = this.X(q.x + q.w), w = x1 - x0, cx = (x0 + x1) / 2, z = fz - 0.012;    // 문틀
      for (const s of [-1, 1]) { b.box(M.body, e, H - 0.004, 0.02, s < 0 ? x0 + e / 2 : x1 - e / 2, cy, z); b.box(M.rubber, 0.008, H - e * 2 + 0.02, 0.006, s < 0 ? x0 + e - 0.006 : x1 - e + 0.006, cy, fz + 0.001); }
      b.box(M.body, w, e, 0.02, cx, B + H - e / 2, z); b.box(M.body, w, e, 0.02, cx, B + e / 2, z); for (const y of [B + H - e + 0.006, B + e - 0.006]) b.box(M.rubber, w - e * 2 + 0.012, 0.008, 0.006, cx, y, fz + 0.001);
      if (i) b.box(M.inner, 0.03, H - 0.02, D - 0.03, x0, cy, 0); });
    if (L.base) { b.rbox(M.plinth, W - 0.008, B, D - 0.02, 0, B / 2, 0, 0.004); const k = L.cool.includes('roof') ? 0 : 1; if (k) { const xs = L.bays.length > 1 ? [...new Set(L.bays.flatMap(q => [q.x + 45, q.x + q.w - 45]))] : [45, L.W - 45]; for (const x of xs) for (const z of [-D / 2 + 0.05, D / 2 - 0.05]) { b.cyl(M.steel, 0.016, 0.014, this.X(x), B + H + 0.007, z); b.add(M.steel, new THREE.TorusGeometry(0.021, 0.0058, 10, 24), m4(this.X(x), B + H + 0.037, z)); } } }
    else for (const x of [-1, 1]) for (const y of [-1, 1]) b.rbox(M.steel, 0.05, 0.03, 0.006, x * (W / 2 - 0.05), cy + y * (H / 2 + 0.012), -D / 2 + 0.004);
    if (L.cool.includes('roof')) { b.rbox(M.body, W + 0.12, 0.014, D + 0.16, 0, B + H + 0.055, 0.02, 0.004); b.rbox(M.body, W + 0.12, 0.05, 0.01, 0, B + H + 0.032, D / 2 + 0.096, 0.003); for (const x of [-1, 1]) b.box(M.body, 0.03, 0.05, D - 0.1, x * (W / 2 - 0.06), B + H + 0.025, 0); }
    if (L.vent) for (const q of L.bays) { const vw = mm(Math.min(q.w - 200, 620)), vd = D - 0.16, x = this.X(q.x + q.w / 2), y = B + H; b.rbox(M.body, vw, 0.012, vd, x, y + 0.046, 0, 0.004); b.box(M.hole, vw - 0.05, 0.032, vd - 0.05, x, y + 0.018, 0); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box(M.body, 0.016, 0.04, 0.016, x + sx * (vw / 2 - 0.02), y + 0.02, sz * (vd / 2 - 0.02)); for (let i = 0; i < 2; i++) b.box(M.body, vw - 0.02, 0.005, vd - 0.02, x, y + 0.014 + i * 0.014, 0); }
    if (L.cool.startsWith('ac')) for (const sd of L.th?.acs > 1 ? [1, -1] : [1]) { const h = L.wall ? 0.42 : 0.72, d = Math.min(0.3, D - 0.04), w = 0.19 * sd, x = sd * W / 2 + w / 2, y = B + H * 0.62; b.rbox(M.light, Math.abs(w), h, d, x, y, 0, 0.012); for (let i = 0; i < 9; i++) { b.box(M.plinth, 0.004, 0.007, d - 0.07, x + w / 2, y - h * 0.38 + i * 0.019, 0); b.box(M.plinth, 0.004, 0.007, d - 0.07, x + w / 2, y + h * 0.16 + i * 0.019, 0); } }
    return b.build();
  }
  inside(L) {
    const g = new THREE.Group(), b = new Bag(), X = this.X, Y = this.Y, Z = this.Zp; if (L.kind === 'panel') for (const q of L.bays) b.rbox(M.plate, mm(q.w - L.edge * 2), mm(L.H - L.edge * 2), 0.003, X(q.x + q.w / 2), Y(L.H / 2), Z - 0.0015, 0.001);
    else for (const q of L.bays) for (const s of [0.09, 0.91]) b.box(M.zinc, 0.03, mm(L.H - 60), 0.03, X(q.x + q.w * s), Y(L.H / 2), Z);
    g.add(b.build()); const dz = 0.06;
    for (const d of L.ducts) { const w = mm(d.w), h = mm(d.h), v = d.v, t = slotTex.clone(); t.repeat.set((v ? d.h : d.w) / 10, 1); t.needsUpdate = true; const sl = std(0xFFFFFF, 0.7, 0, { map: t }), tv = v ? t : t, mt = v ? [sl, sl, M.duct, M.duct, M.duct, M.duct] : [M.duct, M.duct, sl, sl, M.duct, M.duct];
      const geo = new THREE.BoxGeometry(w, h, dz - 0.008); if (v) { const u = geo.attributes.uv; for (let i = 0; i < 8; i++) { const a = u.getX(i); u.setXY(i, u.getY(i), a); } } else { const u = geo.attributes.uv; for (let i = 8; i < 12; i++) u.setY(i, 1 - u.getY(i)); }
      const o = new THREE.Mesh(geo, mt); o.position.set(X(d.x + d.w / 2), Y(d.y + d.h / 2), Z + (dz - 0.008) / 2); o.castShadow = o.receiveShadow = true; const lid = new THREE.Mesh(new RoundedBoxGeometry(w, h, 0.009, 2, 0.003), M.duct); lid.position.z = dz / 2; lid.receiveShadow = lid.castShadow = true; o.add(lid); g.add(o); }
    for (const d of L.rails) { const t = railTex.clone(); t.repeat.set(d.w / 25, 1); t.needsUpdate = true; const o = new THREE.Mesh(new THREE.BoxGeometry(mm(d.w), mm(d.h), 0.0075), [M.zinc, M.zinc, M.zinc, M.zinc, std(0xFFFFFF, 0.4, 0.55, { map: t }), M.zinc]); o.position.set(X(d.x + d.w / 2), Y(d.y + d.h / 2), Z + 0.006); o.receiveShadow = true; g.add(o); }
    return g;
  }
  fmat(n) { return this.mats[n] || (this.mats[n] = std(0xFFFFFF, n.startsWith('atv') || n.startsWith('apm') || n === 'bm' ? 0.5 : 0.55, 0, { map: this.T[n], alphaTest: n.startsWith('atv') ? 0.5 : 0 })); }
  face(n, i, w, h, r, z) { // 앞 그림의 한 부분을 그대로 붙인 판
    const g = new THREE.PlaneGeometry(mm(r[2]), mm(r[3])), u = g.attributes.uv; for (let k = 0; k < 4; k++) u.setXY(k, (r[0] + u.getX(k) * r[2]) / w, 1 - (r[1] + (1 - u.getY(k)) * r[3]) / h);
    const o = new THREE.Mesh(g, this.fmat(n)); o.position.set(mm(r[0] + r[2] / 2 - w / 2), mm(h / 2 - r[1] - r[3] / 2), z); o.receiveShadow = true; return o;
  }
  item(i, L) {
    const g = new THREE.Group(), b = new Bag(), w = mm(i.w), h = mm(i.h), d = mm(i.d), side = SIDE[i.k] || M.nav;
    if (i.k === 'atv') {
      const n = 'atv' + i.f, e = i.f < 5; b.rbox(M.navs, w * (e ? 0.995 : 1), h * (e ? 0.94 : 1), 0.012, 0, 0, 0.006, 0.003); b.rbox(M.navs, w * 0.935, h * 0.93, d - 0.014, 0, -h * 0.005, d / 2 - 0.002, 0.006);
      const gy = e ? i.w * 0.303 : 82, gh = e ? i.w * 0.985 : 262; b.rbox(M.green, w * 0.955, mm(gh), 0.03, 0, h / 2 - mm(gy + gh / 2), d - 0.0165, 0.006); g.add(this.face(n, i, i.w, i.h, [0, 0, i.w, i.h], d));
      const k = e ? [i.w * 0.222, i.w * 0.318, i.w * 0.602, i.w * 0.865] : [(i.w - 150) / 2, 107, 150, 214.8]; b.rbox(M.nav, mm(k[2]), mm(k[3]), 0.016, mm(k[0] + k[2] / 2 - i.w / 2), h / 2 - mm(k[1] + k[3] / 2), d + 0.0045, 0.006); g.add(this.face(n, i, i.w, i.h, [k[0] + 3, k[1] + 3, k[2] - 6, k[3] - 6], d + 0.0127)); g.add(this.lcd(LCD[i.f], i, d + 0.0131, i.motor, L.c.volt));
      for (let s of [-1, 1]) for (let q = 0; q < 9; q++) b.box(M.hole, 0.002, h * 0.022, d * 0.62, s * w * 0.4675, h * 0.22 - q * h * 0.045, d * 0.5);
    } else if (i.k === 'term') {
      const pe = Math.min(4, Math.round(i.n / 5)), n = i.n - pe, pw = 5.2; for (const [t, c, off] of [['t25', n, 0], ['tpe', pe, n]]) if (c) { const ge = new THREE.BoxGeometry(mm(c * pw), h, d); const u = ge.attributes.uv; for (let k = 16; k < 20; k++) u.setX(k, u.getX(k) * c); const sd = t === 'tpe' ? M.yel : std(0xC2C9D1, 0.6), o = new THREE.Mesh(ge, [sd, sd, sd, sd, this.fmat(t), sd]); o.position.set(mm(4 + (off + c / 2) * pw - i.w / 2), 0, d / 2); o.castShadow = o.receiveShadow = true; g.add(o); }
      for (const s of [-1, 1]) b.rbox(M.plinth, 0.004, h * 1.02, d * 0.8, s * (w / 2 - 0.002), 0, d * 0.4, 0.001);
    } else if (i.k === 'apm' || i.k === 'apmlh' || i.k === 'bm') {
      const f = [[0, 440], [440, 700], [1430, 275]]; b.rbox(M.zinc, w - 0.004, h, d - 0.07, 0, 0, (d - 0.07) / 2, 0.003); for (const [y, q] of f) { b.rbox(M.nav, w - 0.003, mm(q - 3), 0.07, 0, h / 2 - mm(y + q / 2), d - 0.0355, 0.003); g.add(this.face(i.k, i, i.w, i.h, [2, y + 2, i.w - 4, q - 6], d + 0.0002)); }
      g.add(this.face(i.k, i, i.w, i.h, [0, 1141, i.w, 288], d - 0.0695)); const cols = i.w > 300 ? 2 : 1, cw = i.w / cols; for (let c = 0; c < cols; c++) for (let q = 0; q < 3; q++) { const x = mm((c + 0.5) * cw - i.w / 2), y = h / 2 - mm(1166 + q * 84 + 25); b.rbox(M.copper, mm(cw - 44), 0.05, 0.012, x, y, d - 0.04, 0.002); for (const s of [-1, 1]) b.cyl(M.chrome, 0.011, 0.01, x + s * mm(cw / 2 - 46), y, d - 0.03, 'z', 6); }
      for (let c = 0; c < cols; c++) { const x = mm((c + 0.5) * cw - i.w / 2), dw = mm(cw * 0.74), dh = 0.052, dd = 0.3; for (const s of [-1, 1]) { b.box(M.zinc, 0.004, dh, dd, x + s * dw / 2, h / 2 + dh / 2, d * 0.45); b.box(M.zinc, dw, dh, 0.004, x, h / 2 + dh / 2, d * 0.45 + s * dd / 2); } b.box(M.hole, dw - 0.004, 0.002, dd - 0.004, x, h / 2 + 0.003, d * 0.45); }
      b.rbox(M.zinc, w - 0.006, 0.206, d - 0.03, 0, -h / 2 - 0.103, (d - 0.03) / 2, 0.003); for (let c = 0; c < cols; c++) { const x = mm((c + 0.5) * cw - i.w / 2); b.box(M.sup, mm(cw - 44), 0.15, 0.004, x, -h / 2 - 0.1, d - 0.029); for (const s of [-1, 1]) b.box(M.steel, 0.006, 0.15, 0.014, x + s * mm(cw / 2 - 20), -h / 2 - 0.1, d - 0.026); }
    } else if (i.k === 'apmcu') {
      b.rbox(M.nav, w - 0.002, h, 0.024, 0, 0, d - 0.013, 0.004); g.add(this.face('apmcu', i, i.w, i.h, [2, 2, i.w - 4, i.h - 4], d)); const k = [39, 158, 152, 204]; b.rbox(M.green, mm(k[2]), mm(k[3]), 0.014, mm(k[0] + k[2] / 2 - i.w / 2), h / 2 - mm(k[1] + k[3] / 2), d + 0.005, 0.006); g.add(this.face('apmcu', i, i.w, i.h, [k[0] + 3, k[1] + 3, k[2] - 6, k[3] - 6], d + 0.0122)); g.add(this.lcd(LCD.cu, i, d + 0.0126, L.c.kw, L.c.volt));
    } else if (i.k === 'pe') {                       // 접지 바: 동판에 나사, 받침 둘
      b.rbox(M.copper, w, h, 0.005, 0, 0, d - 0.004, 0.001); for (const q of [-1, 1]) b.box(M.zinc, 0.016, h * 0.8, d - 0.006, q * (w / 2 - 0.03), 0, (d - 0.006) / 2); const n = Math.max(4, Math.round(i.w / 34)); for (let q = 0; q < n; q++) b.cyl(M.chrome, 0.0052, 0.006, -w / 2 + w * (q + 0.5) / n, 0, d + 0.0005, 'z', 6);
    } else {
      const back = mm(BACK[i.k] || i.d - Math.max(0, ...(POP[i.k] || []).map(p => p[4]))); b.rbox(side, w - 0.0006, h, back, 0, 0, back / 2, 0.0015); g.add(this.face(pic(i), i, i.w, i.h, [0, 0, i.w, i.h], back + 0.0003));
      const sx = i.w / { mccb: 74.5, tr: 160, smps: 63.5, spd: 72 }[i.k] || 1, sy = i.h / { mccb: 130.4, tr: 150 }[i.k] || 1;
      for (const p of POP[i.k] || []) { const q = [p[0] * sx, p[1] * sy, p[2] * sx, p[3] * sy], pz = mm(p[4]); b.rbox(i.k === 'rb' || i.k === 'mcb' ? SIDE.blue : i.k === 'ry' ? M.light : i.k === 'spd' ? SIDE.mcb : i.k === 'sr' ? SIDE.safe : i.k === 'tr' ? M.copper : M.black, mm(q[2]), mm(q[3]), pz, mm(q[0] + q[2] / 2 - i.w / 2), h / 2 - mm(q[1] + q[3] / 2), back + pz / 2, 0.001); g.add(this.face(pic(i), i, i.w, i.h, q, back + pz + 0.0004)); }
    }
    g.add(b.build()); return g;
  }
  lcd(r, i, z, kw, volt) { const key = 'lcd' + kw + volt, m = this.mats[key] || (this.mats[key] = new THREE.MeshBasicMaterial({ map: lcd(kw, volt), toneMapped: false })), o = new THREE.Mesh(new THREE.PlaneGeometry(mm(r[2]), mm(r[3])), m); o.position.set(mm(r[0] + r[2] / 2 - i.w / 2), mm(i.h / 2 - r[1] - r[3] / 2), z); return o; }
  /* ---- 문 ---- */
  doorset(L) {
    const H = mm(L.H), D = mm(L.D), B = mm(L.base), th = 0.022;
    L.bays.forEach((q, bi) => {
      const dbl = q.w >= 1000, leaves = dbl ? [[q.x, q.w / 2, -1], [q.x + q.w / 2, q.w / 2, 1]] : [[q.x, q.w, L.bays.length === 2 && bi === 0 ? -1 : 1]];
      for (const [x, w, side] of leaves) {              // side 1: 오른쪽 경첩
        const P = new THREE.Group(), hx = this.X(side > 0 ? x + w : x), b = new Bag(), W = mm(w) - 0.004, cx = -side * mm(w) / 2; P.position.set(hx, B + H / 2, D / 2 + 0.004);
        b.rbox(M.body, W, H - 0.004, th, cx, 0, th / 2, 0.005); b.box(M.inner, W - 0.05, H - 0.05, 0.004, cx, 0, -0.001); if (bi === 0 && side === leaves.at(-1)[2] && !L.wall) { const lo = Math.max(...L.door.filter(e => e.k[0] === 'l' || e.k === 'hmi').map(e => e.y + e.h), L.H * 0.3), hi = Math.min(...L.door.filter(e => e.k === 'grille' && e.x < q.x + q.w).map(e => e.y), L.H * 0.86); if (hi - lo > 310) { const py = H / 2 - mm((lo + hi) / 2) - 0.02; b.rbox(M.body, Math.min(0.3, W - 0.2), 0.22, 0.03, cx, py, -0.018, 0.006); b.box(M.light, Math.min(0.27, W - 0.23), 0.06, 0.012, cx, py + 0.13, -0.014); } } for (const s of [-1, 1]) b.box(M.zinc, 0.022, H - 0.14, 0.014, cx + s * (W / 2 - 0.05), 0, -0.008);
        for (const y of [-0.36, 0, 0.36]) b.cyl(M.steel, 0.007, 0.07, side * 0.001, y * H, 0.012, 'y', 12);
        if (!L.door.length) { b.rbox(M.nav, 0.033, 0.16, 0.024, cx - side * (W / 2 - 0.045), 0.02, th + 0.012, 0.012); this.louver(b, cx, -H / 2 + 0.28, mm(Math.min(w - 120, 300)), 0.3, th); if (bi === 0 || w > 500) this.louver(b, cx, H / 2 - 0.24, mm(Math.min(w - 120, 300)), 0.18, th); }
        const dz = o => { o.position.x -= hx; o.position.y -= B + H / 2; o.position.z += th; P.add(o); return o; };
        for (const e of L.door) { const ex = e.x + e.w / 2; if (ex < q.x || ex >= q.x + q.w) continue; const on = e.k === 'hmi' || e.k === 'plate' || e.k[0] === 'l' || e.k === 'sel' || e.k === 'estop' ? (!dbl || side < 0) : ex >= x && ex < x + w; if (!on) continue; let px = ex; if (dbl && !['handle', 'grille'].includes(e.k)) px = ex - q.w / 4; if (e.k === 'handle') px = dbl ? x + (side > 0 ? 45 : w - 45) : side > 0 ? x + 45 : x + w - 45; this.fit(e, this.X(px), this.Y(e.y + e.h / 2), dz, b, hx, B + H / 2, th, L); }
        const m = b.build(); P.add(m); P.userData = { side, t: L.bays.length > 2 }; this.g.add(P); this.doors.push(P);
      }
    });
  }
  louver(b, x, y, w, h, z) { b.rbox(M.body, w, h, 0.012, x, y, z + 0.004, 0.006); const n = Math.round(h / 0.0142); for (let i = 0; i < n; i++) { const yy = y + h / 2 - 0.012 - i * (h - 0.022) / (n - 1); b.box(M.plinth, w - 0.03, 0.0035, 0.003, x, yy, z + 0.0104); b.box(M.body, w - 0.026, 0.0062, 0.009, x, yy + 0.0052, z + 0.0125, 0.55); } }
  fit(e, x, y, put, b, hx, hy, th, L) {
    const w = mm(e.w), h = mm(e.h), lx = x - hx, ly = y - hy;
    if (e.k === 'grille') { if (e.fan) { const d = mm(e.fan) - 0.024; b.rbox(M.black, w * 0.88, h * 0.88, d, lx, ly, -d / 2 - 0.003, 0.004); b.cyl(M.navs, w * 0.37, 0.004, lx, ly, -d - 0.005, 'z', 40); for (const q of [0.3, 0.2, 0.1]) b.add(M.steel, new THREE.TorusGeometry(w * q, 0.0016, 6, 40), m4(lx, ly, -d - 0.009)); b.cyl(M.black, w * 0.07, 0.006, lx, ly, -d - 0.009, 'z', 24); } return this.louver(b, lx, ly, w, h, th); }
    if (e.k === 'handle') { b.rbox(M.nav, w, h, 0.014, lx, ly, th + 0.007, 0.012); b.rbox(M.navs, w * 0.66, h * 0.74, 0.016, lx, ly + h * 0.06, th + 0.018, 0.008); b.cyl(M.chrome, 0.0065, 0.004, lx, ly - h * 0.38, th + 0.016, 'z', 20); return; }
    if (e.k === 'plate') { const t = ctex(canvas(800, 120, (g, W, H) => { g.fillStyle = '#F7F9FB'; g.fillRect(0, 0, W, H); g.strokeStyle = '#8B95A1'; g.lineWidth = 6; g.strokeRect(6, 6, W - 12, H - 12); g.fillStyle = '#0A2A55'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `800 56px ${FONT}`; const s = e.t === 'inv' ? (this.en ? 'INVERTER PANEL' : '인 버 터 반') : L.c.data ? (this.en ? 'INTELLIGENT CONTROL PANEL' : '지 능 형  제 어 반') : (this.en ? 'CONTROL PANEL' : '제 어 반'); if (s.length > 20) g.font = `800 44px ${FONT}`; g.fillText(s, W / 2, H / 2 + 4); })); const o = new THREE.Mesh(new THREE.PlaneGeometry(w, h), std(0xFFFFFF, 0.4, 0.1, { map: t })); o.userData.own = 1; o.position.set(x, y, 0.0025); put(o); b.box(M.steel, w, h, 0.002, lx, ly, th + 0.001); return; }
    if (e.k === 'hmi') { b.rbox(M.nav, w, h, 0.012, lx, ly, th + 0.006, 0.007); const pw = w - 0.022, ph = h - 0.026, t = hmi(L.c, L.P, this.en, 1024, Math.round(1024 * ph / pw)), o = new THREE.Mesh(new THREE.PlaneGeometry(pw, ph), new THREE.MeshBasicMaterial({ map: t, toneMapped: false })); o.userData.own = 1; o.position.set(x, y, 0.0124); put(o); b.rbox(M.black, w - 0.016, h - 0.016, 0.045, lx, ly, -0.024, 0.004); return; }
    const c = { lampw: M.lw, lampg: M.lg, lampr: M.lr, sel: M.black, estop: M.red }[e.k]; b.cyl(M.rubber, 0.013, 0.05, lx, ly, -0.026, 'z', 16);
    if (e.k === 'estop') { b.cyl(M.yel, 0.03, 0.003, lx, ly, th + 0.0015, 'z', 36); b.cyl(M.black, 0.012, 0.018, lx, ly, th + 0.011, 'z', 20); b.cyl(c, 0.02, 0.012, lx, ly, th + 0.025, 'z', 32, 0.018); return; }
    b.cyl(M.chrome, 0.0165, 0.007, lx, ly, th + 0.0035, 'z', 32); if (e.k === 'sel') { b.cyl(c, 0.013, 0.012, lx, ly, th + 0.012, 'z', 24); b.add(M.light, new THREE.BoxGeometry(0.005, 0.024, 0.008), m4(lx, ly, th + 0.021, 0, 0, 0.6)); } else b.cyl(c, 0.0125, 0.01, lx, ly, th + 0.01, 'z', 28, 0.011);
  }
  /* ---- 치수선과 이름표 ---- */
  dims(L) {
    const W = mm(L.W) / 2, H = mm(L.H + L.base), D = mm(L.D) / 2, p = [], k = 0.014, ln = (a, b) => p.push(...a, ...b), y = H + 0.16, z = D + 0.12, x = W + (L.cool.startsWith('ac') ? 0.3 : 0.1), lf = W + (L.th?.acs > 1 ? 0.2 : 0);
    ln([-W, y, D], [W, y, D]); for (const s of [-1, 1]) { ln([s * W, y - 0.03, D], [s * W, y + 0.03, D]); } ln([-lf - 0.11, 0, D], [-lf - 0.11, H, D]); for (const q of [0, H]) ln([-lf - 0.14, q, D], [-lf - 0.08, q, D]); ln([-lf - 0.27, 0.004, -D], [-lf - 0.27, 0.004, D]); for (const s of [-1, 1]) ln([-lf - 0.3, 0.004, s * D], [-lf - 0.24, 0.004, s * D]);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); const o = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ color: 0x1857A5 })); this.g.add(o); this.dim = o;
    const f = v => v.toLocaleString('en-US'); this.lab.replaceChildren(); this.tags = [[f(L.W), new V3(0, y, D), 'd'], [f(L.H + L.base), new V3(-lf - 0.11, H * 0.52, D), 'd'], [f(L.D), new V3(-lf - 0.27, 0.004, 0), 'd']].map(([t, v, c]) => { const e = document.createElement('span'); e.textContent = t; e.className = c; this.lab.append(e); return { e, v }; });
    const seen = new Set(); for (const o of this.parts) { const i = o.userData.i, n = i.k === 'atv' ? i.tag : { m262: 'PLC', smps: 'SMPS', mccb: i.tag === 'MCCB' ? (this.en ? 'Main breaker' : '메인 차단기') : '', tr: this.en ? 'Transformer' : '변압기', rb: this.en ? 'Relays' : '릴레이', sr: this.en ? 'Safety relay' : '안전 릴레이', spd: this.en ? 'Surge protector' : '서지 보호기', pe: this.en ? 'Earth bar' : '접지 바', term: this.en ? 'Terminals' : '단자대', apm: i.tag, apmlh: i.tag, bm: this.en ? 'Braking' : '제동 모듈', apmcu: this.en ? 'Control unit' : '컨트롤 유닛' }[i.k]; if (!n || (i.k !== 'atv' && i.k !== 'apm' && i.k !== 'apmlh' && seen.has(n))) continue; seen.add(n); const e = document.createElement('span'); e.textContent = n; e.className = 'p'; this.lab.append(e); const big = i.h > 300; this.tags.push({ e, v: new V3(this.X(i.x + i.w / 2), this.Y(big ? i.y + i.h * (i.k === 'apmcu' ? 0.12 : 0.9) : i.y + i.h + 26), this.Zp + mm(i.d) + 0.01), p: 1 }); }
  }
  labels() {
    const r = this.r.domElement, W = r.clientWidth, H = r.clientHeight, inn = this.swing > 0.6 && this.asm >= 1, v = new V3(), put = [];
    for (const t of this.tags || []) { v.copy(t.v).project(this.cam); const x = (v.x + 1) / 2 * W, y = (1 - v.y) / 2 * H; let on = v.z < 1 && x > 8 && x < W - 8 && y > 6 && y < H - 6 && (t.p ? inn && this.names : this.asm >= 1); if (on && t.p) { const w = t.w ??= [...t.e.textContent].reduce((s, q) => s + (q > '~' ? 12.6 : 7.8), 16); if (put.some(q => Math.abs(q[0] - x) < (q[2] + w) / 2 && Math.abs(q[1] - y) < 20)) on = false; else put.push([x, y, w]); } t.e.hidden = !on; if (on) t.e.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) translate(-50%,-50%)`; }
  }
  /* ---- 보기 ---- */
  view(n, now) {
    this.vw = n; const L = this.L; if (!L) return; const W = mm(L.W), H = mm(L.H + L.base), D = mm(L.D), a = this.cam.aspect, two = L.bays.length === 2, sw = this.open && L.bays.length < 3 ? mm(L.bays.at(-1).w) : 0;
    const az = { iso: two ? 0.1 : L.bays.length > 2 ? -0.3 : this.open ? -0.17 : -0.42, front: 0, side: -1.02, top: -0.5 }[n], el = { iso: 0.13, front: 0.02, side: 0.14, top: 0.62 }[n], c = new V3(0, H / 2 + 0.02, 0), pad = 0.24, pl = 0.34;
    const dir = new V3(Math.sin(az) * Math.cos(el), Math.sin(el), Math.cos(az) * Math.cos(el)), up = new V3(0, 1, 0), rt = new V3().crossVectors(up, dir).normalize(), u = new V3().crossVectors(dir, rt), pts = []; const ac = L.cool.startsWith('ac') ? 0.2 : 0;
    for (const x of [-W / 2 - (n === 'front' ? 0.2 : pl) - (L.th?.acs > 1 ? 0.2 : 0), W / 2 + 0.08 + ac]) for (const y of [0, H + pad]) for (const z of [-D / 2, D / 2]) pts.push(new V3(x, y, z)); if (sw) for (const y of [0, H]) { pts.push(new V3(W / 2 + sw * 0.3, y, D / 2 + sw * 0.95)); if (two || L.bays.at(-1).w >= 1000) pts.push(new V3(-W / 2 - sw * 0.3, y, D / 2 + mm(L.bays[0].w) * 0.95)); }
    const tv = Math.tan(this.cam.fov * PI / 360), th = tv * a; let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; const fitAt = () => { let d = 0; for (const p of pts) { const q = p.clone().sub(c), f = q.dot(dir); d = Math.max(d, Math.abs(q.dot(rt)) / th + f, Math.abs(q.dot(u)) / tv + f); } return d; };
    for (let k = 0; k < 3; k++) { const d = fitAt(); x0 = y0 = 1e9; x1 = y1 = -1e9; for (const p of pts) { const q = p.clone().sub(c), z = d - q.dot(dir), px = q.dot(rt) / z, py = q.dot(u) / z; x0 = Math.min(x0, px); x1 = Math.max(x1, px); y0 = Math.min(y0, py); y1 = Math.max(y1, py); } c.addScaledVector(rt, (x0 + x1) / 2 * d).addScaledVector(u, (y0 + y1) / 2 * d); }
    const d = fitAt() * 1.03, to = c.clone().addScaledVector(dir, d); this.ctl.minDistance = d * 0.35; this.ctl.maxDistance = d * 1.5;
    if (now || this.still) { this.cam.position.copy(to); this.ctl.target.copy(c); this.fly = null; } else this.fly = { a: this.cam.position.clone(), b: to, c: this.ctl.target.clone(), d: c, k: 0 }; this.ctl.update(); this.wake(60);
  }
  door(open) { this.open = open; this.onState(); if (this.still) this.swing = open ? 1 : 0; this.view(this.vw || 'iso'); this.wake(80); }
  zoom(f) { const v = this.cam.position.clone().sub(this.ctl.target).multiplyScalar(f), l = clamp(v.length(), this.ctl.minDistance, this.ctl.maxDistance); this.fly = { a: this.cam.position.clone(), b: this.ctl.target.clone().add(v.setLength(l)), c: this.ctl.target.clone(), d: this.ctl.target.clone(), k: 0.4 }; this.wake(60); }
  build(sec) { this.asm = 0; this.dur = sec; this.place(0); this.wake(60); }
  /** 조립: 큰 것부터 차례로 제자리에 들어간다 */
  place(k) { this.asm = k; const n = this.parts.length, sp = 0.45; this.parts.forEach((o, i) => { const q = ease((k - (1 - sp) * i / Math.max(1, n)) / sp); o.visible = q > 0.001; o.position.z = o.userData.z + (1 - q) * 0.55; }); }
  resize() { const w = this.el.clientWidth, h = this.el.clientHeight; if (!w || !h) return; this.r.setPixelRatio(Math.min(devicePixelRatio || 1, this.phone ? 2 : 2)); this.r.setSize(w, h); this.cam.aspect = w / h; this.cam.updateProjectionMatrix(); if (this.L) this.view(this.vw || 'iso', true); this.wake(4); }
  wake(n = 6) { this.left = Math.max(this.left || 0, n); if (!this.raf) { this.last = performance.now(); this.raf = requestAnimationFrame(t => this.frame(t)); } }
  frame(t) {
    this.raf = 0; const dt = Math.min(0.12, (t - this.last) / 1000); this.last = t; let busy = false;
    if (this.fly) { const f = this.fly; f.k = Math.min(1, f.k + dt / 0.7); const q = io(f.k); this.cam.position.lerpVectors(f.a, f.b, q); this.ctl.target.lerpVectors(f.c, f.d, q); if (f.k >= 1) this.fly = null; busy = true; }
    if (this.asm < 1) { this.place(Math.min(1, this.asm + dt / this.dur)); busy = true; }
    const go = this.open ? 1 : 0; if (this.swing !== go) { this.swing = go > this.swing ? Math.min(1, this.swing + dt / 0.9) : Math.max(0, this.swing - dt / 0.9); busy = true; }
    const s = io(this.swing || 0); for (const d of this.doors || []) { if (d.userData.t) { d.visible = s < 0.98; d.position.z = mm(this.L.D) / 2 + 0.004 + s * 1.1; d.traverse(o => { if (o.isMesh) o.castShadow = s < 0.05; }); } else d.rotation.y = d.userData.side * s * 2.02; }
    const mv = this.ctl.update(); this.r.render(this.s, this.cam); this.labels(); this.left--; if (busy || mv || this.left > 0) { this.raf = requestAnimationFrame(q => this.frame(q)); this.last = t; }
  }
  pickSetup() {
    const ray = new THREE.Raycaster(), el = this.r.domElement; let dn = null; const at = e => { const r = el.getBoundingClientRect(); ray.setFromCamera(new THREE.Vector2((e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2), this.cam); const h = ray.intersectObjects([...(this.parts || []), ...(this.doors || []).filter(d => d.visible)], true)[0]; let o = h && h.object; while (o && !o.userData?.i) o = o.parent; return o || null; };
    el.addEventListener('pointerdown', e => { dn = [e.clientX, e.clientY]; }); el.addEventListener('pointerup', e => { if (dn && Math.hypot(e.clientX - dn[0], e.clientY - dn[1]) < 6) this.onPick(at(e)?.userData.i || null, e); dn = null; }); el.addEventListener('pointermove', e => { if (e.pointerType === 'mouse' && !e.buttons) el.style.cursor = at(e) ? 'pointer' : 'grab'; });
  }
  shot(w = 1600, h = 1000) { const a = this.cam.aspect, pr = this.r.getPixelRatio(); this.r.setPixelRatio(1); this.r.setSize(w, h, false); this.cam.aspect = w / h; this.cam.updateProjectionMatrix(); this.r.render(this.s, this.cam); const u = this.r.domElement.toDataURL('image/jpeg', 0.92); this.r.setPixelRatio(pr); this.cam.aspect = a; this.resize(); return u; }
}
