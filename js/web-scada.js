/* 웹 감시 화면 시연 (web-scada.html · en/web-scada.html)
   - 모의 데이터로 움직이는 시연이다. 실제 설비·서버와 연결하지 않는다.
   - 같은 화면을 현장 판넬 PC·사무실 PC·휴대폰 너비로 바꿔 보여 준다(컨테이너 너비에 따라 배치가 바뀜).
   - 글은 아래 T에서 국문·영문을 함께 고친다. 꾸밈은 css/web-scada.css. */
(function () {
  'use strict';
  var root = document.getElementById('ws-demo');
  if (!root) return;
  var en = (document.documentElement.lang || 'ko').slice(0, 2) === 'en';
  var T = en ? {
    dev: 'View as', devs: [['panel', 'Panel PC on site'], ['office', 'Office PC'], ['phone', 'Phone']],
    title: 'Pump room', sim: 'Simulated data', live: 'Receiving', tabs: [['flow', 'Process'], ['trend', 'Trend'], ['alarm', 'Alarms'], ['report', 'Report']],
    k: { power: 'Power', flow: 'Flow', press: 'Pressure', run: 'Running', alarm: 'Active alarms' }, of: ' / 2',
    tank: 'Water tank', p1: 'Pump', hx: 'Heat exchanger', out: 'To process', run: 'RUN', stby: 'STANDBY', warn: 'WARNING', high: 'ALARM',
    det: 'P-101 details', d: { cur: 'Current', kw: 'Power', temp: 'Winding temp.', vib: 'Vibration', rpm: 'Speed' }, lim: 'limit',
    range: 'Period', ranges: [[1, '1 hour'], [8, '8 hours'], [24, '24 hours']], lanes: { temp: 'P-101 winding temperature', cur: 'P-101 current', press: 'Discharge pressure' },
    trendNote: 'Move over or touch the chart to read the values at that moment.', hl: 'High limit', ll: 'Low limit',
    al: { on: 'Raised', eq: 'Equipment', msg: 'Message', ack: 'Acknowledged', off: 'Cleared', st: 'Status', btn: 'Acknowledge', s: { on: 'Active', ack: 'Acknowledged', off: 'Cleared' }, wait: '–' },
    msgs: { temp: 'Winding temperature high', press: 'Discharge pressure low', comm: 'No data received (recovered)' },
    rp: { h: 'Daily report · last 7 days', day: 'Date', hr: 'Run time (h)', kwh: 'Energy (kWh)', vol: 'Flow (m³)', al: 'Alarms', bar: 'Energy per day (kWh)', csv: 'Download CSV', sum: 'Total', file: 'pump-room-report-sample.csv' },
    go: 'Try a fault', going: 'Temperature rising', toAck: 'Alarm raised. Press “Acknowledge” to record who saw it and when.', back: 'Checked on site. Returning to normal', done: 'The whole sequence is recorded in Alarms.',
    hint: 'Time is sped up for the demo.'
  } : {
    dev: '보는 곳', devs: [['panel', '현장 판넬 PC'], ['office', '사무실 PC'], ['phone', '휴대폰']],
    title: '펌프실 감시 화면', sim: '모의 데이터', live: '수신 중', tabs: [['flow', '공정도'], ['trend', '추세'], ['alarm', '알람'], ['report', '보고서']],
    k: { power: '사용 전력', flow: '송수 유량', press: '송수 압력', run: '운전 중', alarm: '발생 중 알람' }, of: ' / 2대',
    tank: '저수조', p1: '펌프', hx: '열교환기', out: '공정으로', run: '운전', stby: '대기', warn: '경고', high: '알람',
    det: 'P-101 상세', d: { cur: '전류', kw: '전력', temp: '권선 온도', vib: '진동', rpm: '회전속도' }, lim: '상한',
    range: '기간', ranges: [[1, '1시간'], [8, '8시간'], [24, '24시간']], lanes: { temp: 'P-101 권선 온도', cur: 'P-101 전류', press: '송수 압력' },
    trendNote: '그래프에 대거나 누르면 그 시각의 값이 나옵니다.', hl: '상한', ll: '하한',
    al: { on: '발생', eq: '설비', msg: '내용', ack: '확인', off: '복귀', st: '상태', btn: '확인', s: { on: '발생 중', ack: '확인함', off: '복귀' }, wait: '–' },
    msgs: { temp: '권선 온도 높음', press: '송수 압력 낮음', comm: '데이터 수신 끊김 (복구됨)' },
    rp: { h: '일 보고 · 최근 7일', day: '날짜', hr: '가동시간 (h)', kwh: '전력량 (kWh)', vol: '송수량 (m³)', al: '알람', bar: '하루 전력량 (kWh)', csv: 'CSV 내려받기', sum: '합계', file: '펌프실_일보고_시연.csv' },
    go: '이상 상황 만들어 보기', going: '온도가 오르는 중', toAck: '알람이 떴습니다. 「확인」을 누르면 본 시각이 남습니다.', back: '현장 점검 후 정상으로 돌아오는 중', done: '발생부터 복귀까지 「알람」에 남았습니다.',
    hint: '시연이라 시간을 빠르게 돌립니다.'
  };
  var HI = 85, WARN = 75;
  var V = { level: 72.4, press: 4.21, flow: 128.6, cur: 36.4, kw: 21.4, temp: 61.2, vib: 1.8, rpm: 1768, out: 24.8 };
  var BASE = Object.assign({}, V), DEC = { level: 1, press: 2, flow: 1, cur: 1, kw: 1, temp: 1, vib: 1, rpm: 0, out: 1 };
  var tab = 'flow', range = 8, phase = 'idle', t0 = 0, alarms = [], dip = [0, 0];
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return (r || root).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || root).querySelectorAll(s)); };
  var p2 = function (n) { return (n < 10 ? '0' : '') + n; };
  var hm = function (d) { return p2(d.getHours()) + ':' + p2(d.getMinutes()); }, hms = function (d) { return hm(d) + ':' + p2(d.getSeconds()); };
  var num = function (v, d) { return Number(v).toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d }); };
  var md = function (d) { return p2(d.getMonth() + 1) + '-' + p2(d.getDate()); };

  /* ---------- 공정도 그림 ---------- */
  function pump(x, y, id, down) {
    return '<g class="ws-pump" data-p="' + id + '"><rect class="ws-base" x="' + (x - 24) + '" y="' + (y + 22) + '" width="48" height="8" rx="2"/><circle class="ws-ring" cx="' + x + '" cy="' + y + '" r="25"/>' +
      '<path class="ws-tri" d="' + (down ? 'M' + (x - 19) + ' ' + (y - 11) + 'h38l-19 33z' : 'M' + (x - 11) + ' ' + (y - 19) + 'v38l33 -19z') + '"/></g>';
  }
  function box(x, y, tag, k, unit, w) {
    w = w || 108;
    return '<g><rect class="ws-box" x="' + x + '" y="' + y + '" width="' + w + '" height="44" rx="5"/><text class="ws-tag" x="' + (x + 10) + '" y="' + (y + 17) + '">' + tag + '</text><text class="ws-val" x="' + (x + 10) + '" y="' + (y + 36) + '"><tspan data-k="' + k + '"></tspan><tspan class="ws-unit" dx="4">' + unit + '</tspan></text></g>';
  }
  function tank(x, y, w, h, id) {
    return '<clipPath id="' + id + '"><rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="9"/></clipPath><rect class="ws-tank" x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="9"/><rect class="ws-water" data-level="' + y + ',' + h + '" clip-path="url(#' + id + ')" x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '"/><rect class="ws-tank-o" x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="9"/>';
  }
  function hx(x, y, w, h) {
    var s = '<rect class="ws-hx" x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="6"/>', d = 'M' + (x + 12) + ' ' + (y + h / 2), n = 5, st = (w - 24) / n;
    for (var i = 0; i < n; i++) d += 'l' + st / 4 + ' ' + (-h / 4) + 'l' + st / 2 + ' ' + h / 2 + 'l' + st / 4 + ' ' + (-h / 4);
    return s + '<path class="ws-coil" d="' + d + '"/>';
  }
  var BW = en ? 148 : 112;
  function badge(x, y, id) { return '<g class="ws-badge" data-b="' + id + '"><rect x="' + (x - BW / 2) + '" y="' + y + '" width="' + BW + '" height="25" rx="12.5"/><circle cx="' + (x - BW / 2 + 15) + '" cy="' + (y + 12.5) + '" r="4.5"/><text x="' + (x - BW / 2 + 26) + '" y="' + (y + 17.5) + '"><tspan class="ws-bid">' + id + '</tspan><tspan dx="6" data-s="' + id + '"></tspan></text></g>'; }
  var valve = function (x, y, v) { return '<path class="ws-valve" d="' + (v ? 'M' + (x - 7) + ' ' + (y - 9) + 'h14l-14 18h14z' : 'M' + (x - 9) + ' ' + (y - 7) + 'v14l18 -14v14z') + '"/>'; };
  function wide() {
    return '<svg class="ws-svg ws-w" viewBox="0 0 760 372" role="img" aria-label="' + T.title + '"><path class="ws-pipe off" d="M214 190V286H262M314 286H392V190"/><path class="ws-pipe" d="M140 190H214V94H262M314 94H392V190H536M640 190H736"/><path class="ws-run" d="M140 190H214V94H262M314 94H392V190H536M640 190H728"/><path class="ws-head" d="M732 181l16 9l-16 9z"/>' +
      valve(238, 94) + valve(238, 286) + valve(350, 94) + valve(350, 286) + tank(28, 92, 112, 168, 'wsT1') + '<text class="ws-name" x="84" y="284" text-anchor="middle">' + T.tank + ' T-101</text><text class="ws-in" x="84" y="122" text-anchor="middle"><tspan data-k="level"></tspan> %</text>' +
      pump(288, 94, 'P-101') + pump(288, 286, 'P-102') + badge(288, 30, 'P-101') + badge(288, 330, 'P-102') + hx(536, 158, 104, 64) + '<text class="ws-name" x="588" y="246" text-anchor="middle">' + T.hx + '</text>' +
      box(414, 124, 'PT-101', 'press', 'bar') + box(414, 212, 'FT-101', 'flow', 'm³/h') + box(646, 124, 'TT-102', 'out', '℃', 100) + '<text class="ws-name" x="694" y="222" text-anchor="middle">' + T.out + '</text></svg>';
  }
  function narrow() {
    return '<svg class="ws-svg ws-n" viewBox="0 0 340 486" role="img" aria-label="' + T.title + '"><path class="ws-pipe off" d="M88 130H252V178M252 230V284H170"/><path class="ws-pipe" d="M88 96V178M88 230V284H170V376M170 428V458H306"/><path class="ws-run" d="M88 96V178M88 230V284H170V376M170 428V458H300"/><path class="ws-head" d="M303 449l16 9l-16 9z"/>' +
      tank(18, 12, 140, 84, 'wsT2') + '<text class="ws-in" x="88" y="72" text-anchor="middle"><tspan data-k="level"></tspan> %</text><text class="ws-name" x="172" y="36">' + T.tank + ' T-101</text>' + valve(88, 158, 1) + valve(252, 158, 1) +
      pump(88, 204, 'P-101', 1) + pump(252, 204, 'P-102', 1) + badge(88, 240, 'P-101') + badge(252, 240, 'P-102') + box(44, 308, 'PT-101', 'press', 'bar') + box(188, 308, 'FT-101', 'flow', 'm³/h') +
      hx(118, 376, 104, 52) + '<text class="ws-name" x="108" y="407" text-anchor="end">' + T.hx + '</text>' + box(236, 384, 'TT-102', 'out', '℃', 96) + '<text class="ws-name" x="238" y="480" text-anchor="middle">' + T.out + '</text></svg>';
  }

  /* ---------- 틀 ---------- */
  var dt = [['temp', '℃', HI], ['cur', 'A', 46], ['kw', 'kW', 26], ['vib', 'mm/s', 4.5], ['rpm', 'rpm', 0]];
  root.innerHTML =
    '<div class="ws-ctl"><div class="ws-dev" role="group" aria-label="' + T.dev + '"><span>' + T.dev + '</span>' + T.devs.map(function (d) { return '<button type="button" data-dev="' + d[0] + '" aria-pressed="' + (d[0] === 'office') + '">' + d[1] + '</button>'; }).join('') + '</div>' +
    '<div class="ws-try"><button type="button" class="ws-go">' + T.go + '</button><p class="ws-msg" role="status">' + T.hint + '</p></div></div>' +
    '<div class="ws-stage"><div class="ws-frame" data-dev="office"><div class="ws-bar" aria-hidden="true"><i></i><i></i><i></i><span>https://plant.local</span></div><div class="ws-app">' +
    '<div class="ws-top"><b>' + T.title + '</b><em>' + T.sim + '</em><span class="ws-live"><i></i>' + T.live + '</span><time></time></div>' +
    '<div class="ws-tabs" role="tablist" aria-label="' + T.title + '">' + T.tabs.map(function (t, i) { return '<button type="button" role="tab" id="ws-t-' + t[0] + '" aria-controls="ws-p-' + t[0] + '" aria-selected="' + !i + '" tabindex="' + (i ? -1 : 0) + '" data-tab="' + t[0] + '">' + t[1] + (t[0] === 'alarm' ? '<sup hidden></sup>' : '') + '</button>'; }).join('') + '</div>' +
    '<div class="ws-alert" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 9v4m0 4h.01M10.4 3.9 2.6 17.4A1.8 1.8 0 0 0 4.2 20h15.6a1.8 1.8 0 0 0 1.6-2.6L13.6 3.9a1.8 1.8 0 0 0-3.2 0z"/></svg><span></span><button type="button" class="ws-ack">' + T.al.btn + '</button></div>' +
    '<div class="ws-pane" role="tabpanel" id="ws-p-flow" aria-labelledby="ws-t-flow"><dl class="ws-kpi">' +
    [['power', 'kw', 'kW'], ['flow', 'flow', 'm³/h'], ['press', 'press', 'bar'], ['run', '', ''], ['alarm', '', '']].map(function (k) { return '<div data-kpi="' + k[0] + '"><dt>' + T.k[k[0]] + '</dt><dd>' + (k[1] ? '<b data-k="' + k[1] + '"></b><small>' + k[2] + '</small>' : '<b data-n="' + k[0] + '"></b><small>' + (k[0] === 'run' ? T.of : '') + '</small>') + '</dd></div>'; }).join('') + '</dl>' +
    '<div class="ws-body"><div class="ws-dia">' + wide() + narrow() + '</div><div class="ws-det"><h4>' + T.det + '</h4>' + dt.map(function (d) { return '<div class="ws-row" data-d="' + d[0] + '"><span>' + T.d[d[0]] + '</span><b><i data-k="' + d[0] + '"></i> <small>' + d[1] + '</small></b><u><i></i></u><small class="ws-lim">' + (d[2] ? T.lim + ' ' + d[2] : '') + '</small></div>'; }).join('') + '</div></div></div>' +
    '<div class="ws-pane" role="tabpanel" id="ws-p-trend" aria-labelledby="ws-t-trend" hidden><div class="ws-filter" role="group" aria-label="' + T.range + '"><span>' + T.range + '</span>' + T.ranges.map(function (r) { return '<button type="button" data-r="' + r[0] + '" aria-pressed="' + (r[0] === range) + '">' + r[1] + '</button>'; }).join('') + '</div><div class="ws-lanes" tabindex="0" aria-label="' + T.tabs[1][1] + '"></div><p class="ws-foot">' + T.trendNote + '</p></div>' +
    '<div class="ws-pane" role="tabpanel" id="ws-p-alarm" aria-labelledby="ws-t-alarm" hidden><table class="ws-tbl ws-al"><thead><tr>' + ['st', 'eq', 'msg', 'on', 'ack', 'off'].map(function (k) { return '<th scope="col">' + T.al[k] + '</th>'; }).join('') + '</tr></thead><tbody></tbody></table></div>' +
    '<div class="ws-pane" role="tabpanel" id="ws-p-report" aria-labelledby="ws-t-report" hidden><div class="ws-rh"><h4>' + T.rp.h + '</h4><button type="button" class="ws-csv">' + T.rp.csv + '</button></div><div class="ws-rb"><div class="ws-bars"></div><table class="ws-tbl ws-rt"><thead><tr>' + ['day', 'hr', 'kwh', 'vol', 'al'].map(function (k) { return '<th scope="col">' + T.rp[k] + '</th>'; }).join('') + '</tr></thead><tbody></tbody></table></div></div>' +
    '</div></div></div>';

  /* ---------- 값 ---------- */
  function wob(t, a, b) { return Math.sin(t / a) * .6 + Math.sin(t / b + 1.7) * .4; }
  function noise(i, s) { var x = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return (x - Math.floor(x)) * 2 - 1; }
  function base(k, t) {   /* t: 분 단위 시각 — 지금 값과 지난 추세가 같은 식에서 나온다 */
    var day = Math.sin((t / 1440) * 6.283 - 2);
    return k === 'temp' ? BASE.temp + day * 3.2 + wob(t, 47, 19) * 1.3 : k === 'cur' ? BASE.cur + day * 1.4 + wob(t, 31, 13) * .9 : BASE.press + wob(t, 23, 9) * .05 - day * .03;
  }
  function past(k, t) {   /* 같은 시각이면 늘 같은 값. 압력은 알람이 있던 8분 동안 내려가 있다 */
    var i = Math.round(t * 2), n = (noise(i, k.length) + noise(i >> 1, k.length + 3)) / 2, v = base(k, t) + n * { temp: .35, cur: .5, press: .03 }[k];
    return k === 'press' && t > dip[0] && t < dip[1] ? v - .52 : v;
  }
  function tick() {
    var n = Date.now(), s = n / 1000, up = 0;
    if (phase === 'rise') { up = Math.min(1, (n - t0) / 9000); if (BASE.temp + up * 27.4 >= HI && !alarms[0].live) raise(); if (up >= 1) phase = 'hold'; }
    else if (phase === 'hold') up = 1;
    else if (phase === 'fall') { up = Math.max(0, 1 - (n - t0) / 8000); if (up <= .35 && alarms[0].live && !alarms[0].off) { alarms[0].off = new Date(); alarmView(); } if (!up) { phase = 'idle'; alarms[0].live = false; msg(T.done); $('.ws-go').disabled = false; } }
    Object.keys(BASE).forEach(function (k) { var a = { level: .5, press: .02, flow: .9, cur: .35, kw: .2, temp: .15, vib: .07, rpm: 1.6, out: .15 }[k]; V[k] = (k === 'temp' || k === 'cur' || k === 'press' ? base(k, n / 60000) : BASE[k]) + wob(s, 5.3, 2.1) * a; });
    V.temp += up * 27.4; V.cur += up * 5.1; V.kw += up * 2.3; V.vib += up * 1.6; V.rpm -= up * 6;
    paint();
  }
  function paint() {
    var now = new Date(), st = V.temp >= HI ? 'high' : V.temp >= WARN ? 'warn' : 'run';
    $$('[data-k]').forEach(function (e) { var k = e.getAttribute('data-k'); e.textContent = num(V[k], DEC[k]); });
    $$('[data-level]').forEach(function (e) { var a = e.getAttribute('data-level').split(','), h = a[1] * V.level / 100; e.setAttribute('y', +a[0] + (a[1] - h)); e.setAttribute('height', h); });
    $('time').textContent = hms(now);
    $$('[data-p="P-101"],[data-b="P-101"]').forEach(function (e) { e.setAttribute('data-st', st); }); $$('[data-p="P-102"],[data-b="P-102"]').forEach(function (e) { e.setAttribute('data-st', 'stby'); });
    $$('[data-s="P-101"]').forEach(function (e) { e.textContent = T[st]; }); $$('[data-s="P-102"]').forEach(function (e) { e.textContent = T.stby; });
    dt.forEach(function (d) { var r = $('[data-d="' + d[0] + '"]'), v = V[d[0]]; r.setAttribute('data-st', d[0] === 'temp' ? st : 'run'); $('u i', r).style.width = (d[2] ? Math.min(100, v / d[2] * 100) : 82) + '%'; });
    var on = alarms.filter(function (a) { return !a.off; }).length;
    $('[data-n="run"]').textContent = '1'; $('[data-n="alarm"]').textContent = on; $('[data-kpi="alarm"]').setAttribute('data-on', on ? 1 : 0);
    var sup = $('.ws-tabs sup'); sup.hidden = !on; sup.textContent = on;
    if (tab === 'trend' && hover === null) lanes();
  }

  /* ---------- 알람 ---------- */
  function seed() {
    var n = Date.now(), at = function (m, s) { return new Date(n - m * 60000 + (s || 0) * 1000); }; dip = [n / 60000 - 313, n / 60000 - 304];
    alarms = [{ eq: 'PT-101', m: 'press', on: at(312), ack: at(310, 20), off: at(304, 5) }, { eq: 'PLC-01', m: 'comm', on: at(1478), ack: at(1476, 12), off: at(1475, 40) }];
    for (var i = 3; i <= 7; i += 3) { var d = new Date(n - i * 864e5); d.setHours(i === 3 ? 15 : 9, 20 + i * 4, 11 + i); alarms.push({ eq: i === 3 ? 'P-101' : 'PT-101', m: i === 3 ? 'temp' : 'press', on: d, ack: new Date(+d + 97e3), off: new Date(+d + 1121e3) }); }
  }
  function raise() { alarms.unshift({ eq: 'P-101', m: 'temp', on: new Date(), live: true }); alarms[0].live = true; var a = $('.ws-alert'); a.hidden = false; $('span', a).textContent = 'P-101 · ' + T.msgs.temp + ' · ' + T.lim + ' ' + HI + ' ℃'; msg(T.toAck); alarmView(); }
  function ack() { if (phase !== 'hold' && phase !== 'rise') return; if (!alarms[0].live) return; alarms[0].ack = new Date(); $('.ws-alert').hidden = true; phase = 'fall'; t0 = Date.now(); msg(T.back); alarmView(); }
  function stamp(d) { if (!d) return T.al.wait; var s = d.toDateString() === new Date().toDateString(); return (s ? '' : md(d) + ' ') + hms(d); }
  function alarmView() {
    var b = $('.ws-al tbody'); b.textContent = '';
    alarms.slice(0, 6).forEach(function (a) {
      var st = a.off ? 'off' : a.ack ? 'ack' : 'on', r = document.createElement('tr'); r.setAttribute('data-st', st);
      [['st', T.al.s[st]], ['eq', a.eq], ['msg', T.msgs[a.m]], ['on', stamp(a.on)], ['ack', stamp(a.ack)], ['off', stamp(a.off)]].forEach(function (c) {
        var d = document.createElement('td'); d.setAttribute('data-h', T.al[c[0]]); d.className = 'c-' + c[0];
        if (c[0] === 'st') { var i = document.createElement('i'); d.appendChild(i); }
        if (c[0] === 'ack' && st === 'on') { var q = document.createElement('button'); q.type = 'button'; q.className = 'ws-ack'; q.textContent = T.al.btn; d.appendChild(q); } else d.appendChild(document.createTextNode(c[1]));
        r.appendChild(d); });
      b.appendChild(r); });
  }
  function msg(t) { $('.ws-msg').textContent = t; }

  /* ---------- 추세: 값마다 축이 하나인 그래프 세 줄 ---------- */
  var hover = null, LN = [['temp', '℃', 50, 95, [50, 65, 80, 95], 1, HI], ['cur', 'A', 25, 50, [25, 35, 45], 1, 46], ['press', 'bar', 3.5, 4.5, [3.5, 4, 4.5], 2, 3.8]];
  function series(k, w) {
    var n = Math.min(240, Math.max(90, Math.round(w / 3))), end = Date.now() / 60000, a = [], i, f, v;
    for (i = 0; i < n; i++) { var t = end - range * 60 * (1 - i / (n - 1)); v = past(k, Math.round(t * 2) / 2); f = (i - (n - 9)) / 8; if (f > 0) v += (V[k] - v) * f; a.push([t, v]); }
    return a;
  }
  function lanes() {
    var h = $('.ws-lanes'), W = Math.max(280, h.clientWidth), small = W < 560, L = 46, R = 14, H = small ? 112 : 104, o = '', end = Date.now() / 60000;
    LN.forEach(function (l, li) {
      var s = series(l[0], W), X = function (t) { return L + (t - s[0][0]) / (s[s.length - 1][0] - s[0][0]) * (W - L - R); }, Y = function (v) { return 30 + (1 - (Math.min(l[3], Math.max(l[2], v)) - l[2]) / (l[3] - l[2])) * (H - 36); }, last = li === 2, hh = H + (last ? 24 : 4), g = '';
      l[4].forEach(function (v) { g += '<line class="g" x1="' + L + '" x2="' + (W - R) + '" y1="' + Y(v) + '" y2="' + Y(v) + '"/><text class="a" x="' + (L - 8) + '" y="' + (Y(v) + 4) + '" text-anchor="end">' + num(v, l[0] === 'press' ? 1 : 0) + '</text>'; });
      if (l[6]) g += '<line class="lim" x1="' + L + '" x2="' + (W - R) + '" y1="' + Y(l[6]) + '" y2="' + Y(l[6]) + '"/><text class="lt" x="' + (L + 6) + '" y="' + (Y(l[6]) - 5) + '">' + (li === 2 ? T.ll : T.hl) + ' ' + num(l[6], li === 2 ? 1 : 0) + '</text>';
      var pick = hover === null ? s.length - 1 : Math.round(hover * (s.length - 1)), c = s[pick];
      g += '<path class="ln" d="' + s.map(function (p, i) { return (i ? 'L' : 'M') + X(p[0]).toFixed(1) + ' ' + Y(p[1]).toFixed(1); }).join('') + '"/>' + (hover !== null ? '<line class="cx" x1="' + X(c[0]) + '" x2="' + X(c[0]) + '" y1="26" y2="' + (H - 2) + '"/>' : '') + '<circle class="pt" cx="' + X(c[0]) + '" cy="' + Y(c[1]) + '" r="4.5"/>';
      if (last) for (var i = 0, n = small ? 4 : 8; i <= n; i++) { var t = end - range * 60 * (1 - i / n); g += '<text class="a" x="' + X(t) + '" y="' + (H + 15) + '" text-anchor="' + (i === 0 ? 'start' : i === n ? 'end' : 'middle') + '">' + hm(new Date(t * 60000)) + '</text>'; }
      o += '<svg viewBox="0 0 ' + W + ' ' + hh + '" height="' + hh + '" role="img" aria-label="' + T.lanes[l[0]] + '"><text class="h" x="' + (L - 38) + '" y="15">' + T.lanes[l[0]] + '</text><text class="v" x="' + (W - R) + '" y="15" text-anchor="end"><tspan class="tm">' + hm(new Date(c[0] * 60000)) + '</tspan><tspan dx="8" class="n">' + num(c[1], l[5]) + '</tspan><tspan dx="3">' + l[1] + '</tspan></text>' + g + '</svg>';
    });
    h.innerHTML = o;
  }

  /* ---------- 보고서 ---------- */
  var week = [];
  function report() {
    week = []; for (var i = 7; i >= 1; i--) { var d = new Date(Date.now() - i * 864e5), q = (noise(d.getDate() * 7 + d.getMonth(), 5) + 1) / 2, we = d.getDay() === 0 || d.getDay() === 6, h = we ? 11.5 + q * 2 : 22.6 + q * 1.3; week.push({ d: md(d), h: h, kwh: h * 21.4, v: h * 128.6, a: alarms.filter(function (a) { return a.on.toDateString() === d.toDateString(); }).length }); }
    var b = $('.ws-rt tbody'); b.textContent = '';
    var row = function (c, cl) { var r = document.createElement('tr'); if (cl) r.className = cl; c.forEach(function (x, i) { var t = document.createElement(i ? 'td' : 'th'); if (!i) t.scope = 'row'; t.textContent = x; r.appendChild(t); }); b.appendChild(r); };
    week.forEach(function (w) { row([w.d, num(w.h, 1), num(w.kwh, 0), num(w.v, 0), w.a]); });
    var S = function (k) { return week.reduce(function (a, w) { return a + Math.round(w[k] * (k === 'h' ? 10 : 1)) / (k === 'h' ? 10 : 1); }, 0); }; row([T.rp.sum, num(S('h'), 1), num(S('kwh'), 0), num(S('v'), 0), S('a')], 'sum');
    var m = 600; $('.ws-bars').innerHTML = '<p>' + T.rp.bar + '</p><div>' + week.map(function (w) { return '<span tabindex="0" aria-label="' + w.d + ' ' + num(w.kwh, 0) + ' kWh"><b>' + num(w.kwh, 0) + '</b><i style="height:' + (w.kwh / m * 100).toFixed(1) + '%"></i><small>' + w.d + '</small></span>'; }).join('') + '</div>';
  }
  function csv() {
    var l = [[T.rp.day, T.rp.hr, T.rp.kwh, T.rp.vol, T.rp.al].join(',')].concat(week.map(function (w) { return [w.d, w.h.toFixed(1), w.kwh.toFixed(0), w.v.toFixed(0), w.a].join(','); })), a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob(['\ufeff' + l.join('\r\n')], { type: 'text/csv;charset=utf-8' })); a.download = T.rp.file; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
  }

  /* ---------- 누르기 ---------- */
  function show(t, focus) {
    tab = t; hover = null; $$('[role=tab]').forEach(function (b) { var on = b.getAttribute('data-tab') === t; b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1; if (on && focus) b.focus(); });
    $$('.ws-pane').forEach(function (p) { p.hidden = p.id !== 'ws-p-' + t; }); if (t === 'trend') lanes(); if (t === 'alarm') alarmView();
  }
  root.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    if (b.dataset.tab) show(b.dataset.tab);
    else if (b.dataset.dev) { $('.ws-frame').setAttribute('data-dev', b.dataset.dev); $$('[data-dev][aria-pressed]').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); if (tab === 'trend') { lanes(); setTimeout(lanes, 380); } }
    else if (b.dataset.r) { range = +b.dataset.r; $$('[data-r]').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); lanes(); }
    else if (b.classList.contains('ws-ack')) ack();
    else if (b.classList.contains('ws-csv')) csv();
    else if (b.classList.contains('ws-go') && phase === 'idle') { phase = 'rise'; t0 = Date.now(); b.disabled = true; msg(T.going); if (tab === 'report') show('flow'); }
  });
  $('.ws-tabs').addEventListener('keydown', function (e) { var i = T.tabs.map(function (t) { return t[0]; }).indexOf(tab), d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); show(T.tabs[(i + d + 4) % 4][0], true); } });
  var ln = $('.ws-lanes');
  function at(x) { var r = ln.getBoundingClientRect(); hover = Math.min(1, Math.max(0, (x - r.left - 46) / (r.width - 60))); lanes(); }
  ln.addEventListener('pointermove', function (e) { at(e.clientX); }); ln.addEventListener('pointerdown', function (e) { at(e.clientX); });
  ln.addEventListener('pointerleave', function () { hover = null; lanes(); }); ln.addEventListener('blur', function () { hover = null; lanes(); });
  ln.addEventListener('keydown', function (e) { var d = { ArrowRight: .02, ArrowLeft: -.02 }[e.key]; if (d) { e.preventDefault(); hover = Math.min(1, Math.max(0, (hover === null ? 1 : hover) + d)); lanes(); } });
  if (window.ResizeObserver) new ResizeObserver(function () { if (tab === 'trend') lanes(); }).observe($('.ws-app'));

  /* 화면에 보일 때만 움직인다 */
  seed(); report(); alarmView(); tick();
  var seen = true, timer = setInterval(function () { if ((seen || phase !== 'idle') && !document.hidden) tick(); }, still ? 2000 : 700);
  if (window.IntersectionObserver) new IntersectionObserver(function (e) { seen = e[0].isIntersecting; root.classList.toggle('ws-off', !seen); }).observe(root);
})();
