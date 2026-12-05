"""상세페이지 '그림으로 설명하는 카드' (AI 예지보전 페이지 .aiw/.pt-card 형식과 같음).

쓰는 법:
  python _src/seo/why_diagrams.py      # 국·영문 5쪽의 카드 줄을 그림 카드로 바꿔 씀
  (build_plc_page.py 도 cards('plc', lang) 로 같은 카드를 씀)

대상 카드 줄: 제조기업 도입(benefit-grid), 스마트공장·제어반 제작·PLC·수소(why-txt).
그림은 인라인 SVG(360x190). 글자는 국문/영문 표를 따로 둔다.
"""
import html, os, re, sys

INK, SUB, BLUE, NAVY, LIGHT, LINE, RED, GREEN = '#111B2E', '#5A6577', '#1857A5', '#0A2A55', '#EAF1FA', '#C9D3E0', '#E83E30', '#1E9E5A'
e = html.escape


def T(x, y, s, size=12, w=700, fill=INK, anchor='middle'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{e(s)}</text>'


def flow(d, color=BLUE, width=1.6):
    return f'<path class="pt-flow" d="{d}" fill="none" stroke="{color}" stroke-width="{width}"/>'


def motor(x, y, w=64, h=44):
    fins = ''.join(f'<line x1="{x + 10 + i * (w - 20) / 3:.1f}" y1="{y + 8}" x2="{x + 10 + i * (w - 20) / 3:.1f}" y2="{y + h - 8}" stroke="{LINE}" stroke-width="2"/>' for i in range(4))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="#fff" stroke="{BLUE}" stroke-width="2"/>{fins}'
            f'<rect x="{x + w}" y="{y + h / 2 - 6}" width="12" height="12" rx="2" fill="{BLUE}"/>'
            f'<rect x="{x + 10}" y="{y + h}" width="{w - 20}" height="7" rx="2" fill="{LINE}"/>')


def panel(x, y, w=60, h=106, hl=False):
    sw = 2.4 if hl else 2
    st = BLUE if hl else INK
    sx, sy, swd = x + 10, y + 12, w - 20
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#fff" stroke="{st}" stroke-width="{sw}"/>'
            f'<rect x="{sx}" y="{sy}" width="{swd}" height="{h * .2:.0f}" rx="2" fill="{NAVY}"/>'
            f'<path d="M{sx + 4} {sy + h * .15:.0f} l{swd * .2:.0f} -6 l{swd * .2:.0f} 4 l{swd * .25:.0f} -8 l{swd * .2:.0f} 5" fill="none" stroke="#7FB3F5" stroke-width="1.5"/>'
            f'<circle cx="{x + w * .32:.1f}" cy="{y + h * .42:.0f}" r="4" fill="{GREEN}"/><circle cx="{x + w * .5:.1f}" cy="{y + h * .42:.0f}" r="4" fill="{RED}"/><circle cx="{x + w * .68:.1f}" cy="{y + h * .42:.0f}" r="4" fill="#E8A33D"/>'
            + ''.join(f'<line x1="{x + w * .28:.0f}" y1="{y + h * .66 + i * 6:.0f}" x2="{x + w * .72:.0f}" y2="{y + h * .66 + i * 6:.0f}" stroke="{LINE}" stroke-width="2"/>' for i in range(4)))


def cyl(x, y, w=54, h=50):
    r = w / 2
    return (f'<path d="M{x} {y} v{h} a{r} 8 0 0 0 {w} 0 v-{h}" fill="#fff" stroke="{BLUE}" stroke-width="2"/>'
            f'<ellipse cx="{x + r}" cy="{y}" rx="{r}" ry="8" fill="{LIGHT}" stroke="{BLUE}" stroke-width="2"/>'
            f'<path d="M{x} {y + h * .35:.0f} a{r} 8 0 0 0 {w} 0 M{x} {y + h * .7:.0f} a{r} 8 0 0 0 {w} 0" fill="none" stroke="{LINE}" stroke-width="1.5"/>')


