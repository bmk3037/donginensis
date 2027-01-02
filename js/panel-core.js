// 제어반 시뮬레이션 계산(제어반 제작 쪽 #sim, 인버터 쪽 #apm-sim 공용). 화면과 떨어진 순수 계산이라 node 로도 돌린다.
// 배치 규칙은 동인엔시스 외형도 016-260824-001(600×400×1,700, 1:20)에서 읽었다: 덕트 40, 기구 줄 160, 차단기 줄 220, 단자 줄 120, 취부판 안쪽 여백 55.
// 인버터 크기·띄움 거리·발열량·필요 풍량: 슈나이더 EAV64301 설치 설명서 98~101쪽. 입력 전류: ATV600 카탈로그(2017-09) 18~19쪽. APM 용량·너비: 산업 자동화 제품 가이드 74~76쪽.
// 높이 기준: EN 60204-1:2018 5.3.4(차단기 손잡이 0.6~1.9 m)·10.1.2(조작 기기 0.6 m 이상)·11.2.1(기기 0.4~2.0 m, 단자 0.2 m 이상). 열: 리탈 기술 자료 3-5·3-6쪽(k 5.5 W/m²K, 풍량 = 3.1 × 열 ÷ 온도차).
export const DUCT = 40, ROW = 160, TERM = 120, TR_ROW = 190, EDGE_F = 55, EDGE_W = 30, BASE = 100;

/* ---------- 인버터(ATV630·930, 3상 380~480 V 벽부형) ---------- */
export const FRAMES = [
  { f: 1, to: 5.5, w: 144, h: 350, d: 206, up: 100, dn: 100, gap: 30 }, { f: 2, to: 11, w: 171, h: 409, d: 236, up: 100, dn: 100, gap: 30 },
  { f: 3, to: 22, w: 211, h: 546, d: 235, up: 100, dn: 100, gap: 30 }, { f: 4, to: 45, w: 226, h: 673, d: 274, up: 100, dn: 100, gap: 110 },
  { f: 5, to: 90, w: 290, h: 922, d: 326, up: 100, dn: 100, gap: 110 }, { f: 6, to: 160, w: 320, h: 852, d: 393, up: 250, dn: 250, gap: 110 },
  { f: 7, to: 220, w: 440, h: 1195, d: 380, up: 200, dn: 150, gap: 110 }, { f: 8, to: 315, w: 598, h: 1195, d: 380, up: 200, dn: 150, gap: 110 }];
export const KW = [0.75, 1.5, 2.2, 3, 4, 5.5, 7.5, 11, 15, 18.5, 22, 30, 37, 45, 55, 75, 90, 110, 132, 160, 220, 250, 315];
const two = n => String(n).padStart(2, '0');
/** 용량별 [380 V 입력 전류, 480 V 입력 전류, 발열 W, 필요 풍량 m³/h, 방열판을 밖으로 뺄 때 안에 남는 열 W]. 220 kW 부터는 바람길을 밖으로 빼므로 안에 남는 열만 센다 */
const ELEC = { 0.75: [1.5, 1.3, 47, 38, 26], 1.5: [3, 2.6, 69, 38, 28], 2.2: [4.3, 3.8, 90, 38, 30], 3: [5.8, 5.1, 109, 38, 31], 4: [7.6, 6.7, 130, 38, 33], 5.5: [10.4, 9.1, 182, 38, 36], 7.5: [13.8, 11.9, 216, 103, 44], 11: [19.8, 17, 306, 103, 51], 15: [27, 23.3, 425, 215, 59], 18.5: [33.4, 28.9, 527, 215, 67], 22: [39.6, 34.4, 573, 215, 68], 30: [53.3, 45.9, 733, 240, 93], 37: [66.2, 57.3, 902, 240, 106], 45: [79.8, 69.1, 1064, 240, 121], 55: [97.2, 84.2, 1048, 295, 131], 75: [131.3, 112.7, 1543, 295, 174], 90: [156.2, 135.8, 1781, 295, 196], 110: [201, 165, 2820, 600, 0], 132: [237, 213, 3357, 600, 0], 160: [284, 262, 3912, 600, 0], 220: [397, 324, 451, 860, 451], 250: [451, 366, 606, 1260, 606], 315: [569, 461, 769, 1260, 769] };
/** 모터 한 대의 전원 쪽 전류. 440 V 는 380·480 V 값 사이에서 구한다 */
export const drvAmp = (kw, v, load) => { const e = ELEC[kw]; return (e[0] + (e[1] - e[0]) * (v - 380) / 100) * (load === 'heavy' ? 1.03 : 1); };
export const ref = (kw, s) => `ATV${s}` + (kw < 10 ? 'U' + two(Math.floor(kw * 10)) : kw < 100 ? 'D' + two(Math.floor(kw)) : 'C' + two(Math.floor(kw / 10))) + 'N4';
/** 부하에 맞는 인버터: 펌프·팬은 일반 부하(ATV630), 그 밖은 한 단계 큰 것(ATV930 중부하) */
export function drive(kw, load) {
  const s = load === 'pump' ? 630 : 930, i = KW.indexOf(kw), n = load === 'heavy' ? KW[i + 1] : kw;
  return n ? { kw: n, s, ref: ref(n, s), ...FRAMES.find(f => n <= f.to) } : null;
}
/* ---------- 차단기 ---------- */
export const MCCB = [[63, 74.5, 130.4, 68], [125, 90, 155, 68], [250, 105, 165, 68], [400, 140, 257, 110], [630, 210, 280, 110], [800, 210, 280, 110], [1200, 220, 340, 150]];
export const amp = (kw, v) => kw * 1000 / (Math.sqrt(3) * v * 0.87);
const AT = [15, 20, 30, 40, 50, 60, 75, 100, 125, 150, 175, 200, 225, 250, 300, 350, 400, 500, 600, 700, 800, 1000, 1200];
/** 전류에 여유 25 %를 둔 정격(AT)과 그 정격이 들어가는 틀(AF). 인버터 한 대만 보호할 때는 슈나이더 권장 정격(SCB)을 lo 로 넘긴다 */
export const mccb = (i, lo = i * 1.25) => { const at = AT.find(x => x >= Math.max(lo, i * 1.05)) || 0, m = MCCB.find(x => x[0] >= (at || 1e9)) || MCCB[MCCB.length - 1]; return { i, at, af: m[0], w: m[1], h: m[2], d: m[3], over: !at }; };
/** ATV600·900 앞 차단기의 권장 정격 A. 슈나이더 EAV64301(2019-03) 87쪽 380~480 V */
export const SCB = { 0.75: 2.5, 1.5: 4, 2.2: 6.3, 3: 10, 4: 10, 5.5: 14, 7.5: 18, 11: 25, 15: 32, 18.5: 40, 22: 50, 30: 65, 37: 80, 45: 100, 55: 150, 75: 150, 90: 220, 110: 220, 132: 320, 160: 320, 220: 500, 250: 500, 315: 800 };
export const rate = m => m.over ? '' : `${fmt(m.af)}AF/${fmt(m.at)}AT`;
/* ---------- 열과 바람 ---------- */
export const TAMB = 40, TIN = 50, K = 5.5;
// [겉 크기 mm, 배기 필터까지 단 풍량 m³/h(60 Hz), 소비 W, 안으로 들어오는 깊이]. 리탈 SK 3238·3239·3241·3243·3244 자료의 값
const AIR = [[148, 42, 13, 60], [204, 87, 14, 90], [255, 182, 42, 107], [323, 460, 87, 119], [323, 520, 138, 131]];
const CHILL = [300, 500, 1000, 1500, 2000, 2500, 4000];
/** 벽에 붙여 놓은 외함이 열을 내보내는 넓이(m²). 옆이 다른 칸에 붙으면 그만큼 준다 */
export const surf = (w, h, d, i = 0, n = 1) => (1.4 * w * (h + d) + (n === 1 ? 1.8 : i === 0 || i === n - 1 ? 1.4 : 1) * d * h) / 1e6;
const hit = (a, b, g = 8) => a.x < b.x + b.w + g && b.x < a.x + a.w + g && a.y < b.y + b.h + g && b.y < a.y + a.h + g;
/** 문 아래쪽에 팬을 놓는다. 다른 문 기기와 부딪치지 않는 조합 가운데 가장 작은 것 */
function fans(need, b, H, wall, used, fan = 1) {
  const dbl = b.w >= 1000, lw = dbl ? b.w / 2 : b.w, bot = H - (wall ? 40 : 200), c = [];
  for (const a of fan ? AIR : [[323, 700, 0, 25]]) for (const n of [1, 2, 3, 4]) if (a[1] * n >= need) c.push([n * a[0] * a[0], a, n]); c.sort((p, q) => p[0] - q[0]);
  for (const [, a, n] of c) { const m = a[0]; for (const cols of dbl ? [1, 2] : n === 1 ? [1] : n === 2 ? [2, 1] : [2]) {
    const per = dbl ? n / 2 : n; if (dbl && n % 2) continue; if (per < cols || per / cols > (wall ? 1 : 2)) continue; const gw = m * cols + 20 * (cols - 1); if (gw > lw - (wall ? 60 : 110)) continue; const out = [];
    for (let q = 0; q < (dbl ? 2 : 1); q++) { const l = b.x + q * lw, mid = gw > lw - 200 && !dbl ? l + 82 + (lw - 100 - gw) / 2 : l + (lw - gw) / 2; for (let k = 0; k < per; k++) out.push({ k: 'grille', x: mid + (per === 3 && k === 2 ? 0.5 : k % cols) * (m + 20), y: bot - m - Math.floor(k / cols) * (m + 20), w: m, h: m, fan: fan ? a[3] : 0 }); }
    if (out.every(o => o.y > 20 && used.every(u => !hit(o, u)))) return { mm: m, n, q: a[1] * n, watt: a[2] * n, out, fan };
  } }
  return null;
}

