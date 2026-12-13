"""회사소개(company.html) #business 「지능형 제어반을 중심으로」 — 영문 페이지에는 이 절이 아직 없음"""
import math
from kit import *

BIZ = dict(
    aria="지능형 제어반을 중심으로 제조·스마트팩토리, 수소·에너지, 데이터센터 냉각, 조선·해양 현장을 제어하고, IT기업 협업에서는 MES·AI 프로젝트의 OT 구간을 맡음",
    hub="지능형 제어반", hub_s1="설비 제어 +", hub_s2="24시간 데이터 기록",
    cards=[("manufacturing.html", "factory", "제조·스마트팩토리", "제어반 교체로 시작"),
           ("applications.html#hydrogen", "h2", "수소·에너지", "충전소 · 수소추진선박"),
           ("applications.html#datacenter", "cool", "데이터센터 냉각", "냉동기 · 펌프 · 냉각탑 · CDU"),
           ("applications.html", "ship", "조선·해양", "LNG선 · 해상풍력 · 크레인")],
    it=("partner.html", "IT기업 협업", "MES·AI 프로젝트의 OT 구간"),
)


def card_pc(x, y, w, h, href, ic, t, s):
    return (f'<a href="{href}">' + R(x, y, w, h, 12) + R(x + 18, y + (h - 52) / 2, 52, 52, 12, LB, None)
            + icon(ic, x + 30, y + (h - 28) / 2, 28, BLUE) + T(x + 86, y + h / 2 - 3, 17, t, NAVY, 800, "start")
            + T(x + 86, y + h / 2 + 17, 12.5, s, GRAY, 600, "start") + T(x + w - 20, y + h / 2 + 6, 16, "→", BLUE, 800) + '</a>')


def biz_pc(B):
    o = []
    cx, cy = 500, 172
    pos = [(30, 44), (30, 210), (680, 44), (680, 210)]  # 제조, 수소, 데이터센터, 조선
    W, H = 290, 92
    dots = []
    for (x, y) in pos:  # connectors under cards
        ex = x + W if x < cx else x
        ey = y + H / 2
        # end on the hub ring
        import math
        ang = math.atan2(ey - cy, ex - cx)
        rx, ry = cx + 112 * math.cos(ang), cy + 112 * math.sin(ang)
        o.append(f'<path d="M{ex:g} {ey:g}L{rx:.1f} {ry:.1f}" fill="none" stroke="{BLUE}" stroke-width="2" class="pt-flow"/>')
        dots.append(f'<circle cx="{ex:g}" cy="{ey:g}" r="4" fill="{BLUE}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="112" fill="{LB}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="86" fill="{BLUE}"/>')
    o.append(icon("panel", cx - 14, cy - 64, 28, "#fff"))
    o.append(T(cx, cy + 4, 19, B["hub"], "#fff"))
    o.append(T(cx, cy + 26, 12.5, B["hub_s1"], SUBW, 600))
    o.append(T(cx, cy + 44, 12.5, B["hub_s2"], SUBW, 600))
    order = [B["cards"][0], B["cards"][1], B["cards"][2], B["cards"][3]]
    for (x, y), (href, ic, t, s) in zip(pos, order):
        o.append(card_pc(x, y, W, H, href, ic, t, s))
    o.extend(dots)
    # IT collaboration
    href, t, s = B["it"]
    o.append(f'<path d="M{cx} {cy + 112}V{cy + 150}" stroke="{BLUE}" stroke-width="2"/>')
    bx, by, bw, bh = 330, cy + 150, 340, 62
    o.append(f'<a href="{href}">' + R(bx, by, bw, bh, 12, "#fff", BLUE, 1.4)
             + R(bx + 14, by + 11, 40, 40, 10, LB, None) + icon("link", bx + 23, by + 20, 22, BLUE)
             + T(bx + 68, by + 27, 15.5, t, NAVY, 800, "start") + T(bx + 68, by + 46, 12, s, GRAY, 600, "start")
             + T(bx + bw - 20, by + 37, 16, "→", BLUE, 800) + '</a>')
    return f'<svg class="sf-pc" viewBox="0 0 1000 {by + bh + 8}" role="img" aria-label="{B["aria"]}">' + "".join(o) + '</svg>'


def biz_m(B):
    o = []
    cx, cy = 170, 92
    trunk_end = 436
    o.append(f'<path d="M{cx} {cy}V{trunk_end}" fill="none" stroke="{BLUE}" stroke-width="2" class="pt-flow"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="84" fill="{LB}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="66" fill="{BLUE}"/>')
    o.append(icon("panel", cx - 11, cy - 50, 22, "#fff"))
    o.append(T(cx, cy + 2, 15, B["hub"], "#fff"))
    o.append(T(cx, cy + 20, 10.5, B["hub_s1"], SUBW, 600))
    o.append(T(cx, cy + 34, 10.5, B["hub_s2"], SUBW, 600))
    W, H = 152, 100
    pos = [(10, 196), (178, 196), (10, 312), (178, 312)]
    for (x, y), (href, ic, t, s) in zip(pos, B["cards"]):
        o.append(f'<a href="{href}">' + R(x, y, W, H, 12) + R(x + 12, y + 12, 36, 36, 9, LB, None)
                 + icon(ic, x + 19, y + 19, 22, BLUE) + T(x + W - 14, y + 34, 14, "→", BLUE, 800)
                 + T(x + 12, y + 70, 13.5, t, NAVY, 800, "start") + T(x + 12, y + 87, 10.5, s.replace(" · ", "·"), GRAY, 600, "start") + '</a>')
    for (x, y) in pos:
        o.append(f'<circle cx="{(x + W) if x < cx else x}" cy="{y + H / 2:g}" r="3.5" fill="{BLUE}"/>')
    href, t, s = B["it"]
    bx, by, bw, bh = 30, trunk_end, 280, 58
    o.append(f'<a href="{href}">' + R(bx, by, bw, bh, 12, "#fff", BLUE, 1.4)
             + R(bx + 12, by + 10, 38, 38, 9, LB, None) + icon("link", bx + 20, by + 18, 22, BLUE)
             + T(bx + 62, by + 25, 14, t, NAVY, 800, "start") + T(bx + 62, by + 43, 11, s, GRAY, 600, "start") + '</a>')
    return f'<svg class="sf-m" viewBox="0 0 340 {by + bh + 6}" role="img" aria-label="{B["aria"]}">' + "".join(o) + '</svg>'



def build(root):
    replace_pair(f"{root}/company.html", 'id="business"', biz_pc(BIZ) + biz_m(BIZ))
    tablet_rule(f"{root}/company.html", "#business .sfig")
