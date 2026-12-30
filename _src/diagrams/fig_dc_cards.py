"""설비 데이터 수집 페이지(equipment-data-collection.html)의 삽화 카드 3장 (360×190, 다른 상세페이지 pt-card와 같은 그림체)

이 파일은 _src/seo/build_data_collection.py 가 불러 쓴다(페이지 전체를 만들 때 같이 그려짐).
"""
BLUE, INK, LINE, LB, RED, GRAY = '#1857A5', '#111B2E', '#C9D3E0', '#EAF1FA', '#E83E30', '#5A6577'


def T(x, y, s, t, fill=INK, w=700, a='middle'):
    return f'<text x="{x}" y="{y}" font-size="{s}" font-weight="{w}" fill="{fill}" text-anchor="{a}">{t}</text>'


def panel(x, y, w=56, h=96):
    """잉크 윤곽선 제어반 + 화면·램프 (다른 카드와 같은 모양)"""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{x + 9}" y="{y + 11}" width="{w - 18}" height="19" rx="2" fill="{BLUE}"/>'
            f'<path d="M{x + 13} {y + 25} l7 -5 l7 4 l9 -7 l7 4" fill="none" stroke="#7FB3F5" stroke-width="1.5"/>'
            f'<circle cx="{x + w / 2 - 10}" cy="{y + 42}" r="3.6" fill="#1B7A36"/><circle cx="{x + w / 2}" cy="{y + 42}" r="3.6" fill="{RED}"/><circle cx="{x + w / 2 + 10}" cy="{y + 42}" r="3.6" fill="#E8A33D"/>'
            + ''.join(f'<line x1="{x + 14}" y1="{y + 56 + 8 * i}" x2="{x + w - 14}" y2="{y + 56 + 8 * i}" stroke="{LINE}" stroke-width="2"/>' for i in range(4)))


def arrow(x1, y, x2, flow=True):
    d = 1 if x2 > x1 else -1
    cls = ' class="pt-flow"' if flow else ''
    return (f'<path{cls} d="M{x1} {y} H{x2}" fill="none" stroke="{BLUE}" stroke-width="1.8"/>'
            f'<path d="M{x2 - 6 * d} {y - 5} l{6 * d} 5 l{-6 * d} 5" fill="none" stroke="{BLUE}" stroke-width="1.8" stroke-linejoin="round"/>')


def card_methods(L):
    """수집 방식 5종 → 지능형 제어반 하나"""
    names = ['Modbus', 'EtherNet/IP', 'EtherCAT', L['hw'], 'Socket']
    o = []
    for i, n in enumerate(names):
        y = 22 + i * 30
        o.append(f'<rect x="14" y="{y}" width="112" height="22" rx="11" fill="{LB}" stroke="{BLUE}" stroke-width="1.2"/>' + T(70, y + 15, 11, n, BLUE))
        o.append(f'<path class="pt-flow" d="M126 {y + 11} C160 {y + 11} 160 95 196 95" fill="none" stroke="{BLUE}" stroke-width="1.5"/>')
    o.append(f'<path d="M190 90 l6 5 l-6 5" fill="none" stroke="{BLUE}" stroke-width="1.8" stroke-linejoin="round"/>')
    o.append(panel(202, 44, 64, 104))
    o.append(T(234, 166, 12, L['panel']))
    o.append(T(306, 90, 11, L['one1'], BLUE) + T(306, 105, 11, L['one2'], BLUE))
    return ''.join(o)


def card_buffer(L):
    """통신이 끊겨도 제어반에 보관 → 복구되면 다시 보냄"""
    o = [panel(20, 40, 60, 100), T(50, 160, 12, L['panel'])]
    # 보관 표시(쌓인 기록) — 제어반 옆
    o.append(''.join(f'<rect x="90" y="{88 - 10 * i}" width="34" height="8" rx="2" fill="{BLUE}" opacity="{0.45 + 0.18 * i}"/>' for i in range(4)))
    o.append(T(107, 110, 10.5, L['kept'][0], GRAY, 600) + T(107, 123, 10.5, L['kept'][1], GRAY, 600))
    # 위: 끊긴 선 / 아래: 복구되면 다시 보냄
    o.append(f'<path d="M136 58 H226" fill="none" stroke="{LINE}" stroke-width="2" stroke-dasharray="4 4"/>')
    o.append(f'<circle cx="181" cy="58" r="9" fill="#fff" stroke="{RED}" stroke-width="2"/><path d="M177 54 l8 8 M185 54 l-8 8" stroke="{RED}" stroke-width="2"/>')
    o.append(T(181, 40, 10.5, L['cut'], RED, 700))
    o.append(arrow(136, 128, 226))
    o.append(T(181, 148, 10.5, L['resend'], BLUE, 700))
    # 서버
    o.append(f'<ellipse cx="278" cy="58" rx="38" ry="10" fill="#fff" stroke="{BLUE}" stroke-width="2"/>'
             f'<path d="M240 58 V122 C240 138 316 138 316 122 V58" fill="#fff" stroke="{BLUE}" stroke-width="2"/>'
             f'<path d="M240 80 C240 94 316 94 316 80 M240 102 C240 116 316 116 316 102" fill="none" stroke="{BLUE}" stroke-width="2"/>')
    o.append(T(278, 160, 12, L['server']))
    return ''.join(o)