/* ---------- 입력값 다듬기(주소로 들어온 값도 여기서 거른다) ---------- */
const int = (v, a, b, d = a) => { v = Math.round(+v); return Number.isFinite(v) ? Math.min(b, Math.max(a, v)) : d; };
const one = (v, list, d) => list.find(x => String(x) === String(v)) ?? d;
export const MAX = 8;
export const DEF = { mode: 'both', volt: 380, inv: [{ kw: 15, n: 2, load: 'pump' }], di: 32, dq: 16, ai: 8, aq: 2, hmi: 10, data: 1, env: 'in', spare: 1 };
export function clean(c) {
  const o = {}; o.mode = one(c.mode, ['both', 'inv', 'plc'], 'both'); o.volt = one(c.volt, o.mode === 'plc' ? [220, 380, 440] : [380, 440], 380);
  o.inv = (Array.isArray(c.inv) ? c.inv : []).slice(0, 3).map(g => ({ kw: one(g.kw, KW, 15), n: int(g.n, 1, 6), load: one(g.load, ['pump', 'mid', 'heavy'], 'pump') }));
  if (!o.inv.length) o.inv = [{ ...DEF.inv[0] }];
  for (let left = MAX, i = 0; i < o.inv.length; i++) { const g = o.inv[i], rest = o.inv.length - i - 1; g.n = Math.min(g.n, left - rest); left -= g.n; }
  for (const g of o.inv) if (g.load === 'heavy' && g.kw === 315) g.kw = 250;
  o.di = int(c.di, 0, 128); o.dq = int(c.dq, 0, 96); o.ai = int(c.ai, 0, 32); o.aq = int(c.aq, 0, 16);
  o.hmi = one(c.hmi, [0, 7, 10, 12, 15], 10); o.data = c.data ? 1 : 0; o.env = one(c.env, ['in', 'dust', 'out'], 'in'); o.spare = c.spare ? 1 : 0;
  if (o.mode === 'inv') o.di = o.dq = o.ai = o.aq = 0, o.data = 0;
  return o;
}
export const encode = c => [c.mode, c.volt, c.inv.map(g => `${g.kw}x${g.n}${g.load[0]}`).join('.').replace(/0\.75/g, '0_75').replace(/(\d)\.(\d+x)/g, (m, a, b) => `${a}_${b}`), c.di, c.dq, c.ai, c.aq, c.hmi, c.data, c.env, c.spare].join('-');
export function decode(s) {
  const p = String(s || '').slice(0, 120).split('-'); if (p.length < 11) return null;
  const L = { p: 'pump', m: 'mid', h: 'heavy' };
  return clean({ mode: p[0], volt: p[1], inv: p[2].split('.').map(t => { const m = /^(\d+(?:_\d+)?)x(\d)([pmh])$/.exec(t); return m ? { kw: +m[1].replace('_', '.'), n: m[2], load: L[m[3]] } : null; }).filter(Boolean), di: p[3], dq: p[4], ai: p[5], aq: p[6], hmi: p[7], data: +p[8], env: p[9], spare: +p[10] });
}

/* ---------- 한 칸(문 하나 뒤의 취부판)에 줄을 쌓기 ---------- */
// group: { it: [부품…], h: 줄 높이, zone: 인버터처럼 덕트 없이 넓게 쓰는 칸 }
function stack(groups, W, H, edge, { topDuct = true } = {}) {
  const cut0 = Math.min(40, edge - 10);      // 맨 위 칸은 함 가장자리도 빈 공간으로 친다. 인버터 위는 언제나 100 mm 이상
  const pw = W - edge * 2, in0 = edge + DUCT, iw = pw - DUCT * 2, out = [], ducts = [], rails = [], srail = []; let y = edge;
  for (const g of groups) {
    /* 인버터 옆 빈자리에 차단기·전원을 쌓는 칸. ATV600 설명서 96쪽: 크기 1~3은 옆 간격 제한 없음(여기서는 40 mm), 4~6은 110 mm */
    if (g.side) {
      const wd = l => l.reduce((q, i, k) => q + i.w + (k ? i.gap ?? 0 : 0), 0), sw = Math.max(...g.side.map(wd)), tw = wd(g.it.map(i => ({ ...i, gap: i.gap ?? 0 }))), lx = in0 + 15 + sw + (g.it.some(i => i.f >= 4) ? 110 : 40), up = Math.max(...g.it.map(i => i.up)), dn = Math.max(...g.it.map(i => i.dn)), mh = Math.max(...g.it.map(i => i.h));
      if (lx + tw > W - edge - 20) return null;
      const sh = g.side.map(l => Math.max(...l.map(i => i.h)) + 30), need = sh.reduce((a, b) => a + b, 0) + DUCT * (sh.length - 1), h = Math.max(up + mh + dn - cut0, need + 10), air = Math.min(60, (h - need) / 2);
      let sy = y + air; g.side.forEach((l, k) => { if (k) { ducts.push({ x: in0, y: sy, w: sw + 30, h: DUCT, s: 1 }); sy += DUCT; } let px = in0 + 15; for (const [q, i] of l.entries()) { px += q ? i.gap ?? 0 : 0; out.push({ ...i, x: px, y: sy + sh[k] / 2 - i.h / 2 }); px += i.w; } srail.push({ x: in0, y: sy + sh[k] / 2 - 17.5, w: sw + 30, h: 35 }); sy += sh[k]; });
      let px = lx + (W - edge - lx - tw) / 2; for (const [q, i] of g.it.entries()) { px += q ? i.gap ?? 0 : 0; out.push({ ...i, x: px, y: y + up - cut0 + (mh - i.h) / 2 }); px += i.w; }
      const dx = in0 + sw + 30, mid = lx + (W - edge - lx - tw) / 2 - dx >= DUCT + (g.it.some(i => i.f >= 4) ? 110 : 10); ducts.push({ x: edge, y, w: DUCT, h, v: 1, z: 1 }); if (mid) ducts.push({ x: dx, y, w: DUCT, h, v: 1, z: 1 }); y += h; out.zone = y; ducts.push({ x: edge, y, w: pw, h: DUCT }); y += DUCT; continue;
    }
    const lim = g.zone ? pw : iw, x0 = g.zone ? edge : in0;
    // 너비가 넘치면 줄을 나눈다
    const lines = [[]]; let x = 0;
    for (const it of g.it) { const gap = lines.at(-1).length ? (it.gap ?? g.gap ?? 0) : 0; if (x + gap + it.w > lim - (g.zone ? 20 : 30) && lines.at(-1).length) { lines.push([]); x = 0; } if (it.w > lim - (g.zone ? 20 : 30)) return null; x += (lines.at(-1).length ? gap : 0) + it.w; lines.at(-1).push(it); }
    for (const ln of lines) {
      const up = g.zone ? Math.max(...ln.map(i => i.up)) : 0, dn = g.zone ? Math.max(...ln.map(i => i.dn)) : 0, mh = Math.max(...ln.map(i => i.h)), h = g.zone ? up + mh + dn - (y === edge ? cut0 : 0) : Math.max(g.h, mh + 30);
      if (!g.zone && topDuct && !ducts.some(d => Math.abs(d.y + DUCT - y) < 1)) { ducts.push({ x: edge, y, w: pw, h: DUCT }); y += DUCT; }
      const gaps = ln.reduce((s, it, i) => s + (i ? (it.gap ?? g.gap ?? 0) : 0), 0), tw = ln.reduce((s, it) => s + it.w, 0) + gaps;
      let px = g.zone ? x0 + (lim - tw) / 2 : x0 + (g.it.length === 1 && g.mid ? (lim - tw) / 2 : 15), cy = y + h / 2;
      ln.forEach((it, i) => { px += i ? (it.gap ?? g.gap ?? 0) : 0; if (it.end && i === ln.length - 1) px = Math.max(px, x0 + lim - it.w - 15); out.push({ ...it, x: px, y: g.zone ? y + (y === edge ? up - cut0 : up) + (mh - it.h) / 2 : cy - it.h / 2 }); px += it.w; });
      if (!g.zone) rails.push({ x: in0, y: cy - 17.5, w: iw, h: 35 });
      y += h; ducts.push({ x: edge, y, w: pw, h: DUCT }); y += DUCT;
    }
  }
  const first = rails.length ? Math.max(...ducts.filter(d => d.y + DUCT <= rails[0].y + 1).map(d => d.y)) : y, last = y;
  const side = rails.length ? [{ x: edge, y: first + DUCT, w: DUCT, h: last - DUCT - first - DUCT, v: 1 }, { x: W - edge - DUCT, y: first + DUCT, w: DUCT, h: last - DUCT - first - DUCT, v: 1 }] : [];
  return { items: out, ducts: [...ducts, ...side], rails: [...rails, ...srail], used: y - edge, room: H - edge * 2, zone: out.zone };
}
const push = (o, k) => { for (const a of ['items', 'ducts', 'rails']) for (const i of o[a]) i[k.ax || 'x'] += k.v; return o; };

