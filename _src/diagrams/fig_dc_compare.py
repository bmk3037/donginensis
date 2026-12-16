"""설비 데이터 수집 페이지 — 「일반 센서 · Edge 게이트웨이 · 지능형 제어반」 데이터 흐름 비교 그림 (PC·모바일 두 장)

_src/seo/build_data_collection.py 가 불러 비교표 위(#dcflow)에 넣는다. 규칙은 README.md(로고색 주 색, 실선, 아이콘 칸).
2026.12.16 대표 검수 반영: 줄마다 「보내는 방식」, 아래 「불편 / 장점」 줄, 게이트웨이는 PLC에 물어서 읽어 감(점선 = 묻는 신호).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import ICON, icon, T, R, NAVY, BLUE, GRAY, LB, BG, ZONE, LINE

ICON.update({
    'sensor': '<circle cx="12" cy="12" r="3.2"/><path d="M7.5 7.5a6.4 6.4 0 0 0 0 9M16.5 7.5a6.4 6.4 0 0 1 0 9M4.6 4.6a10.5 10.5 0 0 0 0 14.8M19.4 4.6a10.5 10.5 0 0 1 0 14.8"/>',
    'gateway': '<rect x="3" y="10" width="18" height="10" rx="2"/><path d="M7 15h.01M11 15h.01M8 10V6M16 10V4"/><circle cx="16" cy="4" r="1"/>',
    'cloud': '<path d="M7 18h10a4 4 0 0 0 .5-7.97A6 6 0 0 0 6 9.5 4.3 4.3 0 0 0 7 18z"/>',
})
CON, CON_BG = '#C8372D', '#FDECEC'      # 불편
PRO, PRO_BG = '#1E8A43', '#E7F5EC'      # 장점
NOTE = '#3A4556'

D = {
    'ko': dict(
        title='데이터가 가는 길 비교',
        aria='일반 센서는 센서가 값을 업체 전용 플랫폼으로 따로 보내고, Edge 게이트웨이는 제어반 밖 게이트웨이가 PLC에 주기적으로 물어 값을 읽어 간 뒤 서버로 보내며, 지능형 제어반은 설비를 제어하는 PLC가 지령과 결과를 함께 서버로 직접 보냄',
        add='추가 장비', con='불편', pro='장점',
        rows=[
            dict(t='① 일반 센서', k='아는 것: 센서 값만', how='보내는 방식: 센서가 수신기로 보냄',
                 nodes=[('motor', '설비'), ('sensor', '센서 추가', 'add'), ('db', '수신기 · 전용 플랫폼')],
                 m_nodes=['설비', '센서 추가', '수신기 ·\n전용 플랫폼'],
                 up='센서가 보냄', down='수신기까지만',
                 note='값이 대부분 업체 플랫폼에 따로 쌓여 MES로 다시 옮겨야 함 · 지령을 몰라 이상인지 부하 탓인지 구분 어려움',
                 m_note=['값이 대부분 업체 플랫폼에 따로 쌓여', 'MES로 다시 옮겨야 함', '지령을 몰라 이상인지 부하 탓인지 구분 어려움']),
            dict(t='② Edge 게이트웨이', k='아는 것: 읽어 온 값', how='보내는 방식: 게이트웨이가 읽어 감(대부분)',
                 nodes=[('motor', '설비'), ('panel', '제어반 PLC'), ('gateway', '게이트웨이', 'add'), ('cloud', '서버')],
                 m_nodes=['설비', '제어반 PLC', '게이트웨이', '서버'],
                 poll='물어서 읽어 감', m_poll='읽어 감',
                 note='남이 짠 PLC 주소를 찾아 하나씩 연결 · 읽는 주기 사이 짧은 알람은 놓칠 수 있음 · 게이트웨이 PC 장애·보안 관리',
                 m_note=['남이 짠 PLC 주소를 찾아 하나씩 연결', '읽는 주기 사이 짧은 알람은 놓칠 수 있음', '게이트웨이 PC 장애·보안 관리']),
            dict(t='③ 지능형 제어반', k='아는 것: 지령 + 결과 함께', how='보내는 방식: 제어하는 PLC가 직접 보냄',
                 nodes=[('motor', '설비'), ('panel', '제어 + 데이터 한 번에', 'me'), ('cloud', '서버 직접')],
                 m_nodes=['설비', '제어 + 데이터\n한 번에', '서버 직접'],
                 up='PLC가 직접 보냄', down='MQTT·HTTPS', m_direct='직접',
                 note='지령과 결과가 같은 시각에 함께 기록 · 게이트웨이·수신기 없음 · 제어반 하나로 관리',
                 m_note=['지령과 결과가 같은 시각에 함께 기록', '게이트웨이·수신기 없음', '제어반 하나로 관리']),
        ],
    ),
    'en': dict(
        title='Data paths compared',
        aria='Add-on sensors send values to their own vendor platform; an edge gateway outside the panel polls the PLC at intervals and forwards what it reads to the server; in the Intelligent Control Panel the PLC that controls the equipment sends commands and results together straight to the server',
        add='extra device', con='Cons', pro='Pros',
        rows=[
            dict(t='① Add-on sensors', k='Knows: sensor values only', how='Sends: sensor → its receiver',
                 nodes=[('motor', 'Equipment'), ('sensor', 'Added sensor', 'add'), ('db', 'Receiver · platform')],
                 m_nodes=['Equipment', 'Added\nsensor', 'Receiver ·\nplatform'],
                 up='Sensor sends', down='to its receiver only',
                 note='Data mostly stays on a vendor platform and needs a second hop to the MES · faults look like load changes',
                 m_note=['Data mostly stays on a vendor platform', 'and needs a second hop to the MES', 'Faults look like load changes']),
            dict(t='② Edge gateway', k='Knows: values it reads', how='Sends: gateway polls the PLC (usually)',
                 nodes=[('motor', 'Equipment'), ('panel', 'Panel PLC'), ('gateway', 'Gateway', 'add'), ('cloud', 'Server')],
                 m_nodes=['Equipment', 'Panel PLC', 'Gateway', 'Server'],
                 poll='Polls and reads', m_poll='polls',
                 note='PLC addresses mapped one by one · short alarms between polls can be missed · gateway PC upkeep and security',
                 m_note=['PLC addresses mapped one by one', 'Short alarms between polls can be missed', 'Gateway PC upkeep and security']),
            dict(t='③ Intelligent panel', k='Knows: commands + results', how='Sends: the PLC pushes directly',
                 nodes=[('motor', 'Equipment'), ('panel', 'Control + data in one', 'me'), ('cloud', 'Server, direct')],
                 m_nodes=['Equipment', 'Control +\ndata in one', 'Server,\ndirect'],
                 up='PLC sends directly', down='MQTT·HTTPS', m_direct='',
                 note='Commands and results logged at the same moment · no gateway or receiver · one panel to manage',
                 m_note=['Commands and results logged together', 'No gateway or receiver', 'One panel to manage']),
        ],
    ),
}


def tw(s, fs):
    """글자 폭 어림(Pretendard 굵은 글씨): 칸 안 아이콘+글자를 가운데 맞출 때 씀"""
    w = 0
    for c in s:
        if '가' <= c <= '힣': w += .867
        elif c == ' ': w += .28
        elif c.isupper(): w += .66
        elif c.isdigit(): w += .58
        elif c.isalpha(): w += .55
        elif c in '·,.': w += .3
        else: w += .6
    return w * fs


def arrow(x1, x2, y, color=BLUE, flow=True, dash=None, sw=2):
    d = 1 if x2 > x1 else -1
    a = f'<path d="M{x1:g} {y:g}H{x2:g}" fill="none" stroke="{color}" stroke-width="{sw}"'
    a += f' stroke-dasharray="{dash}"' if dash else ''
    a += ' class="pt-flow"/>' if flow else '/>'
    return a + f'<path d="M{x2 - 8 * d:g} {y - 6:g}l{8 * d:g} 6{-8 * d:+g} 6" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round"/>'


def pc_node(x, y, w, h, ic, label, kind):
    if kind == 'me':
        fs, isz = 15, 26
        gx = x + (w - (isz + 6 + tw(label, fs))) / 2
        return (R(x, y, w, h, 12, BLUE, BLUE, 1.4) + icon(ic, round(gx, 1), y + (h - isz) / 2, isz, '#fff')
                + T(round(gx + isz + 6, 1), y + h / 2 + 5, fs, label, '#fff', 800, 'start'))
    fs, isz = 13.5, 24
    gx = x + (w - (isz + 8 + tw(label, fs))) / 2
    return (R(x, y, w, h, 12, '#fff', LINE, 1.4) + icon(ic, round(gx, 1), y + (h - isz) / 2, isz, GRAY if kind == 'add' else BLUE)
            + T(round(gx + isz + 8, 1), y + h / 2 + 5, fs, label, NAVY, 700, 'start'))


def fit(s, fs, maxw, minfs):
    while fs > minfs and tw(s, fs) > maxw: fs -= .5
    return fs


COLS = {0: [(270, 120), (515, 150), (790, 170)], 1: [(270, 120), (420, 122), (630, 135), (790, 170)], 2: [(270, 120), (430, 240), (790, 170)]}


def pc(L):
    o = []
    for r, row in enumerate(L['rows']):
        y0 = 8 + r * 142; me = r == 2
        o.append(R(10, y0, 980, 128, 14, LB if me else BG, BLUE if me else ZONE, 1.6 if me else 1.2))
        o.append(T(30, y0 + 38, 16, row['t'], BLUE if me else NAVY, 800, 'start'))
        o.append(T(30, y0 + 60, 12.5, row['k'], BLUE if me else GRAY, 700 if me else 600, 'start'))
        o.append(T(30, y0 + 80, 12.5, row['how'], BLUE if me else CON, 700, 'start'))
        ny, nh = y0 + 24, 50; cy = ny + nh / 2
        cols = COLS[r]
        for (ic, label, *kind), (x, w) in zip(row['nodes'], cols):
            kd = kind[0] if kind else None
            o.append(pc_node(x, ny, w, nh, ic, label, kd))
            if kd == 'add':
                o.append(T(x + w / 2, y0 + 18, 10.5, L['add'], GRAY, 700))
        if r == 0:
            o.append(arrow(392, 513, cy)); o.append(arrow(667, 788, cy))
            o.append(T(727, y0 + 40, 11, row['up'], BLUE, 700)); o.append(T(727, y0 + 69, 10.5, row['down'], GRAY, 600))
        elif r == 1:
            o.append(arrow(392, 418, cy))
            o.append(arrow(626, 546, cy - 7, GRAY, False, '4 3')); o.append(arrow(546, 626, cy + 7, BLUE, False))
            o.append(T(587, y0 + 18, 10.5, row['poll'], CON, 800))
            o.append(arrow(767, 788, cy))
        else:
            o.append(arrow(392, 428, cy - 7)); o.append(arrow(428, 392, cy + 7, BLUE, False))
            o.append(arrow(672, 788, cy))
            o.append(T(729, y0 + 40, 11.5, row['up'], BLUE, 800)); o.append(T(729, y0 + 69, 10.5, row['down'], GRAY, 600))
        tag, tc, tb = (L['pro'], PRO, PRO_BG) if me else (L['con'], CON, CON_BG)
        o.append(R(270, y0 + 92, 44, 22, 11, tb, None))
        o.append(T(292, y0 + 107, 11.5, tag, tc, 800))
        o.append(T(324, y0 + 107.5, fit(row['note'], 12.5, 655, 11), row['note'], NAVY if me else NOTE, 600, 'start'))
    return f'<svg class="sf-pc" viewBox="0 0 1000 430" role="img" aria-label="{L["aria"]}">' + ''.join(o) + '</svg>'


MCOLS = {0: [(20, 80), (130, 80), (240, 80)], 1: [(20, 62), (98, 62), (202, 62), (280, 40)], 2: [(20, 80), (130, 80), (240, 80)]}


def mob(L):
    o = []
    for r, row in enumerate(L['rows']):
        y0 = 6 + r * 224; me = r == 2
        o.append(R(6, y0, 328, 214, 14, LB if me else BG, BLUE if me else ZONE, 1.6 if me else 1.2))
        o.append(T(20, y0 + 26, 14, row['t'], BLUE if me else NAVY, 800, 'start'))
        o.append(T(20, y0 + 44, 11, row['k'], BLUE if me else GRAY, 600, 'start'))
        o.append(T(20, y0 + 61, 11, row['how'], BLUE if me else CON, 700, 'start'))
        ty = y0 + 74; lc = BLUE if me else NAVY
        for (ic, _l, *kind), (x, w), lab in zip(row['nodes'], MCOLS[r], row['m_nodes']):
            kd = kind[0] if kind else None
            fill = BLUE if kd == 'me' else '#fff'
            o.append(R(x, ty, w, 44, 10, fill, BLUE if kd == 'me' else LINE, 1.4))
            o.append(icon(ic, x + (w - 22) / 2, ty + 11, 22, '#fff' if kd == 'me' else (GRAY if kd == 'add' else BLUE)))
            ls = lab.split('\n')
            if len(ls) == 1: o.append(T(x + w / 2, y0 + 134, 10.5, ls[0], lc, 700))
            else:
                o.append(T(x + w / 2, y0 + 132, 10.5, ls[0], lc, 700)); o.append(T(x + w / 2, y0 + 144, 10.5, ls[1], lc, 700))
        cy = ty + 22
        if r == 0:
            o.append(arrow(102, 128, cy, flow=False)); o.append(arrow(212, 238, cy, flow=False))
        elif r == 1:
            o.append(arrow(84, 96, cy, flow=False))
            o.append(arrow(198, 164, cy - 6, GRAY, False, '3 3')); o.append(arrow(164, 198, cy + 6, BLUE, False))
            o.append(T(181, y0 + 116, 9.5, row['m_poll'], CON, 800))
            o.append(arrow(266, 278, cy, flow=False))
        else:
            o.append(arrow(102, 128, cy - 6, flow=False)); o.append(arrow(128, 102, cy + 6, flow=False))
            o.append(arrow(212, 238, cy, flow=False))
            if row['m_direct']: o.append(T(225, y0 + 116, 9.5, row['m_direct'], BLUE, 800))
        tag, tc, tb = (L['pro'], PRO, PRO_BG) if me else (L['con'], CON, CON_BG)
        o.append(R(20, y0 + 154, 40, 22, 11, tb, None))
        o.append(T(40, y0 + 169, 11.5, tag, tc, 800))
        for i, line in enumerate(row['m_note']):
            o.append(T(68, y0 + 169 + 17 * i, fit(line, 11, 258, 10), line, NAVY if me else NOTE, 600, 'start'))
    return f'<svg class="sf-m" viewBox="0 0 340 674" role="img" aria-label="{L["aria"]}">' + ''.join(o) + '</svg>'


def figure(lang):
    L = D[lang]
    return f'<div class="sfig rv" id="dcflow"><p class="sfig-t">{L["title"]}</p>{pc(L)}{mob(L)}</div>'
