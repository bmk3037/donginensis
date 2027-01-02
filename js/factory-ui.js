// 가상 공장 디지털트윈의 틀과 글 (web-scada.html · en/web-scada.html 의 #ws-fac). 3D는 js/factory.js, 흐름 계산은 js/factory-sim.js.
// 펌프실 감시 화면(js/web-scada.js)과 같은 틀·단추·알람 모양을 쓴다. 3D 파일은 이 칸이 가까워졌을 때만 불러온다.
import { Sim, preview, K } from './factory-sim.js?v=1';
const root = document.getElementById('ws-fac'), EN = document.documentElement.lang === 'en';
const BASE = { rate: 10, cycle: 4 };
const T = EN ? {
  title: 'Packing line twin', sim: 'Simulated data', live: 'Live', look: 'Go to', views: { all: 'Whole plant', conv: 'Conveyor', robot: 'Palletizing robot', panel: 'Control panel', store: 'Warehouse', desk: 'Monitoring desk' },
  go: 'Try a fault', idle: 'Time is sped up for the demo.', rise: 'CV-102 motor is heating up', toAck: 'Alarm raised. Press “Acknowledge” to record when it was seen.', back: 'Acknowledged. The conveyor stays stopped while the motor cools.', ready: 'Motor is cool again. Check that the site is safe, then press “Restart”.', cool: 'CV-102 · Acknowledged {t} · cooling down · conveyor stopped', okT: 'CV-102 · Temperature normal · waiting for restart', again: 'Restart', done: 'Back to normal. Boxes are moving again.',
  alarm: 'CV-102 · Gear motor temperature high · limit 85 ℃ · conveyor stopped', ack: 'Acknowledge', hint: 'Drag to turn · press a label for details', open: 'Open in 3D', size: 'About 1.5 MB', wait: 'Loading the 3D plant', fail: 'This device cannot show 3D. The picture is shown instead.', full: 'Full screen', exit: 'Exit full screen', zin: 'Zoom in', zout: 'Zoom out', close: 'Close',
  kpi: ['Packed today', 'Current output', 'Inspection pass rate', 'Robot utilization', 'Active alarms'], box: 'boxes', bph: 'boxes/h',
  st: { run: 'RUN', hold: 'WAIT', warn: 'WARNING', high: 'ALARM', stop: 'STOP', ok: 'NORMAL' },
  u: { vis: 'pass ', cv2: 'motor ', rob: '', agv: 'battery ', mcp: 'power ', pump: '', robU: ' s/box', rackU: ' slots' },
  n: { cv1: 'Infeed conveyor', pack: 'Packing machine', vis: 'Vision inspection', cv2: 'Inspection conveyor', cv3: 'Accumulation conveyor', rob: 'Palletizing robot', agv: 'AGV', rack: 'Automated warehouse', mcp: 'Intelligent Control Panel', pump: 'Circulation pumps', desk: 'Monitoring desk' },
  s: { cv1: 'Infeed', pack: 'Packing', vis: 'Inspection', cv2: 'Conveyor', cv3: 'Queue', rob: 'Robot', agv: 'AGV', rack: 'Warehouse', mcp: 'Control panel', pump: 'Pumps', desk: 'Web SCADA' },
  r: { speed: 'Speed', temp: 'Motor temperature', cur: 'Current', load: 'Load', rate: 'Packing rate', air: 'Air pressure', total: 'Packed today', checked: 'Inspected', pass: 'Pass rate', ng: 'Rejected', queue: 'Boxes waiting', cycle: 'Time per box', util: 'Utilization', pal: 'On this pallet', bat: 'Battery', task: 'Task', stock: 'Pallets stored', free: 'Free slots', kw: 'Line power', comm: 'Communication', scan: 'PLC scan', flow: 'Flow', press: 'Pressure', lim: 'limit', alarm: 'Active alarms', users: 'Viewing now', ppl: 'people', upd: 'Refresh' },
  task: { load: 'Loading', out: 'Moving out', drop: 'Storing', back: 'Returning', wait: 'Waiting', in: 'Moving in' }, good: 'Normal', trend: 'Motor temperature, last minute',
  what: 'What if you change the conditions?', whatP: 'Move a slider and the plant above changes too. The numbers come from running one hour ahead with the same calculation. Utilization counts only the time spent moving boxes.', rate: 'Packing speed', cyc: 'Robot time per box', perMin: 'boxes/min', sec: 's', reset: 'Reset',
  res: ['Output next hour', 'Robot utilization', 'Packing machine waiting'], min: 'min', now: 'Base',
  flowOk: 'Boxes flow without a jam.', flowSlow: 'The robot has time to spare. You could pack faster.', flowNeck: 'Boxes back up in front of the robot. Packing faster does not raise the output. Shorten the robot time per box.',
} : {
  title: '상자 포장 라인 디지털트윈', sim: '모의 데이터', live: '수신 중', look: '보는 곳', views: { all: '공장 전체', conv: '컨베이어', robot: '적재 로봇', panel: '제어반', store: '자동창고', desk: '감시 자리' },
  go: '이상 상황 만들어 보기', idle: '시연이라 시간이 빠르게 갑니다.', rise: 'CV-102 모터 온도가 오르는 중', toAck: '알람이 떴습니다. 「알람 확인」을 누르면 본 시각이 남습니다.', back: '확인했습니다. 모터가 식을 때까지 컨베이어는 서 있습니다.', ready: '모터가 식었습니다. 현장 안전을 확인한 뒤 「다시 운전」을 누르세요.', cool: 'CV-102 · 알람 확인 {t} · 모터가 식는 중 · 컨베이어 정지', okT: 'CV-102 · 온도 정상 · 다시 운전을 기다리는 중', again: '다시 운전', done: '정상으로 돌아와 상자가 다시 흐릅니다.',
  alarm: 'CV-102 · 감속모터 온도 높음 · 상한 85 ℃ · 컨베이어 정지', ack: '알람 확인', hint: '끌면 돌아갑니다 · 이름표를 누르면 값이 나옵니다', open: '3D로 보기', size: '약 1.5MB', wait: '3D 공장을 불러오는 중', fail: '이 기기에서는 3D를 열 수 없어 그림으로 보여 드립니다.', full: '크게 보기', exit: '크게 보기 끝내기', zin: '가까이', zout: '멀리', close: '닫기',
  kpi: ['오늘 포장', '지금 생산 속도', '검사 합격률', '로봇 가동률', '발생 중 알람'], box: '상자', bph: '상자/시간',
  st: { run: '운전', hold: '대기', warn: '경고', high: '알람', stop: '정지', ok: '정상' },
  u: { vis: '합격 ', cv2: '모터 ', rob: '상자당 ', agv: '배터리 ', mcp: '전력 ', pump: '압력 ', robU: '초', rackU: '칸' },
  n: { cv1: '공급 컨베이어', pack: '포장기', vis: '비전 검사', cv2: '검사 컨베이어', cv3: '대기 컨베이어', rob: '적재 로봇', agv: '무인운반차', rack: '자동창고', mcp: '지능형 제어반', pump: '순환펌프', desk: '감시 자리' },
  s: { cv1: '공급', pack: '포장기', vis: '비전 검사', cv2: '컨베이어', cv3: '대기', rob: '적재 로봇', agv: '무인운반차', rack: '자동창고', mcp: '지능형 제어반', pump: '순환펌프', desk: '웹 감시 화면' },
  r: { speed: '속도', temp: '모터 온도', cur: '전류', load: '부하율', rate: '포장 속도', air: '공기 압력', total: '오늘 포장', checked: '검사 수', pass: '합격률', ng: '불량 배출', queue: '기다리는 상자', cycle: '상자당 시간', util: '가동률', pal: '이 팔레트', bat: '배터리', task: '하는 일', stock: '보관 팔레트', free: '빈 자리', kw: '라인 전력', comm: '통신', scan: 'PLC 처리 주기', flow: '유량', press: '압력', lim: '상한', alarm: '발생 중 알람', users: '보고 있는 사람', ppl: '명', upd: '화면 갱신' },
  task: { load: '상자 싣는 중', out: '나가는 중', drop: '창고에 넣는 중', back: '돌아오는 중', wait: '다음 차례 대기', in: '들어오는 중' }, good: '정상', trend: '모터 온도, 지난 1분',
  what: '조건을 바꾸면 어떻게 될까요?', whatP: '막대를 움직이면 위 공장도 같이 바뀝니다. 아래 숫자는 같은 계산식으로 한 시간을 미리 돌려 본 결과입니다. 로봇 가동률은 상자를 옮긴 시간만 셉니다.', rate: '포장 속도', cyc: '로봇이 상자 하나를 옮기는 시간', perMin: '상자/분', sec: '초', reset: '처음 값으로',
  res: ['한 시간 예상 생산', '로봇 가동률', '포장기가 기다린 시간'], min: '분', now: '처음',
  flowOk: '막히는 곳 없이 흐릅니다.', flowSlow: '로봇에 여유가 있습니다. 포장 속도를 더 올릴 수 있습니다.', flowNeck: '로봇 앞에 상자가 밀립니다. 포장을 더 빨리해도 생산은 늘지 않습니다. 로봇이 옮기는 시간을 줄여 보세요.',
};
const CODE = { cv1: 'CV-101', pack: 'PK-101', vis: 'VS-101', cv2: 'CV-102', cv3: 'CV-103', rob: 'RB-101', agv: 'AGV-1', rack: 'AS-101', mcp: 'MCP-101', pump: 'P-101', desk: 'WEB-SCADA' };
const VIEW = { cv1: 'conv', pack: 'conv', vis: 'conv', cv2: 'motor', cv3: 'conv', rob: 'robot', agv: 'robot', rack: 'store', mcp: 'panel', pump: 'all', desk: 'desk' };
const nf = n => Math.round(n).toLocaleString(EN ? 'en-US' : 'ko-KR'), f1 = n => n.toFixed(1), f2 = n => n.toFixed(2);
const jit = (k, a) => Math.sin(performance.now() / 1000 * (0.7 + k * 0.13) + k * 1.7) * a + Math.sin(performance.now() / 1000 * (0.21 + k * 0.05) + k) * a * 0.6;