/* ---------- 부품 고르기 ---------- */
const HMI = { 7: [208, 153, 45, 9], 10: [273, 203, 47, 12], 12: [313, 235, 50, 15], 15: [412, 268, 50, 20] };
const SMPS = [[120, 5, 40], [240, 10, 63.5], [480, 20, 85.5]], TRVA = [200, 300, 500, 750, 1000, 1500, 2000, 3000];
const BLOSS = { 63: 15, 125: 25, 250: 45, 400: 60, 630: 100, 800: 120, 1200: 170 };                 // 차단기가 정격 전류에서 내는 열(W)
export function parts(c) {
  const P = { drives: [], plc: [], pow: [], rel: [], brk: [], term: [], mod: [] }, plc = c.mode !== 'inv', shut = c.env !== 'in';
  if (c.mode !== 'plc') { let k = 0; for (const g of c.inv) { const d = drive(g.kw, g.load); for (let i = 0; i < g.n; i++) { k++; const e = ELEC[d.kw]; P.drives.push({ k: 'atv', tag: `INV-${k}`, motor: g.kw, load: g.load, ...d, heat: e[2], flow: e[3], duct: d.f >= 7 }); } } }
  // 먼지 많은 곳·실외: 발열이 크면 방열판을 외함 뒤로 빼서 안에 남는 열을 줄인다(90 kW 까지)
  if (shut && P.drives.reduce((q, d) => q + d.heat, 0) > 1500) P.drives.forEach(d => { if (d.f <= 5) { d.heat = ELEC[d.kw][4]; d.flush = 1; } });
  /* 시스템제어: M262L 본체 내장 입력 4점·출력 4점을 여유로 쓰고, 모자라면 모듈을 하나 더 넣는다 */
  if (plc) {
    const m = [], add = (n, k, w, d) => { for (let i = 0; i < n; i++) m.push({ k: 'tm3', ref: k, w, h: 99, d: d, tag: k }); }, more = n => n ? Math.max(Math.ceil(n / 16), Math.ceil((n * (c.spare ? 1.1 : 1) - 4) / 16)) : 0;
    const di = more(c.di), dq = more(c.dq); add(di, 'TM3DI16', 27.4, 85); add(dq, 'TM3DQ16R', 27.4, 85);
    const a8 = Math.floor(c.ai / 8), r = c.ai % 8; add(a8 + (r > 4 ? 1 : 0), 'TM3AI8', 23.6, 70); add(r && r <= 4 ? 1 : 0, 'TM3AI4', 23.6, 70); add(Math.ceil(c.aq / 4), 'TM3AQ4', 23.6, 70);
    P.cpu = { k: 'm262', ref: 'TM262L10MESE8T', w: 125, h: 100, d: 90, tag: 'PLC' }; P.mod = m; P.io = { di: di * 16 + 4, dq: dq * 16 + 4, ai: (a8 + (r > 4 ? 1 : 0)) * 8 + (r && r <= 4 ? 4 : 0), aq: Math.ceil(c.aq / 4) * 4 };
    // 본체 옆 7개, 연장 모듈로 이은 다음 줄 7개까지. 그보다 많으면 이더넷으로 잇는 분산 입출력(TM3BCEIP) 한 대에 7개씩
    const x = (r, w = 23.6) => ({ k: 'tm3', ref: r, w, h: 99, d: 70, tag: r }); P.plc = [[P.cpu, ...m.slice(0, 7)]];
    if (m.length > 7) { P.plc[0].push(x('TM3XTRA1')); P.plc.push([x('TM3XREC1'), ...m.slice(7, 14)]); } for (let i = 14; i < m.length; i += 7) P.plc.push([x('TM3BCEIP', 27), ...m.slice(i, i + 7)]);
  }
  P.hmi = c.hmi ? { k: 'hmi', inch: c.hmi, w: HMI[c.hmi][0], h: HMI[c.hmi][1], d: HMI[c.hmi][2] } : null;
  /* 직류 24 V: PLC 82 W(자료의 최댓값) + 화면 + 센서·전송기 + 릴레이 + 램프, 여유 25 % */
  const sw = plc && (c.data || P.drives.length); P.w24 = Math.round((plc ? 82 : 0) + (c.hmi ? HMI[c.hmi][3] : 0) + (sw ? 5 : 0) + c.di * 0.4 + c.ai * 0.5 + c.dq * 0.5 + 6);
  const ps = SMPS.find(q => q[0] >= P.w24 * 1.25) || SMPS[2]; P.ps = { w: ps[0], a: ps[1] };
  /* 제어용 변압기: 직류 전원 + 밸브·램프 출력 + 팬 + 조명, 여유 25 % */
  const hot = P.drives.reduce((q, d) => q + d.heat, 0), va = P.w24 / 0.78 + c.dq * 8 + (shut ? 0 : Math.max(hot * 0.06, 14)) + 20; P.va = Math.round(va); P.trva = TRVA.find(q => q >= va * 1.25) || 3000;
  const sum = P.drives.reduce((q, d) => q + drvAmp(d.motor, c.volt, d.load), 0); P.drvA = sum; P.auxA = va / c.volt + (shut && hot ? (hot + 200) / 2.5 / (Math.sqrt(3) * c.volt * 0.8) : 0); P.amps = sum + P.auxA;
  if (P.drives.length > 1) P.drives.forEach((d, i) => { d.cb = { k: 'mccb', tag: `MCCB-${i + 1}`, ...mccb(drvAmp(d.motor, c.volt, d.load), SCB[d.kw]) }; });
  /* 메인: 인버터가 한 대면 그 인버터의 권장 정격, 여러 대면 전원 전류 + 25 %. 가지 차단기보다 작지 않게 */
  P.main = { k: 'mccb', tag: 'MCCB', ...mccb(P.amps, P.drives.length === 1 ? SCB[P.drives[0].kw] : Math.max(P.amps * 1.25, ...P.drives.map(d => d.cb.at))) };
  const loss = [P.main, ...P.drives.map(d => d.cb)].filter(Boolean).reduce((q, m) => q + BLOSS[m.af] * (m.at ? (m.i / m.at) ** 2 : 1), 0);
  P.other = Math.round((plc ? 30 + P.mod.length * 2 : 0) + (c.hmi ? HMI[c.hmi][3] : 0) + (sw ? 5 : 0) + c.dq * 0.25 + P.w24 * 0.12 + P.va * 0.06 + loss);
  P.pow.push({ k: 'nf', w: 39, h: 85.5, d: 60, tag: 'NF' }, { k: 'smps', w: ps[2], h: 125.3, d: 112, tag: 'SMPS' });
  if (sw) P.pow.push({ k: 'sw', w: 40, h: 130, d: 100, tag: 'HUB' });
  const rb = Math.ceil(c.dq / 4); for (let i = 0; i < rb; i++) P.rel.push({ k: 'rb', w: 31.3, h: 88, d: 69, tag: 'CR', gap: 0 }); P.rel.push({ k: 'ry', w: 30.5, h: 70.3, d: 69, tag: 'RY', gap: 4 });
  if (P.drives.length) P.rel.push({ k: 'sr', w: 22.5, h: 99, d: 114, tag: 'SR', gap: 4 });             // 비상정지 → 인버터 STO
  const mcb = gap => ({ k: 'mcb', w: 35.6, h: 90.6, d: 66, tag: 'MCB', gap }), one = c.mode === 'plc' && c.volt === 220;
  P.mcb = [{ k: 'spd', w: one ? 36 : 72, h: 90, d: 66, tag: 'SPD', gap: 24 }, mcb(10), mcb(0)]; P.tr = { k: 'tr', w: P.trva > 1000 ? 190 : 160, h: P.trva > 1000 ? 170 : 150, d: P.trva > 1000 ? 170 : 150, tag: 'TR', gap: 20, end: 1 };
  if (shut && hot) P.mcb.push(mcb(0));
  if (one) { P.main = null; P.tr = null; P.mcb.push(mcb(0)); }
  const pole = c.di + c.dq + c.ai * 2 + c.aq * 2 + 16; P.pole = pole; P.poles = Math.ceil(pole * (c.spare ? 1.2 : 1) / 11) * 11;
  P.term = strip(P.poles, 1); return P;
}
/** 단자대 묶음. lv 2 는 한 자리에 두 선을 무는 2단 단자대 */
function strip(poles, lv) { const r = []; for (let left = Math.ceil(poles / lv), i = 0; left > 0; i++) { const n = Math.min(left, 22); r.push({ k: 'term', n, lv, w: n * 5.2 + 8, h: 48.3, d: lv > 1 ? 62 : 47, tag: `X${i + 1}`, gap: 12 }); left -= n; } return r; }
/**
 * 제어 쪽 줄 묶음을 여러 가지로 짜 본다. 묶음(PLC 한 줄, 릴레이, 전원, 소형 차단기)은 나누지 않고 남는 자리에 이어 붙인다.
 * 인버터가 있으면 전원 줄을 사이에 두어 PLC를 인버터에서 떼어 놓는다.
 */
