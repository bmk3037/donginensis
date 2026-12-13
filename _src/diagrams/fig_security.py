"""제조기업 도입(manufacturing.html·영문) #security 「연결 구조와 보안 원칙」"""
from kit import *

SEC = {
    "ko": dict(
        aria="현장 제어반에서 서버까지 데이터만 암호화해 보내고, 서버는 설비를 직접 제어하지 않음. 인터록과 최종 제어는 현장 PLC가 보유",
        site="고객 현장", srv="클라우드 또는 고객사 서버",
        eq=["설비 · 센서"], panel="지능형 제어반", panel_s="PLC 제어 · 데이터 수집",
        p1="인터록 · 최종 제어는 현장 PLC가 보유", p1m="인터록 · 최종 제어는 현장 PLC",
        tls="TLS 암호화 전송", proto="MQTT · HTTPS",
        lte=["클라우드형도 LTE로", "사내망과 분리 가능"], ltem="LTE로 사내망 분리 가능",
        hub="DataHub", hub_s="저장 · 관리", dash="대시보드 · API", dash_s="고객 · 파트너 시스템", key="계정 · 권한별 접속",
        p3="온프레미스형은 외부 인터넷 없이 운영", p3m="온프레미스형은 외부망 없이 운영",
        no=["서버는 설비를", "직접 제어하지 않음"], data="데이터", ctrl="제어",
        fs=dict(eq=14.5, panel=16, hub=18, dash=15, pill=12.5, tls=14, small=12),
    ),
    "en": dict(
        aria="Only data is sent, encrypted, from the site panel to the server; the server never controls machines. Interlocks and final control stay with the site PLC",
        site="Customer site", srv="Cloud or your own server",
        eq=["Machines", "sensors"], panel="Intelligent Control Panel", panel_s="PLC control · data",
        p1="Interlocks and final control stay with the site PLC", p1m="Interlocks · final control stay on site",
        tls="TLS encrypted", proto="MQTT · HTTPS",
        lte=["Cloud option can use LTE,", "separate from plant network"], ltem="LTE option, separate network",
        hub="DataHub", hub_s="Storage · management", dash="Dashboard · API", dash_s="Customer · partner", key="Per-account access",
        p3="On-premise option runs with no internet", p3m="On-premise: no internet needed",
        no=["The server never", "controls machines"], data="data", ctrl="control",
        fs=dict(eq=13.5, panel=14.5, hub=18, dash=14.5, pill=12, tls=14, small=11.5),
    ),
}


