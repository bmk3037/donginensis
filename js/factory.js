// 가상 공장 디지털트윈 (web-scada.html · en/web-scada.html 의 #ws-fac). 포장 → 비전 검사 → 로봇 적재 → 무인운반차 → 자동창고.
// 흐름 계산은 factory-sim.js, 제어반·모터 모형은 디지털트윈 쪽과 같은 files/twin/testbench_01.glb 를 쓴다. 모두 모의 데이터이고 외부에 연결하지 않는다.
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { Sim, K } from './factory-sim.js?v=1';

const PI = Math.PI, V3 = THREE.Vector3;
const GLB = new URL('../files/twin/testbench_01.glb', import.meta.url).href;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), lerp = (a, b, k) => a + (b - a) * k;
const ease = k => { k = clamp(k); return k * k * (3 - 2 * k); }, seg = (t, a, b) => ease((t - a) / (b - a));
const HOT = new THREE.Color(0xE0301E), BLUE = 0x1857A5, SKY = 0xE9F0F9;
const X0 = -3.2;                                   // 포장기 출구의 x. 흐름 계산의 s=0 자리
const DECK = 0.86;                                 // 컨베이어 윗면 높이
const BOX = [0.6, 0.38, 0.4];                      // 상자 가로(진행 방향)·높이·세로
const MX = -1.95;                                  // CV-102 감속모터의 x
const ROBOT = { x: 8.75, z: 0 }, PAL = { x: 8.95, z: 2.25 };

/* ---------- 재질과 모양 도우미 ---------- */
const std = (color, roughness = 0.6, metalness = 0, more) => new THREE.MeshStandardMaterial({ color, roughness, metalness, ...more });
const M = {
  white: std(0xF1F4F8, 0.5), grey: std(0xD3D9E0, 0.55), mid: std(0x9AA5B3, 0.55), dark: std(0x3E4754, 0.6), black: std(0x232932, 0.7),
  blue: std(BLUE, 0.45), steel: std(0xC9D0D8, 0.32, 0.85), alu: std(0xDDE3EA, 0.42, 0.55), belt: std(0x4B5563, 0.85), yellow: std(0xF0B81C, 0.55),
  floor: std(0xAFB9C6, 0.58), line: std(0xF0B81C, 0.8), lane: std(0x3F7FC8, 0.8), paint: std(0xFAFCFE, 0.8), wall: std(0xF3F6FA, 0.85), seam: std(0xD9E0E9, 0.85), side: Object.assign(std(0xF3F6FA, 0.85), { emissive: new THREE.Color(0x3C4147) }), wood: std(0xC9A06C, 0.85), red: std(0xC9271B, 0.5), green: std(0x1B7F46, 0.5),
  glass: std(0xBBD3EE, 0.08, 0, { transparent: true, opacity: 0.2, depthWrite: false, side: THREE.DoubleSide }),
  pane: std(0xCFE2F6, 0.15, 0, { emissive: 0xDCEBFA, emissiveIntensity: 0.55 }),
};
const m4 = (x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) => new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(rx, ry, rz)).setPosition(x, y, z);
/** 같은 재질끼리 한 덩어리로 묶어 그리는 횟수를 줄인다 */
class Bag {
  constructor() { this.m = new Map(); }
  add(mat, geo, mtx) {
    let g = geo.index ? geo.toNonIndexed() : geo.clone();
    for (const k of Object.keys(g.attributes)) if (!['position', 'normal', 'uv'].includes(k)) g.deleteAttribute(k);
    g.clearGroups(); if (mtx) g.applyMatrix4(mtx);
    (this.m.get(mat) || this.m.set(mat, []).get(mat)).push(g); return this;
  }
  box(mat, w, h, d, x, y, z, ry = 0, rz = 0) { return this.add(mat, new THREE.BoxGeometry(w, h, d), m4(x, y, z, 0, ry, rz)); }
  rbox(mat, w, h, d, x, y, z, r = 0.04, ry = 0) { return this.add(mat, new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2.01, h / 2.01, d / 2.01)), m4(x, y, z, 0, ry)); }
  cyl(mat, r, h, x, y, z, axis = 'y', n = 24, r2 = r) { return this.add(mat, new THREE.CylinderGeometry(r2, r, h, n), m4(x, y, z, axis === 'z' ? PI / 2 : 0, 0, axis === 'x' ? PI / 2 : 0)); }
  build(shadow = true) {
    const g = new THREE.Group();
    for (const [mat, list] of this.m) { const o = new THREE.Mesh(mergeGeometries(list), mat); o.castShadow = shadow && !mat.transparent; o.receiveShadow = !mat.transparent; g.add(o); }
    return g;
  }
}
const canvas = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return c; };
const tex = (c, aniso = 8) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = aniso; return t; };
const FONT = '"Pretendard Variable",Pretendard,"Noto Sans KR",sans-serif';