function rows(P, drives, W, edge) {
  const lim = W - edge * 2 - DUCT * 2 - 30, wide = g => g.reduce((q, i, k) => q + i.w + (k ? i.gap || 0 : 0), 0), out = [], cb = drives.map(d => d.cb && { ...d.cb, gap: 24 }).filter(Boolean), head = [P.main, ...cb].filter(Boolean);
  const cut = g => { const r = [[]]; for (const i of g) { if (r.at(-1).length && wide([...r.at(-1), i]) > lim) r.push([]); r.at(-1).push(i); } return r; }, flow = (gs, mix = 0) => { const r = []; for (const g of gs) { if (!g.length) continue; const l = r.at(-1), near = plc.includes(g) || l && ['m262', 'tm3'].includes(l.at(-1).k), j = g.map((i, k) => k ? i : { ...i, gap: near ? 40 : 22 }); if (l && wide([...l, ...j]) <= (near ? lim - 25 : lim) && (mix || !(drives.length && r.length === 1 && plc.includes(g)))) l.push(...j); else r.push(j); } return r.map(l => ({ it: l, h: ROW })); };
  const pow = P.pow.map(i => ({ ...i, gap: i.gap ?? 14 })), rel = cut(P.rel), plc = P.plc.map(l => l.map(i => ({ ...i, gap: 0 }))), top = drives.length ? [{ it: drives, zone: 1 }] : [], end = [{ it: wide(P.term) <= lim ? P.term : strip(P.poles, 2), h: TERM, gap: 12 }];
  /* 인버터가 있으면 먼저: 주 차단기는 인버터 바로 아래 전원 줄에(전선이 짧고 손잡이가 높다), 열나고 무거운 변압기는 맨 아래 단자대 왼쪽에. PLC는 오른쪽, 변압기는 왼쪽이라 PLC 밑에 열나는 것이 없다 */
  const k00 = l => l.map((i, k) => k ? i : { ...i, gap: 0 });
  if (drives.length && P.tr && P.main) { const pw = [...head, ...pow.map((i, k) => k ? i : { ...i, gap: 24 })], tm = wide(P.term) + P.tr.w + 24 <= lim ? P.term : strip(P.poles, 2), low = [{ ...P.tr, end: 0 }, ...tm.map((i, k) => k ? i : { ...i, gap: 24 })];
    if (wide(pw) <= lim && wide(low) <= lim) for (const g of [[[...pw, ...P.mcb], ...rel, ...plc], [pw, P.mcb, ...rel, ...plc], [[...pw, ...P.mcb], ...plc, ...rel]]) { const f = flow(g); f[0].h = 220; out.push([...top, ...f, { it: low, h: TR_ROW, gap: 12 }]); }
    if (cb.length && wide(head) <= lim && wide(low) <= lim) for (const h of [220, 200]) for (const g of [[[...k00(pow), ...P.mcb], ...rel, ...plc], [k00(pow), ...rel, P.mcb, ...plc]]) out.push([...top, { it: head.map((i, k) => k ? { ...i, gap: 24 } : i), h, gap: 24 }, ...flow(g), { it: low, h: TR_ROW, gap: 12 }]);
    /* 인버터 옆이 비면 주 차단기·전원을 그 자리에 세워 한 줄을 줄인다. 여러 대면 가지 차단기는 인버터 바로 아래 */
    const k0 = l => l.map((i, k) => k ? i : { ...i, gap: 0 }), nf = pow.filter(i => i.k === 'nf'), ps = pow.filter(i => i.k !== 'nf');
    if (wide(low) <= lim && wide(cb) <= lim) for (const [side, rest] of [[[[P.main, ...nf.map(i => ({ ...i, gap: 14 }))], k0(ps), k0(P.mcb)], []], [[[P.main, ...nf.map(i => ({ ...i, gap: 14 }))], k0(ps)], P.mcb], [[[P.main, ...nf.map(i => ({ ...i, gap: 14 }))], k0(P.mcb)], ps], [[[P.main, ...nf.map(i => ({ ...i, gap: 14 }))]], [...ps, ...P.mcb]]])
      for (const g of [[cb, rest, ...rel, ...plc], [cb, ...rel, rest, ...plc], [cb, ...rel, ...plc, rest]]) for (const mix of cb.length ? [0] : [0, 1]) { const f = flow(g, mix); if (cb.length) f[0].h = 220; out.push([{ it: drives, side }, ...f, { it: low, h: TR_ROW, gap: 12 }]); } }
  for (const tr of P.tr ? [0, 1] : [0]) for (const k of [0, 1, 2]) {
    const pw = tr ? [...pow, { ...P.tr, gap: 20, end: 0 }] : pow, g = drives.length ? [[pw, P.mcb, ...rel, ...plc], [pw, ...rel, P.mcb, ...plc], [pw, P.mcb, ...plc, ...rel]][k] : [[...plc, ...rel, pw, P.mcb], [...plc, pw, P.mcb, ...rel], [...plc, pw, ...rel, P.mcb]][k];
    /* 변압기는 오른쪽 끝, 또는 PLC 밑을 피해 왼쪽 끝 */
    for (const lt of drives.length && P.tr && !tr ? [0, 1] : [0]) out.push([...top, ...flow(g), { it: lt ? [{ ...P.tr, end: 0 }, ...head.map(i => ({ ...i, gap: 24 }))] : [...head, ...(P.tr && !tr ? [P.tr] : [])], h: edge === EDGE_W ? 190 : 220, gap: 24 }, ...end].filter(q => q.it.length));
  }
  return out;
}
/**
 * PLC를 동력선 길(왼쪽 세로 덕트)에서 떼어 신호선 길(오른쪽)에 붙인다. M262 설명서(EIO0000003659) 67쪽: 옆 40 mm, 위아래 25 mm.
 * 돌려주는 값은 어긴 정도: 같은 크기에 들어가는 배치가 여럿이면 덜 어긴 것을 쓴다.
 * 덕트 사이 200 mm 는 ATV600 설명서(EAV64301) 169쪽 권장, 열나는 것 위에 PLC를 두지 않기는 M262 설명서 66쪽.
 */
function apart(t, W, edge) {
  const lo = edge + DUCT, hi = W - edge - DUCT, own = i => i.k === 'm262' || i.k === 'tm3', cpu = t.items.find(i => i.k === 'm262'), tr = t.items.find(i => i.k === 'tr');
  for (const y of new Set(t.items.filter(own).map(i => Math.round(i.y + i.h / 2)))) { const l = t.items.filter(i => Math.abs(i.y + i.h / 2 - y) < 1.5), m = l.filter(own), x1 = Math.max(...m.map(i => i.x + i.w)), sh = hi - 40 - x1; if (sh > 0 && !l.some(i => !own(i) && i.x > m[0].x)) m.forEach(i => { i.x += sh; }); }
  const end = Math.max(...t.items.filter(i => own(i) && Math.abs(i.y - cpu.y) < 3).map(i => i.x + i.w)), under = tr && tr.y > cpu.y ? Math.min(tr.x + tr.w, end) - Math.max(tr.x, cpu.x) : 0;
  const mc = t.items.find(i => i.tag === 'MCCB');
  return (mc && mc.y > cpu.y ? 0.5 : 0) + (cpu.x - lo < 200 ? 1 : 0) + (under > 5 ? 1 : 0) + (hi - end < 39.9 ? 2 : 0);
}
/* 인버터가 오른쪽 위에 있으면 아랫부분은 좌우를 바꾼다: 전원·모터선은 인버터 밑 오른쪽으로 바로 내리고, PLC와 신호선은 왼쪽에 둔다.
   PLC와 확장 모듈처럼 이어 붙인 것은 순서를 그대로 두고 덩어리째 옮긴다. */
function swap(items, W) {
  const kind = i => i.k === 'm262' || i.k === 'tm3' ? 'plc' : ['rb', 'ry', 'sr'].includes(i.k) ? 'rel' : i.k, blk = new Map();
  for (const i of items) { const k = kind(i) + Math.round(i.y + i.h / 2); blk.set(k, [...(blk.get(k) || []), i]); }
  for (const l of blk.values()) { const a = Math.min(...l.map(i => i.x)), b = Math.max(...l.map(i => i.x + i.w)), dx = W - b - a; l.forEach(i => { i.x += dx; }); }
}
const pick = (list, v) => list.find(x => x >= v) || list[list.length - 1];