def pill(cx, cy, w, s, fill=NAVY, color='#fff', size=11):
    return (f'<rect x="{cx - w / 2}" y="{cy - 11}" width="{w}" height="22" rx="11" fill="{fill}"/>'
            + T(cx, cy + 4, s, size, 700, color))


def arrow_defs(k):
    return (f'<defs><marker id="{k}b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{BLUE}"/></marker>'
            f'<marker id="{k}r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{RED}"/></marker></defs>')


# ---------- 아이콘 (48x48 상자 기준) ----------
def ic_ship(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M2 30 L46 30 L40 42 L8 42 Z" fill="{BLUE}"/>'
            f'<rect x="12" y="16" width="18" height="14" rx="1" fill="#fff" stroke="{BLUE}" stroke-width="2"/><rect x="31" y="8" width="7" height="22" fill="{NAVY}"/>'
            f'<path d="M0 47 q6 -4 12 0 t12 0 t12 0 t12 0" fill="none" stroke="#7FB3F5" stroke-width="2"/></g>')


def ic_tank(x, y, s=1.0, label='LNG'):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="2" y="12" width="44" height="24" rx="12" fill="{LIGHT}" stroke="{BLUE}" stroke-width="2"/>'
            f'<line x1="12" y1="36" x2="10" y2="46" stroke="{INK}" stroke-width="2"/><line x1="36" y1="36" x2="38" y2="46" stroke="{INK}" stroke-width="2"/>'
            f'<text x="24" y="28" font-size="10" font-weight="800" fill="{BLUE}" text-anchor="middle">{e(label)}</text></g>')


def ic_station(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="0" y="4" width="48" height="6" rx="1" fill="{NAVY}"/>'
            f'<rect x="6" y="10" width="4" height="34" fill="{LINE}"/><rect x="38" y="10" width="4" height="34" fill="{LINE}"/>'
            f'<rect x="17" y="20" width="15" height="24" rx="2" fill="#fff" stroke="{BLUE}" stroke-width="2"/><rect x="20" y="24" width="9" height="6" fill="{NAVY}"/>'
            f'<text x="24.5" y="40" font-size="7" font-weight="800" fill="{BLUE}" text-anchor="middle">H2</text><line x1="0" y1="45" x2="48" y2="45" stroke="{INK}" stroke-width="2"/></g>')


def ic_plant(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M2 44 V24 L14 16 V24 L26 16 V24 L38 16 V44 Z" fill="{LIGHT}" stroke="{BLUE}" stroke-width="2" stroke-linejoin="round"/>'
            f'<rect x="38" y="4" width="8" height="40" fill="#fff" stroke="{BLUE}" stroke-width="2"/><rect x="8" y="30" width="7" height="7" fill="{BLUE}"/><rect x="21" y="30" width="7" height="7" fill="{BLUE}"/></g>')


def ic_rig(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="2" y="18" width="22" height="20" rx="3" fill="#fff" stroke="{BLUE}" stroke-width="2"/>'
            f'<circle cx="35" cy="28" r="10" fill="{LIGHT}" stroke="{BLUE}" stroke-width="2"/><circle cx="35" cy="28" r="3" fill="{BLUE}"/>'
            f'<line x1="24" y1="28" x2="25" y2="28" stroke="{BLUE}" stroke-width="3"/><path d="M35 18 V8 H46" fill="none" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="0" y="40" width="48" height="5" rx="1" fill="{LINE}"/></g>')


# ---------- 그림 ----------
def d_record(L, k):
    ax = ''.join(T(212 + i * 30, 132, a, 9, 600, SUB) for i, a in enumerate(L['axis']))
    return (motor(12, 78) + T(44, 150, L['motor'], 12.5)
            + flow('M88 100 H112') + panel(112, 42) + T(142, 168, L['panel'], 12)
            + flow('M172 92 H196')
            + f'<rect x="196" y="30" width="152" height="112" rx="6" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>'
            + T(208, 47, L['log'], 11, 700, INK, 'start')
            + f'<polyline points="210,80 232,76 252,82 272,74 292,78 312,72 334,76" fill="none" stroke="{BLUE}" stroke-width="2"/>'
            + f'<polyline points="210,100 232,96 252,102 272,98 292,104 312,98 334,100" fill="none" stroke="{NAVY}" stroke-width="2"/>'
            + f'<polyline points="210,114 232,112 252,116 272,110 292,114 312,112 334,113" fill="none" stroke="#E8A33D" stroke-width="2"/>'
            + ax + T(272, 168, L['cap'], 12, 700, BLUE))


