// 가상 공장의 흐름 계산 (js/factory.js 전용). 화면과 떼어 두어 「조건 바꿔 보기」에서 한 시간을 미리 돌려 볼 때도 같은 식을 쓴다.
// 거리 s는 포장기 출구에서 잰 미터, 시간은 초. 모두 모의 값이며 실제 설비 자료가 아니다.
export const K = {
  PITCH: 0.72,                                   // 상자가 밀렸을 때의 간격
  VISION: 2.6, REJECT: 4.5, BELT: 5.8, PICK: 10.1, // 비전 검사, 불량 배출, CV-102 끝, 로봇이 집는 자리
  PALLET: 18, SWAP: 9,                           // 팔레트 한 장의 상자 수, 팔레트를 바꾸는 시간
  NG: 120,                                       // 몇 상자에 한 번 불량으로 볼지
  GRIP: 0.15, DROP: 0.74,                        // 로봇 한 동작에서 집는 때와 놓는 때
  WARN: 75, HIGH: 85,
};
export class Sim {
  constructor(rate = 10, cycle = 4) {
    Object.assign(this, { rate, cycle, line: [], id: 0, acc: 0.6, made: 0, checked: 0, ng: 0, done: 0, run: true, held: 0, t: 0, busy: 0, blocked: 0,
      robot: { on: false, t: 0, box: null, slot: 0 }, pallet: { n: 0, ready: true, swap: 0, no: 1 }, phase: 'idle', temp: 52, events: [] });
  }
  get speed() { return 0.16 + 0.016 * this.rate; }          // m/s
  get stopped() { return ['alarm', 'recover', 'ready'].includes(this.phase); }
  fault() { if (this.phase === 'idle') this.phase = 'rise'; }
  ack() { if (this.phase === 'alarm') this.phase = 'recover'; }
  restart() { if (this.phase === 'ready') { this.phase = 'idle'; return true; } return false; }
  step(dt) {
    const L = this.line, v = this.speed * dt, r = this.robot, p = this.pallet;
    this.t += dt; this.events.length = 0;
    // 이상 상황: 온도 상승 → 상한 초과(컨베이어 정지) → 알람 확인 → 온도 정상 → 사람이 「다시 운전」을 눌러야 돈다
    if (this.phase === 'rise') { this.temp += 4.2 * dt; if (this.temp >= K.HIGH) { this.phase = 'alarm'; this.events.push('alarm'); } }
    else if (this.phase === 'alarm') this.temp = Math.min(88.6, this.temp + 0.9 * dt);
    else if (this.phase === 'recover') { this.temp -= 5 * dt; if (this.temp <= 56) { this.phase = 'ready'; this.events.push('ready2'); } }
    else this.temp += (52 - this.temp) * Math.min(1, dt);
    // CV-103: 앞이 비면 나아가고, 막히면 간격을 두고 선다
    let lim = K.PICK, i = 0;
    for (; i < L.length && L[i].s >= K.BELT; i++) { const c = L[i]; c.s = Math.max(c.s, Math.min(c.s + v, lim)); lim = c.s - K.PITCH; }
    // CV-102: 벨트라서 맨 앞 상자가 막히면 벨트 전체가 선다
    const lead = L[i]; this.run = !this.stopped && !(lead && lead.s + v > lim);
    if (this.run) for (let j = i; j < L.length; j++) {
      const c = L[j], o = c.s; c.s += v;
      if (o < K.VISION && c.s >= K.VISION) { this.checked++; c.ok = c.id % K.NG !== 31; c.seen = this.t; if (!c.ok) this.ng++; this.events.push('seen'); }
      if (!c.ok && c.seen && c.s >= K.REJECT) { c.out = true; this.events.push('reject'); this.out = c; }
    }
    if (this.out) { this.line = L.filter(c => c !== this.out); this.out = null; }
    // 포장기: 정한 속도로 상자를 내보낸다. 벨트가 서면 함께 기다린다
    const last = this.line[this.line.length - 1], room = !last || last.s >= K.PITCH;
    if (this.run) this.acc = Math.min(1, this.acc + this.rate / 60 * dt);
    if (this.acc >= 1 && room && this.run) { this.acc -= 1; this.line.push({ id: ++this.id, s: 0, ok: true, seen: 0 }); this.made++; }
    this.held = this.run ? Math.max(0, this.held - dt * 2) : Math.min(3, this.held + dt); if (!this.run) this.blocked += dt;
    // 적재 로봇
    const first = this.line[0];
    if (!r.on && p.ready && first && first.s >= K.PICK - 1e-3) Object.assign(r, { on: true, t: 0, box: null, slot: p.n });
    if (r.on) {
      const o = r.t; r.t += dt / this.cycle; this.busy += dt;
      if (o < K.GRIP && r.t >= K.GRIP) r.box = this.line.shift();
      if (o < K.DROP && r.t >= K.DROP) { r.box = null; p.n++; this.done++; this.events.push('placed'); }
      if (r.t >= 1 - 1e-6) { r.on = false; r.t = 0; if (p.n >= K.PALLET) { p.ready = false; p.swap = 0; this.events.push('full'); } }
    }
    if (!p.ready) { p.swap += dt; if (p.swap >= K.SWAP - 1e-6) { p.ready = true; p.n = 0; p.no++; this.events.push('ready'); } }
  }
  get queue() { let n = 0; for (const c of this.line) if (c.s >= K.BELT) n++; return n; }
}
// 조건 하나를 정해 10분 돌린 뒤 한 시간을 잰다
export function preview(rate, cycle) {
  const s = new Sim(rate, cycle), dt = 0.05;
  for (let i = 0; i < 12000; i++) s.step(dt);
  const a = [s.done, s.busy, s.blocked];
  for (let i = 0; i < 72000; i++) s.step(dt);
  const block = (s.blocked - a[2]) / 3600;
  return { boxes: s.done - a[0], util: (s.busy - a[1]) / 36, block: block * 100, neck: block > 0.02 };
}