/* ---------- 제어반 한 벌 ---------- */
export function panel(input) {
  const c = clean(input), P = parts(c), D = P.drives, big = D.filter(d => d.f >= 5), small = D.filter(d => d.f < 5), shut = c.env !== 'in';
  const cb = l => l.map(d => d.cb && { ...d.cb, gap: 24 }).filter(Boolean), base = D.some(d => d.duct) && shut ? 200 : BASE;
  const maxd = l => Math.max(0, ...l.map(i => i.d + (i.zone || i.k === 'atv' ? 0 : 12)));
  // 아래에 비워 두는 높이: 접지 바 45 + 증설용 기구 한 줄(160) 또는 케이블 꺾는 자리
  const keep = edge => edge === EDGE_W ? (c.spare ? 110 : 40) : c.spare ? ROW + 45 : 140;
  const try1 = (W, H, edge, list) => { let r = null; for (const g of rows(P, list, W, edge)) { const t = stack(g, W, H, edge); if (!t || t.used + keep(edge) > t.room) continue; t.bad = list.length && P.cpu ? apart(t, W, edge) : 0; if (!r || t.bad < r.bad || t.bad === r.bad && t.used < r.used) r = t; }
    /* 인버터 옆을 쓴 배치는 PLC가 바로 아랫줄이라, 남는 높이로 60 mm 더 내려 모터 케이블에서 200 mm 띄운다 */
    if (r?.zone) { const sl = Math.max(0, Math.min(60, r.room - r.used - keep(edge))), z = r.zone - 0.5; for (const a of ['items', 'ducts', 'rails']) for (const i of r[a]) if (i.y >= z) i.y += sl; for (const d of r.ducts) if (d.z) d.h += sl; r.used += sl; swap(r.items.filter(i => i.y >= z), W); r.flip = 1; }
    return r; };
  /** 칸 하나의 열·바람·문: 팬이 문에 들어가지 않으면 null */
  const air = (b, i, n, H, D0, wall, own, sun) => {
    const heat = own.reduce((q, d) => q + d.heat, 0) + (i ? 0 : P.other) + sun, A = surf(b.w, H, D0, i, n) * 1, nat = K * A * (TIN - TAMB), free = own.filter(d => !d.duct), kit = doorkit(c, P, b, i === 0, H, wall, base), o = { heat, A, nat, rise: heat / (K * A), flow: 0, kit };
    if (c.env === 'dust' || c.env === 'out' && D.length) { o.ok = true; return o; }
    if (free.length || heat > nat) { o.flow = Math.max(free.reduce((q, d) => q + d.flow, 0), 3.1 * (heat - nat) / (TIN - TAMB)); o.fan = fans(o.flow, b, H, wall, kit); if (!o.fan) return null; kit.push(...o.fan.out); }
    else if (own.length) { o.inlet = own.reduce((q, d) => q + d.flow, 0); o.fan = fans(o.inlet, b, H, wall, kit, 0); if (!o.fan) return null; kit.push(...o.fan.out); }
    return o;
  };
  const sunny = (w, h) => c.env === 'out' ? 150 * w * h / 1e6 : 0;
  let best = null;
  const sheet = (W, H, d) => 2 * (W * H + W * d + H * d) / 1e6;
  // 1) 벽걸이 함
  if (!big.length && D.reduce((q, d) => q + d.kw, 0) <= 15 && D.length <= 2 && (!P.main || P.main.af <= 125) && !D.some(d => d.flush))
    for (const [w, h] of [[400, 600], [500, 600], [500, 700], [600, 700], [600, 800], [600, 900], [600, 1000], [700, 800], [700, 900], [700, 1000], [600, 1200], [700, 1200], [800, 900], [800, 1000], [800, 1200]]) { const q = try1(w, h, EDGE_W, small); if (!q) continue; const b = { x: 0, w, s: q }, a = air(b, 0, 1, h, 250, true, D, sunny(w, h)); if (!a) continue; const v = sheet(w, h, 250); if (!best || v < best.v) best = { v, H: h, wall: true, bays: [{ w, s: q }] }; }
  // 2) 세우는 함: 들어가는 표준 크기를 모두 놓아 보고 철판이 가장 적게 드는 것을 고른다
  const sizes = []; for (const h of [1400, 1600, 1800, 2000]) for (const w of [600, 700, 800, 1000, 1200, 1400]) sizes.push([w, h]);
  const minH = big.some(d => d.f >= 6) ? 2000 : big.length ? 1800 : 1400;
  const one1 = (list, lo) => { let r = null; for (const [w, h] of sizes) { if (h < lo) continue; const q = try1(w, h, EDGE_F, list); if (!q) continue; if (!air({ x: 0, w, s: q }, 0, big.length || list.length < small.length ? 2 : 1, h, 400, false, list, sunny(w, h))) continue; const v = sheet(w, h, 400) * (w >= 1000 ? 1.08 : 1); if (!r || v < r.v - 1e-6) r = { v, H: h, bays: [{ w, s: q }] }; } return r; };
  /** 인버터 칸: 너비마다 몇 대까지 들어가는지 보고, 한 대당 너비가 가장 작은 것을 고른다 */
  const invBay = (list, h) => {
    let r = null;
    for (const w of [600, 800, 1000]) for (let n = Math.min(list.length, 4); n > 0; n--) {
      const same = list.slice(0, n); if (same.some(d => d.f >= 5) && same.some(d => d.f !== list[0].f)) continue;
      const sets = [same]; if (n === 2 && same.every(d => d.f === 4 || d.f === 5)) sets.unshift(same.map((d, i) => i ? { ...d, gap: 0 } : d));      // 두 대까지는 붙여 달 수 있다
      let s = null; for (const l of sets) { const q = cb(l); s = stack([{ it: l, zone: 1 }, { it: q, h: Math.max(0, ...q.map(m => m.h)) + 60, gap: 24, mid: 1 }].filter(g => g.it.length), w, h, EDGE_F); if (s && s.used + 45 > s.room) s = null;
        if (!s && n === 1 && q.length) { s = stack([{ it: [{ ...l[0], gap: 0 }, { ...q[0], up: 0, dn: 0, gap: 40 }], zone: 1 }], w, h, EDGE_F); if (s && s.used + 45 > s.room) s = null; } if (s) break; }
      if (s && air({ x: 0, w, s }, 1, 3, h, 400, false, same, sunny(w, h))) { const v = w / n; if (!r || v < r.v) r = { v, n, w, s, drive: 1, own: same }; break; }
    }
    return r;
  };
  if (!best) {
    let r = one1(small, minH), left = []; if (!r) { r = one1([], Math.max(minH, 1800)); left = small.slice(); } if (!r) return { c, P, fail: true };
    const H = r.H, bays = r.bays; bays[0].own = left.length ? [] : small;
    for (const l of [left, big.slice().sort((a, b) => a.f - b.f)]) for (let q = l; q.length;) { const b = invBay(q, H); if (!b) return { c, P, fail: true }; bays.push(b); q = q.slice(b.n); }
    best = { H, bays, wall: false };
  } else best.bays[0].own = D;
  const { H, bays, wall } = best, edge = wall ? EDGE_W : EDGE_F, TH = H + (wall ? 0 : base), items = [], ducts = [], rails = []; let x = 0;
  for (const b of bays) { const extra = b.s.room - b.s.used - 45, top = b.s.items.filter(i => !i.zone && i.k !== 'term' && i.k !== 'atv').map(i => TH - i.y - i.h / 2), low = wall || b.drive ? 0 : Math.max(0, Math.max(0, ...top) - 2000), sh = b.drive ? Math.min(Math.max(0, extra) / 2, 160) : Math.min(Math.max(0, extra), low); for (const i of b.s.items) items.push({ ...i, x: i.x + x, y: i.y + sh }); for (const d of b.s.ducts) ducts.push({ ...d, x: d.x + x, y: d.y + sh }); for (const r of b.s.rails) rails.push({ ...r, x: r.x + x, y: r.y + sh });
    b.x = x; b.free = Math.round(extra - sh * (b.drive ? 2 : 1)); b.end = edge + b.s.used + sh; items.push({ k: 'pe', x: x + edge + 20, y: H - edge - 30, w: b.w - edge * 2 - 40, h: 20, d: 32, tag: 'PE' }); x += b.w; }
  const W = x; let depth = wall ? 200 : 400, airs = null;
  /* 깊이: 취부판 30 + 부품 + 문 안쪽 기기(화면은 그 칸만, 팬은 마주 보는 부품만) */
  for (let pass = 0; pass < 3; pass++) {
    airs = bays.map((b, i) => air(b, i, bays.length, H, depth, wall, b.own || [], sunny(b.w, H))); if (airs.some(a => !a)) return { c, P, fail: true };
    const need = Math.max(...bays.map((b, i) => { const l = items.filter(q => q.x >= b.x && q.x < b.x + b.w), g = airs[i].fan?.out || []; return Math.max(maxd(l) + 30 + (!i && P.hmi ? 60 : 30), ...g.map(f => Math.max(0, ...l.filter(q => hit(q, f, 0)).map(q => q.d + 12)) + 30 + f.fan + 10)); })), nd = pick(wall ? [200, 250, 300, 350, 400] : [400, 500, 600], need); if (nd === depth) break; depth = nd;
  }
  const heat = Math.round(airs.reduce((q, a) => q + a.heat, 0)), flow = Math.round(airs.reduce((q, a) => q + a.flow, 0)), th = { heat, drv: Math.round(D.reduce((q, d) => q + d.heat, 0)), sun: Math.round(bays.reduce((q, b) => q + sunny(b.w, H), 0)), flow, rise: Math.max(...airs.map(a => a.rise)), nat: Math.round(airs.reduce((q, a) => q + a.nat, 0)), fans: airs.map(a => a.fan).filter(f => f && f.fan), inlet: airs.some(a => a.inlet), duct: D.some(d => d.duct), flush: D.some(d => d.flush), ac: 0, acs: 0 };
  let cool = th.fans.length || th.inlet ? 'fan' : 'none';
  if (shut) { const chill = D.length > 0 || heat > K * airs.reduce((q, a) => q + a.A, 0) * (TIN - TAMB) && c.env === 'dust'; if (chill) { for (const n of [1, 2]) { th.ac = CHILL.find(q => q * n >= heat) || 0; th.acs = n; if (th.ac) break; } if (!th.ac) return { c, P, fail: 'heat', heat }; } cool = c.env === 'dust' ? (chill ? 'ac' : 'seal') : chill ? 'acroof' : th.fans.length ? 'roofan' : 'roof'; }
  const mid = k => { const i = items.find(k); return i ? TH - i.y - i.h / 2 : 0; }, zb = Math.max(0, ...items.filter(i => i.k === 'atv' && i.x < bays[0].w).map(i => i.y + i.h)), pt = Math.min(...items.filter(i => i.k === 'm262').map(i => i.y)), scr = airs[0].kit.find(e => e.k === 'hmi');
  const ht = { term: Math.min(...items.filter(i => i.k === 'term').map(i => TH - i.y - i.h)), main: mid(i => i.tag === 'MCCB'), hmi: scr ? TH - scr.y - scr.h / 2 : 0, gap: zb && Number.isFinite(pt) ? Math.round(pt - zb) : 0 }, s0 = bays[0].s, fill = Math.round(100 * (s0.used + 45) / s0.room);
  return { kind: 'panel', c, P, W, H, D: depth, base: wall ? 0 : base, wall, edge, bays: bays.map(b => ({ x: b.x, w: b.w, free: b.free, end: b.end, drive: b.drive })), items, ducts, rails, door: airs.flatMap(a => a.kit), cool, th, ht, fill, flip: !!s0.flip, over: !!P.main?.over, vent: !wall && cool === 'fan' || th.duct && c.env === 'dust' };
}
/** 문 앞면(팬 빼고): 외형도 자리(명판 60, 화면 130, 램프 줄, 손잡이)를 함 크기에 맞춰 옮긴다. 화면 한가운데는 바닥에서 1.55 m 를 넘지 않게 */
function doorkit(c, P, b, first, H, wall, base) {
  const out = [], cx = b.x + b.w / 2; let y = wall ? 32 : 60;
  out.push({ k: 'plate', x: cx - 100 * (wall ? 0.8 : 1), y, w: 200 * (wall ? 0.8 : 1), h: 30 * (wall ? 0.8 : 1), t: first ? 'main' : 'inv' }); y += wall ? 50 : 70;
  if (first) {
    if (P.hmi) { if (!wall) y = Math.max(y, H + base - 1550 - P.hmi.h / 2); out.push({ ...P.hmi, x: cx - P.hmi.w / 2, y }); y += P.hmi.h; } else if (!wall) y = Math.max(y, H + base - 1550);
    y += wall ? 44 : 80; const n = P.drives.length ? ['lampw', 'lampg', 'lampr', 'sel', 'estop'] : ['lampw', 'lampg', 'sel', 'estop'], st = wall ? 54 : 60, x0 = cx - (n.length - 1) * st / 2;
    n.forEach((t, i) => out.push({ k: t, x: x0 + i * st - 17, y, w: 34, h: 34 }));
  }
  out.push({ k: 'handle', x: b.w >= 1000 ? cx - 70 : b.x + 40, y: wall ? H * 0.5 : H * 0.458, w: 33, h: 145 * (wall ? 0.8 : 1) }); return out;
}

