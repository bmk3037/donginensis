"""수소 제어시스템(hydrogen-control-system.html·영문) #h2scope 「수소 설비별 제어 범위」"""
from kit import *

LINE = ZONE

D = {
    'ko': dict(
        aria='액화수소충전소와 수소추진선박의 제어 범위',
        rows=[
            dict(ic='h2', t='액화수소충전소', s='충전소 설비 제어',
                 eq=[('pump', '펌프'), ('oil', '열매체유 순환 장비')],
                 c=('VFD · PLC · UPS', '제어시스템 · 전력제어'), o=('실시간 감시', ['에너지 절감 · 설비 보호 · 안전 관리'])),
            dict(ic='ship', t='수소추진선박', s='시스템통합제어',
                 eq=[('fc', '연료전지'), ('tank', '수소탱크'), ('motor', '추진모터')],
                 c=('통합 제어반', '하나의 제어로 묶음'), o=('통합 감시', ['운전 · 전력 데이터 수집'])),
        ], eqf=14.5, cf=16.5, of=15.5, osf=11.5, tf=17),
    'en': dict(
        aria='Control scope for liquid hydrogen stations and hydrogen-powered vessels',
        rows=[
            dict(ic='h2', t='Liquid H2 station', s='Station control',
                 eq=[('pump', 'Pumps'), ('oil', 'Thermal oil circulation')],
                 c=('VFD · PLC · UPS', 'Control and power control'), o=('Real-time monitoring', ['Energy saving ·', 'protection · safety'])),
            dict(ic='ship', t='Hydrogen vessel', s='Integrated control',
                 eq=[('fc', 'Fuel cell'), ('tank', 'H2 tank'), ('motor', 'Propulsion motor')],
                 c=('Integrated panel', 'One control for all'), o=('Integrated monitoring', ['Operating and power data'])),
        ], eqf=13.5, cf=15.5, of=14, osf=11, tf=16),
}


def curve(x1, y1, x2, y2):
    mx = (x1 + x2) / 2
    return (f'<path d="M{x1:g} {y1:g}C{mx:g} {y1:g} {mx:g} {y2:g} {x2:g} {y2:g}" fill="none" stroke="{BLUE}" stroke-width="2" class="pt-flow"/>')


def head(x, y):
    return f'<path d="M{x - 8:g} {y - 6:g}l8 6-8 6" fill="none" stroke="{BLUE}" stroke-width="2" stroke-linejoin="round"/>'


def pc(L):
    o = []; y = 12
    for r in L['rows']:
        n = len(r['eq']); eh, gap = 44, 10
        stack = n * eh + (n - 1) * gap
        H = max(stack + 48, 150)
        o.append(R(10, y, 980, H, 14, BG, LINE, 1.2))
        cy = y + H / 2
        # 줄 이름
        o.append(R(32, cy - 26, 52, 52, 12, LB, None)); o.append(icon(r['ic'], 44, cy - 14, 28, BLUE))
        o.append(T(98, cy - 2, L['tf'], r['t'], NAVY, 800, 'start')); o.append(T(98, cy + 19, 12.5, r['s'], GRAY, 600, 'start'))
        # 설비 카드
        x0, w = 276, 214; top = cy - stack / 2
        cx, cw, ch = 560, 214, 92
        for k, (ic, name) in enumerate(r['eq']):
            ey = top + k * (eh + gap)
            o.append(R(x0, ey, w, eh, 10)); o.append(icon(ic, x0 + 14, ey + 11, 22, BLUE))
            o.append(T(x0 + 46, ey + eh / 2 + 5, L['eqf'], name, NAVY, 700, 'start'))
            o.append(curve(x0 + w, ey + eh / 2, cx - 4, cy))
        o.append(head(cx - 2, cy))
        # 가운데 제어반 (로고색)
        o.append(R(cx, cy - ch / 2, cw, ch, 12, BLUE, BLUE))
        o.append(icon('panel', cx + cw / 2 - 12, cy - ch / 2 + 12, 24, '#fff'))
        o.append(T(cx + cw / 2, cy + 12, L['cf'], r['c'][0], '#fff')); o.append(T(cx + cw / 2, cy + 31, 12, r['c'][1], SUBW, 600))
        # 감시
        ox, ow = 812, 166
        o.append(f'<path d="M{cx + cw:g} {cy:g}H{ox - 4:g}" fill="none" stroke="{BLUE}" stroke-width="2" class="pt-flow"/>'); o.append(head(ox - 2, cy))
        oh = ch + 14 * (len(r['o'][1]) - 1); top = cy - oh / 2
        o.append(R(ox, top, ow, oh, 12, '#fff', BLUE, 1.5))
        o.append(icon('dash', ox + ow / 2 - 12, top + 12, 24, BLUE))
        o.append(T(ox + ow / 2, top + 58, L['of'], r['o'][0], NAVY))
        for i, ln in enumerate(r['o'][1]):
            o.append(T(ox + ow / 2, top + 77 + i * 14, L['osf'], ln, GRAY, 600))
        y += H + 14
    return f'<svg class="sf-pc" viewBox="0 0 1000 {y - 2:g}" role="img" aria-label="{L["aria"]}">' + ''.join(o) + '</svg>'


