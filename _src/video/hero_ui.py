"""첫 화면 영상에 합성할 화면 그림 — HMI 운전 화면, 사무실 모니터(설비 운전 현황) 화면.
시각 t(초, 장면 안에서)를 받아 그 순간의 화면을 PIL 이미지로 돌려준다.
"""
import math
from PIL import Image, ImageDraw, ImageFont

FONT = 'C:/Windows/Fonts/NotoSansKR-VF.ttf'
_fc = {}


def F(size, w='Regular'):
    k = (size, w)
    if k not in _fc:
        f = ImageFont.truetype(FONT, size)
        f.set_variation_by_name(w)
        _fc[k] = f
    return _fc[k]


def ease(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def noise(t, seed):
    """부드러운 흔들림(여러 사인 합)."""
    return (math.sin(t * 1.3 + seed) * .5 + math.sin(t * 2.9 + seed * 1.7) * .3 + math.sin(t * 6.1 + seed * .3) * .2)


GREEN, RED, GREY, NAVY = (34, 170, 90), (215, 60, 50), (150, 158, 168), (16, 42, 84)


# ───────────────────────── HMI 운전 화면 (800×480, 슈나이더 HMI 느낌의 밝은 회색 계통도)
def hmi(t, press=1.0, S=2, state=None):
    """press 시각에 '운전' 버튼이 눌리고 펌프가 돈다. state='run'이면 처음부터 운전 중."""
    W, H = 800 * S, 480 * S
    im = Image.new('RGB', (W, H), (226, 230, 234))
    d = ImageDraw.Draw(im)
    s = lambda v: int(v * S)
    run = 1.0 if state == 'run' else ease((t - press - .15) / .35)
    on = run > .5
    # 위 제목줄
    d.rectangle([0, 0, W, s(44)], fill=NAVY)
    d.text((s(16), s(8)), '펌프실 · P-101 급수 펌프', font=F(s(20), 'Medium'), fill='white')
    d.text((W - s(16), s(10)), '운전 화면', font=F(s(17)), fill=(190, 205, 225), anchor='ra')
    # 계통도: 탱크 → 펌프 → 밸브 → 배관
    pipe = (110, 118, 128)
    flow = (60, 140, 210)
    y = s(250)
    d.rectangle([s(40), s(120), s(150), s(330)], outline=(80, 88, 98), width=s(3), fill=(235, 238, 241))
    lvl = s(330) - int(s(150) * (0.72 - 0.05 * run * min(1, max(0, t - press) / 6)))
    d.rectangle([s(43), lvl, s(147), s(327)], fill=(150, 195, 235))
    d.text((s(95), s(95)), '저수조', font=F(s(16), 'Medium'), fill=(50, 58, 68), anchor='mm')
    for x0, x1 in [(150, 300), (380, 520), (560, 760)]:
        d.rectangle([s(x0), y - s(7), s(x1), y + s(7)], fill=flow if on else pipe)
    if on:   # 흐름 표시(움직이는 점선)
        ph = (t * 90) % 30
        for x0, x1 in [(150, 300), (380, 520), (560, 760)]:
            xx = x0 + ph
            while xx < x1 - 8:
                d.rectangle([s(xx), y - s(2), s(xx + 12), y + s(2)], fill=(210, 235, 255))
                xx += 30
    # 펌프(원 + 회전 날개)
    cx, cy, r = s(340), y, s(40)
    pc = tuple(int(GREY[i] + (GREEN[i] - GREY[i]) * run) for i in range(3))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=pc, outline=(60, 66, 74), width=s(3))
    ang = (t - press) * 9 * run if on else 0
    for k in range(3):
        a = ang + k * 2.094
        d.line([cx, cy, cx + int(math.cos(a) * r * .75), cy + int(math.sin(a) * r * .75)], fill='white', width=s(5))
    d.text((cx, cy + s(56)), 'P-101', font=F(s(16), 'Medium'), fill=(50, 58, 68), anchor='mm')
    # 밸브
    vx = s(540)
    vc = GREEN if on else GREY
    d.polygon([(vx - s(20), y - s(16)), (vx + s(20), y + s(16)), (vx + s(20), y - s(16)), (vx - s(20), y + s(16))], fill=vc, outline=(60, 66, 74))
    # 오른쪽 값 표
    amp = 42.3 + noise(t, 1) * .6 if on else 0.0
    bar = 3.2 + noise(t, 2) * .05 if on else 0.0
    amp *= ease((t - press - .2) / 1.2) if state != 'run' else 1
    bar *= ease((t - press - .4) / 1.5) if state != 'run' else 1
    bx = s(600)
    for i, (k, v, u) in enumerate([('전류', f'{amp:4.1f}', 'A'), ('토출 압력', f'{bar:3.1f}', 'bar')]):
        yy = s(80 + i * 66)
        d.rounded_rectangle([bx, yy, s(780), yy + s(56)], s(6), fill='white', outline=(190, 196, 204))
        d.text((bx + s(10), yy + s(6)), k, font=F(s(14)), fill=(90, 98, 108))
        d.text((s(770), yy + s(50)), u, font=F(s(15)), fill=(90, 98, 108), anchor='rs')
        d.text((s(740), yy + s(52)), v, font=F(s(28), 'Bold'), fill=(20, 26, 34), anchor='rs')
    # 상태 표시
    st = '운전 중' if on else '정지'
    d.rounded_rectangle([s(270), s(322), s(410), s(356)], s(17), fill=GREEN if on else (200, 204, 210))
    d.text((s(340), s(339)), st, font=F(s(18), 'Bold'), fill='white' if on else (70, 76, 84), anchor='mm')
    # 아래 버튼: 정지 / 운전  (운전 버튼은 오른쪽 아래 — 손가락이 누르는 자리)
    pr = 1.0 if state == 'run' else (1.0 if press - .05 <= t <= press + .35 else 0.0)
    d.rounded_rectangle([s(410), s(368), s(545), s(452)], s(8), fill=(200, 70, 60), outline=(150, 40, 35), width=s(2))
    d.text((s(477), s(410)), '정지', font=F(s(22), 'Bold'), fill='white', anchor='mm')
    gb = (24, 130, 66) if pr else (34, 160, 84)
    d.rounded_rectangle([s(560), s(368), s(720), s(452)], s(8), fill=gb, outline=(18, 100, 50), width=s(2) + (s(3) if pr else 0))
    d.text((s(640), s(410)), '운전', font=F(s(22), 'Bold'), fill='white', anchor='mm')
    d.text((s(20), s(440)), '자동 · 원격 허용', font=F(s(14)), fill=(90, 98, 108))
    return im.resize((800, 480), Image.LANCZOS) if S != 1 else im