def sec_pc(L):
    f = L["fs"]; o = []
    # zones
    o.append(R(10, 14, 370, 272, 14, BG, "#D3DDEA", 1.2))
    o.append(R(620, 14, 370, 272, 14, BG, "#D3DDEA", 1.2))
    o.append(T(28, 42, 13.5, L["site"], BLUE, 800, "start"))
    o.append(T(638, 42, 13.5, L["srv"], BLUE, 800, "start"))
    # site: equipment box
    ew = 98 if L is SEC["ko"] else 92
    lf = 10.5 if L is SEC["ko"] else 9.5
    o.append(R(28, 64, ew, 104, 10))
    o.append(icon("motor", 28 + ew / 2 - 14, 80, 28, BLUE))
    if len(L["eq"]) == 1:
        o.append(T(28 + ew / 2, 140, f["eq"], L["eq"][0]))
    else:
        o.append(T(28 + ew / 2, 132, f["eq"], L["eq"][0])); o.append(T(28 + ew / 2, 150, f["eq"], L["eq"][1]))
    # two-way between equipment and panel: data → (blue), control ← (green)
    ax = 28 + ew + 2; mx = (ax + 158) / 2
    o.append(arrow_h(ax, 158, 102, BLUE))
    o.append(T(mx, 92, lf, L["data"], BLUE, 700))
    o.append(arrow_h(158, ax, 132, GREEN, flow=False))
    o.append(T(mx, 150, lf, L["ctrl"], GREEN, 700))
    # panel
    o.append(R(160, 64, 202, 104, 10, BLUE, BLUE))
    o.append(icon("panel", 248, 76, 26, "#fff"))
    o.append(T(261, 130, f["panel"], L["panel"], "#fff"))
    o.append(T(261, 150, 12, L["panel_s"], SUBW, 600))
    o.append(badge(354, 64, "01"))
    # site pill (01)
    o.append(R(28, 196, 334, 36, 18, "#E6F4EA", None))
    o.append(icon("shield", 42, 205, 18, GREEN, 2))
    o.append(T(203, 219, f["pill"], L["p1"], GREEN, 800))
    # channel: encrypted data lane (top)
    o.append(R(370, 98, 260, 36, 18, LB, BLUE, 1.4))
    o.append(arrow_h(380, 622, 116, BLUE))
    o.append(lock(500, 116))
    o.append(badge(424, 62, "02"))
    o.append(T(444, 67, f["tls"], L["tls"], NAVY, 800, "start"))
    o.append(T(500, 88, f["small"], L["proto"], GRAY, 700))
    o.append(icon("lte", 418, 148, 18, GRAY, 1.8))
    o.append(T(442, 160, f["small"], L["lte"][0], GRAY, 600, "start"))
    o.append(T(442, 176, f["small"], L["lte"][1], GRAY, 600, "start"))
    o.append(badge(424, 186, "03") if False else "")
    # channel: blocked control lane (bottom) — from server side, stopped by a wall at the site
    o.append(f'<path d="M612 236H392" fill="none" stroke="{RED}" stroke-width="2"/>')
    o.append(f'<path d="M400 230l-8 6 8 6" fill="none" stroke="{RED}" stroke-width="2" stroke-linejoin="round"/>')
    o.append(f'<path d="M384 220V252" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>')
    o.append(xmark(500, 236))
    o.append(T(500, 266, 12.5, L["no"][0] + " " + L["no"][1], RED, 800))
    # server: DataHub
    o.append(R(638, 64, 146, 104, 10, BLUE, BLUE))
    o.append(icon("db", 698, 76, 26, "#fff"))
    o.append(T(711, 132, f["hub"], L["hub"], "#fff"))
    o.append(T(711, 151, 12, L["hub_s"], SUBW, 600))
    o.append(arrow_h(784, 804, 116, BLUE))
    # dashboard (04)
    o.append(R(806, 64, 166, 104, 10))
    o.append(icon("dash", 876, 74, 26, BLUE))
    o.append(T(889, 122, f["dash"], L["dash"]))
    o.append(T(889, 139, 11.5, L["dash_s"], GRAY, 600))
    o.append(icon("key", 838 if len(L["key"]) < 12 else 829, 146, 13, BLUE, 2))
    o.append(T(855 if len(L["key"]) < 12 else 846, 157, 11.5, L["key"], BLUE, 700, "start"))
    o.append(badge(964, 64, "04"))
    # server pill (03)
    o.append(R(638, 196, 334, 36, 18, LB, None))
    o.append(icon("nonet", 652, 205, 18, BLUE, 2))
    o.append(T(815, 219, f["pill"], L["p3"], BLUE, 800))
    o.append(badge(964, 196, "03"))
    o.append(badge(418 - 0, 186, "03") if False else "")
    body = "".join(o)
    return (f'<svg class="sf-pc" viewBox="0 0 1000 290" role="img" aria-label="{L["aria"]}">{body}</svg>')