def d_alarm(L, k):
    return (f'<rect x="12" y="26" width="200" height="120" rx="6" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>'
            + f'<line x1="22" y1="62" x2="202" y2="62" stroke="{RED}" stroke-width="1.5" stroke-dasharray="5 4"/>' + T(24, 55, L['limit'], 10, 700, RED, 'start')
            + f'<polyline points="24,112 50,106 74,114 98,104 122,110 144,98 160,84 172,50 186,92 200,100" fill="none" stroke="{BLUE}" stroke-width="2.2" stroke-linejoin="round"/>'
            + f'<circle class="pt-blink" cx="172" cy="50" r="7" fill="none" stroke="{RED}" stroke-width="2"/>'
            + T(112, 168, L['sig'], 11.5, 700, INK)
            + flow('M214 70 H246', RED, 2)
            + f'<rect x="250" y="20" width="80" height="136" rx="12" fill="#fff" stroke="{INK}" stroke-width="2"/><rect x="258" y="34" width="64" height="106" rx="3" fill="{LIGHT}"/>'
            + f'<rect x="263" y="44" width="54" height="28" rx="4" fill="{RED}"/>' + T(290, 62.5, L['alert'], 11.5, 800, '#fff')
            + T(290, 94, L['tag'], 9.5, 700, INK) + T(290, 114, '4.8 mm/s', 11, 800, RED)
            + T(290, 176, L['phone'], 11.5, 700, INK))


def d_onepanel(L, k):
    boxes = ''.join(f'<rect x="20" y="{34 + i * 38}" width="120" height="28" rx="4" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>' + T(80, 52 + i * 38, s, 11.5, 600, SUB) for i, s in enumerate(L['old']))
    return (arrow_defs(k) + T(80, 22, L['before'], 11, 700, SUB) + boxes + T(80, 162, L['oldcap'], 10.5, 500, SUB)
            + f'<line x1="150" y1="88" x2="204" y2="88" stroke="{BLUE}" stroke-width="2" marker-end="url(#{k}b)"/>'
            + panel(232, 24, 72, 118, True) + T(268, 162, L['new'], 12.5, 800, INK) + T(268, 180, L['newcap'], 10.5, 700, BLUE))


def d_oneteam(L, k):
    return (f'<path d="M20 34 V26 H340 V34" fill="none" stroke="{BLUE}" stroke-width="1.5"/>' + pill(180, 26, L['pw'], L['bracket'])
            + motor(14, 90, 58, 40) + T(46, 152, L['eq'], 12)
            + flow('M84 110 H130') + T(107, 128, L['wire'], 9.5, 600, SUB)
            + panel(130, 48) + T(160, 172, L['panel'], 12)
            + flow('M190 100 H270') + T(230, 92, L['data'], 9.5, 600, SUB)
            + cyl(272, 76) + T(299, 152, L['server'], 12))


def d_retrofit(L, k):
    m = ''.join(motor(16 + i * 88, 100, 52, 34) for i in range(2))
    ghost = ''.join(f'<rect x="{192 + i * 88}" y="100" width="52" height="34" rx="7" fill="none" stroke="{LINE}" stroke-width="2" stroke-dasharray="4 4"/>' for i in range(2))
    return (f'<rect x="64" y="14" width="168" height="36" rx="6" fill="{NAVY}"/>' + T(148, 37, L['box'], 11.5, 700, '#fff')
            + pill(296, 32, L['kw'], L['keep'], '#E6F5EC', '#1E7A48', 10.5)
            + flow('M148 50 C148 76 42 72 42 100') + flow('M148 50 C148 76 130 72 130 100')
            + f'<path d="M148 50 C148 76 218 72 218 100 M148 50 C148 76 306 72 306 100" fill="none" stroke="{LINE}" stroke-width="1.5" stroke-dasharray="4 4"/>'
            + m + ghost + T(86, 164, L['start'], 12, 800, BLUE) + T(262, 164, L['more'], 11.5, 600, SUB))