/* ---------- APM(대용량 모듈형) ---------- */
// [일반 kW, 무거운 기동 kW, 모듈 수, 기종 부호]. 슈나이더 일렉트릭 APM EU 적합성 선언(2023-10) 3~5쪽의 기종·모듈 수 표
export const APM = {
  400: [[110, 90, 1, 'C11'], [132, 110, 1, 'C13'], [160, 132, 1, 'C16'], [200, 160, 2, 'C20'], [250, 200, 2, 'C25'], [315, 250, 2, 'C31'], [355, 280, 3, 'C35'], [400, 315, 3, 'C40'], [450, 355, 3, 'C45'], [500, 400, 3, 'C50'], [560, 450, 4, 'C56'], [630, 500, 4, 'C63'], [710, 560, 5, 'C71'], [800, 630, 5, 'C80'], [1000, 800, 6, 'M10']],
  690: [[110, 90, 1, 'C11'], [132, 110, 1, 'C13'], [160, 132, 1, 'C16'], [200, 160, 1, 'C20'], [250, 200, 2, 'C25'], [315, 250, 2, 'C31'], [400, 315, 2, 'C40'], [500, 400, 3, 'C50'], [630, 500, 3, 'C63'], [800, 630, 4, 'C80'], [1000, 800, 5, 'M10'], [1200, 1000, 6, 'M12']] };
// 전원 400 V 기준 [모터 kW, 전원 전류 A, 발열 W]: ATV6A0 C11·C16·C20·C31·C50·C63·C80·M10 Q4 자료의 일반 부하·무거운 기동 값
const APMEL = { nd: [[110, 198, 2850], [160, 278, 4680], [200, 352, 4840], [315, 538, 9030], [500, 846, 14970], [630, 1058, 17270], [800, 1335, 21670], [1000, 1542, 29940]], hd: [[90, 167, 2240], [132, 233, 3590], [160, 290, 3780], [250, 432, 6630], [400, 681, 10350], [500, 849, 12450], [630, 1061, 15750], [800, 1246, 20700]] };
const between = (T, kw, k) => { if (kw <= T[0][0]) return T[0][k] * kw / T[0][0]; const i = Math.min(T.findIndex(r => r[0] >= kw) < 0 ? T.length - 1 : T.findIndex(r => r[0] >= kw), T.length - 1), a = T[i - 1], b = T[i]; return a[k] + (b[k] - a[k]) * (kw - a[0]) / (b[0] - a[0]); };
const BAY = { std: [[400], [600], [800], [600, 600], [800, 600], [800, 800]], stdb: [[600], [800], [800, 400], [800, 800], [800, 600, 600], [800, 800, 600]], lh: [[600], [1000], [600, 1000], [1000, 1000], [600, 1000, 1000], [1000, 1000, 1000]], lhb: [[600, 400], [1000, 400], [600, 1000, 400]] };
export const APM_DEF = { volt: 400, kw: 315, load: 'pump', duty: 'nd', type: 'std', brake: 0 };
export function cleanApm(c) { const volt = one(c.volt, [400, 690], 400), max = APM[volt].at(-1)[0]; const load = one(c.load, ['pump', 'mid'], 'pump'); return { volt, kw: int(c.kw, 90, max, 315), load, duty: load === 'pump' ? 'nd' : one(c.duty, ['nd', 'hd'], 'nd'), type: one(c.type, ['std', 'lh', 'reg'], 'std'), brake: c.brake ? 1 : 0 }; }
export const encodeApm = c => [c.volt, c.kw, c.load, c.duty, c.type, c.brake].join('-');
export const decodeApm = s => { const p = String(s || '').slice(0, 60).split('-'); return p.length < 6 ? null : cleanApm({ volt: p[0], kw: p[1], load: p[2], duty: p[3], type: p[4], brake: +p[5] }); };
export function apm(input) {
  const c = cleanApm(input), r = APM[c.volt].find(q => q[c.duty === 'hd' ? 1 : 0] >= c.kw);
  if (c.type === 'reg') c.brake = 0;
  if (!r) return { c, fail: 'kw' };
  const n = r[2], lh = c.type !== 'std', bm = c.brake ? (lh ? 1 : n > 3 ? 2 : 1) : 0;
  if (lh && c.brake && (n > 3 || c.volt === 690)) return { c, fail: 'brake', n, kw: r[0] };
  const w = lh && n === 6 && c.volt === 400 ? [600, 1000, 1000, 600] : BAY[(lh ? 'lh' : 'std') + (c.brake ? 'b' : '')][n - 1], W = w.reduce((a, b) => a + b, 0), mw = lh ? 430 : 230, H = 2000, items = [], bays = []; let x = 0, left = n, b = bm, m = 0;
  for (const bw of w) {
    const cap = Math.floor((bw - 20) / mw), list = []; const lhOnly = lh && bw === 400;
    for (let q = 0; q < Math.floor((bw - 20) / 230) && !lhOnly; q++) { const used = list.reduce((s, t) => s + (t === 'bm' ? 230 : mw), 0); if (left && used + mw <= bw - 20) { list.push('apm'); left--; } else if (!left && b && used + 230 <= bw - 20) { list.push('bm'); b--; } }
    if (lhOnly && b) { list.push('bm'); b--; }
    const tw = list.reduce((s, t) => s + (t === 'bm' ? 230 : mw), 0), gap = list.length > 1 ? Math.min(20, (bw - 20 - tw) / (list.length + 1)) : 0; let px = x + (bw - tw - gap * (list.length - 1)) / 2;
    if (bw === 400 && list[0] === 'apm') px = x + bw - 230 - 40;
    for (const t of list) { const iw = t === 'bm' ? 230 : mw; items.push({ k: t === 'bm' ? 'bm' : lh ? 'apmlh' : 'apm', x: px, y: 65, w: iw, h: 1705, d: 510, tag: t === 'bm' ? 'BM' : `PM${++m}` }); px += iw + gap; }
    bays.push({ x, w: bw }); x += bw;
  }
  const f = items[0]; items.push({ k: 'apmcu', x: f.x, y: 65 + 451, w: 230, h: 678, d: 522, tag: 'CU' });   // 첫 모듈 앞 덮개 자리에 붙는다
  const s = (c.load === 'pump' && c.type !== 'reg' && !c.brake ? 6 : 9) * 100, name = `ATV${s / 100}${lh ? 'B' : 'A'}0`;
  return { kind: 'apm', c, n, bm, edge: 30, kw: r[0], code: r[3], name, s, W, H, D: 600, base: BASE, bays, items, ducts: [], rails: [], door: [], cool: 'fan', amps: c.volt === 400 ? between(APMEL[c.duty], c.kw, 1) : amp(c.kw, c.volt), heat: c.volt === 400 && c.type === 'std' ? between(APMEL[c.duty], c.kw, 2) : 0 };
}