def card_secure(L):
    """MQTT·HTTPS(TLS) → DataHub → MES·ERP"""
    o = [panel(16, 46, 56, 96), T(44, 162, 12 if len(L['panel']) < 10 else 10.5, L['panel'])]
    o.append(arrow(74, 94, 128))
    o.append(f'<circle cx="101" cy="94" r="12" fill="#fff" stroke="{BLUE}" stroke-width="2"/><path d="M97 93 v-3 a4 4 0 0 1 8 0 v3" fill="none" stroke="{INK}" stroke-width="1.8"/><rect x="95" y="93" width="12" height="8" rx="1.5" fill="{INK}"/>')
    o.append(T(101, 121, 10, 'MQTT', GRAY, 700) + T(101, 133, 10, 'HTTPS', GRAY, 700) + T(101, 146, 10, 'TLS', BLUE, 700))
    o.append(f'<rect x="132" y="66" width="86" height="56" rx="8" fill="{BLUE}"/>' + T(175, 92, 12.5, 'DataHub', '#fff', 800) + T(175, 108, 10, L['store'], '#E1ECFA', 600))
    o.append(arrow(220, 78, 250) + arrow(220, 110, 250))
    o.append(f'<rect x="254" y="56" width="92" height="40" rx="8" fill="#fff" stroke="{BLUE}" stroke-width="1.6"/>' + T(300, 81, 11.5, 'MES · ERP', BLUE, 800))
    o.append(f'<rect x="254" y="100" width="92" height="40" rx="8" fill="#fff" stroke="{BLUE}" stroke-width="1.6"/>' + T(300, 125, 11, L['dash'], BLUE, 800))
    o.append(T(300, 160, 10.5, L['api'], GRAY, 600))
    return ''.join(o)


LBL = {
    'ko': dict(hw='하드와이어', panel='지능형 제어반', one1='제어반 하나로', one2='모두 받음', kept=('제어반에', '보관'), cut='통신 끊김', resend='복구되면 재전송',
               server='서버', store='표준화 · 저장', dash='대시보드 · AI', api='API로 전달'),
    'en': dict(hw='Hard-wired', panel='Intelligent panel', one1='One panel', one2='reads them all', kept=('Kept in', 'panel'), cut='Link lost', resend='Resent on recovery',
               server='Server', store='Stored', dash='Dashboard · AI', api='Delivered via API'),
}

TEXT = {
    'ko': [('01 · ANY SIGNAL', '설비가 달라도 하나로', '수집 방식 5종(Modbus·EtherNet/IP·EtherCAT·하드와이어·Socket)으로 설비마다 다른 신호를 지능형 제어반 하나가 받습니다.', card_methods),
           ('02 · NO GAPS', '끊겨도 빠지지 않는 기록', '통신이 끊긴 동안의 측정값은 제어반에 보관했다가, 연결이 돌아오면 자동으로 다시 보냅니다.', card_buffer),
           ('03 · SECURE', '암호화해서 MES까지', 'MQTT·HTTPS를 TLS로 암호화해 DataHub에 표준 구조로 저장하고, API로 MES·ERP·AI에 전달합니다.', card_secure)],
    'en': [('01 · ANY SIGNAL', 'Different machines, one panel', 'Five collection methods (Modbus, EtherNet/IP, EtherCAT, hard-wired, Socket) let one Intelligent Control Panel read signals from different machines.', card_methods),
           ('02 · NO GAPS', 'Records without gaps', 'Readings taken while the link is down are stored in the panel and resent automatically when the connection returns.', card_buffer),
           ('03 · SECURE', 'Encrypted all the way to MES', 'MQTT and HTTPS with TLS encryption deliver data to the DataHub in a standard structure, then to MES, ERP and AI through an API.', card_secure)],
}


def cards(lang):
    L = LBL[lang]; out = []
    for n, h, p, fn in TEXT[lang]:
        out.append(f'<article class="pt-card rv"><div class="pt-fig" role="img" aria-label="{h}: {p}"><svg viewBox="0 0 360 190" aria-hidden="true">{fn(L)}</svg></div>'
                   f'<div class="pt-body"><div class="n">{n}</div><h3>{h}</h3><p class="pt-one">{p}</p></div></article>')
    return '<div class="aiw">' + ''.join(out) + '</div>'