# ───────────────────────── 사무실 모니터: 설비 운전 현황 (1600×900)
SITES = [('1공장 펌프실', '급수 펌프 P-101', 1), ('1공장 압축기실', '공기압축기 C-2', 1),
         ('선박 기관실', '평형수 처리장치', 1), ('2공장 송풍동', '송풍기 F-3', 0)]


def series(t, k, n=120, span=600.0):
    """지난 span초 값 n개. 화면이 열려 있는 동안 오른쪽으로 계속 흘러간다."""
    base = {0: 42.0, 1: 51.5, 2: 1.9}[k]
    amp = {0: 1.6, 1: .9, 2: .35}[k]
    out = []
    for i in range(n):
        tt = t * 8 + i * span / n
        v = base + amp * (math.sin(tt * .021 + k) * .6 + math.sin(tt * .067 + k * 2) * .3 + math.sin(tt * .19 + k * 3) * .1)
        out.append(v)
    return out


def dash(t, S=1):
    W, H = 1600 * S, 900 * S
    s = lambda v: int(v * S)
    im = Image.new('RGB', (W, H), (240, 243, 247))
    d = ImageDraw.Draw(im)
    # 윗줄
    d.rectangle([0, 0, W, s(64)], fill=NAVY)
    d.text((s(28), s(14)), '설비 운전 현황', font=F(s(28), 'Bold'), fill='white')
    sec = int(t)
    d.text((W - s(28), s(18)), f'14:32:{7 + sec:02d}', font=F(s(24), 'Medium'), fill=(200, 215, 235), anchor='ra')
    d.text((W - s(150), s(20)), '실시간', font=F(s(20)), fill=(200, 215, 235), anchor='ra')
    d.ellipse([W - s(232), s(26), W - s(218), s(40)], fill=(60, 210, 120))
    # 왼쪽 현장 목록
    d.rectangle([0, s(64), s(400), H], fill='white')
    d.text((s(28), s(90)), '연결된 제어반 4', font=F(s(22), 'Medium'), fill=(70, 80, 95))
    for i, (a, b, r) in enumerate(SITES):
        y = s(140 + i * 112)
        sel = i == 0
        d.rounded_rectangle([s(18), y, s(382), y + s(96)], s(10), fill=(232, 240, 252) if sel else (248, 249, 251),
                            outline=(120, 160, 220) if sel else (225, 229, 235), width=s(2))
        d.text((s(40), y + s(14)), a, font=F(s(20)), fill=(100, 110, 125))
        d.text((s(40), y + s(46)), b, font=F(s(26), 'Bold'), fill=(25, 32, 45))
        c = GREEN if r else (170, 175, 185)
        d.ellipse([s(300), y + s(38), s(318), y + s(56)], fill=c)
        d.text((s(326), y + s(34)), '운전' if r else '정지', font=F(s(20), 'Medium'), fill=c)
    # 오른쪽 위: 선택한 설비 값 카드 4개
    x0 = s(430)
    d.text((x0, s(84)), '1공장 펌프실 · 급수 펌프 P-101', font=F(s(30), 'Bold'), fill=(25, 32, 45))
    d.rounded_rectangle([s(1290), s(86), s(1572), s(124)], s(19), fill=(226, 245, 233))
    d.text((s(1431), s(105)), '기준 이내 · 정상', font=F(s(20), 'Medium'), fill=(20, 130, 70), anchor='mm')
    vals = series(t, 0)[-1], series(t, 1)[-1], series(t, 2)[-1]
    cards = [('전류', f'{vals[0]:.1f}', 'A'), ('모터 온도', f'{vals[1]:.1f}', '℃'), ('진동', f'{vals[2]:.2f}', 'mm/s'), ('운전 시간', f'{1283 + sec // 60:,}', 'h')]
    cw = s(270)
    for i, (k, v, u) in enumerate(cards):
        cx = x0 + i * (cw + s(16))
        d.rounded_rectangle([cx, s(144), cx + cw, s(274)], s(12), fill='white', outline=(222, 227, 234))
        d.text((cx + s(20), s(160)), k, font=F(s(22)), fill=(100, 110, 125))
        d.text((cx + s(20), s(260)), v, font=F(s(52), 'Bold'), fill=(20, 26, 36), anchor='ls')
        vw = d.textlength(v, font=F(s(52), 'Bold'))
        d.text((cx + s(28) + vw, s(256)), u, font=F(s(22)), fill=(100, 110, 125), anchor='ls')
    # 추세 그래프
    gx0, gy0, gx1, gy1 = x0, s(296), s(1572), s(866)
    d.rounded_rectangle([gx0, gy0, gx1, gy1], s(12), fill='white', outline=(222, 227, 234))
    d.text((gx0 + s(22), gy0 + s(16)), '최근 10분 추세', font=F(s(22), 'Medium'), fill=(60, 70, 85))
    cols = [(40, 110, 220), (230, 120, 40), (30, 160, 120)]
    names = ['전류', '모터 온도', '진동']
    lx = gx1 - s(22)
    for i in reversed(range(3)):
        tw = d.textlength(names[i], font=F(s(20)))
        lx -= tw
        d.text((lx, gy0 + s(18)), names[i], font=F(s(20)), fill=(90, 100, 115))
        d.rectangle([lx - s(30), gy0 + s(30), lx - s(8), gy0 + s(34)], fill=cols[i])
        lx -= s(52)
    px0, py0, px1, py1 = gx0 + s(30), gy0 + s(70), gx1 - s(30), gy1 - s(40)
    for j in range(5):   # 가로 눈금선
        yy = py0 + (py1 - py0) * j // 4
        d.line([px0, yy, px1, yy], fill=(236, 239, 243), width=s(2))
    # 기준선(진동 경보 기준)
    bands = [(py0, py0 + (py1 - py0) // 3), (py0 + (py1 - py0) // 3, py0 + 2 * (py1 - py0) // 3), (py0 + 2 * (py1 - py0) // 3, py1)]
    rng = [(38, 46), (49, 54), (1.2, 2.6)]
    for i in range(3):
        sv = series(t, i)
        a, b = bands[i]
        lo, hi = rng[i]
        pts = []
        for n, v in enumerate(sv):
            x = px0 + (px1 - px0) * n / (len(sv) - 1)
            yy = b - s(14) - (b - a - s(28)) * (v - lo) / (hi - lo)
            pts.append((x, yy))
        d.line(pts, fill=cols[i], width=s(4), joint='curve')
        d.ellipse([pts[-1][0] - s(7), pts[-1][1] - s(7), pts[-1][0] + s(7), pts[-1][1] + s(7)], fill=cols[i])
    d.text((px0, gy1 - s(14)), '10분 전', font=F(s(18)), fill=(140, 148, 160), anchor='ls')
    d.text((px1, gy1 - s(14)), '지금', font=F(s(18)), fill=(140, 148, 160), anchor='rs')
    return im


if __name__ == '__main__':
    import os
    os.makedirs('ui_test', exist_ok=True)
    for t in (0.5, 1.2, 2.5):
        hmi(t).save(f'ui_test/hmi_{t}.png')
    dash(0).save('ui_test/dash_0.png')
    dash(2.5).save('ui_test/dash_2.5.png')