/* ---------- 부품 목록: 3D·도면·문의 글이 함께 쓴다. 금액은 넣지 않는다 ---------- */
export const fmt = v => v.toLocaleString('en-US');
export const LOAD = { ko: { pump: '펌프·팬·압축기', mid: '컨베이어·교반기', heavy: '호이스트·분쇄기' }, en: { pump: 'pump, fan, compressor', mid: 'conveyor, agitator', heavy: 'hoist, crusher' } };
export const ENV = { ko: { in: '실내 전기실', dust: '먼지·물기 많은 곳', out: '실외' }, en: { in: 'Indoor electrical room', dust: 'Dusty or wet area', out: 'Outdoor' } };
export const MODE = { ko: { both: '인버터 + PLC', inv: '인버터만', plc: 'PLC만' }, en: { both: 'Drives + PLC', inv: 'Drives only', plc: 'PLC only' } };
export const COOL = { ko: { fan: '냉각 팬·필터', none: '자연 방열', ac: '밀폐형 + 제어반 냉각기', seal: '밀폐형(방진·방수)', roof: '옥외형(차양·밀폐)', roofan: '옥외형(차양) + 필터 팬', acroof: '옥외형(차양) + 제어반 냉각기' }, en: { fan: 'Fan and filter', none: 'Natural cooling', ac: 'Sealed, with panel cooler', seal: 'Sealed (dust and water)', roof: 'Outdoor type with canopy', roofan: 'Outdoor type with canopy and filter fan', acroof: 'Outdoor type with canopy and cooler' } };
export const size = (L, sep = ' × ') => [fmt(L.W), fmt(L.H + L.base), fmt(L.D)].join(sep);
const HREF = { 7: 'HMIST6400', 10: 'HMIST6500', 12: 'HMIST6600', 15: 'HMIST6700' };
export function bom(L, en) {
  const t = (k, e) => en ? e : k, out = [], ea = t('대', ''), pc = t('개', ''), set = t('조', ' set'), c = L.c, lang = en ? 'en' : 'ko';
  const add = (k, name, spec, qty, unit = pc) => { if (qty) out.push({ n: out.length + 1, k, name, spec, qty, unit }); };
  const count = f => L.items.filter(f).length, group = (list, key) => { const m = new Map(); for (const i of list) m.set(key(i), (m.get(key(i)) || 0) + 1); return [...m]; };
  add('box', t('외함', 'Enclosure'), `${size(L)} mm, ${L.wall ? t('벽걸이형', 'wall-mounted') : t('자립형', 'floor-standing')}${L.bays.length > 1 ? t(' 연결', ', bays joined') : ''}`, L.bays.length, t('면', L.bays.length > 1 ? ' bays' : ''));
  if (L.kind === 'apm') {
    const pm = L.bays.map(b => L.items.filter(i => (i.k === 'apm' || i.k === 'apmlh') && i.x >= b.x && i.x < b.x + b.w).length), used = pm.filter(Boolean).length, a = fmt(Math.round(L.amps / 10) * 10);
    add(L.c.type === 'std' ? 'apm' : 'apmlh', t('APM 파워모듈', 'APM power module'), `${L.name} ${t('계열', 'range')}, ${fmt(L.kw)} kW ${t('조합', 'arrangement')}`, L.n, ea); add('apmcu', t('컨트롤 유닛', 'Control unit'), t('그래픽 조작기 포함', 'with graphic keypad'), 1, ea); add('bm', t('제동 모듈', 'Braking module'), t('제동 저항기는 따로 선정', 'braking resistor selected separately'), L.bm, ea);
    add('cover', t('파워모듈 앞 덮개', 'Module front cover'), t('컨트롤 유닛이 없는 모듈', 'for modules without the control unit'), L.n - 1); add('fuse', t('고속 퓨즈', 'High-speed fuses'), t('모듈마다 3개 한 조', '3 per module'), L.n, set); add('mount', t('모듈 취부 키트', 'Module mounting kit'), t('칸 너비에 맞춤', 'to suit the bay width'), used, set);
    add('bar', t('전원 부스바 키트', 'Mains busbar kit'), t(`예상 전류 ${a} A`, `approx. ${a} A`), used, set); add('link', t('모듈 연결 부스바', 'Module link busbars'), t('직류·모터, 모듈 사이마다', 'DC and motor, between modules'), pm.reduce((q, v) => q + Math.max(0, v - 1), 0) + L.bm, set); add('bay', t('칸 연결 부스바', 'Bay link busbars'), t('나란한 칸 사이마다', 'between adjoining bays'), used - 1, set);
    add('air', t('위·아래 공기 덕트', 'Top and bottom air ducts'), t('모듈마다 한 조', '1 per module'), L.n + L.bm, set); add('dc24', t('직류 전원 장치(SMPS)', 'DC power supply'), '24 V', 1); { const m = mccb(L.amps); add('main', t('메인 차단기', 'Main breaker'), m.over ? t('1,200 A 초과, 기중 차단기(ACB)로 검토', 'over 1,200 A, air circuit breaker to be considered') : t(`약 ${fmt(m.at)}AT, 설치 자리는 확인 후 정함`, `approx. ${fmt(m.at)} A, location to be confirmed`), 1); } return out;
  }
  const P = L.P; for (const [k, n] of group(P.drives, d => d.ref + '|' + d.kw + '|' + d.f)) { const [ref, kw] = k.split('|'); add('atv:' + ref, t('인버터', 'Drive'), `${ref}, ${kw} kW`, n, ea); }
  if (P.cpu) { add('m262', t('PLC 본체', 'PLC'), P.cpu.ref + (c.data ? t(', 제어·데이터 수집·전송', ', control and data') : ''), 1, ea); for (const [k, n] of group(L.items.filter(i => i.k === 'tm3'), i => i.ref)) add('tm3:' + k, t('PLC 확장 모듈', 'PLC module'), k + ({ TM3BCEIP: t(' (이더넷 분산 입출력)', ' (Ethernet remote I/O)'), TM3DI16: t(' (디지털 입력 16점)', ' (16 DI)'), TM3DQ16R: t(' (디지털 출력 16점)', ' (16 DO)'), TM3AI8: t(' (아날로그 입력 8점)', ' (8 AI)'), TM3AI4: t(' (아날로그 입력 4점)', ' (4 AI)'), TM3AQ4: t(' (아날로그 출력 4점)', ' (4 AO)') }[k] || t(' (연장)', ' (extension)')), n); }
  if (P.hmi) add('hmi', t('운전 화면', 'Operator screen'), `${HREF[c.hmi]}, ${t(c.hmi + '인치', c.hmi + ' in')}`, 1, ea);
  add('sw', t('산업용 이더넷 스위치', 'Industrial Ethernet switch'), '', count(i => i.k === 'sw'), ea);
  if (P.main) add('mccb:MCCB', t('메인 차단기', 'Main breaker'), P.main.over ? t('1,200 A 초과, 기중 차단기(ACB)로 검토', 'over 1,200 A, air circuit breaker to be considered') : `3P ${rate(P.main)}`, 1);
  for (const [k, n] of group(P.drives.filter(d => d.cb), d => d.cb.af + '|' + d.cb.at)) { const [af, at] = k.split('|').map(Number); add(`mccb:${af}/${at}`, t('인버터 앞 차단기', 'Drive breaker'), `3P ${rate({ af, at })}`, n); }
  add('mcb', t('제어용 소형 차단기', 'Control breaker'), '2P', count(i => i.k === 'mcb')); add('spd', t('서지 보호기', 'Surge protector'), t('SPD, 번개·개폐 서지 차단', 'SPD, lightning and switching surges'), count(i => i.k === 'spd')); if (P.tr) add('tr', t('제어용 변압기', 'Control transformer'), `${c.volt}/220 V, ${fmt(P.trva)} VA`, 1); add('nf', t('노이즈 필터', 'Noise filter'), '', count(i => i.k === 'nf')); add('smps', t('직류 전원 장치(SMPS)', 'DC power supply'), `24 V ${P.ps.a} A`, 1);
  add('rb', t('릴레이 보드', 'Relay board'), t('4점', '4 points'), count(i => i.k === 'rb')); add('ry', t('보조 릴레이', 'Auxiliary relay'), '', count(i => i.k === 'ry')); add('sr', t('안전 릴레이', 'Safety relay'), t('비상정지로 인버터 출력 차단(STO)', 'emergency stop to drive STO'), count(i => i.k === 'sr')); add('term', t('단자대', 'Terminal blocks'), '2.5 mm²' + (L.items.some(i => i.lv === 2) ? t(', 2단', ', double-level') : ''), P.poles, t('극', ' poles')); add('pe', t('접지 바(PE)', 'Earth bar (PE)'), t('동', 'copper'), L.bays.length);
  add('sw1', t('램프·선택 스위치·비상정지', 'Lamps, selector, emergency stop'), t('문 앞면', 'on the door'), 1, set);
  const th = L.th, F = new Map(); for (const f of th.fans) { const k = f.mm + '|' + f.q / f.n; F.set(k, (F.get(k) || 0) + f.n); } for (const [k, n] of F) { const [mm, q] = k.split('|'); add('fan:' + mm + q, t('필터 팬', 'Filter fan'), t(`${mm} mm, 대당 ${fmt(+q)} m³/h`, `${mm} mm, ${fmt(+q)} m³/h each`), n, ea); }
  if (L.vent) add('vent', t('위쪽 배기구', 'Roof exhaust'), th.duct ? t('인버터 배기 덕트 포함', 'with drive exhaust duct') : '', th.fans.length || L.bays.length, pc);
  add('flush', t('인버터 매립 취부 키트', 'Drive flush-mounting kit'), t('방열판을 외함 밖으로', 'heatsink outside the enclosure'), P.drives.filter(d => d.flush).length, set); if (th.acs) add('ac', t('제어반 냉각기', 'Panel cooler'), `${fmt(th.ac)} W`, th.acs, ea);
  if (!th.fans.length && !th.acs || /roof/.test(L.cool)) add('cool', t('방열·설치 형식', 'Cooling type'), COOL[lang][L.cool], 1, t('식', ''));
  return out;
}
/** 도면 번호를 찾을 때 쓰는 부품 → 목록 열쇠 */
export const bomKey = i => i.k === 'atv' ? 'atv:' + i.ref : i.k === 'tm3' ? 'tm3:' + i.ref : i.k === 'mccb' ? (i.tag === 'MCCB' ? 'mccb:MCCB' : `mccb:${i.af}/${i.at}`) : i.k;

