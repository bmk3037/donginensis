"""메인 '별도 수집장비 없이' 비교 그림 + 제조기업 체크·IT기업 페인포인트 그림 카드 (2026.12.05)

쓰는 법:  python _src/seo/more_diagrams.py
- 메인(index, en/index) #nogw 의 두 줄 비교를 칸이 맞는 비교 그림으로 바꾼다(PC 가로 / 휴대폰 세로 두 열).
- 제조기업 도입·IT기업 협업의 체크 목록(check-grid)을 그림 아이콘 카드(pain-grid)로 바꾼다.
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from why_diagrams import T, INK, SUB, BLUE, NAVY, LIGHT, LINE, RED, GREEN

e = html.escape
GREY, GFILL, RFILL = '#8A94A6', '#F5F7FA', '#FDF2F1'

CMP = {
 'ko': dict(cols=['현장 설비', '제어', '데이터 수집', '서버'], old='일반적인 구성', old2='PLC + 별도 수집장비', new='지능형 제어반', new2='동인엔시스',
            o=['설비 · 센서', '제어 PLC', '별도 게이트웨이', '클라우드'], gw2='추가 장비 · 설치 · 관리', same='그대로',
            merge='둘을 하나로', panel='지능형 제어반', chips=['설비 제어', '운전 데이터 수집'], cloud='클라우드 · 사내 서버', cloud2='DataHub · API 연동',
            n_old='2대', n_old2='현장 장비', n_new='1면', n_new2='현장 장비', nogw='별도 수집장비 없음', lc='제어 신호', ld='데이터 흐름', mq='MQTT · HTTPS'),
 'en': dict(cols=['Field', 'Control', 'Data collection', 'Server'], old='Typical setup', old2='PLC + extra gateway', new='Intelligent panel', new2='DONG-IN ENSIS',
            o=['Equipment', 'Control PLC', 'Separate gateway', 'Cloud'], gw2='Extra box · upkeep', same='Unchanged',
            merge='Two become one', panel='Intelligent Control Panel', chips=['Equipment control', 'Data collection'], cloud='Cloud · server', cloud2='DataHub · API',
            n_old='2', n_old2='devices on site', n_new='1', n_new2='panel on site', nogw='No extra gateway', lc='Control signal', ld='Data flow', mq='MQTT · HTTPS'),
}


def defs(k):
    m = lambda i, c: f'<marker id="{k}{i}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>'
    return (f'<defs>{m("g", GREY)}{m("b", BLUE)}{m("n", NAVY)}'
            f'<pattern id="{k}h" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="{RFILL}"/><line x1="0" y1="0" x2="0" y2="8" stroke="#F6D9D5" stroke-width="3"/></pattern></defs>')


def box(x, y, w, h, t, sub=None, kind='old', k=''):
    st = {'old': (GFILL, LINE, '', SUB), 'gw': (f'url(#{k}h)', '#E8A39B', ' stroke-dasharray="6 4"', '#7A4A45'), 'new': ('#fff', BLUE, '', NAVY)}[kind]
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{st[0]}" stroke="{st[1]}" stroke-width="1.6"{st[2]}/>'
    cy = y + h / 2 + (-4 if sub else 5)
    out += T(x + w / 2, cy, t, 14, 700, st[3])
    if sub:
        out += T(x + w / 2, cy + 19, sub, 11, 700, RED if kind == 'gw' else SUB)
    return out


def cmp_pc(lang, k='cmpp'):
    L = CMP[lang]
    cx = [260, 450, 650, 850]
    out = defs(k)
    out += ''.join(T(c, 30, s, 12, 700, GREY) for c, s in zip(cx, L['cols']))
    out += f'<line x1="190" y1="42" x2="920" y2="42" stroke="{LINE}" stroke-width="1"/>'
    # 일반 구성
    out += T(10, 102, L['old'], 15, 800, SUB, 'start') + T(10, 122, L['old2'], 11.5, 600, GREY, 'start')
    out += box(190, 72, 140, 64, L['o'][0]) + box(380, 72, 140, 64, L['o'][1]) + box(580, 72, 140, 64, L['o'][2], L['gw2'], 'gw', k) + box(780, 72, 140, 64, L['o'][3])
    out += ''.join(f'<line x1="{a}" y1="104" x2="{b}" y2="104" stroke="{GREY}" stroke-width="1.8" marker-end="url(#{k}g)"/>' for a, b in ((334, 374), (524, 574), (724, 774)))
    # 가운데: 그대로 / 둘을 하나로
    for c in (260, 850):
        out += f'<line x1="{c}" y1="140" x2="{c}" y2="246" stroke="{LINE}" stroke-width="1.5" stroke-dasharray="2 5"/>' + T(c + 8, 198, L['same'], 11, 600, GREY, 'start')
    out += (f'<path d="M450 140 C450 176 550 168 550 196" fill="none" stroke="{NAVY}" stroke-width="1.6" stroke-dasharray="4 4"/>'
            f'<path d="M650 140 C650 176 550 168 550 196" fill="none" stroke="{NAVY}" stroke-width="1.6" stroke-dasharray="4 4"/>'
            f'<line x1="550" y1="208" x2="550" y2="240" stroke="{NAVY}" stroke-width="1.8" marker-end="url(#{k}n)"/>'
            f'<rect x="490" y="186" width="120" height="24" rx="12" fill="{NAVY}"/>' + T(550, 202.5, L['merge'], 11.5, 800, '#fff'))
    # 지능형 제어반
    out += T(10, 280, L['new'], 15, 800, BLUE, 'start') + T(10, 300, L['new2'], 11.5, 700, BLUE, 'start')
    out += box(190, 258, 140, 64, L['o'][0], None, 'new')
    out += (f'<rect x="380" y="246" width="340" height="88" rx="10" fill="{LIGHT}" stroke="{BLUE}" stroke-width="2.4"/>' + T(550, 270, L['panel'], 15, 800, BLUE)
            + ''.join(f'<rect x="{c - 62}" y="282" width="124" height="38" rx="6" fill="#fff" stroke="{BLUE}" stroke-width="1.2"/>' + T(c, 306, s, 13, 700, NAVY) for c, s in zip((450, 650), L['chips'])))
    out += box(780, 258, 140, 64, L['cloud'], L['cloud2'], 'new')
    # 선: 제어 신호(점선, 왼쪽으로) · 데이터(실선, 오른쪽으로)
    out += (f'<line x1="376" y1="278" x2="336" y2="278" stroke="{NAVY}" stroke-width="1.8" stroke-dasharray="4 3" marker-end="url(#{k}n)"/>'
            f'<line x1="334" y1="302" x2="374" y2="302" stroke="{BLUE}" stroke-width="2" marker-end="url(#{k}b)"/>'
            f'<line x1="724" y1="290" x2="774" y2="290" stroke="{BLUE}" stroke-width="2" marker-end="url(#{k}b)"/>' + T(749, 268, L['mq'].split(' · ')[0], 9.5, 700, BLUE) + T(749, 280, L['mq'].split(' · ')[-1], 9.5, 700, BLUE))
    out += (f'<rect x="575" y="346" width="150" height="26" rx="13" fill="#E6F5EC"/>'
            f'<path d="M589 359 l4 4 l8 -8" fill="none" stroke="#1E7A48" stroke-width="2"/>' + T(658, 363.5, L['nogw'], 11.5, 800, '#1E7A48'))
    # 오른쪽 숫자
    out += f'<line x1="950" y1="62" x2="950" y2="340" stroke="{LINE}" stroke-width="1"/>'
    out += T(1025, 106, L['n_old'], 30, 800, GREY) + T(1025, 128, L['n_old2'], 11.5, 600, GREY)
    out += T(1025, 292, L['n_new'], 30, 800, BLUE) + T(1025, 314, L['n_new2'], 11.5, 700, BLUE)
    # 범례
    out += (f'<line x1="190" y1="360" x2="222" y2="360" stroke="{NAVY}" stroke-width="1.8" stroke-dasharray="4 3"/>' + T(230, 364, L['lc'], 11, 600, SUB, 'start')
            + f'<line x1="320" y1="360" x2="352" y2="360" stroke="{BLUE}" stroke-width="2"/>' + T(360, 364, L['ld'], 11, 600, SUB, 'start'))
    return f'<svg class="cmp-pc" viewBox="0 0 1100 384" aria-hidden="true">{out}</svg>'


def cmp_m(lang, k='cmpm'):
    L = CMP[lang]
    out = defs(k)
    out += T(85, 22, L['old'], 13, 800, SUB) + T(255, 22, L['new'], 13, 800, BLUE)
    out += T(85, 38, L['old2'], 9.5, 600, GREY) + T(255, 38, L['new2'], 9.5, 700, BLUE)
    ys = [52, 128, 204, 280]
    for i, y in enumerate(ys):
        kind = 'gw' if i == 2 else 'old'
        out += box(10, y, 150, 56, L['o'][i], L['gw2'] if i == 2 else None, kind, k).replace('font-size="14"', 'font-size="13"').replace('font-size="11"', 'font-size="9.5"')
        if i < 3:
            out += f'<line x1="85" y1="{y + 59}" x2="85" y2="{y + 72}" stroke="{GREY}" stroke-width="1.6" marker-end="url(#{k}g)"/>'
    # 새 구성
    out += box(180, 52, 150, 56, L['o'][0], None, 'new').replace('font-size="14"', 'font-size="13"')
    out += (f'<line x1="245" y1="124" x2="245" y2="112" stroke="{NAVY}" stroke-width="1.6" stroke-dasharray="3 3" marker-end="url(#{k}n)"/>'
            f'<line x1="265" y1="112" x2="265" y2="124" stroke="{BLUE}" stroke-width="1.8" marker-end="url(#{k}b)"/>')
    out += (f'<rect x="180" y="128" width="150" height="132" rx="9" fill="{LIGHT}" stroke="{BLUE}" stroke-width="2.2"/>' + T(255, 146, L['panel'], 12 if lang == 'en' else 13, 800, BLUE)
            + ''.join(f'<rect x="190" y="{y}" width="130" height="40" rx="6" fill="#fff" stroke="{BLUE}" stroke-width="1.2"/>' + T(255, y + 25, s, 11.5, 700, NAVY) for y, s in ((158, L['chips'][0]), (210, L['chips'][1]))))
    out += f'<line x1="255" y1="263" x2="255" y2="276" stroke="{BLUE}" stroke-width="1.8" marker-end="url(#{k}b)"/>'
    out += box(180, 280, 150, 56, L['cloud'], L['cloud2'], 'new').replace('font-size="14"', 'font-size="12"').replace('font-size="11"', 'font-size="9.5"')
    # 합치기 표시
    out += f'<path d="M163 156 H172 M163 232 H172 M172 156 V232 M172 194 H177" fill="none" stroke="{NAVY}" stroke-width="1.4"/>'
    out += T(85, 372, L['n_old'], 22, 800, GREY) + T(85, 390, L['n_old2'], 10, 600, GREY)
    out += T(255, 372, L['n_new'], 22, 800, BLUE) + T(255, 390, L['n_new2'], 10, 700, BLUE)
    out += (f'<rect x="185" y="402" width="140" height="22" rx="11" fill="#E6F5EC"/>' + T(255, 417, L['nogw'], 10.5, 800, '#1E7A48'))
    out += (f'<line x1="20" y1="446" x2="44" y2="446" stroke="{NAVY}" stroke-width="1.6" stroke-dasharray="4 3"/>' + T(50, 450, L['lc'], 10, 600, SUB, 'start')
            + f'<line x1="150" y1="446" x2="174" y2="446" stroke="{BLUE}" stroke-width="2"/>' + T(180, 450, L['ld'], 10, 600, SUB, 'start'))
    return f'<svg class="cmp-m" viewBox="0 0 340 462" aria-hidden="true">{out}</svg>'


def cmp_block(lang):
    L = CMP[lang]
    label = e(f"{L['old']}: {' → '.join(L['o'])} / {L['new']}: {L['o'][0]} → {L['panel']}({', '.join(L['chips'])}) → {L['cloud']} — {L['nogw']}", quote=True)
    return f'<!--wd:cmp--><div class="cmp-fig" role="img" aria-label="{label}">{cmp_pc(lang)}{cmp_m(lang)}</div><!--/wd:cmp-->'


# ---------- 체크 목록 아이콘 (64x64) ----------
def ic(body):
    return f'<svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="{LIGHT}"/>{body}</svg>'


def motor_s(x, y, w=30, h=20):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#fff" stroke="{BLUE}" stroke-width="2"/>'
            + ''.join(f'<line x1="{x + 7 + i * 6}" y1="{y + 5}" x2="{x + 7 + i * 6}" y2="{y + h - 5}" stroke="{LINE}" stroke-width="1.6"/>' for i in range(3))
            + f'<rect x="{x + w}" y="{y + h / 2 - 3}" width="6" height="6" fill="{BLUE}"/>')


def person(x, y, c=BLUE, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    fill = 'none' if dash else c
    return (f'<circle cx="{x}" cy="{y}" r="7" fill="{fill}" stroke="{c}" stroke-width="2"{d}/>'
            f'<path d="M{x - 12} {y + 26} a12 12 0 0 1 24 0" fill="{fill}" stroke="{c}" stroke-width="2"{d}/>')


ICONS = {
 'night': ic(f'<path d="M46 9 a13 13 0 1 0 10 21 a10 10 0 1 1 -10 -21z" fill="{NAVY}"/>' + motor_s(10, 34)),
 'stop': ic(motor_s(8, 30, 30, 22) + f'<path d="M47 9 L60 32 H34 Z" fill="{RED}"/><rect x="46" y="16" width="2.6" height="9" fill="#fff"/><rect x="46" y="27" width="2.6" height="2.6" fill="#fff"/>'),
 'retire': ic(person(26, 22) + f'<path d="M17 18 a9 9 0 0 1 18 0" fill="#E8A33D"/><path d="M42 44 H58 M52 38 l6 6 l-6 6" fill="none" stroke="{RED}" stroke-width="2.6" stroke-linecap="round"/>'),
 'paper': ic(f'<rect x="13" y="11" width="28" height="42" rx="3" fill="#fff" stroke="{BLUE}" stroke-width="2"/><rect x="21" y="8" width="12" height="7" rx="2" fill="{BLUE}"/>'
             + ''.join(f'<line x1="18" y1="{24 + i * 7}" x2="36" y2="{24 + i * 7}" stroke="{LINE}" stroke-width="2"/>' for i in range(4))
             + f'<path d="M37 51 L54 34 L58 38 L41 55 L36 56 Z" fill="#E8A33D"/>'),
 'oldpanel': ic(f'<rect x="10" y="9" width="26" height="46" rx="2" fill="#fff" stroke="{GREY}" stroke-width="2"/><rect x="15" y="14" width="16" height="9" fill="{LINE}"/><circle cx="18" cy="31" r="2.5" fill="{GREY}"/><circle cx="26" cy="31" r="2.5" fill="{GREY}"/>'
                + f'<path d="M57 40 a10 10 0 1 1 -3 -7" fill="none" stroke="{BLUE}" stroke-width="2.6"/><path d="M55 27 v7 h-7" fill="none" stroke="{BLUE}" stroke-width="2.6"/>'),
 'grant': ic(f'<rect x="11" y="9" width="28" height="40" rx="3" fill="#fff" stroke="{BLUE}" stroke-width="2"/>' + ''.join(f'<line x1="16" y1="{18 + i * 7}" x2="34" y2="{18 + i * 7}" stroke="{LINE}" stroke-width="2"/>' for i in range(3))
             + f'<circle cx="44" cy="43" r="12" fill="{BLUE}"/>' + '<text x="44" y="48" font-size="14" font-weight="800" fill="#fff" text-anchor="middle">₩</text>'),
 'plcs': ic(f'<rect x="7" y="14" width="14" height="24" rx="2" fill="#fff" stroke="{BLUE}" stroke-width="2"/><rect x="25" y="10" width="14" height="28" rx="2" fill="#fff" stroke="#E8A33D" stroke-width="2"/><rect x="43" y="16" width="14" height="22" rx="2" fill="#fff" stroke="{GREEN}" stroke-width="2"/>'
            + f'<circle cx="14" cy="47" r="4" fill="{BLUE}"/><rect x="28" y="43" width="8" height="8" fill="#E8A33D"/><path d="M50 43 l5 8 h-10 z" fill="{GREEN}"/>'),
 'gateway': ic(f'<rect x="8" y="26" width="34" height="22" rx="3" fill="#fff" stroke="{BLUE}" stroke-width="2"/><line x1="16" y1="26" x2="14" y2="14" stroke="{BLUE}" stroke-width="2"/><line x1="34" y1="26" x2="36" y2="14" stroke="{BLUE}" stroke-width="2"/>'
               + f'<circle cx="16" cy="37" r="2.5" fill="{GREEN}"/><circle cx="24" cy="37" r="2.5" fill="{LINE}"/><rect x="40" y="6" width="20" height="16" rx="8" fill="{RED}"/>' + '<text x="50" y="18" font-size="10" font-weight="800" fill="#fff" text-anchor="middle">+1</text>'),
 'shock': ic(f'<path d="M32 8 L57 52 H7 Z" fill="#FDECEA" stroke="{RED}" stroke-width="2.4" stroke-linejoin="round"/><path d="M35 20 L25 36 H33 L29 48 L41 31 H33 Z" fill="{NAVY}"/>'),
 'formats': ic(f'<rect x="7" y="9" width="22" height="12" rx="2" fill="#fff" stroke="{BLUE}" stroke-width="1.6"/><rect x="33" y="16" width="24" height="12" rx="6" fill="#fff" stroke="#E8A33D" stroke-width="1.6"/><rect x="10" y="30" width="18" height="12" rx="0" fill="#fff" stroke="{GREEN}" stroke-width="1.6"/>'
               + '<text x="18" y="18.5" font-size="7.5" font-weight="800" fill="#1857A5" text-anchor="middle">°C</text><text x="45" y="25.5" font-size="7.5" font-weight="800" fill="#B9761B" text-anchor="middle">A</text><text x="19" y="39.5" font-size="7" font-weight="800" fill="#1E9E5A" text-anchor="middle">mm/s</text>'
               + f'<circle cx="46" cy="46" r="10" fill="{RED}"/>' + '<text x="46" y="51" font-size="13" font-weight="800" fill="#fff" text-anchor="middle">?</text>'),
 'crew': ic(person(22, 22) + person(44, 22, GREY, '3 3')),
 'site': ic(f'<rect x="6" y="12" width="28" height="20" rx="2" fill="#fff" stroke="{BLUE}" stroke-width="2"/><path d="M11 27 l6 -6 l5 4 l7 -8" fill="none" stroke="{BLUE}" stroke-width="1.8"/><rect x="16" y="32" width="8" height="4" fill="{BLUE}"/>'
            + f'<path d="M30 54 V44 L38 39 V44 L46 39 V44 L54 39 V54 Z" fill="#fff" stroke="{NAVY}" stroke-width="2" stroke-linejoin="round"/>'
            + f'<path d="M36 22 H48 M44 18 l4 4 l-4 4" fill="none" stroke="{RED}" stroke-width="2"/>'),
}


# ---------- 상세페이지(스마트공장·제어반·PLC·AI·수소) 체크 아이콘 ----------
def qbadge(x, y, s='?', c=RED, r=10, fs=13):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><text x="{x}" y="{y + fs * 0.36:.1f}" font-size="{fs}" font-weight="800" fill="#fff" text-anchor="middle">{s}</text>'


def ladder(x0, x1, ys, c=NAVY):
    out = f'<line x1="{x0}" y1="{ys[0] - 8}" x2="{x0}" y2="{ys[-1] + 8}" stroke="{c}" stroke-width="2.4"/><line x1="{x1}" y1="{ys[0] - 8}" x2="{x1}" y2="{ys[-1] + 8}" stroke="{c}" stroke-width="2.4"/>'
    for y in ys:
        a, b = x0 + (x1 - x0) * 0.3, x0 + (x1 - x0) * 0.75
        out += (f'<path d="M{x0} {y} H{a} M{a} {y - 5} V{y + 5} M{a + 4} {y - 5} V{y + 5} M{a + 4} {y} H{b - 4} M{b + 4} {y} H{x1}" fill="none" stroke="{c}" stroke-width="1.8"/>'
                f'<circle cx="{b}" cy="{y}" r="4" fill="#fff" stroke="{BLUE}" stroke-width="1.8"/>')
    return out


def ship(dy=0):
    return (f'<path d="M8 {38 + dy} H56 L49 {50 + dy} H15 Z" fill="{NAVY}"/><rect x="20" y="{26 + dy}" width="18" height="12" rx="1.5" fill="#fff" stroke="{NAVY}" stroke-width="2"/>'
            f'<rect x="33" y="{18 + dy}" width="5" height="8" fill="{RED}"/><path d="M6 {57 + dy} q5 -4 10 0 t10 0 t10 0 t10 0 t10 0" fill="none" stroke="{BLUE}" stroke-width="2"/>')


def clip(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="#fff" stroke="{BLUE}" stroke-width="2"/><rect x="{x + w / 2 - 6}" y="{y - 3}" width="12" height="7" rx="2" fill="{BLUE}"/>'


REFRESH = f'<path d="M57 44 a10 10 0 1 1 -3 -7" fill="none" stroke="{BLUE}" stroke-width="2.6"/><path d="M55 31 v7 h-7" fill="none" stroke="{BLUE}" stroke-width="2.6"/>'

ICONS.update({
 'start': ic(f'<rect x="30" y="16" width="4" height="42" fill="{NAVY}"/><path d="M12 12 H44 L50 18 L44 24 H12 Z" fill="{BLUE}"/><path d="M50 28 H20 L14 34 L20 40 H50 Z" fill="#fff" stroke="{BLUE}" stroke-width="2"/>' + qbadge(50, 50, r=9, fs=12)),
 'walk': ic(person(18, 20) + clip(34, 16, 22, 30) + ''.join(f'<line x1="38" y1="{26 + i * 6}" x2="52" y2="{26 + i * 6}" stroke="{LINE}" stroke-width="2"/>' for i in range(3)) + f'<path d="M38 50 q4 -5 8 0 t8 0" fill="none" stroke="#E8A33D" stroke-width="2"/>'),
 'mes': ic(f'<rect x="30" y="8" width="28" height="20" rx="2" fill="#fff" stroke="{BLUE}" stroke-width="2"/><text x="44" y="21.5" font-size="9" font-weight="800" fill="{NAVY}" text-anchor="middle">MES</text><rect x="40" y="28" width="8" height="4" fill="{BLUE}"/>'
           + motor_s(6, 38, 26, 18) + f'<path d="M38 47 H44 V36" fill="none" stroke="{GREY}" stroke-width="2" stroke-dasharray="3 3"/><path d="M47 42 l9 9 M56 42 l-9 9" stroke="{RED}" stroke-width="2.8" stroke-linecap="round"/>'),
 'olddata': ic(f'<rect x="7" y="30" width="32" height="22" rx="4" fill="{GFILL}" stroke="{GREY}" stroke-width="2"/>' + ''.join(f'<line x1="{14 + i * 6}" y1="35" x2="{14 + i * 6}" y2="47" stroke="{LINE}" stroke-width="1.6"/>' for i in range(3))
               + f'<rect x="39" y="38" width="6" height="6" fill="{GREY}"/><path d="M23 28 V20 H38" fill="none" stroke="{GREY}" stroke-width="2" stroke-dasharray="3 3"/>' + qbadge(48, 20)),
 'newpanel': ic(f'<rect x="12" y="8" width="28" height="48" rx="2" fill="#fff" stroke="{BLUE}" stroke-width="2"/><rect x="17" y="14" width="18" height="11" rx="1.5" fill="{LIGHT}" stroke="{BLUE}" stroke-width="1.4"/>'
                f'<circle cx="21" cy="33" r="2.6" fill="{GREEN}"/><circle cx="31" cy="33" r="2.6" fill="{RED}"/><line x1="17" y1="42" x2="35" y2="42" stroke="{LINE}" stroke-width="2"/>' + qbadge(48, 46, '+', GREEN, 10, 16)),
 'vfd': ic(f'<rect x="8" y="10" width="26" height="42" rx="3" fill="#fff" stroke="{BLUE}" stroke-width="2"/><rect x="12" y="15" width="18" height="11" rx="1.5" fill="{NAVY}"/><text x="21" y="23.5" font-size="7.5" font-weight="800" fill="#fff" text-anchor="middle">Hz</text>'
           f'<circle cx="16" cy="34" r="2.4" fill="{GREEN}"/><circle cx="26" cy="34" r="2.4" fill="{LINE}"/><path d="M37 32 q3.5 -10 7 0 t7 0 t7 0" fill="none" stroke="{BLUE}" stroke-width="2.4"/>'),
 'ship': ic(ship()),
 'fat': ic(clip(14, 12, 34, 44) + ''.join(f'<path d="M19 {25 + i * 10} l3 3 l6 -6" fill="none" stroke="{GREEN}" stroke-width="2.4"/><line x1="31" y1="{25 + i * 10}" x2="43" y2="{25 + i * 10}" stroke="{LINE}" stroke-width="2"/>' for i in range(3))),
 'panelplc': ic(f'<rect x="7" y="9" width="22" height="46" rx="2" fill="#fff" stroke="{BLUE}" stroke-width="2"/><rect x="11" y="14" width="14" height="9" rx="1" fill="{LIGHT}" stroke="{BLUE}" stroke-width="1.2"/><circle cx="14" cy="30" r="2.2" fill="{GREEN}"/><circle cx="22" cy="30" r="2.2" fill="{RED}"/>'
                + f'<text x="34" y="36" font-size="12" font-weight="800" fill="{SUB}" text-anchor="middle">+</text>' + ladder(40, 58, [22, 40])),
 'reladder': ic(ladder(8, 40, [18, 34]) + REFRESH),
 'interlock': ic(motor_s(5, 36, 24, 18) + f'<path d="M37 30 V23 a7 7 0 0 1 14 0 V30" fill="none" stroke="{NAVY}" stroke-width="3"/><rect x="32" y="29" width="24" height="21" rx="3" fill="{NAVY}"/><circle cx="44" cy="38" r="3" fill="#fff"/><rect x="43" y="39" width="2" height="6" fill="#fff"/>'),
 'cloudup': ic(f'<rect x="6" y="30" width="20" height="26" rx="2" fill="#fff" stroke="{BLUE}" stroke-width="2"/><circle cx="12" cy="37" r="2" fill="{GREEN}"/><circle cx="19" cy="37" r="2" fill="{LINE}"/><line x1="10" y1="46" x2="22" y2="46" stroke="{LINE}" stroke-width="2"/>'
               f'<path d="M29 40 L40 30" stroke="{BLUE}" stroke-width="2.4"/><path d="M33 29 L41 29 L40 37" fill="none" stroke="{BLUE}" stroke-width="2.4"/>'
               f'<path d="M42 26 a6 6 0 0 1 1 -11 a8 8 0 0 1 15 2 a5 5 0 0 1 0 9 Z" fill="#fff" stroke="{BLUE}" stroke-width="2"/>'),
 'nodata': ic(f'<ellipse cx="28" cy="15" rx="16" ry="6" fill="none" stroke="{GREY}" stroke-width="2" stroke-dasharray="4 3"/><path d="M12 15 V45 a16 6 0 0 0 32 0 V15" fill="none" stroke="{GREY}" stroke-width="2" stroke-dasharray="4 3"/>' + qbadge(48, 46, '0')),
 'fewfail': ic(f'<rect x="12" y="14" width="28" height="28" rx="4" fill="{NAVY}"/>' + ''.join(f'<line x1="{17 + i * 9}" y1="8" x2="{17 + i * 9}" y2="14" stroke="{NAVY}" stroke-width="2"/><line x1="{17 + i * 9}" y1="42" x2="{17 + i * 9}" y2="48" stroke="{NAVY}" stroke-width="2"/>' for i in range(3))
               + '<text x="26" y="32.5" font-size="12" font-weight="800" fill="#fff" text-anchor="middle">AI</text>' + qbadge(48, 46)),
 'detect': ic(f'<rect x="6" y="12" width="52" height="34" rx="3" fill="#fff" stroke="{BLUE}" stroke-width="2"/><path d="M10 34 h6 l3 -4 l3 4 h6 l3 -4 l3 4 h4 l3 -16 l3 16 h8" fill="none" stroke="{BLUE}" stroke-width="2"/>'
              f'<circle cx="41" cy="27" r="9" fill="none" stroke="{RED}" stroke-width="2.4"/><path d="M26 52 h12" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>'),
 'power': ic(f'<path d="M30 7 L14 35 H27 L22 57 L42 27 H30 Z" fill="{NAVY}"/><path d="M52 16 V46 M44 38 l8 8 l8 -8" fill="none" stroke="{GREEN}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'),
 'offline': ic(f'<path d="M6 30 a22 22 0 0 1 32 0 M11 36 a14 14 0 0 1 22 0" fill="none" stroke="{GREY}" stroke-width="2.6" stroke-linecap="round"/><circle cx="22" cy="43" r="3" fill="{GREY}"/><path d="M8 16 L36 48" stroke="{RED}" stroke-width="2.8" stroke-linecap="round"/>'
               f'<path d="M47 24 L59 28 V38 Q59 48 47 54 Q35 48 35 38 V28 Z" fill="{GREEN}"/><path d="M41 39 l4 4 l7 -7" fill="none" stroke="#fff" stroke-width="2.6"/>'),
 'h2station': ic(f'<rect x="10" y="10" width="26" height="42" rx="3" fill="#fff" stroke="{BLUE}" stroke-width="2"/><rect x="14" y="15" width="18" height="11" rx="1.5" fill="{NAVY}"/><text x="23" y="23.8" font-size="8" font-weight="800" fill="#fff" text-anchor="middle">H₂</text>'
                 f'<line x1="15" y1="34" x2="31" y2="34" stroke="{LINE}" stroke-width="2"/><path d="M36 22 h10 v20 a4 4 0 0 0 8 0 v-8" fill="none" stroke="{BLUE}" stroke-width="2.4"/><rect x="51" y="26" width="6" height="9" rx="1.5" fill="{NAVY}"/><rect x="6" y="52" width="34" height="4" rx="1" fill="{NAVY}"/>'),
 'proven': ic(f'<path d="M23 36 L16 56 L24 52 L28 58 L32 42 Z" fill="{RED}"/><path d="M41 36 L48 56 L40 52 L36 58 L32 42 Z" fill="{RED}"/><circle cx="32" cy="26" r="16" fill="{BLUE}"/><path d="M24 26 l5 5 l10 -10" fill="none" stroke="#fff" stroke-width="3"/>'),
 'h2ship': ic(ship(2) + qbadge(51, 14, 'H₂', GREEN, 10, 9)),
 'h2data': ic(f'<rect x="7" y="9" width="50" height="34" rx="3" fill="#fff" stroke="{BLUE}" stroke-width="2"/>' + ''.join(f'<rect x="{14 + i * 10}" y="{37 - h}" width="6" height="{h}" fill="{c}"/>' for i, (h, c) in enumerate(((10, LINE), (16, BLUE), (12, LINE), (22, BLUE))))
              + f'<rect x="28" y="43" width="8" height="6" fill="{NAVY}"/><rect x="20" y="49" width="24" height="4" rx="1" fill="{NAVY}"/>'),
 'local': ic(f'<rect x="7" y="12" width="30" height="30" rx="4" fill="{NAVY}"/>' + ''.join(f'<line x1="{14 + i * 8}" y1="6" x2="{14 + i * 8}" y2="12" stroke="{NAVY}" stroke-width="2"/><line x1="1" y1="{19 + i * 8}" x2="7" y2="{19 + i * 8}" stroke="{NAVY}" stroke-width="2"/>' for i in range(3))
             + '<text x="22" y="30.5" font-size="9" font-weight="800" fill="#fff" text-anchor="middle">PLC</text>'
             + f'<circle cx="46" cy="46" r="13" fill="#fff"/><path d="M34 46 a12 12 0 0 1 24 0 Z" fill="{RED}"/><path d="M34 46 a12 12 0 0 0 24 0 Z" fill="{BLUE}"/><circle cx="40" cy="46" r="6" fill="{RED}"/><circle cx="52" cy="46" r="6" fill="{BLUE}"/>'),
 'alarm': ic(motor_s(5, 34, 28, 20) + f'<path d="M38 32 Q38 15 47 13 Q56 15 56 32 L59 36 H35 Z" fill="#E8A33D"/><circle cx="47" cy="40" r="3" fill="#E8A33D"/><path d="M60 14 l3 -3 M61 22 h3" stroke="{RED}" stroke-width="2" stroke-linecap="round"/>'),
 'paneldata': ic(f'<rect x="7" y="8" width="26" height="48" rx="2" fill="#fff" stroke="{BLUE}" stroke-width="2"/><rect x="12" y="14" width="16" height="10" rx="1.5" fill="{LIGHT}" stroke="{BLUE}" stroke-width="1.4"/><circle cx="15" cy="32" r="2.4" fill="{GREEN}"/><circle cx="25" cy="32" r="2.4" fill="{RED}"/>'
                 f'<path d="M35 32 H41" stroke="{BLUE}" stroke-width="2.4"/><rect x="41" y="20" width="18" height="24" rx="3" fill="{BLUE}"/>' + ''.join(f'<rect x="{45 + i * 4.5}" y="{38 - h}" width="3" height="{h}" fill="#fff"/>' for i, h in enumerate((6, 11, 8)))),
 'bop': ic(f'<path d="M6 56 V30 L18 24 V30 L30 24 V30 L42 24 V56 Z" fill="#fff" stroke="{NAVY}" stroke-width="2" stroke-linejoin="round"/><rect x="46" y="12" width="8" height="44" fill="{NAVY}"/><rect x="12" y="38" width="7" height="7" fill="{LIGHT}" stroke="{BLUE}" stroke-width="1.4"/><rect x="27" y="38" width="7" height="7" fill="{LIGHT}" stroke="{BLUE}" stroke-width="1.4"/>'
           f'<circle cx="50" cy="12" r="9" fill="{GREEN}"/><path d="M51 6 L46 13 H50 L48 18 L54 11 H50 Z" fill="#fff"/>'),
})


def vfd_s(x, y, w=24, h=40, c=BLUE, dash=''):
    """인버터 한 대: 표시창 · 단추 둘 · 통풍구"""
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="#fff" stroke="{c}" stroke-width="2"{d}/><rect x="{x + 4}" y="{y + 5}" width="{w - 8}" height="9" rx="1.5" fill="{GREY if dash else NAVY}"/>'
            f'<circle cx="{x + w / 2 - 4}" cy="{y + 20}" r="2" fill="{LINE if dash else GREEN}"/><circle cx="{x + w / 2 + 4}" cy="{y + 20}" r="2" fill="{LINE}"/>'
            + ''.join(f'<line x1="{x + 5}" y1="{y + 27 + i * 4}" x2="{x + w - 5}" y2="{y + 27 + i * 4}" stroke="{LINE}" stroke-width="1.8"/>' for i in range(max(1, int((h - 27) // 4)))))


ICONS.update({   # 인버터·PLC·UPS 공급(2026.12.30): 고장 / 단종 / 설정·시운전 / 선박·플랜트 경험
 'transfer': ic(f'<rect x="7" y="12" width="19" height="14" rx="2.4" fill="#fff" stroke="{NAVY}" stroke-width="2.4"/><rect x="26.6" y="16.4" width="2.8" height="5.2" rx="1" fill="{NAVY}"/><path d="M12.4 16 V22 M16.5 16 V22 M20.6 16 V22" stroke="{BLUE}" stroke-width="2.4" stroke-linecap="round"/>'   # 배터리와 엔진 가운데 하나로 갈아타는 전환 스위치
                + ''.join(f'<rect x="14.6" y="35.4" width="3.8" height="19.2" rx="1" fill="{NAVY}" transform="rotate({a} 16.5 45)"/>' for a in (0, 45, 90, 135)) + f'<circle cx="16.5" cy="45" r="7" fill="{NAVY}"/><circle cx="16.5" cy="45" r="2.8" fill="#fff"/>'
                + f'<path d="M49 32 L36.5 45" stroke="{GREY}" stroke-width="2.6" stroke-dasharray="3 3.4" stroke-linecap="round"/><path d="M49 32 L36.5 19" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/><path d="M49 32 H59" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/>'
                + f'<circle cx="36.5" cy="19" r="3.4" fill="{BLUE}"/><circle cx="36.5" cy="45" r="3" fill="#fff" stroke="{GREY}" stroke-width="2.2"/><circle cx="49" cy="32" r="4.2" fill="#fff" stroke="{BLUE}" stroke-width="2.6"/>'),
 'vfdfail': ic(vfd_s(9, 13) + f'<path d="M46 12 L60 37 H32 Z" fill="{RED}" stroke="{LIGHT}" stroke-width="2.4" stroke-linejoin="round"/><rect x="44.6" y="20" width="2.8" height="9" fill="#fff"/><rect x="44.6" y="31" width="2.8" height="2.8" fill="#fff"/>'),
 'vfdnew': ic(vfd_s(5, 17, 18, 34, GREY, '3 3') + f'<path d="M26 34 H34 M30.5 29.5 l4.5 4.5 l-4.5 4.5" fill="none" stroke="{BLUE}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>' + vfd_s(38, 13, 21, 40)),
 'vfdset': ic(vfd_s(9, 11) + ''.join(f'<rect x="43.5" y="28" width="5" height="26" rx="1.4" fill="{BLUE}" transform="rotate({a} 46 41)"/>' for a in (0, 45, 90, 135)) + f'<circle cx="46" cy="41" r="9.4" fill="{BLUE}"/><circle cx="46" cy="41" r="4" fill="#fff"/>'),
 'shipok': ic(ship(2) + f'<circle cx="50" cy="15" r="10" fill="{BLUE}"/><path d="M45 15 l4 4 l7 -8" fill="none" stroke="#fff" stroke-width="2.6"/>'),
})
CHECK_ICONS = {'manufacturing': ['night', 'stop', 'retire', 'paper', 'oldpanel', 'grant'],
               'partner': ['plcs', 'gateway', 'shock', 'formats', 'crew', 'site'],
               'smart-factory': ['start', 'walk', 'mes', 'olddata', 'grant', 'alarm'],
               'control-panel-manufacturing': ['newpanel', 'oldpanel', 'vfd', 'ship', 'fat', 'paneldata'],
               'plc-programming': ['panelplc', 'reladder', 'interlock', 'cloudup', 'fat', 'h2ship'],
               'inverter': ['vfdfail', 'vfdnew', 'grant', 'vfdset', 'power', 'shipok'],
               'ai-predictive-maintenance': ['nodata', 'fewfail', 'detect', 'power', 'offline', 'site'],
               'hydrogen-control-system': ['h2station', 'proven', 'h2ship', 'h2data', 'local', 'bop'],
               'integrated-control-system': ['ship', 'transfer', 'plcs', 'interlock', 'crew', 'cloudup']}


def pain_grid(page, texts):
    cells = ''.join(f'<div class="pain">{ICONS[n]}<p>{t}</p></div>' for n, t in zip(CHECK_ICONS[page], texts))
    return f'<!--wd:pain--><div class="pain-grid rv">{cells}</div><!--/wd:pain-->'


# ---------- IT 협업 역할 분담 (위: IT기업 플랫폼 / 가운데: 표준 API 경계 / 아래: 동인엔시스 OT) ----------
ROLE = {
 'ko': dict(it='IT PARTNER', it2='플랫폼 · 서비스', me='DONG-IN ENSIS', me2='현장 데이터 · OT', top=['MES · ERP · EAM', 'AI 분석 · 예지보전', '디지털트윈 · 대시보드', '고객 플랫폼 운영'],
            api='표준 데이터 모델 + API', api2='REST · WebSocket', edge='역할 경계', bot=['제어반 제작 · 시운전', 'PLC · 인버터 · 센서', '암호화 전송 · DataHub', 'AI 운전값 PLC 반영'],
            pilot='실증 중', up='설비 데이터', down='AI 운전값', fs=14, fsm=11.5,
            cap='경계는 표준 API 한 줄입니다. 현장은 동인엔시스가, 플랫폼은 귀사가 맡습니다.'),
 'en': dict(it='IT PARTNER', it2='Platform · services', me='DONG-IN ENSIS', me2='Field data · OT', top=['MES · ERP · EAM', 'AI analytics · models', 'Digital twin · dashboards', 'Customer platform ops'],
            api='Standard data model + API', api2='REST · WebSocket', edge='Handoff', bot=['Panel build · start‑up', 'PLC · drives · sensors', 'Encrypted link · DataHub', 'AI setpoints to PLC'],
            pilot='In pilot', up='Equipment data', down='AI setpoints', fs=13, fsm=10,
            cap='The boundary is one standard API: we handle the field, you handle the platform.'),
}


def role_pc(lang, k='rolp'):
    L = ROLE[lang]
    out = defs(k)
    out += T(10, 56, L['it'], 13, 800, SUB, 'start') + T(10, 76, L['it2'], 15, 800, INK, 'start')
    out += T(10, 166, L['edge'], 13, 800, RED, 'start')
    out += T(10, 256, L['me'], 13, 800, BLUE, 'start') + T(10, 276, L['me2'], 15, 800, BLUE, 'start')
    out += f'<rect x="190" y="20" width="900" height="80" rx="10" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>'
    out += f'<rect x="190" y="220" width="900" height="80" rx="10" fill="{NAVY}"/>'
    for i in range(4):
        x = 204 + i * 222
        out += f'<rect x="{x}" y="40" width="206" height="40" rx="6" fill="{LIGHT}"/>' + T(x + 103, 65, L['top'][i], L['fs'], 700, NAVY)
        out += f'<rect x="{x}" y="240" width="206" height="40" rx="6" fill="#fff"/>' + T(x + 103, 265, L['bot'][i], L['fs'], 700, NAVY)
    out += f'<rect x="{204 + 3 * 222 + 140}" y="230" width="62" height="20" rx="10" fill="{RED}"/>' + T(204 + 3 * 222 + 171, 244, L['pilot'], 10.5, 800, '#fff')
    out += (f'<line x1="190" y1="160" x2="1090" y2="160" stroke="{RED}" stroke-width="1.2" stroke-dasharray="5 5"/>'
            f'<rect x="440" y="138" width="400" height="44" rx="22" fill="{BLUE}"/>' + T(640, 158, L['api'], 15, 800, '#fff') + T(640, 174, L['api2'], 10.5, 600, '#CFE0F5'))
    for y1, y2 in ((216, 186), (134, 104)):
        out += f'<line x1="330" y1="{y1}" x2="330" y2="{y2}" stroke="{BLUE}" stroke-width="2.2" marker-end="url(#{k}b)"/>'
        out += f'<line x1="950" y1="{y2}" x2="950" y2="{y1}" stroke="{NAVY}" stroke-width="2" stroke-dasharray="4 3" marker-end="url(#{k}n)"/>'
    out += T(342, 124, L['up'], 12, 700, BLUE, 'start') + T(938, 124, L['down'], 12, 700, NAVY, 'end')
    return f'<svg class="role-pc" viewBox="0 0 1100 310" aria-hidden="true">{out}</svg>'


def role_m(lang, k='rolm'):
    L = ROLE[lang]
    out = defs(k)
    out += T(14, 16, f"{L['it']} · {L['it2']}", 12, 800, SUB, 'start')
    out += f'<rect x="6" y="26" width="328" height="100" rx="8" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>'
    out += f'<rect x="6" y="222" width="328" height="100" rx="8" fill="{NAVY}"/>'
    for i in range(4):
        x, dy = 16 + (i % 2) * 158, (i // 2) * 44
        out += f'<rect x="{x}" y="{36 + dy}" width="150" height="36" rx="5" fill="{LIGHT}"/>' + T(x + 75, 58 + dy, L['top'][i], L['fsm'], 700, NAVY)
        out += f'<rect x="{x}" y="{232 + dy}" width="150" height="36" rx="5" fill="#fff"/>' + T(x + 75, 254 + dy, L['bot'][i], L['fsm'], 700, NAVY)
    out += f'<rect x="{174 + 92}" y="{232 + 44 + 27}" width="60" height="18" rx="9" fill="{RED}"/>' + T(174 + 122, 232 + 44 + 39.5, L['pilot'], 9.5, 800, '#fff')
    out += (f'<line x1="6" y1="174" x2="334" y2="174" stroke="{RED}" stroke-width="1.2" stroke-dasharray="5 5"/>'
            f'<rect x="40" y="152" width="260" height="44" rx="22" fill="{BLUE}"/>' + T(170, 171, L['api'], 13, 800, '#fff') + T(170, 187, L['api2'], 9.5, 600, '#CFE0F5'))
    for y1, y2 in ((218, 200), (148, 130)):
        out += f'<line x1="22" y1="{y1}" x2="22" y2="{y2}" stroke="{BLUE}" stroke-width="2" marker-end="url(#{k}b)"/>'
        out += f'<line x1="318" y1="{y2}" x2="318" y2="{y1}" stroke="{NAVY}" stroke-width="1.8" stroke-dasharray="4 3" marker-end="url(#{k}n)"/>'
    out += T(30, 143, L['up'], 10, 700, BLUE, 'start') + T(310, 143, L['down'], 10, 700, NAVY, 'end')
    out += T(14, 340, f"{L['me']} · {L['me2']}", 12, 800, BLUE, 'start')
    return f'<svg class="role-m" viewBox="0 0 340 350" aria-hidden="true">{out}</svg>'


ICONS.update({
 'mesmon': ic(f'<rect x="8" y="12" width="48" height="32" rx="3" fill="#fff" stroke="{BLUE}" stroke-width="2"/><text x="32" y="32" font-size="11" font-weight="800" fill="{NAVY}" text-anchor="middle">MES</text>'
              f'<rect x="28" y="44" width="8" height="6" fill="{NAVY}"/><rect x="20" y="50" width="24" height="4" rx="1" fill="{NAVY}"/>'),
 'aichip': ic(f'<rect x="18" y="18" width="28" height="28" rx="4" fill="{NAVY}"/>' + ''.join(f'<line x1="{23 + i * 9}" y1="11" x2="{23 + i * 9}" y2="18" stroke="{NAVY}" stroke-width="2"/><line x1="{23 + i * 9}" y1="46" x2="{23 + i * 9}" y2="53" stroke="{NAVY}" stroke-width="2"/><line x1="11" y1="{23 + i * 9}" x2="18" y2="{23 + i * 9}" stroke="{NAVY}" stroke-width="2"/><line x1="46" y1="{23 + i * 9}" x2="53" y2="{23 + i * 9}" stroke="{NAVY}" stroke-width="2"/>' for i in range(3))
              + '<text x="32" y="36.5" font-size="12" font-weight="800" fill="#fff" text-anchor="middle">AI</text>'),
 'aiplc': ic(f'<rect x="7" y="8" width="22" height="22" rx="4" fill="{NAVY}"/><text x="18" y="23" font-size="10" font-weight="800" fill="#fff" text-anchor="middle">AI</text>'
             f'<path d="M30 19 H42 V30" fill="none" stroke="{RED}" stroke-width="2.4" stroke-dasharray="4 3"/><path d="M37 27 l5 6 l5 -6" fill="none" stroke="{RED}" stroke-width="2.4"/>'
             f'<rect x="26" y="36" width="32" height="20" rx="3" fill="#fff" stroke="{BLUE}" stroke-width="2"/><text x="42" y="50" font-size="9.5" font-weight="800" fill="{BLUE}" text-anchor="middle">PLC</text>'),
})
ROLE_ICONS = {'me': ['newpanel', 'vfd', 'cloudup', 'aiplc'], 'it': ['mesmon', 'aichip', 'h2data', 'crew']}


def role_block(lang):
    """좌: 동인엔시스(현장 OT) · 가운데: 표준 API 다리 · 우: IT기업(플랫폼). HTML 카드 + 아이콘"""
    L = ROLE[lang]
    tiles = lambda names, labels, pilot=None: ''.join(
        f'<li>{ICONS[n]}<span>{e(t)}</span>' + (f'<em>{e(pilot)}</em>' if pilot and j == 3 else '') + '</li>' for j, (n, t) in enumerate(zip(names, labels)))
    arrow_r = '<svg viewBox="0 0 120 16" aria-hidden="true"><line x1="2" y1="8" x2="110" y2="8" stroke="#1857A5" stroke-width="2.4"/><path d="M104 2 L116 8 L104 14" fill="none" stroke="#1857A5" stroke-width="2.4"/></svg>'
    arrow_l = '<svg viewBox="0 0 120 16" aria-hidden="true"><line x1="10" y1="8" x2="118" y2="8" stroke="#0A2A55" stroke-width="2" stroke-dasharray="5 4"/><path d="M16 2 L4 8 L16 14" fill="none" stroke="#0A2A55" stroke-width="2.2"/></svg>'
    label = e(f"{L['me']}({L['me2']}): {', '.join(L['bot'])} ↔ {L['api']} ↔ {L['it']}({L['it2']}): {', '.join(L['top'])}", quote=True)
    return (f'<!--wd:role--><div class="role-fig rv" role="img" aria-label="{label}"><div class="r2">'
            f'<div class="r2-side r2-me"><h4>{L["me"]}</h4><h3>{e(L["me2"])}</h3><ul>{tiles(ROLE_ICONS["me"], L["bot"], L["pilot"])}</ul></div>'
            f'<div class="r2-bridge"><div class="r2-ar"><span>{e(L["up"])}</span>{arrow_r}</div>'
            f'<div class="r2-api"><b>{e(L["api"])}</b><small>{e(L["api2"])}</small></div>'
            f'<div class="r2-ar r2-back">{arrow_l}<span>{e(L["down"])}</span></div></div>'
            f'<div class="r2-side r2-it"><h4>{L["it"]}</h4><h3>{e(L["it2"])}</h3><ul>{tiles(ROLE_ICONS["it"], L["top"])}</ul></div>'
            f'</div><p class="role-cap">{e(L["cap"])}</p></div><!--/wd:role-->')


ROLE_RE = r'<!--wd:role-->.*?<!--/wd:role-->|<div class="role rv"[^>]*>.*?</ul>\s*</div>\s*<div[^>]*>.*?</ul>\s*</div>\s*</div>'


def apply_role(site):
    for lang, pre in (('ko', ''), ('en', 'en/')):
        for page in ('index', 'partner'):
            f = os.path.join(site, pre + page + '.html'); t = open(f, encoding='utf-8', newline='').read()
            m = re.search(ROLE_RE, t, re.S)
            if m:
                t = t[:m.start()] + role_block(lang) + t[m.end():]
                open(f, 'w', encoding='utf-8', newline='').write(t); print('역할 그림', f)


def apply(site):
    for lang, pre in (('ko', ''), ('en', 'en/')):
        f = os.path.join(site, pre + 'index.html'); t = open(f, encoding='utf-8', newline='').read()
        m = re.search(r'<!--wd:cmp-->.*?<!--/wd:cmp-->|<div class="row old">.*?<div class="legend">.*?</div>', t, re.S)
        if m:   # 2026.12.30 메인 비교 그림을 뺐다(대표 의견): 그림이 없으면 건너뛴다(바로 아래 95초 영상이 같은 이야기)
            t = t[:m.start()] + cmp_block(lang) + t[m.end():]
            open(f, 'w', encoding='utf-8', newline='').write(t); print('바꿈', f)
        for page in CHECK_ICONS:
            f = os.path.join(site, pre + page + '.html'); t = open(f, encoding='utf-8', newline='').read()
            m = re.search(r'<!--wd:pain-->.*?<!--/wd:pain-->|<div class="check-grid rv">.*?</div>\s*</div>', t, re.S)
            texts = re.findall(r'<div class="check-item">(.*?)</div>', m.group(0)) or re.findall(r'</svg><p>(.*?)</p></div>', m.group(0))
            assert len(texts) == len(CHECK_ICONS[page]), f
            t = t[:m.start()] + pain_grid(page, texts) + t[m.end():]
            open(f, 'w', encoding='utf-8', newline='').write(t); print('바꿈', f)


if __name__ == '__main__':
    _root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
    apply(_root)
    apply_role(_root)