def sec_m(L):
    f = L["fs"]; o = []
    # zone A
    o.append(R(6, 6, 328, 196, 14, BG, "#D3DDEA", 1.2))
    o.append(T(22, 30, 12.5, L["site"], BLUE, 800, "start"))
    ew = 86 if L is SEC["ko"] else 80
    lf = 9.5 if L is SEC["ko"] else 8.5
    o.append(R(20, 44, ew, 92, 10))
    o.append(icon("motor", 20 + ew / 2 - 13, 54, 26, BLUE))
    if len(L["eq"]) == 1:
        o.append(T(20 + ew / 2, 116, 13, L["eq"][0]))
    else:
        o.append(T(20 + ew / 2, 108, 12, L["eq"][0])); o.append(T(20 + ew / 2, 124, 12, L["eq"][1]))
    ax = 20 + ew + 2; mx = (ax + 136) / 2
    o.append(arrow_h(ax, 136, 76, BLUE))
    o.append(T(mx, 67, lf, L["data"], BLUE, 700))
    o.append(arrow_h(136, ax, 104, GREEN, flow=False))
    o.append(T(mx, 121, lf, L["ctrl"], GREEN, 700))
    o.append(R(138, 44, 182, 92, 10, BLUE, BLUE))
    o.append(icon("panel", 217, 52, 22, "#fff"))
    pfs = 14.5 if len(L["panel"]) < 10 else 12.5
    o.append(T(229, 98, pfs, L["panel"], "#fff"))
    o.append(T(229, 116, 11, L["panel_s"], SUBW, 600))
    o.append(badge(312, 44, "01"))
    o.append(R(20, 150, 300, 34, 17, "#E6F4EA", None))
    o.append(icon("shield", 32, 158, 17, GREEN, 2))
    o.append(T(176, 172, 11.5, L["p1m"], GREEN, 800))
    # channel
    o.append(R(42, 194, 30, 132, 15, LB, BLUE, 1.4))
    o.append(arrow_v(57, 204, 318, BLUE))
    o.append(lock(57, 258, 17))
    o.append(badge(100, 226, "02"))
    o.append(T(120, 231, 13, L["tls"], NAVY, 800, "start"))
    o.append(T(88, 250, 11.5, L["proto"], GRAY, 700, "start"))
    o.append(icon("lte", 86, 260, 14, GRAY, 1.8))
    o.append(T(104, 272, 11, L["ltem"], GRAY, 600, "start"))
    # blocked control lane (right)
    o.append(f'<path d="M306 318V214" fill="none" stroke="{RED}" stroke-width="2"/>')
    o.append(f'<path d="M300 222l6-8 6 8" fill="none" stroke="{RED}" stroke-width="2" stroke-linejoin="round"/>')
    o.append(f'<path d="M292 207H320" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>')
    o.append(xmark(306, 266, 10))
    o.append(T(290, 296, 11.5, L["no"][0], RED, 800, "end"))
    o.append(T(290, 312, 11.5, L["no"][1], RED, 800, "end"))
    # zone B
    o.append(R(6, 322, 328, 196, 14, BG, "#D3DDEA", 1.2))
    o.append(T(22, 346, 12.5, L["srv"], BLUE, 800, "start"))
    o.append(R(20, 360, 132, 92, 10, BLUE, BLUE))
    o.append(icon("db", 75, 368, 22, "#fff"))
    o.append(T(86, 414, 16, L["hub"], "#fff"))
    o.append(T(86, 432, 10.5, L["hub_s"], SUBW, 600))
    o.append(arrow_h(152, 168, 406, BLUE))
    o.append(R(170, 360, 150, 92, 10))
    o.append(icon("dash", 234, 366, 22, BLUE))
    o.append(T(245, 408, 13.5, L["dash"]))
    o.append(T(245, 424, 10.5, L["dash_s"], GRAY, 600))
    o.append(T(245, 442, 10.5, L["key"], BLUE, 700))
    o.append(badge(312, 360, "04"))
    o.append(R(20, 466, 300, 34, 17, LB, None))
    o.append(icon("nonet", 32, 474, 17, BLUE, 2))
    o.append(T(176, 488, 11.5, L["p3m"], BLUE, 800))
    o.append(badge(312, 466, "03"))
    body = "".join(o)
    return (f'<svg class="sf-m" viewBox="0 0 340 524" role="img" aria-label="{L["aria"]}">{body}</svg>')



def build(root):
    replace_pair(f"{root}/manufacturing.html", 'id="security"', sec_pc(SEC["ko"]) + sec_m(SEC["ko"]))
    replace_pair(f"{root}/en/manufacturing.html", 'id="security"', sec_pc(SEC["en"]) + sec_m(SEC["en"]))
    for p in ("manufacturing.html", "en/manufacturing.html"):
        tablet_rule(f"{root}/{p}", "#security .sfig")