if (root) {
  const poster = root.querySelector('img'), phone = matchMedia('(max-width:640px)').matches, sim = new Sim(BASE.rate, BASE.cycle);
  let fac = null, sel = null, busy = false, seen = false, last = 0, ui = 0, back = 0, pv = preview(BASE.rate, BASE.cycle), base = pv, per = pv.boxes, util = pv.util, hist = null, hT = 0, ph = 'idle';
  const TOTAL0 = 4286, CHECK0 = 4327;
  const box = document.createElement('div'); box.className = 'ws-in2';
  const btn = (k, v) => `<button type="button" data-v="${k}" aria-pressed="${k === 'all'}">${v}</button>`;
  box.innerHTML = `<div class="ws-ctl"><div class="ws-dev wf-views" role="group" aria-label="${T.look}"><span>${T.look}</span>${Object.entries(T.views).map(([k, v]) => btn(k, v)).join('')}</div><div class="ws-try"><button type="button" class="ws-go" disabled>${T.go}</button><p class="ws-msg" role="status">${T.idle}</p></div></div>
<div class="ws-stage"><div class="ws-frame wf-frame"><div class="ws-app">
<div class="ws-top"><b>${T.title}</b><em>${T.sim}</em><span class="ws-live"><i></i>${T.live}</span><time>--:--:--</time></div>
<div class="ws-alert" role="alert" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4 2.8 20h18.4zM12 10v4.5M12 17.4v.1"/></svg><span>${T.alarm}</span><button type="button" class="ws-ack">${T.ack}</button></div>
<div class="wf-view"><div class="wf-pins"></div><aside class="wf-card" hidden></aside><p class="wf-hint" hidden>${T.hint}</p><div class="wf-zoom" hidden><button type="button" data-z="0.8" aria-label="${T.zin}">＋</button><button type="button" data-z="1.25" aria-label="${T.zout}">－</button>${document.fullscreenEnabled ? `<button type="button" class="wf-full">${T.full}</button>` : ''}</div><div class="wf-load"><button type="button" class="wf-open"><b>${T.open}</b><small>${T.size}</small></button><p hidden>${T.wait}<i></i></p></div></div>
<dl class="ws-kpi wf-kpi">${T.kpi.map((t, i) => `<div data-k="${i}"><dt>${t}</dt><dd><b>–</b><small>${[T.box, T.bph, '%', '%', ''][i]}</small></dd></div>`).join('')}</dl>
<section class="wf-sim"><div class="wf-sl"><h3>${T.what}</h3><p>${T.whatP}</p>
<label><span>${T.rate}</span><output></output><input type="range" data-s="rate" min="6" max="18" step="1" value="10"></label>
<label><span>${T.cyc}</span><output></output><input type="range" data-s="cycle" min="2.5" max="6" step="0.5" value="4"></label></div>
<div class="wf-res"><dl>${T.res.map(t => `<div><dt>${t}</dt><dd></dd></div>`).join('')}</dl><p class="wf-say" role="status"></p><button type="button" class="wf-reset" hidden>${T.reset}</button></div></section>
</div></div></div>`;
  root.append(box); const $ = q => box.querySelector(q), $$ = q => [...box.querySelectorAll(q)], view = $('.wf-view'), pins = $('.wf-pins'), card = $('.wf-card'), goB = $('.ws-go'), msg = $('.ws-msg'), alertB = $('.ws-alert');
  if (poster) { poster.classList.add('wf-poster'); view.prepend(poster); }
  pins.innerHTML = Object.keys(CODE).map(k => `<button type="button" data-p="${k}" hidden><b>${T.s[k]}</b><span></span></button>`).join('');
  const pinEl = Object.fromEntries($$('.wf-pins button').map(b => [b.dataset.p, b]));

  /* 설비마다 지금 값 */
  function data() {
    const s = sim, stop = s.stopped, sp = s.speed * 60, hot = Math.max(0, s.temp - 52), agv = fac?.agvs.find(a => a.state === 'load' || a.state === 'in') || fac?.agvs[0], stock = fac ? fac.rack.filter(r => r.visible).length : 7;
    const lv = s.phase === 'alarm' || s.temp >= K.HIGH ? 'high' : s.temp > K.WARN ? 'warn' : 0, wait = s.held > 1.5;
    const tot = TOTAL0 + s.done, chk = CHECK0 + s.checked, ng = CHECK0 - TOTAL0 + s.ng - 6, pass = (1 - ng / chk) * 100;
    return { lv, tot, pass, kw: 18.4 - (stop ? 2.6 : 0) + (s.rate - 10) * 0.35 + jit(1, 0.25), v2: s.run ? sp : 0,
      st: { cv1: wait ? 'hold' : 'run', pack: wait ? 'hold' : 'run', vis: 'run', cv2: lv || (stop ? 'stop' : 'run'), cv3: 'run', rob: s.robot.on ? 'run' : 'hold', agv: 'run', rack: 'run', mcp: lv || 'ok', pump: 'run', desk: 'ok' },
      main: { cv1: f1(wait ? 0 : sp * 0.75) + ' m/min', pack: f1(wait ? 0 : s.rate) + (EN ? ' /min' : ' 상자/분'), vis: T.u.vis + f1(pass) + '%', cv2: T.u.cv2 + f1(s.temp + jit(2, 0.2)) + ' ℃', cv3: s.queue + (EN ? ' boxes' : ' 상자'), rob: T.u.rob + f1(s.cycle) + T.u.robU, agv: agv ? T.u.agv + Math.round(agv.bat) + '%' : '', rack: stock + ' / 12' + T.u.rackU, mcp: T.u.mcp + f1(18.4 + jit(1, 0.25)) + ' kW', pump: T.u.pump + f2(4.2 + jit(3, 0.03)) + ' bar', desk: '' },
      rows: k => ({
        cv1: [[T.r.speed, f1(wait ? 0 : sp * 0.75), 'm/min', sp * 0.75 / 30], [T.r.temp, f1(46.2 + jit(4, 0.3)), '℃', 0.46, 85], [T.r.cur, f2(wait ? 0.9 : 1.62 + jit(5, 0.04)), 'A', 0.5, 3.2]],
        pack: [[T.r.rate, f1(wait ? 0 : s.rate), T.perMin, s.rate / 20], [T.r.cur, f1(wait ? 4.1 : 11.2 + (s.rate - 10) * 0.3 + jit(6, 0.3)), 'A', 0.56, 20], [T.r.air, f2(0.58 + jit(7, 0.006)), 'MPa', 0.58], [T.r.total, nf(tot), T.box]],
        vis: [[T.r.checked, nf(chk), T.box], [T.r.pass, f1(pass), '%', pass / 100], [T.r.ng, nf(ng), T.box]],
        cv2: [[T.r.temp, f1(s.temp + jit(2, 0.2)), '℃', s.temp / 100, 85, lv], [T.r.cur, f2(stop ? 0 : 1.84 + hot * 0.035 + jit(8, 0.04)), 'A', (stop ? 0 : 1.84 + hot * 0.035) / 3.5, 3.2], [T.r.speed, f1(s.run ? sp : 0), 'm/min', s.run ? sp / 30 : 0]],
        cv3: [[T.r.queue, String(s.queue), T.box, s.queue / 6], [T.r.speed, f1(sp), 'm/min', sp / 30], [T.r.temp, f1(44.8 + jit(9, 0.3)), '℃', 0.45, 85]],
        rob: [[T.r.cycle, f1(s.cycle), T.sec, s.cycle / 6], [T.r.util, util.toFixed(0), '%', util / 100], [T.r.pal, s.pallet.n + ' / 18', T.box, s.pallet.n / 18]],
        agv: [[T.r.task, T.task[agv?.state] || '–', ''], [T.r.bat, String(Math.round(agv?.bat || 0)), '%', (agv?.bat || 0) / 100], [T.r.pal, s.pallet.n + ' / 18', T.box, s.pallet.n / 18]],
        rack: [[T.r.stock, String(stock), 'PLT', stock / 12], [T.r.free, String(12 - stock), 'PLT']],
        mcp: [[T.r.kw, f1(18.4 - (stop ? 2.6 : 0) + jit(1, 0.25)), 'kW', 0.61], [T.r.comm, T.good, 'Modbus TCP'], [T.r.scan, f1(4.2 + jit(10, 0.2)), 'ms']],
        desk: [[T.r.alarm, lv === 'high' ? '1' : '0', '', undefined, undefined, lv === 'high' ? 'high' : 0], [T.r.users, '3', T.r.ppl], [T.r.upd, '0.5', T.sec]],
        pump: [[T.r.press, f2(4.2 + jit(3, 0.03)), 'bar', 0.7], [T.r.flow, f1(36.4 + jit(11, 0.4)), 'm³/h', 0.66], [T.r.cur, f1(13.1 + jit(12, 0.15)), 'A', 0.6, 20]],
      })[k] };
  }
  function drawCard(d) {
    card.hidden = !sel; if (!sel) return; const st = d.st[sel];
    if (card.dataset.k !== sel) { card.dataset.k = sel; card.innerHTML = `<header><div><b>${CODE[sel]}</b><span>${T.n[sel]}</span></div><em></em><button type="button" class="wf-x" aria-label="${T.close}">×</button></header><dl></dl>${sel === 'cv2' ? `<figure><figcaption>${T.trend}</figcaption><svg viewBox="0 0 240 76" preserveAspectRatio="none" aria-hidden="true"><line x1="0" x2="240" y1="10.2" y2="10.2"/><path/></svg></figure>` : ''}`; }
    const em = card.querySelector('em'); em.textContent = T.st[st]; em.dataset.st = st;
    const h = d.rows(sel).map(([k, v, u, g, lim, lv]) => `<div${lv ? ` data-st="${lv}"` : ''}><dt>${k}</dt><dd><b>${v}</b><small>${u}</small></dd>${g === undefined ? '' : `<i><u style="width:${Math.min(100, g * 100).toFixed(0)}%"></u></i>`}${lim ? `<small>${T.r.lim} ${lim}</small>` : ''}</div>`).join(''); const dl = card.querySelector('dl'); if (dl.innerHTML !== h) dl.innerHTML = h;
    const p = card.querySelector('path'); if (p && hist) p.setAttribute('d', 'M' + hist.map((v, i) => `${(i * 240 / 59).toFixed(1)} ${(76 - (v - 40) / 52 * 76).toFixed(1)}`).join('L'));
  }
  function place(d) {
    if (!fac) return; const o = place.v ||= new fac.at.cv1.constructor(), W = view.clientWidth, H = view.clientHeight, done = [], show = (W < 700 ? ['pack', 'cv2', 'rob', 'mcp', 'agv', 'rack', 'desk'] : ['pack', 'vis', 'cv2', 'rob', 'agv', 'rack', 'mcp', 'pump', 'desk']).concat(fac.cur === 'all' ? [] : ['cv1', 'cv3', 'vis', 'pump']);
    const a = fac.agvs.find(q => q.state === 'load') || fac.agvs[0]; fac.at.agv.set(a.g.position.x, 0.55, a.g.position.z + 0.75);
    for (const k of Object.keys(CODE)) {
      const el = pinEl[k], [x, y, f] = fac.project(k, o), ok = show.includes(k) && f && x > 30 && x < W - 30 && y > 34 && y < H - 6; if (el.hidden === ok) el.hidden = !ok; if (!ok) continue;
      const w = el.w ||= el.offsetWidth, h = el.h ||= el.offsetHeight; let yy = y; if (k !== 'agv') for (let t = 0; t < 4; t++) { const c = done.find(q => Math.abs(q[0] - x) < (q[2] + w) / 2 + 4 && Math.abs(q[1] - yy) < h + 3); if (!c) break; yy = c[1] - h - 4; }
      done.push([x, yy, w]); el.style.transform = `translate(${(x - w / 2).toFixed(1)}px,${(k === 'agv' ? yy : yy - h).toFixed(1)}px)`;
    }
  }
  function paint() {
    const d = data(), s = sim; $('.ws-top time').textContent = new Date().toLocaleTimeString('en-GB');
    const kv = [nf(d.tot), nf(per), f1(d.pass), util.toFixed(0), s.phase === 'alarm' ? '1' : '0']; $$('.wf-kpi b').forEach((b, i) => { if (b.textContent !== kv[i]) b.textContent = kv[i]; }); $('.wf-kpi [data-k="4"]').dataset.on = kv[4];
    for (const k in pinEl) { const e = pinEl[k], t = d.main[k]; e.dataset.st = d.st[k]; e.lastElementChild.textContent = t; if (e.len !== t.length) { e.len = t.length; e.w = 0; } }
    drawCard(d); fac?.draw({ total: d.tot, iPack: 11.2 + jit(6, 0.3), air: 0.58 + jit(7, 0.006), lastOk: !(fac.rej), pass: d.pass, perHour: per, kw: d.kw, v2: d.v2, util, temp: s.temp });
  }
  // 알람 막대: 알람(빨강) → 확인하고 식기를 기다림(주황) → 정상, 다시 운전을 기다림(초록)
  function bar(s) {
    alertB.hidden = !s; if (!s) return; alertB.dataset.s = s; const b = $('.ws-ack'); b.hidden = s === 'cool'; b.textContent = s === 'ready' ? T.again : T.ack;
    alertB.querySelector('span').textContent = s === 'alarm' ? T.alarm : s === 'ready' ? T.okT : T.cool.replace('{t}', new Date().toLocaleTimeString('en-GB'));
  }
  const say = t => { if (msg.textContent !== t) msg.textContent = t; };
  function setView(v) { fac?.view(v); $$('.wf-views button').forEach(b => b.setAttribute('aria-pressed', b.dataset.v === v)); }
  function pick(k, fly) { sel = k; for (const q in pinEl) pinEl[q].setAttribute('aria-pressed', q === k); drawCard(data()); if (k && fly) setView(VIEW[k]); }
  function loop(t) {
    requestAnimationFrame(loop); if (!fac || !seen || document.hidden) { last = 0; return; }
    const real = last ? (t - last) / 1000 : 0.016; if (fac.slow && real < 0.18) return; last = t; const dt = Math.min(0.3, real);   // 화면이 끊겨도 공장의 시간은 제 속도로 간다
    for (let n = dt; n > 1e-4; n -= 0.05) fac.step(Math.min(0.05, n)); const halt = sim.stopped; per += ((halt ? 0 : pv.boxes) - per) * Math.min(1, dt / 4); util += ((halt && !sim.queue ? 0 : pv.util) - util) * Math.min(1, dt / 4);
    if (ph !== sim.phase) { ph = sim.phase; if (sim.phase === 'rise') say(T.rise); if (sim.phase === 'alarm') { say(T.toAck); bar('alarm'); } if (sim.phase === 'ready') { say(T.ready); bar('ready'); } }
    if (back > 0 && (back -= dt) <= 0) { if (!fac.moved) { pick(null); setView('all'); } }
    if ((hT += dt) > 0.5) { hT = 0; hist.push(sim.temp + jit(2, 0.25)); hist.shift(); fac.hist.temp = hist; fac.hist.out.push(per + jit(13, 9)); fac.hist.out.shift(); }
    fac.render(dt); place(); if ((ui += dt) > 0.25) { ui = 0; paint(); }
    const m = fac.ms; m.push(real * 1000); if (m.length >= 50) { const a = m.slice(8).sort((p, q) => p - q)[21]; fac.ms = []; if (a > 30 && fac.level > 0) fac.lower(); else if (a > 75) fac.slow = true; }   // 느린 기기에서는 그림자·선명도를 낮추고, 그래도 느리면 천천히 그린다
  }
  async function start() {
    if (busy) return; busy = true; const l = $('.wf-load'); l.querySelector('button').hidden = true; l.querySelector('p').hidden = false; const bar = l.querySelector('i');
    try {
      const { Factory } = await import('./factory.js?v=1'); bar.style.width = '30%';
      const f = new Factory(view, { en: EN, phone, sim }); f.r.domElement.style.opacity = 0;
      await f.load(k => { bar.style.width = 30 + 55 * k + '%'; }); if (!phone && devicePixelRatio) await f.ao().catch(() => {}); for (let i = 0; i < 900; i++) f.step(0.05);
      fac = f; window.__fac = f; hist = f.hist.temp; if (matchMedia('(max-width:640px)').matches) f.view('all', true); paint(); f.render(0.016); f.r.domElement.style.opacity = 1; l.hidden = true; poster && (poster.style.opacity = 0); view.classList.add('on'); $('.wf-hint').hidden = $('.wf-zoom').hidden = false; goB.disabled = false; requestAnimationFrame(loop);
    } catch (e) { console.warn(e); view.querySelector('canvas')?.remove(); l.querySelector('p').textContent = T.fail; l.classList.add('bad'); }
  }

  /* 조건 바꿔 보기 */
  const inp = $$('.wf-sl input'), dds = $$('.wf-res dd');
  function what() {
    const r = +inp[0].value, c = +inp[1].value, same = r === BASE.rate && c === BASE.cycle; sim.rate = r; sim.cycle = c; pv = same ? base : preview(r, c);
    inp.forEach((e, i) => { e.style.setProperty('--p', (e.value - e.min) / (e.max - e.min) * 100 + '%'); e.previousElementSibling.innerHTML = `<b>${i ? f1(c) : r}</b> ${i ? T.sec : T.perMin}`; e.setAttribute('aria-valuetext', `${e.value} ${i ? T.sec : T.perMin}`); });
    const w = p => p.block * 0.6, cell = (a, b, u) => `<b>${b}</b><small>${u}</small>${same ? '' : `<em>${T.now} ${a}</em>`}`;
    dds[0].innerHTML = cell(nf(base.boxes), nf(pv.boxes), T.box); dds[1].innerHTML = cell(base.util.toFixed(0) + '%', pv.util.toFixed(0), '%'); dds[2].innerHTML = cell(f1(w(base)) + T.min, f1(w(pv)), T.min);
    const s = $('.wf-say'); s.textContent = pv.neck ? T.flowNeck : pv.util < 72 ? T.flowOk + ' ' + T.flowSlow : T.flowOk; s.dataset.neck = pv.neck; $('.wf-reset').hidden = same; if (fac) paint();
  }
  inp.forEach(e => e.addEventListener('input', what)); $('.wf-reset').onclick = () => { inp[0].value = BASE.rate; inp[1].value = BASE.cycle; what(); inp[0].focus(); };
  $('.wf-views').addEventListener('click', e => { const v = e.target.dataset.v; if (!v) return; if (!fac) start(); pick(v === 'panel' ? 'mcp' : v === 'robot' ? 'rob' : v === 'store' ? 'rack' : v === 'desk' ? 'desk' : null); setView(v); });
  pins.addEventListener('click', e => { const b = e.target.closest('button'); if (b) pick(sel === b.dataset.p ? null : b.dataset.p, sel !== b.dataset.p); });
  card.addEventListener('click', e => { if (e.target.closest('.wf-x')) pick(null); });
  goB.onclick = () => { if (!fac || sim.phase !== 'idle') return; sim.fault(); goB.disabled = true; back = 0; say(T.rise); pick('cv2'); fac.view('motor'); $$('.wf-views button').forEach(b => b.setAttribute('aria-pressed', 'false')); };
  $('.ws-ack').onclick = () => { if (sim.phase === 'alarm') { sim.ack(); bar('cool'); say(T.back); } else if (sim.restart()) { bar(); say(T.done); goB.disabled = false; goB.focus({ preventScroll: true }); back = 2.2; } };
  $('.wf-zoom').addEventListener('click', e => { const z = +e.target.dataset.z; if (z && fac) { const c = fac.cam.position, t = fac.ctl.target, d = c.clone().sub(t).multiplyScalar(z), L = d.length(); if (L > 3.2 && L < 48) { fac.moved = true; fac.fly = { k: 0, t0: t.clone(), p0: c.clone(), t: t.clone(), p: t.clone().add(d) }; } } });
  const fr = $('.wf-frame'), fb = $('.wf-full'); if (fb) { fb.onclick = () => document.fullscreenElement ? document.exitFullscreen() : fr.requestFullscreen().catch(() => {}); document.addEventListener('fullscreenchange', () => { const on = document.fullscreenElement === fr; fb.textContent = on ? T.exit : T.full; if (fac) { fac.ctl.enableZoom = on; fac.moved = false; } }); }
  $('.wf-open').onclick = start; what(); paint();
  new IntersectionObserver(e => { seen = e[e.length - 1].isIntersecting; }, { threshold: 0.02 }).observe(view);
  if (!phone) { const io = new IntersectionObserver(e => { if (e.some(q => q.isIntersecting)) { io.disconnect(); start(); } }, { rootMargin: '500px 0px' }); io.observe(view); }
}