def d_site(L, k):
    return (arrow_defs(k)
            + f'<rect x="10" y="60" width="226" height="122" rx="10" fill="#fff" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="5 4"/>' + T(24, 80, L['site'], 11.5, 800, BLUE, 'start')
            + f'<rect x="26" y="94" width="72" height="56" rx="6" fill="{LIGHT}" stroke="{BLUE}" stroke-width="2"/>' + T(62, 127, 'PLC', 14, 800, BLUE)
            + T(62, 170, L['final'], 10.5, 700, INK)
            + f'<line x1="100" y1="122" x2="146" y2="122" stroke="{BLUE}" stroke-width="2.2" marker-end="url(#{k}b)"/>' + T(122, 112, L['ctrl'], 10, 700, BLUE)
            + motor(150, 104, 56, 36) + T(184, 166, L['eq'], 10.5, 700, INK)
            + flow('M62 94 C62 40 210 38 270 42')
            + f'<rect x="150" y="28" width="16" height="13" rx="2" fill="{BLUE}"/><path d="M153 28 v-4 a5 5 0 0 1 10 0 v4" fill="none" stroke="{BLUE}" stroke-width="2"/>'
            + T(170, 20, L['tls'], 10, 700, BLUE, 'start')
            + cyl(276, 36) + T(303, 112, L['server'], 12)
            + f'<circle cx="303" cy="132" r="9" fill="{RED}"/><path d="M299 128 l8 8 M307 128 l-8 8" stroke="#fff" stroke-width="2"/>'
            + T(303, 158, L['no'], 10.5, 700, RED))


def d_steps(L, k, hl):
    out = arrow_defs(k) + f'<path d="M14 42 V34 H346 V42" fill="none" stroke="{BLUE}" stroke-width="1.5"/>' + pill(180, 34, L['pw'], L['bracket'])
    for i, (s, sub) in enumerate(zip(L['steps'], L['subs'])):
        x, y, w, h = 10 + i * 68, 66, 66, 52
        pts = f'{x},{y} {x + w - 10},{y} {x + w},{y + h / 2} {x + w - 10},{y + h} {x},{y + h}' + ('' if i == 0 else f' {x + 10},{y + h / 2}')
        on = i == hl
        out += f'<polygon points="{pts}" fill="{NAVY if on else LIGHT}" stroke="{BLUE}" stroke-width="1.2"/>'
        out += T(x + w / 2 + (0 if i == 0 else 3), y + h / 2 + 4.5, s, 12 if len(s) <= 6 else 10.5, 800, '#fff' if on else BLUE)
        out += T(x + w / 2, 140, sub, 9.5, 600, SUB)
    return out + T(180, 174, L['foot'], 11.5, 800, BLUE)


def d_fat(L, k):
    rows = ''
    for i, s in enumerate(L['items']):
        y = 64 + i * 24
        rows += f'<circle cx="38" cy="{y - 4}" r="7" fill="{GREEN}"/><path d="M34.5 {y - 4} l2.5 2.5 l4.5 -5" fill="none" stroke="#fff" stroke-width="1.8"/>' + T(52, y, s, 11, 600, INK, 'start')
    return (f'<rect x="16" y="18" width="172" height="156" rx="6" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>' + T(30, 40, L['title'], 12, 800, INK, 'start')
            + rows + T(52, 162, L['more'], 10.5, 700, SUB, 'start')
            + flow('M190 96 H234')
            + f'<path d="M240 24 H318 L336 42 V150 H240 Z" fill="#fff" stroke="{INK}" stroke-width="2"/><path d="M318 24 V42 H336" fill="none" stroke="{INK}" stroke-width="2"/>'
            + T(288, 56, L['report'], 12, 800, NAVY)
            + ''.join(f'<line x1="254" y1="{72 + i * 12}" x2="{322 - (i % 2) * 18}" y2="{72 + i * 12}" stroke="{LINE}" stroke-width="2"/>' for i in range(4))
            + f'<circle cx="314" cy="124" r="15" fill="none" stroke="{RED}" stroke-width="2"/>' + T(314, 127.5, 'PASS', 8.5, 800, RED)
            + T(288, 176, L['ship'], 11.5, 700, BLUE))


