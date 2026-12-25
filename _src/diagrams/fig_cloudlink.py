"""클라우드링크 페이지(cloudlink.html) — 「중간 장비를 거치는 방식 · 클라우드링크」 데이터 경로 그림 (PC·모바일 두 장)

_src/seo/build_cloudlink.py 가 불러 #clflow 에 넣는다. 규칙은 README.md(로고색 주 색, 실선, 아이콘 칸).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import icon, T, R, NAVY, BLUE, GRAY, LB, BG, ZONE, LINE, SUBW
from fig_dc_compare import arrow, tw

D = {
    'ko': dict(
        title='PLC에서 서버까지, 데이터가 가는 길',
        aria='중간 장비를 두는 방식은 설비, 제어반 PLC, 수집 PC 또는 게이트웨이, 서버 순서로 데이터가 가고, 클라우드링크는 제어반 PLC 안의 통신 프로그램이 JSON·XML 데이터를 MQTT·HTTPS로 서버에 직접 보냄',
        old='중간 장비를 두는 방식', old_s='수집 PC·게이트웨이가 읽어서 전달', new='동인엔시스 클라우드링크', new_s='PLC가 직접 전송',
        eq='설비', plc='제어반 PLC', mid='수집 PC·게이트웨이', mid_m=['수집 PC·', '게이트웨이'], srv='서버·클라우드', srv_m=['서버·', '클라우드'], add='추가 장비',
        cl='클라우드링크', cl_s='PLC 안에서 실행', cl_sm='PLC 안에서 실행', up='JSON·XML', dn='MQTT·HTTPS (TLS 암호화)', dn_m='MQTT·HTTPS'),
    'en': dict(
        title='From PLC to server: the data path',
        aria='With a device in between, data goes from the equipment to the panel PLC, then a collection PC or gateway, then the server. With CloudLink, the communication program inside the panel PLC sends JSON or XML data straight to the server over MQTT or HTTPS',
        old='With a device in between', old_s='A PC or gateway reads and forwards', new='DONG-IN ENSIS CloudLink', new_s='The PLC sends directly',
        eq='Equipment', plc='Panel PLC', mid='PC or gateway', mid_m=['PC or', 'gateway'], srv='Server, cloud', srv_m=['Server,', 'cloud'], add='extra device',
        cl='CloudLink', cl_s='runs inside the PLC', cl_sm='inside the PLC', up='JSON or XML', dn='MQTT or HTTPS (TLS)', dn_m='MQTT·HTTPS'),
}


def node(x, y, w, h, ic, label, muted=False):
    fs, isz = 14.5, 24
    gx = x + (w - (isz + 8 + tw(label, fs))) / 2
    return (R(x, y, w, h, 12, '#fff', LINE, 1.4) + icon(ic, round(gx, 1), y + (h - isz) / 2, isz, GRAY if muted else BLUE)
            + T(round(gx + isz + 8, 1), y + h / 2 + 5, fs, label, NAVY, 700, 'start'))


def pc(L):
    o = [R(10, 8, 980, 126, 14, BG, ZONE, 1.2), R(10, 150, 980, 150, 14, LB, BLUE, 1.6)]
    o += [T(32, 66, 16, L['old'], NAVY, 800, 'start'), T(32, 89, 12.5, L['old_s'], GRAY, 600, 'start')]
    y, h = 46, 56; c = y + h / 2
    o += [node(292, y, 118, h, 'motor', L['eq']), node(446, y, 134, h, 'panel', L['plc']),
          node(616, y, 190, h, 'gateway', L['mid'], True), node(838, y, 142, h, 'cloud', L['srv']),
          T(711, 36, 11.5, L['add'], GRAY, 700)]
    o += [arrow(412, 444, c), arrow(582, 614, c), arrow(808, 836, c)]
    o += [T(32, 220, 16, L['new'], BLUE, 800, 'start'), T(32, 243, 12.5, L['new_s'], BLUE, 700, 'start')]
    c = 225
    o += [node(292, c - 28, 118, 56, 'motor', L['eq'])]
    o += [arrow(412, 444, c - 7), arrow(444, 412, c + 7, BLUE, False)]
    # 제어반 PLC 상자 안에 클라우드링크
    o += [R(446, 166, 190, 118, 12, '#fff', BLUE, 1.6), icon('panel', 460, 175, 22, BLUE), T(488, 191, 14.5, L['plc'], NAVY, 700, 'start'),
          R(458, 206, 166, 66, 10, BLUE, None), T(541, 236, 16, L['cl'], '#fff', 800), T(541, 256, 12, L['cl_s'], SUBW, 600)]
    o += [arrow(638, 836, 239), T(737, 226, 14, L['up'], BLUE, 800), T(737, 261, 12, L['dn'], NAVY, 700)]
    o += [node(838, 211, 142, 56, 'cloud', L['srv'])]
    return f'<svg class="sf-pc" viewBox="0 0 1000 308" role="img" aria-label="{L["aria"]}">' + ''.join(o) + '</svg>'


def mnode(x, y, w, ic, lines, muted=False):
    o = R(x, y, w, 44, 10, '#fff', LINE, 1.4) + icon(ic, x + (w - 22) / 2, y + 11, 22, GRAY if muted else BLUE)
    for i, t in enumerate(lines): o += T(x + w / 2, y + 59 + 13 * i, 11, t, NAVY, 700)
    return o


def mob(L):
    o = [R(6, 6, 328, 154, 14, BG, ZONE, 1.2), T(20, 31, 14, L['old'], NAVY, 800, 'start'), T(20, 49, 11, L['old_s'], GRAY, 600, 'start')]
    y = 76; c = y + 22
    for x, ic, ls, m in ((18, 'motor', [L['eq']], 0), (99, 'panel', [L['plc']], 0), (180, 'gateway', L['mid_m'], 1), (261, 'cloud', L['srv_m'], 0)):
        o.append(mnode(x, y, 61, ic, ls, bool(m)))
    o += [arrow(81, 97, c, flow=False), arrow(162, 178, c, flow=False), arrow(243, 259, c, flow=False), T(210.5, 71, 10.5, L['add'], GRAY, 700)]
    o += [R(6, 172, 328, 184, 14, LB, BLUE, 1.6), T(20, 197, 14, L['new'], BLUE, 800, 'start'), T(20, 215, 11, L['new_s'], BLUE, 700, 'start')]
    o += [mnode(16, 261, 50, 'motor', [L['eq']])]
    o += [arrow(68, 82, 277, flow=False), arrow(82, 68, 289, flow=False)]
    o += [R(84, 230, 104, 110, 12, '#fff', BLUE, 1.6), icon('panel', 91, 238, 18, BLUE), T(113, 251, 11.5, L['plc'], NAVY, 700, 'start'),
          R(91, 264, 90, 66, 10, BLUE, None), T(136, 294, 13, L['cl'], '#fff', 800), T(136, 312, 10.5, L['cl_sm'], SUBW, 600)]
    o += [arrow(190, 271, 283, flow=False), T(229, 270, 10.5, L['up'], BLUE, 800), T(229, 302, 10.5, L['dn_m'], NAVY, 700)]
    o += [mnode(273, 261, 51, 'cloud', L['srv_m'])]
    return f'<svg class="sf-m" viewBox="0 0 340 362" role="img" aria-label="{L["aria"]}">' + ''.join(o) + '</svg>'


def figure(lang):
    L = D[lang]
    return f'<div class="sfig rv" id="clflow"><p class="sfig-t">{L["title"]}</p>{pc(L)}{mob(L)}</div>'
