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
            n_old='2대', n_old2='현장 장비', n_new='1면', n_new2='현장 장비', nogw='별도 수집장비 없음', lc='제어 신호', ld='데이터 흐름', mq='MQTT · TLS'),
 'en': dict(cols=['Field', 'Control', 'Data collection', 'Server'], old='Typical setup', old2='PLC + extra gateway', new='Intelligent panel', new2='DONG-IN ENSIS',
            o=['Equipment', 'Control PLC', 'Separate gateway', 'Cloud'], gw2='Extra box · upkeep', same='Unchanged',
            merge='Two become one', panel='Intelligent Control Panel', chips=['Equipment control', 'Data collection'], cloud='Cloud · server', cloud2='DataHub · API',
            n_old='2', n_old2='devices on site', n_new='1', n_new2='panel on site', nogw='No extra gateway', lc='Control signal', ld='Data flow', mq='MQTT/TLS'),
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
            f'<line x1="724" y1="290" x2="774" y2="290" stroke="{BLUE}" stroke-width="2" marker-end="url(#{k}b)"/>' + T(749, 280, L['mq'], 9.5, 700, BLUE))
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
CHECK_ICONS = {'manufacturing': ['night', 'stop', 'retire', 'paper', 'oldpanel', 'grant'],
               'partner': ['plcs', 'gateway', 'shock', 'formats', 'crew', 'site']}


def pain_grid(page, texts):
    cells = ''.join(f'<div class="pain">{ICONS[n]}<p>{t}</p></div>' for n, t in zip(CHECK_ICONS[page], texts))
    return f'<!--wd:pain--><div class="pain-grid rv">{cells}</div><!--/wd:pain-->'


def apply(site):
    for lang, pre in (('ko', ''), ('en', 'en/')):
        f = os.path.join(site, pre + 'index.html'); t = open(f, encoding='utf-8', newline='').read()
        m = re.search(r'<!--wd:cmp-->.*?<!--/wd:cmp-->|<div class="row old">.*?<div class="legend">.*?</div>', t, re.S)
        t = t[:m.start()] + cmp_block(lang) + t[m.end():]
        open(f, 'w', encoding='utf-8', newline='').write(t); print('바꿈', f)
        for page in CHECK_ICONS:
            f = os.path.join(site, pre + page + '.html'); t = open(f, encoding='utf-8', newline='').read()
            m = re.search(r'<!--wd:pain-->.*?<!--/wd:pain-->|<div class="check-grid rv">.*?</div>\s*</div>', t, re.S)
            texts = re.findall(r'<div class="check-item">(.*?)</div>', m.group(0)) or re.findall(r'</svg><p>(.*?)</p></div>', m.group(0))
            assert len(texts) == 6, f
            t = t[:m.start()] + pain_grid(page, texts) + t[m.end():]
            open(f, 'w', encoding='utf-8', newline='').write(t); print('바꿈', f)


if __name__ == '__main__':
    apply(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