def d_sites(L, k):
    icons = [ic_ship, lambda x, y: ic_tank(x, y, 1, 'LNG'), ic_station, ic_plant]
    out = ''
    for i, ((t, s), ic) in enumerate(zip(L['tiles'], icons)):
        x, y = 12 + (i % 2) * 176, 14 + (i // 2) * 86
        out += f'<rect x="{x}" y="{y}" width="160" height="76" rx="6" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>' + ic(x + 12, y + 14)
        out += T(x + 70, y + 35, t, 12.5, 800, INK, 'start') + T(x + 70, y + 55, s, 10, 600, SUB, 'start')
    return out


def d_refs3(L, k):
    icons = [ic_station, ic_rig, ic_ship]
    out = ''
    for i, ((t, s), ic) in enumerate(zip(L['tiles'], icons)):
        x = 10 + i * 118
        out += f'<rect x="{x}" y="16" width="104" height="158" rx="6" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>' + ic(x + 21, 34, 1.3)
        out += T(x + 52, 128, t, 11.5, 800, INK) + T(x + 52, 150, s, 10, 600, SUB)
    return out


def d_loop(L, k):
    return (arrow_defs(k)
            + f'<rect x="120" y="12" width="120" height="46" rx="9" fill="{NAVY}"/>' + T(180, 33, L['ai'], 13.5, 800, '#fff') + T(180, 50, L['ai2'], 10, 600, '#9CC0EE')
            + f'<rect x="14" y="118" width="128" height="56" rx="9" fill="#fff" stroke="{BLUE}" stroke-width="2"/>' + T(78, 142, 'PLC', 14, 800, BLUE) + T(78, 161, L['plc2'], 10, 600, SUB)
            + motor(240, 122, 70, 44) + T(282, 186, L['eq'], 11, 700, INK)
            + f'<line x1="144" y1="146" x2="234" y2="146" stroke="{BLUE}" stroke-width="2" marker-end="url(#{k}b)"/>' + T(189, 138, L['run'], 10.5, 700, BLUE)
            + flow('M300 118 C300 70 280 36 244 36') + T(316, 80, L['data'], 10.5, 700, BLUE, 'end')
            + f'<path d="M118 36 C70 36 60 70 66 112" fill="none" stroke="{RED}" stroke-width="2" marker-end="url(#{k}r)"/>' + T(44, 76, L['set'], 10.5, 700, RED))


def d_station(L, k):
    chips = ''.join(f'<rect x="220" y="{66 + i * 24}" width="112" height="19" rx="3" fill="{LIGHT}"/>' + T(276, 80 + i * 24, s, 10.5, 700, BLUE) for i, s in enumerate(L['chips']))
    return (f'<rect x="20" y="40" width="34" height="96" rx="17" fill="{LIGHT}" stroke="{BLUE}" stroke-width="2"/>' + T(37, 92, 'LH2', 10, 800, BLUE)
            + f'<rect x="70" y="46" width="92" height="8" rx="1" fill="{NAVY}"/><rect x="84" y="54" width="5" height="82" fill="{LINE}"/><rect x="143" y="54" width="5" height="82" fill="{LINE}"/>'
            + f'<rect x="104" y="90" width="22" height="46" rx="3" fill="#fff" stroke="{BLUE}" stroke-width="2"/><rect x="108" y="96" width="14" height="9" fill="{NAVY}"/>'
            + f'<line x1="12" y1="137" x2="172" y2="137" stroke="{INK}" stroke-width="2"/>'
            + flow('M172 96 H204')
            + f'<rect x="206" y="32" width="140" height="106" rx="6" fill="#fff" stroke="{INK}" stroke-width="2"/>' + T(276, 54, L['sys'], 11.5, 800, INK) + chips
            + T(92, 162, L['st'], 11.5, 800, INK) + T(276, 162, L['op'], 11.5, 700, BLUE))


def d_patent(L, k):
    return (ic_ship(26, 30, 2.2) + T(79, 158, L['ship'], 11.5, 800, INK) + T(79, 176, L['ship2'], 10, 600, SUB)
            + flow('M146 84 H206')
            + f'<rect x="232" y="16" width="84" height="104" rx="4" fill="{LIGHT}" stroke="{BLUE}" stroke-width="1.5"/>'
            + f'<rect x="222" y="24" width="84" height="104" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/>' + T(264, 54, L['pat'], 13, 800, NAVY)
            + ''.join(f'<line x1="234" y1="{70 + i * 11}" x2="{294 - (i % 2) * 16}" y2="{70 + i * 11}" stroke="{LINE}" stroke-width="2"/>' for i in range(3))
            + f'<circle cx="290" cy="110" r="9" fill="{RED}"/>'
            + f'<rect x="204" y="140" width="66" height="22" rx="11" fill="{NAVY}"/>' + T(237, 155, L['g'], 10.5, 700, '#fff')
            + f'<rect x="276" y="140" width="66" height="22" rx="11" fill="{LIGHT}"/>' + T(309, 155, L['f'], 10.5, 700, BLUE)
            + T(273, 182, L['tech'], 10, 600, SUB))


def d_lng(L, k):
    tank = lambda x, s, fill: (f'<rect x="{x}" y="56" width="110" height="50" rx="25" fill="{fill}" stroke="{BLUE}" stroke-width="2"/>'
                               f'<line x1="{x + 24}" y1="106" x2="{x + 20}" y2="122" stroke="{INK}" stroke-width="2"/><line x1="{x + 86}" y1="106" x2="{x + 90}" y2="122" stroke="{INK}" stroke-width="2"/>'
                               + T(x + 55, 87, s, 17, 800, BLUE))
    return (tank(14, 'LNG', LIGHT) + tank(236, 'H2', '#fff')
            + flow('M128 81 H232', RED, 2) + pill(180, 58, L['pw'], L['know'])
            + T(69, 148, L['l1'], 11.5, 800, INK) + T(69, 166, L['l2'], 10, 600, SUB)
            + T(291, 148, L['r1'], 11.5, 800, INK) + T(291, 166, L['r2'], 10, 600, SUB))


# ---------- 글자 ----------
TX = {
 'record': {'ko': dict(motor='모터', panel='지능형 제어반', log='운전 기록', axis=['00', '06', '12', '18', '24시'], cap='24시간 자동 기록'),
            'en': dict(motor='Motor', panel='Smart panel', log='Run log', axis=['0h', '6h', '12h', '18h', '24h'], cap='Logged 24/7')},
 'alarm': {'ko': dict(limit='기준값', sig='진동 · 온도 · 전류', alert='경고', tag='P-101 진동', phone='담당자 휴대폰'),
           'en': dict(limit='Limit', sig='Vibration · temp · current', alert='ALERT', tag='P-101 vibration', phone='Your phone')},
 'onepanel': {'ko': dict(before='기존', old=['제어반', '수집장비', '게이트웨이'], oldcap='장비 3종 · 배선 따로', new='지능형 제어반 1면', newcap='제어 + 데이터 수집'),
              'en': dict(before='Before', old=['Control panel', 'Data logger', 'Gateway'], oldcap='3 devices, separate wiring', new='One smart panel', newcap='Control + data')},
 'oneteam': {'ko': dict(bracket='동인엔시스가 한 번에', pw=150, eq='설비', wire='현장 연결', panel='제어반', data='운전 데이터', server='데이터 서버'),
             'en': dict(bracket='One company, end to end', pw=170, eq='Equipment', wire='Wiring', panel='Panel', data='Run data', server='Data server')},
 'retrofit': {'ko': dict(box='제어반 교체 또는 Gateway', keep='설비는 그대로', kw=92, start='1~2대부터 시작', more='단계적으로 확대'),
              'en': dict(box='Panel swap or gateway', keep='Keep machines', kw=96, start='Start with 1–2', more='Add more later')},
 'site': {'ko': dict(site='현장', final='최종 제어', ctrl='제어', eq='설비', tls='데이터만 · TLS 암호화', server='서버', no='설비 직접 제어 없음'),
          'en': dict(site='Site', final='Final control', ctrl='Control', eq='Equipment', tls='Data only · TLS', server='Server', no='No direct control')},
 'steps': {'ko': dict(bracket='한 회사가 책임', pw=124, steps=['설계', '제작', 'PLC', '검사', '시운전'], subs=['도면·BOM', '조립·배선', '프로그램', '13개 항목', '현장'], foot='업체 사이 책임 공백 없음'),
           'en': dict(bracket='One company responsible', pw=176, steps=['Design', 'Build', 'PLC', 'FAT', 'Start-up'], subs=['Drawings', 'Wiring', 'Program', '13 tests', 'On site'], foot='No gaps between vendors')},
 'fat': {'ko': dict(title='공장검사 13개 항목', items=['절연저항', '내전압', '인터록', 'I/O 점별 확인'], more='+ 9개 항목', report='성적서', ship='성적서와 함께 출하'),
         'en': dict(title='13-item factory test', items=['Insulation', 'Dielectric withstand', 'Interlocks', 'Every I/O point'], more='+ 9 more', report='Test report', ship='Ships with report')},
 'sites': {'ko': dict(tiles=[('친환경 선박', '전기추진 제어'), ('LNG FGSS', '연료가스 공급'), ('액화수소충전소', 'VFD·PLC·UPS'), ('생산 플랜트', '국내외')]),
           'en': dict(tiles=[('Green ships', 'E-propulsion'), ('LNG FGSS', 'Fuel gas supply'), ('LH2 stations', 'VFD · PLC · UPS'), ('Plants', 'Korea & abroad')])},
 'refs3': {'ko': dict(tiles=[('액화수소충전소', '충전소 제어'), ('FGSS 시험설비', '조선소'), ('전기추진 선박', '친환경 선박')]),
           'en': dict(tiles=[('LH2 station', 'Station control'), ('FGSS test rig', 'Shipyard'), ('E-propulsion', 'Green ship')])},
 'loop': {'ko': dict(ai='AI 판단', ai2='최적 운전값', plc2='제어 + 데이터 수집', eq='설비', run='운전', data='데이터', set='운전값'),
          'en': dict(ai='AI decision', ai2='Best setpoint', plc2='Control + data', eq='Equipment', run='Run', data='Data', set='Setpoint')},
 'station': {'ko': dict(sys='제어시스템', chips=['VFD 인버터', 'PLC 제어', 'UPS 비상전원'], st='상용 액화수소충전소', op='공급 · 운영 실증'),
             'en': dict(sys='Control system', chips=['VFD drives', 'PLC control', 'UPS backup'], st='Commercial LH2 station', op='Supplied · in operation')},
 'patent': {'ko': dict(ship='수소추진선박 실증', ship2='해양수산부 과제', pat='특허', g='등록 2건', f='출원 3건', tech='통합제어 기술'),
            'en': dict(ship='H2 vessel project', ship2='National R&D', pat='PATENT', g='2 granted', f='3 filed', tech='Integrated control')},
 'lng': {'ko': dict(know='제어 경험', pw=84, l1='선박 LNG FGSS', l2='BOG 압축기 제어', r1='수소 설비', r2='충전소 · 선박'),
         'en': dict(know='Know-how', pw=84, l1='Marine LNG FGSS', l2='BOG compressors', r1='Hydrogen systems', r2='Stations · vessels')},
}

DRAW = {'record': d_record, 'alarm': d_alarm, 'onepanel': d_onepanel, 'oneteam': d_oneteam, 'retrofit': d_retrofit, 'site': d_site,
        'steps1': lambda L, k: d_steps(L, k, 1), 'steps2': lambda L, k: d_steps(L, k, 2), 'fat': d_fat, 'sites': d_sites,
        'refs3': d_refs3, 'loop': d_loop, 'station': d_station, 'patent': d_patent, 'lng': d_lng}

# 페이지 → (그림, 꼬리표) 3개
PAGES = {
 'manufacturing': [('record', '01 · RECORD'), ('alarm', '02 · ALARM'), ('onepanel', '03 · ONE PANEL')],
 'smart-factory': [('oneteam', '01 · ONE TEAM'), ('retrofit', '02 · RETROFIT'), ('site', '03 · SAFETY')],
 'control-panel-manufacturing': [('steps1', '01 · ONE COMPANY'), ('fat', '02 · FAT'), ('sites', '03 · REFERENCE')],
 'plc-programming': [('steps2', '01 · ONE COMPANY'), ('refs3', '02 · REFERENCE'), ('loop', '03 · DATA · AI')],
 'hydrogen-control-system': [('station', '01 · REFERENCE'), ('patent', '02 · PATENT'), ('lng', '03 · LNG')],
}


def svg(name, lang, key):
    base = name[:-1] if name in ('steps1', 'steps2') else name
    return f'<svg viewBox="0 0 360 190" aria-hidden="true">{DRAW[name](TX[base][lang], key)}</svg>'


def cards(page, lang, texts):
    """texts = [(제목, 설명), ...] 3개 → .aiw 그림 카드 줄 HTML"""
    out = []
    for i, ((name, tag), (h, p)) in enumerate(zip(PAGES[page], texts)):
        key = f'wd{page[:3]}{i}'
        label = re.sub('<[^>]+>', ' ', f'{h}: {p}')
        label = html.escape(html.unescape(re.sub(r'\s+', ' ', label)).strip(), quote=True)
        out.append(f'<article class="pt-card rv"><div class="pt-fig" role="img" aria-label="{label}">{svg(name, lang, key)}</div>'
                   f'<div class="pt-body"><div class="n">{tag}</div><h3>{h}</h3><p class="pt-one">{p}</p></div></article>')
    return '<div class="aiw">' + ''.join(out) + '</div>'


BLOCK = re.compile(r'<div class="(?:why-txt|benefit-grid)"><!--ic:(?:why-txt|benefit-grid):0-->.*?</div>\s*</div>(?=\s*<div class="(?:data|corp|photo-row))', re.S)
AIW = re.compile(r'<div class="aiw"><article class="pt-card rv">.*?</article></div>(?=\s*<div class="(?:data|corp|photo-row))', re.S)
CARD2 = re.compile(r'<h3>(.*?)</h3><p class="pt-one">(.*?)</p>', re.S)
CARD = re.compile(r'<div class="(?:benefit )?rv">.*?<h4>(.*?)</h4><p>(.*?)</p></div>', re.S)


def apply(site):
    for page in PAGES:
        for lang, pre in (('ko', ''), ('en', 'en/')):
            f = os.path.join(site, pre + page + '.html')
            t = open(f, encoding='utf-8', newline='').read()
            m = BLOCK.search(t) or AIW.search(t)
            if not m:
                print('찾지 못함', f); continue
            texts = [(re.sub(r'<br\s*/?>', ' ', h).strip(), p.strip()) for h, p in (CARD.findall(m.group(0)) or CARD2.findall(m.group(0)))]
            assert len(texts) == 3, (f, texts)
            t = t[:m.start()] + cards(page, lang, texts) + t[m.end():]
            open(f, 'w', encoding='utf-8', newline='').write(t)
            print('바꿈', f)


if __name__ == '__main__':
    apply(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
