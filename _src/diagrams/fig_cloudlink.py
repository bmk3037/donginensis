"""클라우드링크 페이지(cloudlink.html) — 「중간 장비를 거치는 방식 · 클라우드링크」 데이터 경로 그림 (PC·모바일 두 장)

_src/seo/build_cloudlink.py 가 불러 #clflow 에 넣는다. 규칙은 README.md(로고색 주 색, 실선, 아이콘 칸).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import icon, T, R, NAVY, BLUE, GRAY, LB, BG, ZONE, LINE, SUBW, ICON
from fig_dc_compare import arrow, tw

# 분석 시스템 = 막대 그래프(better-icons lucide:chart-column, 24칸 선 아이콘). 예전 사슬(link)은 「연결」로 읽혀 바꿈(2026.12.25)
ICON.setdefault('chart', '<path d="M3 3v16a2 2 0 0 0 2 2h16M18 17V9M13 17V5M8 17v-3"/>')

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


# ── 내부 서버만 쓰는 공장: 시스템마다 접속 ↔ 한 번 보내고 브로커가 나눠 줌 (#clfan) ──
F = {
    'ko': dict(title='사내 시스템이 늘어날 때',
               aria='시스템마다 PLC에 접속하는 방식은 웹 모니터링, 데이터베이스, MES·ERP, 분석 시스템이 각각 PLC에 접속함. 클라우드링크는 PLC가 사내 서버의 MQTT 브로커에 한 번만 보내고 브로커가 여러 시스템에 나눠 줌',
               a='시스템마다 PLC에 접속', a_s='시스템이 늘면 PLC 접속도 늘어남', b='클라우드링크 + MQTT 브로커', b_s='PLC는 한 번만 보냄',
               plc='PLC', cl='클라우드링크', br='브로커', br_s='사내 서버', sys=['웹 모니터링', '데이터베이스', 'MES·ERP', '분석 시스템']),
    'en': dict(title='When more in-house systems need the data',
               aria='When each system connects to the PLC, web monitoring, database, MES or ERP and analytics each open their own connection. With CloudLink the PLC sends once to an MQTT broker on the in-house server, and the broker passes the data to every system',
               a='Each system connects to the PLC', a_s='More systems mean more PLC connections', b='CloudLink with an MQTT broker', b_s='The PLC sends only once',
               plc='PLC', cl='CloudLink', br='Broker', br_s='in-house', sys=['Web screens', 'Database', 'MES, ERP', 'Analytics']),
}
SYS_IC = ['dash', 'db', 'factory', 'chart']


def _line(x1, y1, x2, y2, color):
    m = (x1 + x2) / 2
    return (f'<path d="M{x1:g} {y1:g}C{m:g} {y1:g} {m:g} {y2:g} {x2 - 2:g} {y2:g}" fill="none" stroke="{color}" stroke-width="2"/>'
            f'<path d="M{x2 - 9:g} {y2 - 5:g}l7 5-7 5" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round"/>')


def _fan(L, me, ox, oy, w, fs):
    """한 칸(왼쪽 PLC → 오른쪽 네 시스템). w = 칸 폭"""
    pcv = w > 400
    t, s = (L['b'], L['b_s']) if me else (L['a'], L['a_s'])
    c = BLUE if me else GRAY
    p = 24 if pcv else 14
    o = [R(ox, oy, w, 296 if pcv else 232, 14, LB if me else BG, BLUE if me else ZONE, 1.6 if me else 1.2),
         T(ox + p, oy + (34 if pcv else 25), 16 if pcv else 14, t, BLUE if me else NAVY, 800, 'start'),
         T(ox + p, oy + (55 if pcv else 43), 12.5 if pcv else 11, s, BLUE if me else GRAY, 700 if me else 600, 'start')]
    sw, sh, gap = (150, 42, 10) if pcv else (108, 34, 7)
    sx, sy = ox + w - p - sw, oy + (74 if pcv else 58)
    cy = sy + (4 * sh + 3 * gap) / 2
    pw, ph = (104, 76) if pcv else (76, 62)
    if me:
        o += [R(ox + p, cy - ph / 2, pw, ph, 12, BLUE, None), T(ox + p + pw / 2, cy - 5, 16 if pcv else 13, L['plc'], '#fff', 800),
              T(ox + p + pw / 2, cy + (16 if pcv else 13), 12.5 if pcv else 10.5, L['cl'], SUBW, 700)]
        bw = 84 if pcv else 60
        bx = ox + p + pw + (40 if pcv else 20)
        o += [arrow(ox + p + pw + 2, bx - 2, cy, flow=False), R(bx, cy - ph / 2, bw, ph, 12, '#fff', BLUE, 1.6),
              T(bx + bw / 2, cy - 3, 14.5 if pcv else 12, L['br'], NAVY, 800), T(bx + bw / 2, cy + (17 if pcv else 14), 12 if pcv else 10.5, L['br_s'], GRAY, 600)]
        x0 = bx + bw
    else:
        o += [R(ox + p, cy - ph / 2, pw, ph, 12, '#fff', LINE, 1.4), T(ox + p + pw / 2, cy + 5, 16 if pcv else 13, L['plc'], NAVY, 800)]
        x0 = ox + p + pw
    for i, name in enumerate(L['sys']):
        y = sy + i * (sh + gap)
        o.append(_line(x0, cy, sx, y + sh / 2, c))
        o += [R(sx, y, sw, sh, 9, '#fff', LINE, 1.3), icon(SYS_IC[i], sx + (12 if pcv else 7), y + (sh - (20 if pcv else 16)) / 2, 20 if pcv else 16, BLUE),
              T(sx + (40 if pcv else 28), y + sh / 2 + 4.5, 13 if pcv else 10.5, name, NAVY, 700, 'start')]
    return ''.join(o)


def figure_fan(lang):
    L = F[lang]
    p = f'<svg class="sf-pc" viewBox="0 0 1000 312" role="img" aria-label="{L["aria"]}">' + _fan(L, False, 8, 8, 484, 13) + _fan(L, True, 508, 8, 484, 13) + '</svg>'
    m = f'<svg class="sf-m" viewBox="0 0 340 484" role="img" aria-label="{L["aria"]}">' + _fan(L, False, 6, 6, 328, 11) + _fan(L, True, 6, 248, 328, 11) + '</svg>'
    return f'<div class="sfig rv" id="clfan"><p class="sfig-t">{L["title"]}</p>{p}{m}</div>'