def mob(L):
    o = []; y = 6
    for r in L['rows']:
        n = len(r['eq'])
        H = 330
        o.append(R(6, y, 328, H, 14, BG, LINE, 1.2))
        o.append(R(20, y + 16, 44, 44, 11, LB, None)); o.append(icon(r['ic'], 30, y + 26, 24, BLUE))
        o.append(T(76, y + 36, 15, r['t'], NAVY, 800, 'start')); o.append(T(76, y + 54, 11.5, r['s'], GRAY, 600, 'start'))
        # 설비 칩: 한 줄에 n개
        cw = (300 - (n - 1) * 8) / n; cy0 = y + 76
        for k, (ic, name) in enumerate(r['eq']):
            x = 20 + k * (cw + 8)
            o.append(R(x, cy0, cw, 62, 10)); o.append(icon(ic, x + cw / 2 - 11, cy0 + 9, 22, BLUE))
            words = name.split(' ') if len(name) > 12 else [name]
            if len(words) > 1:
                half = (len(words) + 1) // 2
                o.append(T(x + cw / 2, cy0 + 44, 10.5, ' '.join(words[:half]), NAVY, 700)); o.append(T(x + cw / 2, cy0 + 56, 10.5, ' '.join(words[half:]), NAVY, 700))
            else:
                o.append(T(x + cw / 2, cy0 + 49, 12, name, NAVY, 700))
        a1 = cy0 + 62
        o.append(f'<path d="M170 {a1 + 2:g}V{a1 + 20:g}" fill="none" stroke="{BLUE}" stroke-width="2" class="pt-flow"/><path d="M164 {a1 + 14:g}l6 8 6-8" fill="none" stroke="{BLUE}" stroke-width="2" stroke-linejoin="round"/>')
        by = a1 + 24
        o.append(R(20, by, 300, 64, 12, BLUE, BLUE)); o.append(icon('panel', 36, by + 20, 24, '#fff'))
        o.append(T(72, by + 29, 14.5, r['c'][0], '#fff', 800, 'start')); o.append(T(72, by + 47, 11, r['c'][1], SUBW, 600, 'start'))
        a2 = by + 64
        o.append(f'<path d="M170 {a2 + 2:g}V{a2 + 20:g}" fill="none" stroke="{BLUE}" stroke-width="2" class="pt-flow"/><path d="M164 {a2 + 14:g}l6 8 6-8" fill="none" stroke="{BLUE}" stroke-width="2" stroke-linejoin="round"/>')
        my = a2 + 24
        o.append(R(20, my, 300, 64, 12, '#fff', BLUE, 1.5)); o.append(icon('dash', 36, my + 20, 24, BLUE))
        o.append(T(72, my + 29, 14, r['o'][0], NAVY, 800, 'start')); o.append(T(72, my + 47, 11, ' '.join(r['o'][1]), GRAY, 600, 'start'))
        H = my + 64 + 14 - y
        o[len(o) - 0:]  # noqa
        y += H + 12
    # 구역 높이를 실제 내용에 맞춤
    body = ''.join(o).replace(f'height="330"', f'height="{H:g}"')
    return f'<svg class="sf-m" viewBox="0 0 340 {y - 6:g}" role="img" aria-label="{L["aria"]}">' + body + '</svg>'



def build(root):
    replace_pair(f"{root}/hydrogen-control-system.html", '<p class="sfig-t">수소 설비별 제어 범위</p>', pc(D["ko"]) + mob(D["ko"]))
    replace_pair(f"{root}/en/hydrogen-control-system.html", '<p class="sfig-t">Hydrogen control scope by', pc(D["en"]) + mob(D["en"]))
    for p in ("hydrogen-control-system.html", "en/hydrogen-control-system.html"):
        tablet_rule(f"{root}/{p}", "#h2scope")
