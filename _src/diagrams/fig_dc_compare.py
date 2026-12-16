"""설비 데이터 수집 페이지 — 「일반 센서 · Edge 게이트웨이 · 지능형 제어반」 데이터 흐름 비교 그림 (PC·모바일 두 장)

_src/seo/build_data_collection.py 가 불러 비교표 위(#dcflow)에 넣는다. 규칙은 README.md(로고색 주 색, 실선, 아이콘 칸).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import ICON, icon, T, R, NAVY, BLUE, GRAY, LB, BG, SUBW, ZONE, arrow_h, arrow_v

ICON.update({
    'sensor': '<circle cx="12" cy="12" r="3.2"/><path d="M7.5 7.5a6.4 6.4 0 0 0 0 9M16.5 7.5a6.4 6.4 0 0 1 0 9M4.6 4.6a10.5 10.5 0 0 0 0 14.8M19.4 4.6a10.5 10.5 0 0 1 0 14.8"/>',
    'gateway': '<rect x="3" y="10" width="18" height="10" rx="2"/><path d="M7 15h.01M11 15h.01M8 10V6M16 10V4"/><circle cx="16" cy="4" r="1"/>',
    'cloud': '<path d="M7 18h10a4 4 0 0 0 .5-7.97A6 6 0 0 0 6 9.5 4.3 4.3 0 0 0 7 18z"/>',
})

D = {
    'ko': dict(
        title='데이터가 가는 길 비교',
        aria='일반 센서는 센서 값만 수신기로 보내고, Edge 게이트웨이는 제어반 밖 게이트웨이가 읽어 서버로 보내며, 지능형 제어반은 설비를 제어하는 PLC가 지령과 결과를 함께 서버로 직접 보냄',
        rows=[
            dict(t='① 일반 센서', k='아는 것: 센서 값만', nodes=[('motor', '설비'), ('sensor', '센서 추가', 'add'), ('db', '수신기 · 전용 플랫폼')]),
            dict(t='② Edge 게이트웨이', k='아는 것: 읽어 온 값', nodes=[('motor', '설비'), ('panel', '제어반 PLC'), ('gateway', '게이트웨이 추가', 'add'), ('cloud', '서버')]),
            dict(t='③ 지능형 제어반', k='아는 것: 지령 + 결과 함께', nodes=[('motor', '설비'), ('panel', '제어 + 데이터 한 번에', 'me'), ('cloud', '서버 직접')]),
        ],
        add='추가 장비', ctrl='제어', data='데이터', direct='MQTT·HTTPS 직접',
    ),
    'en': dict(
        title='Data paths compared',
        aria='Add-on sensors send only sensor values to a receiver; an edge gateway outside the panel reads values and forwards them to the server; the Intelligent Control Panel PLC that controls the equipment sends commands and results together straight to the server',
        rows=[
            dict(t='① Add-on sensors', k='Knows: sensor values only', nodes=[('motor', 'Equipment'), ('sensor', 'Added sensor', 'add'), ('db', 'Receiver · platform')]),
            dict(t='② Edge gateway', k='Knows: values it reads', nodes=[('motor', 'Equipment'), ('panel', 'Panel PLC'), ('gateway', 'Gateway', 'add'), ('cloud', 'Server')]),
            dict(t='③ Intelligent panel', k='Knows: commands + results', nodes=[('motor', 'Equipment'), ('panel', 'Control + data in one', 'me'), ('cloud', 'Server, direct')]),
        ],
        add='extra device', ctrl='control', data='data', direct='MQTT/HTTPS direct',
    ),
}

# PC 열 위치: 노드 시작 x, 폭
COLS = {3: [(270, 120), (430, 240), (790, 170)], 4: [(270, 120), (430, 140), (610, 140), (790, 170)]}


def node(x, y, w, h, ic, label, kind=None):
    if kind == 'me':
        o = R(x, y, w, h, 12, BLUE, BLUE) + icon(ic, x + 16, y + h / 2 - 13, 26, '#fff') + T(x + 52, y + h / 2 + 5, 15, label, '#fff', 800, 'start')
    else:
        o = R(x, y, w, h, 12, '#fff', '#C9D3E0' if kind != 'add' else '#E8A33D', 1.4) + icon(ic, x + 14, y + h / 2 - 12, 24, BLUE if kind != 'add' else '#B26B00')
        o += T(x + 46, y + h / 2 + 5, 13.5, label, NAVY, 700, 'start')
    return o


def pc(L):
    o = []; y = 12; rh = 84; gap = 14
    for r in L['rows']:
        me = r['t'].startswith('③')
        o.append(R(10, y, 980, rh, 14, LB if me else BG, BLUE if me else ZONE, 1.6 if me else 1.2))
        o.append(T(30, y + 36, 16, r['t'], BLUE if me else NAVY, 800, 'start'))
        o.append(T(30, y + 58, 12.5, r['k'], BLUE if me else GRAY, 700 if me else 600, 'start'))
        cols = COLS[len(r['nodes'])]; ny, nh = y + 14, rh - 28
        for k, ((ic, label, *kind), (x, w)) in enumerate(zip(r['nodes'], cols)):
            kd = kind[0] if kind else None
            o.append(node(x, ny, w, nh, ic, label, kd))
            if kd == 'add':
                o.append(T(x + w / 2, ny - 3, 10.5, L['add'], '#B26B00', 700))
            if k < len(cols) - 1:
                nx = cols[k + 1][0]
                if me and k == 0:   # 설비 ⇄ 제어반: 제어(←)와 데이터(→)를 함께
                    o.append(arrow_h(x + w + 2, nx - 2, ny + nh / 2 - 8, BLUE))
                    o.append(arrow_h(nx - 2, x + w + 2, ny + nh / 2 + 8, BLUE, flow=False))
                else:
                    o.append(arrow_h(x + w + 2, nx - 2, ny + nh / 2, BLUE))
                if me and k == 1:
                    o.append(T((x + w + nx) / 2, ny + nh / 2 - 9, 11, L['direct'], BLUE, 700))
        y += rh + gap
    return f'<svg class="sf-pc" viewBox="0 0 1000 {y - gap + 12}" role="img" aria-label="{L["aria"]}">' + ''.join(o) + '</svg>'


def mob(L):
    o = []; y = 6
    for r in L['rows']:
        me = r['t'].startswith('③'); n = len(r['nodes']); h = 132
        o.append(R(6, y, 328, h, 14, LB if me else BG, BLUE if me else ZONE, 1.6 if me else 1.2))
        o.append(T(20, y + 26, 14, r['t'], BLUE if me else NAVY, 800, 'start'))
        o.append(T(20, y + 44, 11, r['k'], BLUE if me else GRAY, 700 if me else 600, 'start'))
        gapx = 14; tw = (300 - (n - 1) * gapx) / n; ty = y + 56
        for k, (ic, label, *kind) in enumerate(r['nodes']):
            kd = kind[0] if kind else None; x = 20 + k * (tw + gapx)
            fill, stroke = (BLUE, BLUE) if kd == 'me' else ('#fff', '#E8A33D' if kd == 'add' else '#C9D3E0')
            o.append(R(x, ty, tw, 46, 10, fill, stroke, 1.4))
            o.append(icon(ic, x + tw / 2 - 11, ty + 12, 22, '#fff' if kd == 'me' else ('#B26B00' if kd == 'add' else BLUE)))
            words = label.split(' ')
            if len(label) > 9 and len(words) > 1:
                half = (len(words) + 1) // 2
                o.append(T(x + tw / 2, ty + 60, 10, ' '.join(words[:half]), BLUE if me else NAVY, 700))
                o.append(T(x + tw / 2, ty + 72, 10, ' '.join(words[half:]), BLUE if me else NAVY, 700))
            else:
                o.append(T(x + tw / 2, ty + 62, 10.5, label, BLUE if me else NAVY, 700))
            if k < n - 1:
                o.append(arrow_h(x + tw + 1, x + tw + gapx - 1, ty + 23, BLUE, flow=False))
        y += h + 10
    return f'<svg class="sf-m" viewBox="0 0 340 {y - 4}" role="img" aria-label="{L["aria"]}">' + ''.join(o) + '</svg>'


def figure(lang):
    L = D[lang]
    return f'<div class="sfig rv" id="dcflow"><p class="sfig-t">{L["title"]}</p>{pc(L)}{mob(L)}</div>'