/* ---------- 설계 근거: 화면의 '설계 근거' 칸, 문의 글, 내부용 도구가 함께 쓴다 ---------- */
// [묶음 이름, 아이콘 열쇠, [[항목, 값, 까닭]…]]
const m1 = v => (v / 1000).toFixed(2) + '\u00a0m', r10 = v => fmt(Math.round(v / 10) * 10);
export function basis(L, en) {
  const t = (k, e) => en ? e : k, c = L.c, E = [], B = [], S = [];
  if (L.kind === 'apm') {
    const m = mccb(L.amps), hd = c.duty === 'hd';
    E.push([t('전원 전류', 'Supply current'), t(`약 ${r10(L.amps)} A`, `approx. ${r10(L.amps)} A`), c.volt === 400 ? t('슈나이더 APM 자료의 400 V 값에서 구함', 'from Schneider APM data at 400 V') : t('690 V, 모터 용량으로 계산', 'calculated from motor rating at 690 V')]);
    E.push([t('메인 차단기', 'Main breaker'), m.over ? t('기중 차단기 검토', 'air circuit breaker') : t(`약 ${fmt(m.at)}AT`, `approx. ${fmt(m.at)} A`), t('전원 전류에 여유 25 %를 둠. 차단 용량은 수전 변압기를 확인한 뒤 정함', 'supply current plus 25%; breaking capacity set after checking the supply transformer')]);
    E.push([t('고조파', 'Harmonics'), c.type === 'std' ? t('THDi 48 % 이하', 'THDi up to 48%') : t('THDi 5 % 이하', 'THDi up to 5%'), c.type === 'std' ? t('정격 부하 기준, 직류 리액터가 든 표준형. 더 줄여야 하면 저고조파형', 'at rated load, standard type with DC chokes; choose low harmonic if lower is needed') : t('전원 쪽도 인버터로 제어하는 형식', 'active front end on the supply side')]);
    B.push([t('외함', 'Enclosure'), size(L) + ' mm', t(`깊이 600, ${L.bays.length > 1 ? `칸 너비 ${L.bays.map(b => b.w).join('·')}` : '한 면'}. 슈나이더 취부 키트에 맞춘 너비`, `600 deep, bay widths ${L.bays.map(b => b.w).join(', ')} to suit Schneider mounting kits`)]);
    if (L.heat) B.push([t('발열', 'Heat'), t(`약 ${(L.heat / 1000).toFixed(1)} kW`, `approx. ${(L.heat / 1000).toFixed(1)} kW`), t('전기실 냉방·환기에 넣을 값(정격 운전)', 'to include in electrical room cooling, at rated load')]);
    B.push([t('바람길', 'Air path'), t('아래에서 위로', 'bottom to top'), t('파워모듈 바람은 덕트로 따로 내보내 제어부가 더워지지 않게 함', 'module air is ducted separately so the control side stays cool')], [t('전기실 온도', 'Room temperature'), t('40 °C 이하', 'up to 40 °C'), t('50 °C까지는 용량을 낮춰서 씀', 'up to 50 °C with derating')]);
    S.push([t('파워모듈', 'Power modules'), t(`${L.n}대`, `${L.n}`), t(`${fmt(c.kw)} kW, ${hd ? '무거운 기동' : '일반 부하'} 기준 ${L.name} ${fmt(L.kw)} kW 조합`, `${fmt(c.kw)} kW ${hd ? 'heavy' : 'normal'} duty, ${L.name} ${fmt(L.kw)} kW arrangement`)], [t('제어', 'Control'), t('컨트롤 유닛 1대', '1 control unit'), t('모듈이 몇 대든 하나로 운전하고 이더넷으로 상위와 연결', 'one unit runs all modules and connects over Ethernet')]);
  } else {
    const P = L.P, D = P.drives, th = L.th, ht = L.ht, one = c.volt === 220;
    if (D.length) E.push([t('전원 전류', 'Supply current'), `${P.amps.toFixed(0)} A`, t(`인버터 ${P.drvA.toFixed(0)} A + 제어 전원 ${P.auxA.toFixed(1)} A. 인버터 입력 전류는 슈나이더 자료 값`, `drives ${P.drvA.toFixed(0)} A + control ${P.auxA.toFixed(1)} A, using Schneider input current data`)]);
    if (P.main) E.push([t('메인 차단기', 'Main breaker'), P.main.over ? t('기중 차단기 검토', 'air circuit breaker') : rate(P.main), (D.length === 1 ? t(`슈나이더가 이 인버터에 권장한 정격 ${SCB[D[0].kw]} A 이상`, `at least the ${SCB[D[0].kw]} A Schneider recommends for this drive`) : t('전원 전류에 여유 25 %를 둠', 'supply current plus 25%')) + t('. 차단 용량은 수전 변압기를 확인한 뒤 정함', '; breaking capacity set after checking the supply transformer')]);
    { const g = [...new Map(D.filter(d => d.cb).map(d => [d.kw, d])).values()]; if (g.length) E.push([t('인버터 앞 차단기', 'Drive breakers'), g.map(d => rate(d.cb)).join(', '), t(`슈나이더 권장 정격 ${g.map(d => SCB[d.kw] + '\u00a0A').join(', ')} 이상`, `at least the Schneider recommended ${g.map(d => SCB[d.kw] + '\u00a0A').join(', ')}`)]); }
    E.push([t('직류 24 V', '24 V DC'), `${P.ps.a} A`, t(`PLC·화면·센서·릴레이 ${P.w24} W에 여유 25 %`, `${P.w24} W for PLC, screen, sensors and relays, plus 25%`)]);
    if (P.tr) E.push([t('제어용 변압기', 'Control transformer'), `${fmt(P.trva)} VA`, t(`직류 전원·밸브·팬 ${fmt(P.va)} VA에 여유 25 %`, `${fmt(P.va)} VA for DC supply, valves and fans, plus 25%`)]);
    if (D.length) E.push([t('비상정지', 'Emergency stop'), t('안전 릴레이 + STO', 'safety relay + STO'), t('인버터의 안전 정지 입력을 직접 끊어 모터 힘을 없앰', 'removes motor torque through the drive safety input')]);
    B.push([t('외함 크기', 'Enclosure size'), `${size(L)}`, t('부품과 여유가 모두 들어가는 표준 크기 가운데 철판이 가장 적게 드는 것', 'the standard size that fits everything with the least sheet metal')]);
    B.push([t('안에서 나는 열', 'Heat inside'), `${fmt(th.heat)} W`, [D.length ? t(`인버터 ${fmt(th.drv)} W`, `drives ${fmt(th.drv)} W`) : '', t(`제어 부품 ${fmt(P.other)} W`, `control parts ${fmt(P.other)} W`), th.sun ? t(`햇빛 ${fmt(th.sun)} W`, `sun ${fmt(th.sun)} W`) : ''].filter(Boolean).join(' + ') + (th.flush ? t('. 방열판은 외함 밖으로 뺌', '; heatsinks sit outside') : th.duct ? t('. 인버터 바람은 덕트로 내보냄', '; drive air is ducted out') : '')]);
    if (th.fans.length) B.push([t('환기', 'Ventilation'), `${fmt(th.flow)} m³/h`, t(`팬 ${th.fans.map(f => `${f.mm} mm ${f.n}대`).join(', ')}, 합계 ${fmt(th.fans.reduce((q, f) => q + f.q, 0))} m³/h. 밖이 ${TAMB} °C여도 안은 ${TIN} °C 이하`, `filter fan ${th.fans.map(f => `${f.mm} mm × ${f.n}`).join(', ')}, ${fmt(th.fans.reduce((q, f) => q + f.q, 0))} m³/h in total; inside stays below ${TIN} °C at ${TAMB} °C ambient`)]);
    else if (th.acs) B.push([t('냉각기', 'Cooler'), `${fmt(th.ac)} W${th.acs > 1 ? ' × ' + th.acs : ''}`, t('밀폐한 채로 안의 열을 모두 빼낼 수 있는 용량', 'removes all internal heat with the enclosure sealed')]);
    else B.push([t('방열', 'Cooling'), t('자연 방열', 'natural'), th.inlet || th.duct ? t('인버터가 제 팬으로 바람을 덕트에 내보냄', 'drives blow their own air through the duct') : t(`외함 겉면으로 충분. 온도 상승 약 ${Math.max(1, Math.round(th.rise))} °C`, `the enclosure surface is enough; about ${Math.max(1, Math.round(th.rise))} °C rise`)]);
    if (!L.wall) B.push([t('높이', 'Heights'), [ht.hmi ? t(`화면\u00a0${m1(ht.hmi)}`, `screen\u00a0${m1(ht.hmi)}`) : '', ht.main ? t(`차단기\u00a0${m1(ht.main)}`, `breaker\u00a0${m1(ht.main)}`) : '', t(`단자\u00a0${m1(ht.term)}`, `terminals\u00a0${m1(ht.term)}`)].filter(Boolean).join(' · '), t('IEC 60204-1: 차단기 손잡이 0.6~1.9 m, 단자 0.2 m 이상 권장', 'IEC 60204-1: breaker handle 0.6 to 1.9 m, terminals above 0.2 m recommended')]);
    if (ht.gap) B.push([t('노이즈 거리', 'Noise distance'), `${ht.gap} mm`, t('인버터와 PLC 사이를 띄우고 그 사이에 전원 부품을 둠', 'between drives and PLC, with power parts placed between')]);
    if (P.cpu) {
      const io = [['DI', c.di, P.io.di], ['DO', c.dq, P.io.dq], ['AI', c.ai, P.io.ai], ['AO', c.aq, P.io.aq]].filter(q => q[1]), nx = P.plc.length > 2 ? t('본체 옆 7개, 연장 7개, 나머지는 이더넷 분산 입출력', '7 beside the CPU, 7 on the extension, the rest over Ethernet') : P.mod.length > 7 ? t('본체 옆 7개, 나머지는 연장 모듈로 다음 줄에', '7 beside the CPU, the rest on the extension row') : t('본체 옆에 7개까지 이어 붙일 수 있음', 'up to 7 fit beside the CPU');
      if (io.length) S.push([t('입출력', 'Inputs and outputs'), io.map(q => `${q[0]} ${q[2]}`).join(' · '), t(`쓰는 점 ${io.map(q => `${q[0]} ${q[1]}`).join(', ')}. 본체 내장 입력 4점·출력 4점 포함`, `in use ${io.map(q => `${q[0]} ${q[1]}`).join(', ')}; includes 4 inputs and 4 outputs on the CPU`)]);
      if (P.mod.length) S.push([t('확장 모듈', 'Expansion modules'), t(`${P.mod.length}개`, `${P.mod.length}`), nx]);
      const field = [D.length && t('인버터', 'drives'), P.hmi && t('운전 화면', 'operator screen')].filter(Boolean).join(t('·', ', '));
      if (c.data) S.push([t('데이터', 'Data'), 'M262L', t('제어하면서 운전 값을 모아 웹 화면과 서버로 보냄. 별도 게이트웨이 없음', 'controls, collects and sends data to web screens and server; no separate gateway')]);
      if (field && c.data) S.push([t('통신망', 'Networks'), t('2개로 나눔', '2, separated'), t(`${field} 쪽과 웹 화면·서버 쪽을 M262L의 다른 이더넷 포트에 연결`, `${field} and web/server sides use different Ethernet ports on the M262L`)]);
    } else S.push([t('운전', 'Operation'), c.hmi ? t('문 화면과 스위치', 'door screen and switches') : t('문 스위치', 'door switches'), t('인버터마다 속도와 운전을 설정', 'speed and run command set for each drive')]);
    const G = [...new Map(D.map(d => [d.ref, d])).values()]; if (G.length) S.push([t('인버터', 'Drives'), G.map(d => d.ref).join(', '), G.map(d => `${d.motor} kW ${LOAD[en ? 'en' : 'ko'][d.load]}`).join(', ') + (G.some(d => d.load === 'heavy') ? t('. 무거운 기동은 한 단계 큰 용량', '; heavy start uses the next size up') : '')]);
  }
  if (en) for (const g of [E, B, S]) for (const r of g) { r[1] = r[1][0].toUpperCase() + r[1].slice(1); r[2] = r[2] && r[2][0].toUpperCase() + r[2].slice(1); }
  return [[t('전장설계', 'Electrical'), 'elec', E], [t('외함·열', 'Enclosure and heat'), 'box', B], [t('시스템제어', 'Control system'), 'ctl', S]].filter(g => g[2].length);
}