/* ---------- 상자 ---------- */
function cartonMat() {
  const c = canvas(1024, 512, (g, W, H) => {
    g.fillStyle = '#CFA678'; g.fillRect(0, 0, W, H);
    for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(${Math.random() < 0.5 ? '120,84,48' : '238,205,160'},${Math.random() * 0.07})`; g.fillRect(Math.random() * W, Math.random() * H, 14 + Math.random() * 60, 1); }
    // 왼쪽 반: 옆면(테이프 끝·상표), 오른쪽 반: 윗면(가운데 이음매와 테이프)
    g.fillStyle = 'rgba(232,214,184,.9)'; g.fillRect(0, 0, 512, 0); g.fillRect(226, 0, 60, 120);
    g.fillStyle = '#FBFCFE'; g.fillRect(292, 250, 190, 190); g.fillStyle = '#1857A5'; g.fillRect(292, 250, 190, 40);
    g.fillStyle = '#FFFFFF'; g.font = `800 26px ${FONT}`; g.fillText('LINE 1', 306, 279);
    g.fillStyle = '#20293A'; for (let x = 306; x < 468;) { const w = 2 + Math.random() * 6; g.fillRect(x, 306, w, 82); x += w + 2 + Math.random() * 5; }
    g.font = `700 24px ${FONT}`; g.fillText('BOX-A 12', 306, 422);
    g.strokeStyle = 'rgba(74,50,28,.75)'; g.lineWidth = 7; g.lineJoin = 'round';
    for (const x of [64, 130]) { g.beginPath(); g.moveTo(x, 430); g.lineTo(x, 340); g.moveTo(x - 20, 364); g.lineTo(x, 338); g.lineTo(x + 20, 364); g.stroke(); }
    g.fillStyle = 'rgba(96,66,36,.5)'; g.fillRect(512, 254, 512, 4); g.fillStyle = 'rgba(236,220,192,.86)'; g.fillRect(512, 222, 512, 68);
  });
  return std(0xffffff, 0.82, 0, { map: tex(c) });
}
function cartonGeo() {
  const g = new RoundedBoxGeometry(...BOX, 1, 0.008), p = g.attributes.position, n = g.attributes.normal, u = g.attributes.uv;
  for (let i = 0; i < p.count; i++) {
    const nx = Math.abs(n.getX(i)), ny = Math.abs(n.getY(i)), nz = Math.abs(n.getZ(i)), x = p.getX(i) / BOX[0] + 0.5, y = p.getY(i) / BOX[1] + 0.5, z = p.getZ(i) / BOX[2] + 0.5;
    if (ny > nx && ny > nz) u.setXY(i, 0.5 + x / 2, z); else if (nz >= nx) u.setXY(i, (n.getZ(i) > 0 ? x : 1 - x) / 2, y); else u.setXY(i, (n.getX(i) > 0 ? 1 - z : z) / 2, y);
  }
  return g;
}
const slotPos = i => [(i % 2 ? 0.305 : -0.305), 0.15 + BOX[1] / 2 + Math.floor(i / 6) * (BOX[1] + 0.004), (Math.floor(i % 6 / 2) - 1) * 0.408];

/** 지난 1분 기록의 첫 모습: 잔떨림이 있는 값 */
export const wave = (v, a) => Array.from({ length: 60 }, (_, i) => v + a * (Math.sin(i * 0.31) * 0.6 + Math.sin(i * 0.93 + 1) * 0.35 + Math.sin(i * 2.3) * 0.25));

/* ---------- 화면 그림(설비에 달린 모니터) ---------- */
function screen(w, h, W = 640) {
  const c = document.createElement('canvas'); c.width = W; c.height = Math.round(W * h / w);
  const t = tex(c), mat = new THREE.MeshBasicMaterial({ map: t, toneMapped: false });
  return { c, g: c.getContext('2d'), t, mat, geo: new THREE.PlaneGeometry(w, h) };
}
function frame(s, title, state, col) {
  const { g, c } = s, W = c.width, H = c.height; g.fillStyle = '#EEF3F9'; g.fillRect(0, 0, W, H); g.fillStyle = '#1857A5'; g.fillRect(0, 0, W, 62);
  g.textBaseline = 'middle'; g.textAlign = 'left'; g.fillStyle = '#fff'; g.font = `800 30px ${FONT}`; g.fillText(title, 20, 33);
  g.font = `800 24px ${FONT}`; const tw = g.measureText(state).width; g.fillStyle = '#fff'; g.beginPath(); g.roundRect(W - tw - 62, 14, tw + 46, 36, 18); g.fill();
  g.fillStyle = col; g.beginPath(); g.arc(W - tw - 42, 32, 7, 0, 7); g.fill(); g.fillText(state, W - tw - 28, 33);
}
function tile(g, x, y, w, h, k, v, u, hot) {
  g.fillStyle = '#fff'; g.strokeStyle = hot ? '#C9271B' : '#C9D6E6'; g.lineWidth = hot ? 4 : 2; g.beginPath(); g.roundRect(x, y, w, h, 8); g.fill(); g.stroke();
  g.fillStyle = '#43506A'; g.font = `700 20px ${FONT}`; g.fillText(k, x + 14, y + 22); g.fillStyle = hot ? '#C9271B' : '#0A2A55'; g.font = `800 38px ${FONT}`; g.fillText(v, x + 14, y + h - 28);
  const tw = g.measureText(v).width; g.fillStyle = '#43506A'; g.font = `600 20px ${FONT}`; g.fillText(u, x + 22 + tw, y + h - 24);
}
function plot(g, x, y, w, h, list, lo, hi, lim) {
  g.fillStyle = '#fff'; g.strokeStyle = '#C9D6E6'; g.lineWidth = 2; g.beginPath(); g.roundRect(x, y, w, h, 8); g.fill(); g.stroke();
  const X = i => x + 12 + (w - 24) * i / Math.max(1, list.length - 1), Y = v => y + h - 12 - (h - 24) * clamp((v - lo) / (hi - lo));
  g.strokeStyle = '#E2E9F2'; for (let i = 1; i < 4; i++) { g.beginPath(); g.moveTo(x + 8, y + h * i / 4); g.lineTo(x + w - 8, y + h * i / 4); g.stroke(); }
  if (lim) { g.strokeStyle = '#C9271B'; g.setLineDash([12, 8]); g.beginPath(); g.moveTo(x + 8, Y(lim)); g.lineTo(x + w - 8, Y(lim)); g.stroke(); g.setLineDash([]); }
  const path = () => { g.beginPath(); list.forEach((v, i) => i ? g.lineTo(X(i), Y(v)) : g.moveTo(X(i), Y(v))); };
  path(); g.lineTo(X(list.length - 1), y + h - 6); g.lineTo(X(0), y + h - 6); g.fillStyle = 'rgba(24,87,165,.13)'; g.fill(); path(); g.strokeStyle = '#1857A5'; g.lineWidth = 4; g.lineJoin = 'round'; g.stroke(); g.fillStyle = '#1857A5'; g.beginPath(); g.arc(X(list.length - 1), Y(list[list.length - 1]), 7, 0, 7); g.fill();
}

/* ---------- 공장 만들기 ---------- */
export class Factory {
  constructor(el, { en = false, phone = false, onPick = () => {}, sim }) {
    Object.assign(this, { el, en, phone, onPick, sim: sim || new Sim() });
    const r = this.r = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'high-performance' });
    r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.toneMapping = THREE.NeutralToneMapping; r.toneMappingExposure = 1;
    el.prepend(r.domElement); r.domElement.setAttribute('aria-hidden', 'true');
    const s = this.s = new THREE.Scene(); s.background = new THREE.Color(SKY); s.fog = new THREE.Fog(SKY, 46, 96);
    const pm = new THREE.PMREMGenerator(r); s.environment = pm.fromScene(new RoomEnvironment(), 0.03).texture; s.environmentIntensity = 0.42;
    s.add(new THREE.HemisphereLight(0xFFFFFF, 0xB9C6D6, 0.62));
    const sun = this.sun = new THREE.DirectionalLight(0xFFF7EC, 2.55); sun.position.set(-9, 19, 13); sun.target.position.set(1, 0, -1); sun.castShadow = true;
    sun.shadow.mapSize.setScalar(phone ? 2048 : 4096); Object.assign(sun.shadow.camera, { left: -19, right: 19, top: 14, bottom: -13, near: 2, far: 52 }); sun.shadow.bias = -0.0003; sun.shadow.normalBias = 0.03; sun.shadow.radius = 3;
    s.add(sun, sun.target);
    this.cam = new THREE.PerspectiveCamera(30, 2, 0.3, 160);
    const c = this.ctl = new OrbitControls(this.cam, r.domElement); c.enableDamping = true; c.dampingFactor = 0.08; c.minDistance = 4; c.maxDistance = 50; c.maxPolarAngle = PI * 0.475; c.enableZoom = false; c.enablePan = false; c.rotateSpeed = 0.55;
    r.domElement.style.touchAction = 'pan-y';     // 휴대폰에서 위아래로 밀면 쪽이 넘어가고, 옆으로 밀면 공장이 돈다
    c.addEventListener('start', () => { this.fly = null; this.moved = true; });
    this.still = new Bag(); this.tick = []; this.tasks = []; this.at = {}; this.led = {}; this.hist = { temp: wave(52, 1.6), out: wave(584, 16) };
    this.carton = { geo: cartonGeo(), mat: cartonMat() };
    this.hall(); this.line(); this.packer(); this.vision(); this.cell(); this.store(); this.utility(); this.desk();
    s.add(this.still.build());
    this.level = phone ? 1 : 2; this.ms = []; this.view('all', true); this.resize();
    new ResizeObserver(() => this.resize()).observe(el);
    this.pickSetup();
  }
  pin(key, x, y, z) { this.at[key] = new V3(x, y, z); }
  mesh(geo, mat, x = 0, y = 0, z = 0, ry = 0) { const o = new THREE.Mesh(geo, mat); o.position.set(x, y, z); o.rotation.y = ry; o.receiveShadow = true; return o; }

  hall() {
    const b = this.still;
    b.rbox(M.floor, 34, 0.5, 17.2, 1, -0.25, -1.25, 0.08);
    // 뒷벽과 왼쪽 벽: 흰 판넬, 높은 창, 아래 파란 띠와 가는 빨간 선(디지털트윈 기계실과 같은 벽)
    const H = 5.4, zb = -9.6, xl = -15.7;
    b.box(M.wall, 33.4, H, 0.22, 1, H / 2, zb); b.box(M.side, 0.22, H, 12.5, xl, H / 2, zb + 6.3);
    b.box(M.blue, 33.4, 1.05, 0.05, 1, 0.525, zb + 0.13); b.box(M.red, 33.4, 0.05, 0.055, 1, 1.12, zb + 0.13);
    b.box(M.blue, 0.05, 1.05, 12.3, xl + 0.13, 0.525, zb + 6.3); b.box(M.red, 0.055, 0.05, 12.3, xl + 0.13, 1.12, zb + 6.3);
    for (let x = -15; x < 17.6; x += 1.1) b.box(M.seam, 0.045, H - 1.2, 0.02, x, 1.2 + (H - 1.2) / 2, zb + 0.115);
    b.box(M.mid, 33.6, 0.14, 0.34, 1, H + 0.05, zb); b.box(M.mid, 0.34, 0.14, 12.6, xl, H + 0.05, zb + 6.3);
    for (let x = -13.6; x <= 5; x += 3.7) {
      if (Math.abs(x + 2.5) < 1.9) continue;
      b.box(M.alu, 2.9, 1.5, 0.1, x, 3.85, zb + 0.1); b.box(M.pane, 1.36, 1.36, 0.04, x - 0.71, 3.85, zb + 0.15); b.box(M.pane, 1.36, 1.36, 0.04, x + 0.71, 3.85, zb + 0.15);
    }
    for (let z = -7.4; z < 2; z += 3.6) { b.box(M.alu, 0.1, 1.5, 2.9, xl + 0.1, 3.85, z + 0.4); b.box(M.pane, 0.04, 1.36, 1.36, xl + 0.15, 3.85, z - 0.31); b.box(M.pane, 0.04, 1.36, 1.36, xl + 0.15, 3.85, z + 1.11); }
    for (const x of [-15.3, -8, -0.3, 7.2, 17.3]) b.rbox(M.grey, 0.3, H, 0.3, x, H / 2, zb + 0.26, 0.02);
    // 바닥 표시선
    const L = (mat, x1, z1, x2, z2, w = 0.09) => { const dx = x2 - x1, dz = z2 - z1, n = Math.hypot(dx, dz); b.add(mat, new THREE.BoxGeometry(n + w, 0.006, w), m4((x1 + x2) / 2, 0.004, (z1 + z2) / 2, 0, -Math.atan2(dz, dx))); };
    const R = (mat, x1, z1, x2, z2, w) => { L(mat, x1, z1, x2, z1, w); L(mat, x1, z2, x2, z2, w); L(mat, x1, z1, x1, z2, w); L(mat, x2, z1, x2, z2, w); };
    R(M.line, -14, -1.9, 6.1, 1.9); R(M.line, -14.6, -8.9, -7.4, -4.4); R(M.line, -4.4, -6.9, 2.4, -4.4);
    for (const [x1, z1, x2, z2] of [[8.95, 4.7, 13.2, 4.7], [13.2, 4.7, 13.2, -3.6], [7.1, 4.7, 8.95, 4.7], [13.2, -1.6, 15.6, -1.6], [15.6, -1.6, 15.6, 6.2], [15.6, 6.2, 5.9, 6.2], [5.9, 6.2, 5.9, 4.7], [5.9, 4.7, 7.1, 4.7]]) {
      const n = Math.round(Math.hypot(x2 - x1, z2 - z1) / 0.5); for (let i = 0; i < n; i++) { const f = i / n, g = f + 0.56 / n; L(M.lane, lerp(x1, x2, f), lerp(z1, z2, f), lerp(x1, x2, g), lerp(z1, z2, g), 0.07); }
    }
    this.text('AGV', 1.1, 0.5, 10.9, 5.42, '#3F7FC8'); this.text('LINE 1', 2.2, 0.62, -12.6, 1.35, '#E2A90F');
    // 벽 간판
    const logo = new Image(); const c = canvas(1024, 300, () => {}), t = tex(c), sg = this.mesh(new THREE.PlaneGeometry(5.1, 1.5), new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: 0.8 }), -2.5, 3.85, zb + 0.13); this.s.add(sg);
    const put = () => { const g = c.getContext('2d'); g.clearRect(0, 0, 1024, 300); if (logo.naturalWidth) { const w = 760, h = w * logo.naturalHeight / logo.naturalWidth; g.drawImage(logo, 132, 40, w, h); } g.fillStyle = '#0A2A55'; g.font = `700 52px ${FONT}`; g.textAlign = 'center'; g.fillText(this.en ? 'Virtual Smart Factory' : '가상 스마트공장', 512, 262); t.needsUpdate = true; };
    logo.onload = put; logo.src = new URL('../img/logo_color.png', import.meta.url).href; put(); document.fonts?.ready.then(put);
  }
  text(str, w, h, x, z, col) {
    const c = canvas(Math.round(w * 150), Math.round(h * 150), (g, W, H) => { g.fillStyle = col; g.font = `800 ${Math.round(H * 0.86)}px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(str, W / 2, H * 0.54, W); });
    const o = this.mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: tex(c), transparent: true, roughness: 0.9, polygonOffset: true, polygonOffsetFactor: -2 }), x, 0.008, z); o.rotation.x = -PI / 2; this.s.add(o);
  }

  /* 컨베이어 한 대. kind: belt | roller */
  conveyor(x1, x2, kind, w = 0.66) {
    const b = this.still, len = x2 - x1, cx = (x1 + x2) / 2, y = DECK;
    for (const s of [-1, 1]) {
      b.rbox(M.alu, len, 0.17, 0.05, cx, y - 0.07, s * (w / 2 + 0.035), 0.012); b.box(M.blue, len - 0.02, 0.05, 0.004, cx, y - 0.07, s * (w / 2 + 0.062));
      b.box(M.steel, len - 0.1, 0.025, 0.02, cx, y + 0.13, s * (w / 2 + 0.03)); for (let x = x1 + 0.35; x < x2 - 0.1; x += 0.95) b.box(M.mid, 0.03, 0.16, 0.02, x, y + 0.06, s * (w / 2 + 0.045));
    }
    const n = Math.max(2, Math.round(len / 2) + 1);
    for (let i = 0; i < n; i++) {
      const x = lerp(x1 + 0.3, x2 - 0.3, i / (n - 1));
      for (const s of [-1, 1]) { b.box(M.alu, 0.07, y - 0.18, 0.07, x, (y - 0.14) / 2, s * (w / 2)); b.cyl(M.dark, 0.06, 0.04, x, 0.02, s * (w / 2), 'y', 16); }
      b.box(M.alu, 0.05, 0.05, w, x, 0.3, 0); b.box(M.alu, 0.05, 0.05, w, x, y - 0.2, 0);
    }
    if (kind === 'belt') {
      const c = canvas(64, 64, g => { g.fillStyle = '#56606E'; g.fillRect(0, 0, 64, 64); g.fillStyle = '#4A5361'; for (let i = 0; i < 64; i += 8) g.fillRect(i, 0, 3, 64); }), t = tex(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(len * 1.6, 1);
      const mat = std(0xffffff, 0.85, 0, { map: t }); this.s.add(Object.assign(this.mesh(new THREE.PlaneGeometry(len, w - 0.03), mat, cx, y, 0)).rotateX(-PI / 2));
      b.box(M.belt, len - 0.1, 0.03, w - 0.03, cx, y - 0.13, 0);
      for (const x of [x1, x2]) b.cyl(M.belt, 0.075, w - 0.03, x, y - 0.075, 0, 'z', 20);
      return v => { t.offset.x -= v * 1.6; };
    }
    const k = Math.floor(len / 0.118), rl = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.043, 0.043, w, 14), M.steel, k), q = new THREE.Matrix4(); rl.castShadow = rl.receiveShadow = true;
    for (let i = 0; i < k; i++) rl.setMatrixAt(i, q.copy(m4(x1 + 0.06 + i * (len - 0.12) / (k - 1), y - 0.043, 0, PI / 2))); this.s.add(rl);
    return () => {};
  }
  drive102(x) { const b = this.still; b.rbox(M.mid, 0.5, 0.03, 0.36, x, 0.345, 0.58, 0.01); for (const s of [-1, 1]) b.box(M.mid, 0.05, 0.42, 0.03, x + s * 0.21, 0.55, 0.415); b.rbox(M.blue, 0.1, 0.42, 0.2, x + 0.27, 0.6, 0.5, 0.03); }
  sensor(x, z, side = 1) { const b = this.still; b.box(M.alu, 0.03, 0.34, 0.03, x, DECK + 0.1, z); b.rbox(M.black, 0.05, 0.08, 0.06, x, DECK + 0.2, z - side * 0.02, 0.01); b.box(M.green, 0.02, 0.014, 0.02, x, DECK + 0.247, z - side * 0.02); }
  tower(key, x, y, z) {
    this.still.cyl(M.alu, 0.022, 0.24, x, y + 0.12, z, 'y', 12);
    this.led[key] = [0x1FBF62, 0xF5A623, 0xE5281B].map((c, i) => { const mat = std(c, 0.35, 0, { emissive: c, emissiveIntensity: 0 }); const o = this.mesh(new THREE.CylinderGeometry(0.05, 0.05, 0.1, 20), mat, x, y + 0.3 + i * 0.105, z); this.s.add(o); return mat; });
    this.still.cyl(M.dark, 0.05, 0.02, x, y + 0.57, z, 'y', 20);
  }

  line() {
    this.mv101 = this.conveyor(-11.6, -6.45, 'belt'); this.mv102 = this.conveyor(-3.15, X0 + K.BELT - 0.06, 'belt'); this.conveyor(X0 + K.BELT + 0.06, X0 + K.PICK + 0.42, 'roller');
    const b = this.still, x = X0 + K.PICK + 0.36; b.box(M.yellow, 0.05, 0.2, 0.6, x, DECK + 0.1, 0);
    this.sensor(X0 + K.PICK, -0.42, -1); this.sensor(X0 + K.PICK, 0.42); this.sensor(X0 + K.BELT + 0.5, 0.42); this.sensor(-7.2, 0.42); this.sensor(-2.6, 0.42);
    // 제품: 두 줄로 들어오는 흰 통과 파란 뚜껑
    const N = 46, body = this.cans = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.085, 0.085, 0.2, 20), M.white, N), cap = this.caps = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.06, 0.075, 0.05, 20), M.blue, N);
    body.castShadow = body.receiveShadow = cap.castShadow = true; body.frustumCulled = cap.frustumCulled = false; this.s.add(body, cap); this.canOff = 0;
    // 라인 위 상자
    const im = this.boxes = new THREE.InstancedMesh(this.carton.geo, this.carton.mat, 48); im.castShadow = im.receiveShadow = true; im.frustumCulled = false; im.count = 0; this.s.add(im);
    for (const q of [-7.6, MX, 4.1]) this.drive102(q);
    this.pin('cv1', -9, 1.35, 0); this.pin('cv2', 1.55, 1.5, 0); this.pin('cv3', 4.9, 1.55, 0);
    // 투입기
    b.rbox(M.white, 1.9, 1.5, 1.5, -12.6, 0.83, 0, 0.05); b.box(M.dark, 1.8, 0.1, 1.4, -12.6, 0.05, 0); b.box(M.blue, 1.91, 0.16, 1.51, -12.6, 1.35, 0);
    b.add(M.steel, new THREE.CylinderGeometry(0.98, 0.5, 0.75, 4, 1, true), m4(-12.6, 1.95, 0, 0, PI / 4)); b.box(M.black, 0.03, 0.34, 0.6, -11.645, DECK + 0.14, 0);
    b.rbox(M.grey, 0.7, 0.9, 0.03, -12.9, 0.68, 0.76, 0.02); b.box(M.dark, 0.03, 0.18, 0.03, -12.62, 0.72, 0.785); this.tower('in', -13.35, 1.58, 0.55);
    M.steel.side = THREE.DoubleSide;
  }

  packer() {
    const b = this.still, x = -4.8, w = 3.1, d = 1.9, h = 2.25, f = 0.09;
    b.rbox(M.grey, w, 0.62, d, x, 0.4, 0, 0.03); b.box(M.dark, w - 0.1, 0.1, d - 0.1, x, 0.05, 0); b.box(M.blue, w + 0.01, 0.07, d + 0.01, x, 0.66, 0);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.rbox(M.white, f, h - 0.7, f, x + sx * (w - f) / 2, 0.7 + (h - 0.7) / 2, sz * (d - f) / 2, 0.015);
    for (const sz of [-1, 1]) { b.box(M.white, f * 0.8, h - 0.75, f * 0.8, x, 0.7 + (h - 0.75) / 2, sz * (d - f) / 2); for (const sx of [-1, 1]) { b.box(M.glass, w / 2 - 0.12, h - 0.85, 0.02, x + sx * w / 4, 1.42, sz * (d / 2 - 0.03)); b.box(M.steel, 0.025, 0.3, 0.03, x + sx * 0.14, 1.35, sz * (d / 2 + 0.01)); } }
    for (const sx of [-1, 1]) { b.box(M.white, 0.06, 0.62, d - 0.1, x + sx * (w / 2 - 0.03), 1.84, 0); b.box(M.white, 0.06, 0.95, 0.5, x + sx * (w / 2 - 0.03), 1.1, 0.66); b.box(M.white, 0.06, 0.95, 0.5, x + sx * (w / 2 - 0.03), 1.1, -0.66); }
    b.rbox(M.white, w + 0.06, 0.34, d + 0.06, x, h + 0.1, 0, 0.05); b.box(M.blue, w + 0.065, 0.1, d + 0.065, x, h + 0.04, 0); b.rbox(M.grey, 1.1, 0.2, 0.9, x - 0.6, h + 0.36, -0.1, 0.03); for (let i = 0; i < 6; i++) b.box(M.dark, 0.9, 0.012, 0.02, x - 0.6, h + 0.3 + i * 0.024, 0.355);
    b.box(M.belt, w, 0.04, 0.6, x, DECK - 0.02, 0);
    const nm = this.mesh(new THREE.PlaneGeometry(1.5, 0.24), new THREE.MeshStandardMaterial({ map: tex(canvas(600, 96, (g, W, H) => { g.fillStyle = '#F1F4F8'; g.fillRect(0, 0, W, H); g.fillStyle = '#1857A5'; g.font = `800 62px ${FONT}`; g.textBaseline = 'middle'; g.fillText('PACKER PK-101', 12, H / 2 + 2, 576); })), roughness: 0.5 }), x - 0.62, h + 0.18, d / 2 + 0.036); this.s.add(nm);
    // 안쪽에서 오르내리는 포장 헤드
    const hd = new Bag().rbox(M.blue, 0.5, 0.22, 0.5, 0, 0.1, 0, 0.03).box(M.steel, 0.42, 0.05, 0.42, 0, -0.04, 0).cyl(M.steel, 0.03, 0.7, -0.16, 0.5, 0).cyl(M.steel, 0.03, 0.7, 0.16, 0.5, 0).build(); hd.position.set(x + 0.35, 1.5, 0); this.s.add(hd); this.head = hd;
    b.box(M.alu, w - 0.2, 0.08, 0.08, x, 2.06, -0.5); b.box(M.alu, w - 0.2, 0.08, 0.08, x, 2.06, 0.5); b.rbox(M.alu, 0.3, 0.1, 1.1, x + 0.35, 2.08, 0, 0.02);
    const ib = this.inbox = new THREE.Mesh(this.carton.geo, this.carton.mat); ib.castShadow = true; this.s.add(ib);
    // 조작 화면
    b.cyl(M.alu, 0.03, 0.55, x + 1.35, 1.0, d / 2 + 0.2); b.box(M.alu, 0.05, 0.05, 0.25, x + 1.35, 0.75, d / 2 + 0.1); b.rbox(M.dark, 0.62, 0.44, 0.06, x + 1.35, 1.42, d / 2 + 0.2, 0.02);
    const sc = this.scPack = screen(0.55, 0.37); this.s.add(this.mesh(sc.geo, sc.mat, x + 1.35, 1.42, d / 2 + 0.233));
    this.tower('pack', x + 1.3, h + 0.27, 0.6); this.pin('pack', x, 2.95, 0.3);
  }

  vision() {
    const b = this.still, x = X0 + K.VISION, w = 1.0;
    for (const s of [-1, 1]) for (const e of [-0.36, 0.36]) b.box(M.alu, 0.06, 1.72, 0.06, x + e, 0.86, s * 0.52);
    b.rbox(M.white, 0.98, 0.62, 1.16, x, 1.84, 0, 0.05); b.box(M.blue, 0.985, 0.1, 1.165, x, 1.62, 0); b.cyl(M.black, 0.07, 0.16, x, 1.5, 0); b.cyl(M.steel, 0.045, 0.06, x, 1.4, 0);
    b.add(M.paint, new THREE.TorusGeometry(0.17, 0.02, 10, 36), m4(x, 1.46, 0, PI / 2));
    this.scan = this.mesh(new THREE.PlaneGeometry(0.62, 0.95), new THREE.MeshBasicMaterial({ color: 0x2F8FFF, transparent: true, opacity: 0, side: THREE.DoubleSide, depthWrite: false }), x, DECK + 0.3, 0, PI / 2); this.s.add(this.scan);
    b.rbox(M.dark, 0.84, 0.54, 0.05, x, 1.96, 0.6, 0.02); const sc = this.scVis = screen(0.76, 0.46); this.s.add(this.mesh(sc.geo, sc.mat, x, 1.96, 0.628)); this.tower('vis', x + 0.32, 2.15, -0.35); this.pin('vis', x, 2.78, 0.2);
    // 불량 배출: 미는 실린더와 옆 받침대
    const rx = X0 + K.REJECT; b.rbox(M.grey, 0.2, 0.16, 0.5, rx, DECK + 0.14, -0.72, 0.02); b.box(M.alu, 0.05, DECK, 0.05, rx, DECK / 2, -0.86); this.push = new Bag().box(M.steel, 0.04, 0.04, 0.5, 0, 0, -0.25).rbox(M.blue, 0.5, 0.2, 0.04, 0, 0, 0, 0.01).build(); this.push.position.set(rx, DECK + 0.16, -0.42); this.s.add(this.push);
    for (const s of [-1, 1]) b.box(M.alu, 0.05, 0.12, 1.35, rx + s * 0.38, DECK - 0.1, 1.1); for (let i = 0; i < 11; i++) b.cyl(M.steel, 0.035, 0.72, rx, DECK - 0.06, 0.5 + i * 0.12, 'x', 14);
    for (const s of [-1, 1]) for (const z of [0.7, 1.65]) b.box(M.alu, 0.06, DECK - 0.14, 0.06, rx + s * 0.38, (DECK - 0.14) / 2, z); b.box(M.alu, 0.82, 0.16, 0.05, rx, DECK + 0.02, 1.8); b.box(M.red, 0.82, 0.05, 0.055, rx, DECK + 0.1, 1.8);
    this.bad = [0, 1].map(() => { const o = new THREE.Mesh(this.carton.geo, this.carton.mat); o.castShadow = o.receiveShadow = true; o.visible = false; this.s.add(o); return o; }); this.badN = 0;
  }

  cell() {
    const b = this.still, { x, z } = ROBOT;
    // 로봇. 반지름 방향이 +x인 한 평면 위에서 두 팔을 계산한다
    b.cyl(M.dark, 0.5, 0.06, x, 0.03, z, 'y', 40); b.cyl(M.white, 0.4, 0.46, x, 0.29, z, 'y', 40, 0.33); b.cyl(M.blue, 0.36, 0.07, x, 0.54, z, 'y', 40);
    const tur = this.turret = new Bag().rbox(M.white, 0.72, 0.42, 0.56, 0.04, 0.78, 0, 0.1).rbox(M.white, 0.42, 0.5, 0.2, 0.26, 1.0, 0.27, 0.08).cyl(M.blue, 0.17, 0.06, 0.28, 1.05, 0.39, 'z', 32).cyl(M.dark, 0.13, 0.34, -0.26, 0.86, -0.3, 'z', 24).rbox(M.grey, 0.3, 0.3, 0.24, -0.34, 0.96, 0.08, 0.05).build(); tur.position.set(x, 0, z); this.s.add(tur);
    const bone = (L, r1, r2, t, mat) => { const a = Math.acos((r1 - r2) / L), sh = new THREE.Shape(); sh.absarc(0, 0, r1, a, 2 * PI - a); sh.absarc(L, 0, r2, -a, a); return [mat, new THREE.ExtrudeGeometry(sh, { depth: t - 0.05, bevelEnabled: true, bevelSize: 0.025, bevelThickness: 0.025, bevelSegments: 3, curveSegments: 20 }), m4(0, 0, -t / 2 + 0.025)]; };
    const A = this.arm1 = new Bag().add(...bone(1.25, 0.18, 0.14, 0.17, M.white)).cyl(M.blue, 0.13, 0.03, 0, 0, 0.1, 'z', 32).cyl(M.blue, 0.1, 0.03, 1.25, 0, 0.1, 'z', 32).build(); A.position.set(0.28, 1.05, 0.1); tur.add(A);
    const B = this.arm2 = new Bag().add(...bone(1.4, 0.15, 0.09, 0.15, M.white)).rbox(M.white, 0.46, 0.26, 0.24, -0.2, 0.02, 0, 0.07).cyl(M.dark, 0.09, 0.2, -0.38, 0.02, 0, 'x', 24).cyl(M.blue, 0.075, 0.03, 1.4, 0, -0.085, 'z', 28).build(); B.position.set(1.25, 0, -0.17); A.add(B);
    const W = this.wrist = new Bag().rbox(M.white, 0.34, 0.16, 0.16, 0.1, 0, 0, 0.05).cyl(M.blue, 0.075, 0.12, 0.2, -0.1, 0, 'y', 28).build(); W.position.set(1.4, 0, 0); B.add(W);
    const T = this.tool = new Bag().cyl(M.steel, 0.06, 0.07, 0, -0.03, 0).rbox(M.dark, 0.5, 0.05, 0.32, 0, -0.09, 0, 0.012).box(M.alu, 0.56, 0.03, 0.05, 0, -0.12, 0.13).box(M.alu, 0.56, 0.03, 0.05, 0, -0.12, -0.13); for (const i of [-1, 0, 1]) for (const k of [-1, 1]) T.cyl(M.black, 0.028, 0.06, i * 0.22, -0.155, k * 0.13, 'y', 14, 0.018); this.tool = T.build(); this.s.add(this.tool);
    this.held = new THREE.Mesh(this.carton.geo, this.carton.mat); this.held.castShadow = true; this.held.visible = false; this.s.add(this.held);
    // 안전 울타리(차가 드나드는 앞쪽은 비운다)
    const mesh = new THREE.MeshStandardMaterial({ map: tex(canvas(128, 128, g => { g.clearRect(0, 0, 128, 128); g.fillStyle = '#8894A4'; for (let i = 0; i < 128; i += 32) { g.fillRect(i, 0, 3, 128); g.fillRect(0, i, 128, 3); } }), 16), transparent: true, side: THREE.DoubleSide, depthWrite: false, roughness: 0.6 }); mesh.map.wrapS = mesh.map.wrapT = THREE.RepeatWrapping;
    const run = (x1, z1, x2, z2, n) => { const len = Math.hypot(x2 - x1, z2 - z1), a = -Math.atan2(z2 - z1, x2 - x1); for (let i = 0; i <= n; i++) { const px = lerp(x1, x2, i / n), pz = lerp(z1, z2, i / n); b.box(M.yellow, 0.07, 1.95, 0.07, px, 0.975, pz); b.box(M.yellow, 0.16, 0.015, 0.16, px, 0.01, pz); if (i < n) { const mx = lerp(x1, x2, (i + 0.5) / n), mz = lerp(z1, z2, (i + 0.5) / n), g = new THREE.PlaneGeometry(len / n - 0.1, 1.66); g.attributes.uv.array.forEach((v, j, u) => { u[j] = v * (j % 2 ? 1.66 : len / n) * 2.1; }); this.still.add(mesh, g, m4(mx, 1.05, mz, 0, a)); for (const y of [0.2, 1.9]) b.box(M.dark, len / n - 0.07, 0.03, 0.03, mx, y, mz, a); } } };
    run(6.1, -1.75, 11.3, -1.75, 4); run(11.3, -1.75, 11.3, 3.5, 4); run(6.1, 3.5, 7.9, 3.5, 2); run(10.0, 3.5, 11.3, 3.5, 1); run(6.1, 0.75, 6.1, 3.5, 2); run(6.1, -1.75, 6.1, -0.75, 1);
    for (const gx of [7.9, 10.0]) { b.rbox(M.yellow, 0.12, 1.5, 0.12, gx, 0.75, 3.72, 0.02); b.box(M.black, 0.05, 1.3, 0.01, gx, 0.8, 3.785); }
    this.tower('rob', 6.1, 1.95, 3.5); this.pin('rob', x - 0.1, 3.0, z);
    // 팔레트와 무인운반차
    const pal = new Bag(); for (const s of [-1, 0, 1]) { pal.box(M.wood, 1.22, 0.02, 0.12, 0, 0.01, s * 0.55); for (const e of [-1, 0, 1]) pal.box(M.wood, 0.13, 0.09, 0.12, e * 0.54, 0.065, s * 0.55); } for (let i = 0; i < 7; i++) pal.box(M.wood, 0.145, 0.022, 1.24, -0.54 + i * 0.18, 0.125, 0); this.palGeo = pal.build();
    this.pallets = [0, 1].map(() => this.newPallet());
    this.agvs = [[PAL.x, PAL.z, -PI / 2], [7.1, 4.7, 0]].map(([ax, az, a], i) => {
      const g = new Bag().rbox(M.white, 1.5, 0.2, 0.96, 0, 0.17, 0, 0.07).rbox(M.dark, 1.36, 0.08, 0.86, 0, 0.05, 0, 0.02).box(M.blue, 1.505, 0.035, 0.7, 0, 0.17, 0).rbox(M.black, 1.0, 0.03, 0.72, 0, 0.285, 0, 0.01).cyl(M.black, 0.06, 0.05, 0.66, 0.29, 0.38, 'y', 20).build();
      for (const s of [-1, 1]) g.add(this.mesh(new THREE.BoxGeometry(0.012, 0.03, 0.6), new THREE.MeshBasicMaterial({ color: s > 0 ? 0x38B6FF : 0xFF6A4D, toneMapped: false }), s * 0.753, 0.215, 0));
      g.position.set(ax, 0, az); g.rotation.y = a * -1; this.s.add(g); const o = { g, pal: this.pallets[i], bat: 86 - i * 9, state: i ? 'wait' : 'load' }; this.carry(o); return o;
    });
    this.pin('agv', 13.2, 1.7, 3.2);
  }
  newPallet(n = 0) { const g = new THREE.Group(); g.add(this.palGeo.clone()); const im = new THREE.InstancedMesh(this.carton.geo, this.carton.mat, K.PALLET), q = new THREE.Matrix4(); for (let i = 0; i < K.PALLET; i++) im.setMatrixAt(i, q.makeTranslation(...slotPos(i))); im.castShadow = im.receiveShadow = true; im.count = n; im.frustumCulled = false; g.add(im); g.im = im; this.s.add(g); return g; }
  carry(a) { if (a.pal) { a.pal.position.set(a.g.position.x, 0.3, a.g.position.z); a.pal.rotation.y = a.g.rotation.y + PI / 2; } }

  store() {
    const b = this.still, x0 = 9.3, bay = 1.62, nb = 4, lv = 3, lh = 1.55, z = -8.1;
    this.slot = (i) => [x0 + bay * (i % nb + 0.5), 0.34 + Math.floor(i / nb) * lh, z];
    for (let i = 0; i <= nb; i++) for (const s of [-1, 1]) { const x = x0 + i * bay; b.box(M.blue, 0.09, lv * lh + 0.25, 0.09, x, (lv * lh + 0.25) / 2, z + s * 0.62); for (let y = 0.4; y < lv * lh; y += 0.75) b.box(M.blue, 0.03, 0.03, 1.2, x, y, z); }
    for (let l = 0; l < lv; l++) for (const s of [-1, 1]) b.box(M.yellow, nb * bay, 0.12, 0.05, x0 + nb * bay / 2, 0.24 + l * lh, z + s * 0.62);
    this.rack = []; for (let i = 0; i < nb * lv; i++) { const p = this.newPallet(K.PALLET); p.position.set(...this.slot(i)); p.visible = ![2, 5, 7, 8, 11].includes(i); this.rack.push(p); }
    // 스태커 크레인과 입고대
    const cz = this.craneZ = -6.5; b.box(M.steel, nb * bay + 0.9, 0.05, 0.09, x0 + nb * bay / 2, 0.025, cz); b.box(M.steel, nb * bay + 0.9, 0.06, 0.09, x0 + nb * bay / 2, 5.1, cz);
    const cr = this.crane = new Bag().rbox(M.blue, 1.7, 0.22, 0.34, 0, 0.16, 0, 0.04).box(M.blue, 0.14, 4.8, 0.2, -0.78, 2.6, 0).box(M.blue, 0.14, 4.8, 0.2, 0.78, 2.6, 0).rbox(M.blue, 1.7, 0.16, 0.24, 0, 4.98, 0, 0.03).rbox(M.white, 0.34, 0.7, 0.34, -1.02, 0.7, 0, 0.04).build(); cr.position.set(x0 + 1, 0, cz); this.s.add(cr);
    const lf = this.lift = new Bag().box(M.grey, 1.4, 0.1, 0.5, 0, -0.06, 0).box(M.dark, 0.1, 0.5, 0.26, -0.68, 0.14, 0).box(M.dark, 0.1, 0.5, 0.26, 0.68, 0.14, 0).build(); cr.add(lf); lf.position.y = 0.4;
    const fk = this.fork = new Bag().box(M.steel, 0.16, 0.04, 1.1, -0.3, 0.02, 0).box(M.steel, 0.16, 0.04, 1.1, 0.3, 0.02, 0).build(); lf.add(fk);
    const dx = this.dockX = 13.2, dz = this.dockZ = -4.5; for (const s of [-1, 1]) { b.rbox(M.alu, 0.1, 0.3, 1.5, dx + s * 0.56, 0.17, dz, 0.02); b.box(M.yellow, 0.11, 0.05, 1.5, dx + s * 0.56, 0.31, dz); }
    this.pin('agv2', dx, 1.6, dz); this.pin('rack', x0 + nb * bay / 2, 5.5, z);
    // 빈 팔레트 공급기
    const ex = 15.6, ez = -1.6; for (const s of [-1, 1]) for (const e of [-1, 1]) b.box(M.blue, 0.1, 2.0, 0.1, ex + s * 0.82, 1, ez + e * 0.72); b.rbox(M.white, 1.76, 0.18, 1.56, ex, 2.05, ez, 0.03); for (const s of [-1, 1]) b.box(M.glass, 0.02, 1.2, 1.3, ex + s * 0.82, 1.35, ez); for (let i = 0; i < 7; i++) { const p = this.palGeo.clone(); p.position.set(ex, 0.72 + i * 0.145, ez); this.s.add(p); }
    this.tasks.push(this.craneTask());
  }

  /* 왼쪽 뒤 설비실: 물탱크와 순환펌프. 모터 모형은 불러온 뒤 얹는다 */
  utility() {
    const b = this.still, tx = -13.2, z = -7.4;
    b.cyl(M.white, 0.95, 2.5, tx, 1.5, z, 'y', 48); b.add(M.white, new THREE.SphereGeometry(0.95, 48, 12, 0, 2 * PI, 0, PI / 2), new THREE.Matrix4().makeScale(1, 0.3, 1).setPosition(tx, 2.75, z)); b.cyl(M.blue, 0.958, 0.16, tx, 2.35, z, 'y', 48); b.cyl(M.mid, 0.98, 0.07, tx, 0.27, z, 'y', 48); for (let i = 0; i < 4; i++) b.box(M.mid, 0.12, 0.28, 0.12, tx + Math.cos(i * PI / 2 + 0.78) * 0.8, 0.14, z + Math.sin(i * PI / 2 + 0.78) * 0.8);
    this.pumps = [-10.9, -8.9].map(x => {
      b.rbox(M.dark, 1.75, 0.13, 0.72, x, 0.1, -6.2, 0.02); b.cyl(M.blue, 0.27, 0.2, x - 0.52, 0.52, -6.2, 'x', 36); b.cyl(M.blue, 0.11, 0.18, x - 0.7, 0.52, -6.2, 'x', 24); b.cyl(M.steel, 0.17, 0.03, x - 0.8, 0.52, -6.2, 'x', 28); b.rbox(M.blue, 0.26, 0.24, 0.34, x - 0.45, 0.28, -6.2, 0.03);
      b.cyl(M.blue, 0.09, 0.28, x - 0.52, 0.88, -6.2); b.cyl(M.steel, 0.15, 0.03, x - 0.52, 1.02, -6.2, 'y', 28); b.cyl(M.steel, 0.075, 1.0, x - 0.52, 1.55, -6.2); b.cyl(M.steel, 0.15, 0.03, x - 0.52, 1.35, -6.2, 'y', 28); b.cyl(M.steel, 0.15, 0.03, x - 0.52, 1.62, -6.2, 'y', 28); b.rbox(M.blue, 0.2, 0.22, 0.2, x - 0.52, 1.48, -6.2, 0.05); b.cyl(M.steel, 0.015, 0.2, x - 0.52, 1.48, -6.0, 'z', 10); b.add(M.blue, new THREE.TorusGeometry(0.13, 0.016, 10, 32), m4(x - 0.52, 1.48, -5.9)); for (let i = 0; i < 3; i++) b.add(M.blue, new THREE.BoxGeometry(0.25, 0.016, 0.014), m4(x - 0.52, 1.48, -5.9, 0, 0, i * PI / 3));
      return x;
    });
    const h = (x1, y1, z1, x2, y2, z2, r = 0.075, mat = M.steel) => { const a = new V3(x1, y1, z1), c = new V3(x2, y2, z2), d = c.clone().sub(a); b.add(mat, new THREE.CylinderGeometry(r, r, d.length(), 20), new THREE.Matrix4().compose(a.add(c).multiplyScalar(0.5), new THREE.Quaternion().setFromUnitVectors(new V3(0, 1, 0), d.normalize()), new V3(1, 1, 1))); b.add(mat, new THREE.SphereGeometry(r * 1.05, 18, 12), m4(x1, y1, z1)); b.add(mat, new THREE.SphereGeometry(r * 1.05, 18, 12), m4(x2, y2, z2)); };
    h(-11.42, 2.05, -6.2, -9.42, 2.05, -6.2, 0.085, M.blue); h(-9.42, 2.05, -6.2, -7.5, 2.05, -6.2, 0.085, M.blue); h(-7.5, 2.05, -6.2, -7.5, 2.05, -9.4, 0.085, M.blue);
    h(-12.4, 0.52, -6.9, -12.05, 0.52, -6.2); h(-12.05, 0.52, -6.2, -11.72, 0.52, -6.2); h(-12.05, 0.52, -6.2, -12.05, 0.26, -5.45, 0.07); h(-12.05, 0.26, -5.45, -10.0, 0.26, -5.45, 0.07); h(-10.0, 0.26, -5.45, -9.72, 0.52, -6.2, 0.07);
    this.pin('pump', -9.9, 2.55, -6.2);
  }

  /* 라인 앞의 감시 자리: 모니터가 보는 사람 쪽을 향한다 */
  desk() {
    const b = this.still, x = -8.9, z = 4.3; this.deskAt = [x, z];
    b.rbox(M.white, 4.0, 0.05, 0.95, x, 0.76, z, 0.015); b.rbox(M.grey, 0.05, 0.74, 0.85, x - 1.9, 0.37, z, 0.01); b.rbox(M.grey, 0.05, 0.74, 0.85, x + 1.9, 0.37, z, 0.01); b.box(M.grey, 3.8, 0.42, 0.03, x, 0.5, z - 0.36); b.rbox(M.white, 0.46, 0.6, 0.6, x + 1.5, 0.34, z + 0.05, 0.02); for (const y of [0.18, 0.36, 0.54]) b.box(M.mid, 0.16, 0.02, 0.012, x + 1.5, y, z + 0.358);
    b.rbox(M.blue, 4.3, 1.1, 0.06, x, 0.57, z - 0.72, 0.02); b.box(M.alu, 4.34, 0.04, 0.09, x, 1.13, z - 0.72);
    this.scDesk = [-1.06, 0, 1.06].map((dx, i) => { const g = new THREE.Group(), k = new Bag().rbox(M.black, 1.0, 0.6, 0.045, 0, 0.42, 0, 0.012).box(M.dark, 0.08, 0.3, 0.05, 0, 0.16, -0.04).rbox(M.dark, 0.34, 0.016, 0.22, 0, 0.008, -0.02, 0.006).build(), sc = screen(0.95, 0.55, 900); g.add(k, this.mesh(sc.geo, sc.mat, 0, 0.42, 0.025)); g.position.set(x + dx, 0.785, z - 0.2 + (i === 1 ? -0.05 : 0.05)); g.rotation.y = -Math.sign(dx) * 0.24; this.s.add(g); return sc; });
    for (const dx of [-0.55, 0.62]) { b.rbox(M.dark, 0.44, 0.02, 0.15, x + dx, 0.797, z + 0.26, 0.006); b.rbox(M.dark, 0.07, 0.025, 0.11, x + dx + 0.34, 0.797, z + 0.27, 0.01); }
    for (const dx of [-0.5, 0.75]) { const cx = x + dx, cz = z + 0.95; b.rbox(M.dark, 0.5, 0.08, 0.48, cx, 0.48, cz, 0.035); b.rbox(M.dark, 0.46, 0.56, 0.06, cx, 0.86, cz + 0.25, 0.03); b.cyl(M.steel, 0.03, 0.34, cx, 0.28, cz); for (let i = 0; i < 5; i++) { const a = i * 2 * PI / 5 + 0.3; b.add(M.dark, new THREE.BoxGeometry(0.28, 0.03, 0.045), m4(cx + Math.cos(a) * 0.14, 0.09, cz + Math.sin(a) * 0.14, 0, -a)); b.add(M.black, new THREE.SphereGeometry(0.03, 10, 8), m4(cx + Math.cos(a) * 0.28, 0.035, cz + Math.sin(a) * 0.28)); } }
    b.cyl(M.white, 0.04, 0.09, x - 1.62, 0.83, z + 0.22); this.pin('desk', x, 2.05, z - 0.3);
    // 공구 선반과 빈 상자 묶음
    const sx = -13.9; for (const y of [0.35, 0.95, 1.55]) b.box(M.alu, 1.5, 0.04, 0.6, sx, y, 4.4); for (const e of [-1, 1]) for (const k of [-1, 1]) b.box(M.mid, 0.05, 1.7, 0.05, sx + e * 0.73, 0.85, 4.4 + k * 0.28); for (let i = 0; i < 9; i++) b.rbox(i % 2 ? M.blue : M.white, 0.4, 0.24, 0.44, sx - 0.47 + (i % 3) * 0.47, 0.5 + Math.floor(i / 3) * 0.6, 4.4, 0.02);
  }

  /* 제어반과 모터 모형: 디지털트윈에서 쓰는 우리 시험설비 모형 */
  async load(onp) {
    const g = await new GLTFLoader().loadAsync(GLB, e => onp?.(e.loaded / (e.total || 788000))), m = g.scene; m.updateMatrixWorld(true);
    // 모형에 법선이 없어 면마다 만들어 준다. 같은 재질은 한 덩어리로 묶는다
    m.traverse(o => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; if (!o.geometry.attributes.normal) { o.geometry = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry; o.geometry.computeVertexNormals(); } o.material.flatShading = false; } });
    const weld = (root, keep) => {
      root.updateMatrixWorld(true); const inv = root.matrixWorld.clone().invert(), by = new Map(), gone = [];
      root.traverse(o => { if (!o.isMesh || (keep && keep.test(o.name))) return; for (let q = o.parent; keep && q && q !== root; q = q.parent) if (q.isMesh && keep.test(q.name)) return; let g = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone(); for (const k of Object.keys(g.attributes)) if (!['position', 'normal', 'uv'].includes(k)) g.deleteAttribute(k); else if (!(g.attributes[k].array instanceof Float32Array)) { const t = g.attributes[k], f = new Float32Array(t.count * t.itemSize); for (let i = 0; i < t.count; i++) for (let j = 0; j < t.itemSize; j++) f[i * t.itemSize + j] = t.getComponent(i, j); g.setAttribute(k, new THREE.BufferAttribute(f, t.itemSize)); } if (!g.attributes.uv) g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(g.attributes.position.count * 2), 2)); g.applyMatrix4(new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld)); const id = o.material.name + (o.material.emissive?.getHex() || 0); (by.get(id) || by.set(id, { m: o.material, l: [] }).get(id)).l.push(g); gone.push(o); });
      for (const { m: mat, l } of by.values()) { const o = new THREE.Mesh(mergeGeometries(l), mat); o.castShadow = o.receiveShadow = true; root.add(o); }
      gone.forEach(o => { o.geometry = new THREE.BufferGeometry(); o.visible = o.children.length > 0; if (o.visible) o.material = new THREE.MeshBasicMaterial({ visible: false }); });
    };
    const cp = m.getObjectByName('ControlPanel'), mo = m.getObjectByName('Motor_A');
    const put = (src, x, z, ry, k, y = 0) => { const o = src.clone(true), h = new THREE.Group(), bx = new THREE.Box3(); o.position.set(0, 0, 0); h.add(o); o.updateMatrixWorld(true); bx.setFromObject(o); const c = bx.getCenter(new V3()); o.position.set(-c.x, -bx.min.y, -c.z); h.scale.setScalar(k); h.position.set(x, y, z); h.rotation.y = ry; this.s.add(h); h.size = bx.getSize(new V3()); return h; };
    // 라인 제어반: 컨베이어 바로 뒤에서 앞을 보고 선다
    const a = this.panel = put(cp, -1, -5.7, 0, 1); this.panelScreens(a); this.pin('mcp', -1, a.size.y + 0.55, -5.4);
    // 감속모터: 컨베이어 옆면 아래. 파란 칠로 바꾼 사본
    const paint = o => { const list = []; o.traverse(q => { if (q.isMesh) { q.material = q.material.clone(); if (/motor_paint/.test(q.material.name)) q.material.color.setHex(BLUE); list.push(q.material); } }); return list; };
    for (const [x, hot] of [[-7.6], [MX, 1], [4.1]]) { const g = put(mo, x, 0.6, 0, 0.66, 0.36); if (hot) { this.hot = paint(g).filter(q => /motor_paint/.test(q.name)); this.motor = g; weld(g); } else { paint(g); weld(g); } }
    for (const x of this.pumps) { const g = put(mo, x + 0.3, -6.2, 0, 0.92, 0.16); paint(g); weld(g); }
    weld(a, /HMI_Screen|Lamp_(Green|Red)(_2)?(_face)?$/);
    const ring = this.ring = new THREE.Mesh(new THREE.RingGeometry(0.4, 0.435, 64), new THREE.MeshBasicMaterial({ color: 0xE5281B, transparent: true, side: THREE.DoubleSide, depthWrite: false, toneMapped: false })); ring.material.depthTest = false; ring.renderOrder = 5; ring.position.set(MX, 0.5, 0.7); ring.visible = false; this.s.add(ring);
    this.glb = { size: a.size.toArray(), mo: new THREE.Box3().setFromObject(mo).getSize(new V3()).toArray() };
    return this.glb;
  }
  /* 제어반 화면 두 개와 램프 */
  panelScreens(a) {
    this.scMcp = ['', '_2'].map(k => { const n = a.getObjectByName('HMI_Screen' + k); if (!n) return null; n.geometry.computeBoundingBox(); const q = n.geometry.boundingBox.getSize(new V3()), sc = screen(q.x, q.y, 480); n.geometry = sc.geo; n.material = sc.mat; n.castShadow = false; return sc; });
    this.lamps = ['Lamp_Green', 'Lamp_Red'].map((k, i) => ['', '_2'].map(q => { const n = a.getObjectByName(k + q), f = n && (a.getObjectByName(k + q + '_face') || n); if (!f) return null; f.geometry.computeBoundingBox(); const z = f.geometry.boundingBox.getSize(new V3()), d = Math.min(z.x, z.y) * 0.62, mat = std([0x1FBF62, 0xE5281B][i], 0.3, 0, { emissive: [0x1FBF62, 0xE5281B][i], emissiveIntensity: 0 }), l = new THREE.Mesh(new THREE.SphereGeometry(0.5, 20, 10), mat); l.scale.set(d, d, d * 0.35); f.add(l); return mat; }));
  }
  /* 설비에 달린 화면을 다시 그린다(1초에 두 번) */
  draw(d) {
    const s = this.sim, bad = s.temp >= K.HIGH || s.phase === 'alarm', warn = s.temp > K.WARN, st = bad ? ['ALARM', '#C9271B'] : warn ? ['WARNING', '#A86400'] : ['RUN', '#1B7F46'];
    const go = (sc, f) => { if (!sc) return; f(sc, sc.g, sc.c.width, sc.c.height); sc.t.needsUpdate = true; };
    go(this.scPack, (sc, g, W, H) => { const hold = s.held > 1.5; frame(sc, 'PK-101 PACKER', hold ? 'HOLD' : 'RUN', hold ? '#A86400' : '#1B7F46'); const w = (W - 56) / 2, h = (H - 62 - 54) / 2; tile(g, 20, 78, w, h, 'RATE', (hold ? 0 : s.rate).toFixed(1), 'box/min'); tile(g, 36 + w, 78, w, h, 'TOTAL', String(d.total), 'box'); tile(g, 20, 94 + h, w, h, 'CURRENT', d.iPack.toFixed(1), 'A'); tile(g, 36 + w, 94 + h, w, h, 'AIR', d.air.toFixed(2), 'MPa'); });
    go(this.scVis, (sc, g, W, H) => {
      const ok = d.lastOk; frame(sc, 'VS-101 VISION', ok ? 'OK' : 'NG', ok ? '#1B7F46' : '#C9271B'); g.fillStyle = '#26303E'; g.fillRect(20, 78, W * 0.56, H - 98); const x = 20 + W * 0.09, y = 78 + (H - 98) * 0.16, w = W * 0.38, h = (H - 98) * 0.68;
      g.fillStyle = '#C79E70'; g.fillRect(x, y, w, h); g.fillStyle = 'rgba(238,222,194,.9)'; g.fillRect(x, y + h * 0.42, w, h * 0.16); g.fillStyle = '#F7F9FC'; g.fillRect(x + w * 0.62, y + h * 0.62, w * 0.3, h * 0.3); g.strokeStyle = ok ? '#3DDC84' : '#FF5A4A'; g.lineWidth = 5; g.strokeRect(x - 10, y - 10, w + 20, h + 20); g.strokeRect(x + w * 0.59, y + h * 0.57, w * 0.36, h * 0.4);
      const X = 36 + W * 0.56, w2 = W - X - 20, h2 = (H - 114) / 2; tile(g, X, 78, w2, h2, 'PASS', d.pass.toFixed(1), '%'); tile(g, X, 94 + h2, w2, h2, 'COUNT', String(d.total), '');
    });
    go(this.scMcp?.[0], (sc, g, W, H) => { frame(sc, 'LINE 1', st[0], st[1]); const w = (W - 42) / 2, h = (H - 62 - 42) / 2; tile(g, 14, 76, w, h, 'OUTPUT', String(Math.round(d.perHour)), '/h'); tile(g, 28 + w, 76, w, h, 'POWER', d.kw.toFixed(1), 'kW'); tile(g, 14, 90 + h, w, h, 'CV-102', d.v2.toFixed(1), 'm/min', s.stopped); tile(g, 28 + w, 90 + h, w, h, 'ROBOT', d.util.toFixed(0), '%'); });
    go(this.scMcp?.[1], (sc, g, W, H) => { frame(sc, 'CV-102 MOTOR', st[0], st[1]); g.fillStyle = bad ? '#C9271B' : '#0A2A55'; g.font = `800 50px ${FONT}`; g.fillText(d.temp.toFixed(1) + ' ℃', 24, 108); g.fillStyle = '#43506A'; g.font = `700 22px ${FONT}`; g.textAlign = 'right'; g.fillText('LIMIT 85 ℃', W - 24, 110); g.textAlign = 'left'; plot(g, 20, 146, W - 40, H - 166, this.hist.temp, 40, 92, 85); });
    // 감시 자리의 모니터: 공정도, 추세, 생산·알람
    const [d0, d1, d2] = this.scDesk || [];
    go(d1, (sc, g, W, H) => {
      frame(sc, 'PACKING LINE OVERVIEW', st[0], st[1]); g.fillStyle = '#fff'; g.strokeStyle = '#C9D6E6'; g.lineWidth = 2; g.beginPath(); g.roundRect(18, 78, W - 36, 236, 8); g.fill(); g.stroke();
      const y = 226, c = bad ? '#C9271B' : '#2F7FD3'; g.fillStyle = '#AEB9C7'; g.fillRect(50, y, 120, 12); g.fillStyle = s.run ? '#2F7FD3' : c; g.fillRect(300, y, 200, 12); g.fillStyle = '#2F7FD3'; g.fillRect(520, y, 150, 12);
      const u = (x, w, h, t) => { g.fillStyle = '#F1F5F9'; g.strokeStyle = '#5A6B82'; g.lineWidth = 3; g.beginPath(); g.roundRect(x, y + 12 - h, w, h, 6); g.fill(); g.stroke(); g.fillStyle = '#33415A'; g.font = `700 19px ${FONT}`; g.textAlign = 'center'; g.fillText(t, x + w / 2, y + 44); g.textAlign = 'left'; };
      u(176, 118, 92, 'PK-101'); u(360, 54, 76, 'VS-101'); u(686, 46, 70, 'RB-101'); u(770, 92, 104, 'AS-101'); g.fillStyle = '#C79E70'; for (let i = 0; i < 6; i++) { const x = 306 + ((i * 62 + s.t * 24) % 360); g.fillRect(x, y - 24, 34, 24); }
      g.fillStyle = st[1]; g.beginPath(); g.roundRect(436, 110, 124, 36, 6); g.fill(); g.fillStyle = '#fff'; g.font = `800 20px ${FONT}`; g.fillText(`${d.temp.toFixed(1)} ℃`, 462, 129);
      const w = (W - 36 - 48) / 4; [['OUTPUT', String(Math.round(d.perHour)), '/h'], ['PASS', d.pass.toFixed(1), '%'], ['ROBOT', d.util.toFixed(0), '%'], ['POWER', d.kw.toFixed(1), 'kW']].forEach((q, i) => tile(g, 18 + i * (w + 16), 330, w, H - 350, ...q));
    });
    go(d0, (sc, g, W, H) => { frame(sc, 'TREND', st[0], st[1]); g.fillStyle = '#33415A'; g.font = `700 22px ${FONT}`; g.fillText('CV-102 MOTOR ℃', 24, 92); plot(g, 18, 112, W - 36, 176, this.hist.temp, 40, 92, 85); g.fillStyle = '#33415A'; g.fillText('OUTPUT box/h', 24, 316); plot(g, 18, 336, W - 36, H - 356, this.hist.out, 420, 680); });
    go(d2, (sc, g, W, H) => {
      frame(sc, 'ALARM · REPORT', bad ? '1 ACTIVE' : '0 ACTIVE', bad ? '#C9271B' : '#1B7F46'); const rows = [bad || s.stopped ? ['CV-102', 'Motor temp high', bad ? 'ACTIVE' : 'CLEARED'] : ['CV-102', 'Motor temp high', 'CLEARED'], ['PK-101', 'Carton low', 'CLEARED'], ['RB-101', 'Gripper vacuum low', 'CLEARED'], ['AGV-2', 'Battery low', 'CLEARED']];
      rows.forEach((q, i) => { const y = 78 + i * 50; g.fillStyle = i % 1 ? '#F4F7FB' : '#fff'; g.fillRect(18, y, W - 36, 46); g.fillStyle = i === 0 && bad ? '#C9271B' : '#33415A'; g.font = `700 21px ${FONT}`; g.fillText(q[0], 34, y + 24); g.fillText(q[1], 190, y + 24); g.textAlign = 'right'; g.fillText(q[2], W - 34, y + 24); g.textAlign = 'left'; });
      g.fillStyle = '#fff'; g.strokeStyle = '#C9D6E6'; g.beginPath(); g.roundRect(18, 292, W - 36, H - 312, 8); g.fill(); g.stroke(); const v = [0.72, 0.8, 0.66, 0.9, 0.84, 0.94, 0.58, 0.88, 0.76, 0.92, 0.81, 0.7], w = (W - 76) / v.length; v.forEach((q, i) => { g.fillStyle = i === 11 ? '#3F97EA' : '#1857A5'; g.fillRect(38 + i * w + 6, H - 34 - (H - 372) * q, w - 14, (H - 372) * q); });
    });
    this.lamps?.forEach((p, i) => p.forEach((m, j) => { if (m) { const on = i ? bad : !bad; m.emissiveIntensity = on ? 1.6 : 0; m.color.setHex([0x1FBF62, 0xE5281B][i]).multiplyScalar(on ? 1 : 0.45); } }));
  }

  /* ---------- 움직임 ---------- */
  *drive(a, x, z, v = 1.25, back = false) {
    const p = a.g.position, dx = x - p.x, dz = z - p.z, len = Math.hypot(dx, dz); if (len < 0.01) return;
    let to = -Math.atan2(dz, dx) + (back ? PI : 0), from = a.g.rotation.y; to = from + Math.atan2(Math.sin(to - from), Math.cos(to - from));
    if (Math.abs(to - from) > 0.02) for (let t = 0; t < 1;) { t += (yield) / 0.7; a.g.rotation.y = lerp(from, to, ease(t)); this.carry(a); }
    const x0 = p.x, z0 = p.z, T = len / v + 0.35; for (let t = 0; t < 1;) { t += (yield) / T; const k = ease(t) * 0.35 + clamp(t) * 0.65; p.set(lerp(x0, x, k), 0, lerp(z0, z, k)); this.carry(a); }
  }
  *swap() {        // 다 쌓은 차가 나가고 빈 차가 들어온다. 흐름 계산의 SWAP(9초) 안에 끝난다
    const [a, b] = this.agvs; a.state = 'out';
    yield* this.drive(a, PAL.x, 4.7, 1.6, true); this.tasks.push(this.deliver(a)); yield* this.pause(0.9);
    b.state = 'in'; yield* this.drive(b, PAL.x, 4.7, 1.6); yield* this.drive(b, PAL.x, PAL.z, 1.6); b.state = 'load'; this.agvs = [b, a];
  }
  *deliver(a) {
    yield* this.drive(a, 13.2, 4.7, 1.5); yield* this.drive(a, this.dockX, this.dockZ, 1.5); a.state = 'drop'; yield* this.pause(0.5);
    const p = a.pal; for (let t = 0; t < 1;) { t += (yield) / 0.8; p.position.y = lerp(0.3, 0.33, ease(t)); } a.pal = null; this.dock = p; a.state = 'back';
    yield* this.drive(a, 13.2, -1.6, 1.4, true); yield* this.drive(a, 15.6, -1.6, 1.2); yield* this.pause(0.6); a.pal = this.spare || this.newPallet(); this.spare = null; a.pal.im.count = 0; a.pal.visible = true; this.carry(a); yield* this.pause(0.5);
    yield* this.drive(a, 15.6, 6.2, 1.4); yield* this.drive(a, 5.9, 6.2, 1.4); yield* this.drive(a, 5.9, 4.7, 1.3); yield* this.drive(a, 7.1, 4.7, 1); a.state = 'wait'; a.bat = a.bat < 40 ? 96 : a.bat - 1;
  }
  *pause(s) { while (s > 0) s -= yield; }
  *move(get, set, to, sp) { const f = get(), T = Math.abs(to - f) / sp + 0.3; for (let t = 0; t < 1;) { t += (yield) / T; set(lerp(f, to, ease(t))); } }
  *craneTask() {
    const c = this.crane, l = this.lift, f = this.fork, X = x => this.move(() => c.position.x, v => { c.position.x = v; }, x, 1.3), Y = y => this.move(() => l.position.y, v => { l.position.y = v; }, y, 0.7), F = z => this.move(() => f.position.z, v => { f.position.z = v; }, z, 0.9);
    let load = null; this.hold = () => { if (load) load.position.set(c.position.x, l.position.y + 0.04, this.craneZ + f.position.z); };
    for (;;) {
      if (!this.dock) { yield* this.pause(1); continue; }
      const p = this.dock; yield* X(this.dockX); yield* Y(0.26); yield* F(this.dockZ - this.craneZ); load = p; this.dock = null; yield* Y(0.42); yield* F(0);
      const free = this.rack.findIndex(r => !r.visible), i = free < 0 ? 0 : free, [sx, sy, sz] = this.slot(i); if (free < 0) this.rack[0].visible = false;
      yield* X(sx); yield* Y(sy + 0.02); yield* F(sz - this.craneZ); yield* Y(sy - 0.04); load = null; this.rack[i].visible = true; p.visible = false; this.spare = p; yield* F(0);
      const out = this.rack.findIndex((r, j) => j !== i && r.visible); if (this.rack.filter(r => r.visible).length > 9) this.rack[out].visible = false;      // 오래된 팔레트는 출하된 것으로 본다
      yield* Y(0.5);
    }
  }
  robotPose(t) {
    const r = this.sim.robot, on = r.on, tp = slotPos(on ? r.slot : 0), pick = new V3(X0 + K.PICK, DECK + BOX[1], 0), put = new V3(PAL.x + tp[2], 0.3 + tp[1] + BOX[1] / 2, PAL.z - tp[0]);
    const k = on ? r.t : 0, up = Math.max(pick.y, put.y) + 0.34, go = seg(k, 0.3, 0.6), back = seg(k, 0.82, 1), w = go - back;
    const cyl = p => { const dx = p.x - ROBOT.x, dz = p.z - ROBOT.z; let a = Math.atan2(dz, dx); if (a < 0) a += 2 * PI; return [a, Math.hypot(dx, dz)]; };
    const [a1, d1] = cyl(pick), [a2, d2] = cyl(put), a = lerp(a1, a2, w), d = lerp(d1, d2, w) ;
    let y = up; if (k < 0.3) y = lerp(lerp(up, pick.y, seg(k, 0, 0.12)), up, seg(k, 0.16, 0.32)); else if (k > 0.56) y = lerp(lerp(up, put.y, seg(k, 0.56, 0.71)), up, seg(k, 0.76, 0.86));
    this.turret.rotation.y = -a;
    const q = this.tool.position.set(ROBOT.x + Math.cos(a) * d, y + 0.185, ROBOT.z + Math.sin(a) * d);
    const L1 = 1.25, L2 = 1.4, tx = d - 0.28 - 0.2, ty = q.y + 0.16 - 1.05, D = Math.min(L1 + L2 - 0.01, Math.hypot(tx, ty)), q1 = Math.atan2(ty, tx) + Math.acos(clamp((L1 * L1 + D * D - L2 * L2) / (2 * L1 * D), -1, 1)), q2 = Math.atan2(ty - L1 * Math.sin(q1), tx - L1 * Math.cos(q1));
    this.arm1.rotation.z = q1; this.arm2.rotation.z = q2 - q1; this.wrist.rotation.z = -q2;
    const turn = lerp(0, PI / 2, w); this.tool.rotation.y = turn; const has = on && k >= K.GRIP && k < K.DROP; this.held.visible = has; if (has) { this.held.position.set(q.x, q.y - 0.185 - BOX[1] / 2, q.z); this.held.rotation.y = turn; }
  }
  step(dt) {
    const s = this.sim; s.step(dt); const v = s.run ? s.speed * dt : 0, mx = new THREE.Matrix4();
    for (const e of s.events) {
      if (e === 'full') this.tasks.push(this.swap());
      if (e === 'seen') this.seenAt = s.t;
      if (e === 'reject') { const o = this.bad[this.badN++ % 2]; this.rej = { o, t: 0 }; o.visible = true; o.rotation.set(0, 0, 0); }
    }
    for (let i = this.tasks.length; i--;) if (this.tasks[i].go ? this.tasks[i].next(dt).done : (this.tasks[i].go = 1, this.tasks[i].next().done)) this.tasks.splice(i, 1);
    this.hold?.();
    this.mv102(v); if (s.held < 1.2) { this.mv101(s.speed * dt * 0.75); this.canOff += s.speed * dt * 0.75; }
    const gap = 0.222, n = this.cans.count; for (let i = 0; i < n; i++) { const row = i % 2, x = -11.5 + ((Math.floor(i / 2) * gap + row * 0.11 + this.canOff) % (n / 2 * gap)); const on = x < -6.35; mx.makeTranslation(x, on ? DECK + 0.1 : -9, row ? 0.1 : -0.1); this.cans.setMatrixAt(i, mx); mx.makeTranslation(x, on ? DECK + 0.222 : -9, row ? 0.1 : -0.1); this.caps.setMatrixAt(i, mx); } this.cans.instanceMatrix.needsUpdate = this.caps.instanceMatrix.needsUpdate = true;
    let i = 0, sc = 0; for (const c of s.line) { const x = X0 + c.s; if (x < -3.3) continue; mx.makeTranslation(x, DECK + BOX[1] / 2 + 0.002, 0); this.boxes.setMatrixAt(i++, mx); sc = Math.max(sc, 1 - Math.abs(c.s - K.VISION) / 0.34); } this.boxes.count = i; this.boxes.instanceMatrix.needsUpdate = true; this.scan.material.opacity = clamp(sc * 3) * 0.3; this.scan.position.x = X0 + K.VISION;
    // 포장기 안: 상자가 만들어져 나오는 모습
    const k = clamp(s.acc); this.inbox.position.set(lerp(-5.7, X0 - 0.02, k), DECK + BOX[1] / 2, 0); this.inbox.visible = k > 0.02; this.head.position.y = 1.62 - 0.24 * Math.pow(Math.sin(clamp((k - 0.28) / 0.34) * PI), 2);
    if (this.rej) { const r = this.rej; r.t += dt; const z = 1.25 * ease(r.t / 1.1); r.o.position.set(X0 + K.REJECT, DECK + BOX[1] / 2, z); this.push.position.z = -0.42 + 0.62 * Math.sin(clamp(r.t / 1.2) * PI); if (r.t > 1.3) { const q = this.bad.find(o => o !== r.o); if (q.visible && q.position.z > 1) q.visible = false; this.rej = null; } }
    this.robotPose(); const now = this.agvs.find(a => a.state === 'load'); if (now?.pal && s.pallet.ready) now.pal.im.count = s.pallet.n;
    this.lights();
  }
  lights() {
    const s = this.sim, on = (k, a) => this.led[k]?.forEach((m, i) => { m.emissiveIntensity = i === a ? 1.7 : 0; m.color.setHex([0x1FBF62, 0xF5A623, 0xE5281B][i]).multiplyScalar(i === a ? 1 : 0.5); }), blink = (performance.now() / 420 | 0) % 2;
    on('pack', s.held > 1.5 ? 1 : 0); on('in', s.held > 1.5 ? 1 : 0); on('vis', s.phase === 'alarm' ? (blink ? 2 : -1) : s.temp > K.WARN ? 1 : 0); on('rob', s.pallet.ready ? 0 : 1);
    if (this.hot) { const h = clamp((s.temp - 62) / 22), p = s.phase === 'alarm' ? 0.65 + 0.35 * Math.sin(performance.now() / 180) : 1; this.hot.forEach(m => { m.color.setHex(BLUE).lerp(HOT, h); m.emissive.copy(HOT).multiplyScalar(h * p * 0.55); }); this.ring.visible = s.temp > K.WARN; if (this.ring.visible) { this.ring.quaternion.copy(this.cam.quaternion); const q = (performance.now() / 1300) % 1; this.ring.scale.setScalar(0.75 + q * 0.9); this.ring.material.opacity = (1 - q) * 0.85; this.ring.material.color.setHex(s.temp >= K.HIGH || s.phase === 'alarm' ? 0xE5281B : 0xF59E0B); } }
  }

  /* ---------- 보기 ---------- */
  static VIEWS = { desk: [[-8.7, 1.25, 2.6], [-7.5, 2.55, 9.3]], all: [[1.35, 0.35, -1.5], [8.6, 14.8, 26.6]], conv: [[0.4, 1.0, -0.6], [3.8, 3.5, 7.6]], robot: [[9.3, 1.1, 0.9], [14.6, 5.2, 11.2]], store: [[12.6, 1.9, -5.4], [17.2, 6.6, 7.2]], panel: [[-1, 1.28, -5.4], [0.35, 1.75, -1.7]], motor: [[-1.7, 0.85, 0.2], [0.2, 1.7, 4.3]] };
  view(name, now) {
    this.cur = name; const [t, p] = Factory.VIEWS[name].map(a => new V3(...a)), a = this.cam.aspect, d = p.clone().sub(t), base = name === 'all' ? 1.9 : 1.5; d.multiplyScalar(Math.max(1, Math.pow(base / a, name === 'all' ? 0.92 : 0.7))); p.copy(t).add(d);
    const far = Math.max(0, d.length() - 33); this.ctl.maxDistance = 50 + far; this.s.fog.near = 46 + far; this.s.fog.far = 96 + far;   // 좁은 화면에서는 더 물러나 공장이 다 들어오게 한다
    this.moved = false; if (now) { this.ctl.target.copy(t); this.cam.position.copy(p); this.ctl.update(); this.fly = null; } else this.fly = { k: 0, t0: this.ctl.target.clone(), p0: this.cam.position.clone(), t, p };
  }
  resize() {
    const w = this.el.clientWidth, h = this.el.clientHeight; if (!w || !h) return; const q = [1, 1.5, 2][this.level];
    this.r.setPixelRatio(Math.min(devicePixelRatio, q)); this.r.setSize(w, h, false); this.cam.aspect = w / h; this.cam.updateProjectionMatrix(); this.comp?.setPixelRatio(this.r.getPixelRatio()); this.comp?.setSize(w, h); if (!this.moved && !this.fly) this.view(this.cur, true);
  }
  /* 구석 그늘(GTAO). 그래픽이 느린 기기에서는 쓰지 않는다 */
  async ao() {
    const [{ EffectComposer }, { RenderPass }, { GTAOPass }, { OutputPass }, { SMAAPass }] = await Promise.all(['EffectComposer', 'RenderPass', 'GTAOPass', 'OutputPass', 'SMAAPass'].map(n => import(`three/addons/postprocessing/${n}.js`)));
    const w = this.el.clientWidth, h = this.el.clientHeight, pr = this.r.getPixelRatio(), c = new EffectComposer(this.r, new THREE.WebGLRenderTarget(w * pr, h * pr, { type: THREE.HalfFloatType, samples: 4 })); c.setPixelRatio(pr); c.setSize(w, h); c.addPass(new RenderPass(this.s, this.cam));
    const g = new GTAOPass(this.s, this.cam, w, h); g.updateGtaoMaterial({ radius: 0.42, distanceExponent: 1.5, thickness: 0.9, scale: 1.1, samples: 16, distanceFallOff: 1, screenSpaceRadius: false }); g.updatePdMaterial({ lumaPhi: 4, depthPhi: 2, normalPhi: 4, radius: 12, radiusExponent: 1, rings: 3, samples: 24 }); g.blendIntensity = 0.85;
    const keep = g.overrideVisibility.bind(g); g.overrideVisibility = function () { keep(); this.scene.traverse(o => { if (o.isMesh && o.material?.transparent) o.visible = false; }); };
    c.addPass(g); c.addPass(new OutputPass()); c.addPass(new SMAAPass(w * pr, h * pr)); this.comp = c;
  }
  lower() { if (this.level > 0) { this.level--; if (this.level < 2 && this.comp) { this.comp.dispose(); this.comp = null; } this.resize(); } }
  render(dt) {
    if (this.fly) { const f = this.fly; f.k = Math.min(1, f.k + dt / 1.25); const k = ease(f.k); this.ctl.target.lerpVectors(f.t0, f.t, k); this.cam.position.lerpVectors(f.p0, f.p, k); if (f.k >= 1) this.fly = null; }
    this.ctl.update(); this.frame = (this.frame || 0) + 1; this.r.shadowMap.autoUpdate = this.level > 1 || this.frame % 2 === 0;
    if (this.comp) this.comp.render(dt); else this.r.render(this.s, this.cam);
  }
  project(key, out) { const p = out.copy(this.at[key]).project(this.cam); return [(p.x * 0.5 + 0.5) * this.el.clientWidth, (-p.y * 0.5 + 0.5) * this.el.clientHeight, p.z < 1]; }
  pickSetup() {}
}
