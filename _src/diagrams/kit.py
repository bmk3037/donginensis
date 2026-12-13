"""동인엔시스 홈페이지 도식(SVG) 공통 도구 — 색·아이콘·상자·화살표. 규칙은 README.md.

그림마다 PC용(sf-pc, viewBox 1000 폭)과 모바일용(sf-m, viewBox 340 폭) 두 장을 만들어 페이지의 <div class="sfig"> 안에 넣는다.
"""
import re, sys

NAVY = "#0A2A55"; BLUE = "#1857A5"; RED = "#E83E30"; GREEN = "#1B7A36"
LINE = "#C9D3E0"; BG = "#F5F7FA"; LB = "#EAF1FA"; GRAY = "#5A6577"; SUBW = "#E1ECFA"

ICON = {
    "motor": '<rect x="2.5" y="7" width="13" height="10" rx="2"/><path d="M15.5 10h3.5v4h-3.5M6 7V5h6v2M5 17v2.5M13 17v2.5M6 10.5h6M6 13.5h6"/>',
    "panel": '<rect x="6" y="3" width="12" height="18" rx="1"/><path d="M9 6.5h6v3.5H9z"/><path d="M9.5 14h.01M12 14h.01M14.5 14h.01M9 18h6"/>',
    "db": '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3"/>',
    "dash": '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M7 13l3-3 3 2 4-4M9 21h6M12 17v4"/>',
    "shield": '<path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
    "nonet": '<path d="M3 3l18 18M8.5 16.5a5 5 0 0 1 6.3-.6M5 13a10 10 0 0 1 4.6-2.6M19 13a10 10 0 0 0-2.6-1.8M2 9.3a15 15 0 0 1 4.3-2.7M22 9.3A15 15 0 0 0 10.8 5.1M12 20h.01"/>',
    "key": '<circle cx="8" cy="16" r="4"/><path d="M11 13l9-9M17 7l3 3M14.5 9.5l2 2"/>',
    "lte": '<path d="M12 11v10M8.5 21h7M8.6 7.6a4.8 4.8 0 0 0 0 6.8M15.4 7.6a4.8 4.8 0 0 1 0 6.8M5.6 4.6a9 9 0 0 0 0 12.8M18.4 4.6a9 9 0 0 1 0 12.8"/><circle cx="12" cy="11" r="1.4"/>',
    "factory": '<path d="M3 21V10l5 3v-3l5 3V6l8 4v11z"/><path d="M7 17h2M12 17h2M17 17h2"/>',
    "h2": '<path d="M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z"/><path d="M10 13v4M14 13v4M10 15h4"/>',
    "cool": '<path d="M12 2v20M3.5 7l17 10M20.5 7l-17 10"/>',
    "ship": '<path d="M3 15l2 5h14l2-5-9-3z"/><path d="M12 3v9M8 7h8l-1 4H9z"/>',
    "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
}


def icon(name, x, y, size, color, sw=1.8):
    s = size / 24
    return (f'<g transform="translate({x:g} {y:g}) scale({s:g})" fill="none" stroke="{color}" '
            f'stroke-width="{sw / s:.2f}" stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</g>')


def T(x, y, s, txt, fill=NAVY, w=800, a="middle"):
    return f'<text x="{x:g}" y="{y:g}" font-size="{s:g}" font-weight="{w}" fill="{fill}" text-anchor="{a}">{txt}</text>'


def R(x, y, w, h, rx=10, fill="#fff", stroke=LINE, sw=1.3, dash=None, extra=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx:g}" fill="{fill}"{st}{d}{extra}/>'


def badge(x, y, n, fill=BLUE):
    """Numbered tag matching the 01-04 list below the figure; (x,y) = centre."""
    return (R(x - 14, y - 9.5, 28, 19, 5, "#fff", fill, 1.5) + T(x, y + 4.3, 11.5, n, fill))


def arrow_h(x1, x2, y, color=BLUE, flow=True, head=True):
    out = f'<path d="M{x1:g} {y:g}H{x2:g}" fill="none" stroke="{color}" stroke-width="2"' + (' class="pt-flow"' if flow else '') + '/>'
    if head:
        d = 1 if x2 > x1 else -1
        out += f'<path d="M{x2 - 8 * d:g} {y - 6:g}l{8 * d:g} 6-{8 * d:g} 6" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round"/>'
    return out


def arrow_v(x, y1, y2, color=BLUE, flow=True, head=True):
    out = f'<path d="M{x:g} {y1:g}V{y2:g}" fill="none" stroke="{color}" stroke-width="2"' + (' class="pt-flow"' if flow else '') + '/>'
    if head:
        d = 1 if y2 > y1 else -1
        out += f'<path d="M{x - 6:g} {y2 - 8 * d:g}l6 {8 * d:g} 6-{8 * d:g}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round"/>'
    return out


def lock(cx, cy, r=19):
    return (f'<circle cx="{cx:g}" cy="{cy:g}" r="{r}" fill="#fff" stroke="{BLUE}" stroke-width="2"/>'
            f'<path d="M{cx - 5:g} {cy - 2:g}v-4a5 5 0 0 1 10 0v4" fill="none" stroke="{BLUE}" stroke-width="2"/>'
            + R(cx - 8, cy - 2, 16, 12, 2.5, BLUE, None))


def xmark(cx, cy, r=11):
    return (f'<circle cx="{cx:g}" cy="{cy:g}" r="{r}" fill="#fff" stroke="{RED}" stroke-width="2"/>'
            f'<path d="M{cx - 4.5:g} {cy - 4.5:g}l9 9M{cx + 4.5:g} {cy - 4.5:g}l-9 9" stroke="{RED}" stroke-width="2.2"/>')



ZONE = "#D3DDEA"   # 구역(묶음) 테두리: 연한 실선

ICON.update({
    'pump': '<circle cx="9" cy="14" r="6"/><path d="M9 8V4h8M15 14h6M9 11v3l2 2"/>',
    'oil': '<path d="M12 3c2.5 3.2 5.5 5.6 5.5 9.6a5.5 5.5 0 0 1-11 0C6.5 8.6 9.5 6.2 12 3z"/><path d="M9.6 14.2a2.4 2.4 0 0 0 4.8 0"/>',
    'fc': '<rect x="3" y="6" width="15" height="12" rx="2"/><path d="M18 10h3v4h-3M7 9v6M10.5 9v6M14 9v6"/>',
    'tank': '<rect x="7" y="3" width="10" height="18" rx="5"/><path d="M10 9v6M14 9v6M10 12h4"/>',
    'motor': '<rect x="2.5" y="7" width="13" height="10" rx="2"/><path d="M15.5 10h3.5v4h-3.5M6 7V5h6v2M5 17v2.5M13 17v2.5M6 10.5h6M6 13.5h6"/>',
})

def curve(x1, y1, x2, y2):
    mx = (x1 + x2) / 2
    return (f'<path d="M{x1:g} {y1:g}C{mx:g} {y1:g} {mx:g} {y2:g} {x2:g} {y2:g}" fill="none" stroke="{BLUE}" stroke-width="2" class="pt-flow"/>')


def head(x, y):
    return f'<path d="M{x - 8:g} {y - 6:g}l8 6-8 6" fill="none" stroke="{BLUE}" stroke-width="2" stroke-linejoin="round"/>'



def replace_pair(path, anchor, new):
    s = open(path, encoding="utf-8").read()
    i = s.index(anchor)
    a = s.index('<svg class="sf-pc"', i)
    b = s.index('<svg class="sf-m"', a)
    e = s.index('</svg>', b) + len('</svg>')
    s = s[:a] + new + s[e:]
    open(path, "w", encoding="utf-8").write(s)




def tablet_rule(path, sel):
    """900px 이하에서는 모바일 그림을 쓰게 하는 규칙(페이지 <head> 안 <style>)을 한 번만 넣는다"""
    s = open(path, encoding="utf-8").read()
    rule = f"@media (max-width:900px){{{sel} .sf-pc{{display:none}}{sel} .sf-m{{display:block}}}}"
    if rule in s:
        return
    head = s.split("</head>")[0]
    if "</style>" in head:
        i = head.rindex("</style>"); s = s[:i] + rule + s[i:]
    else:
        i = s.index("</head>"); s = s[:i] + "<style>" + rule + "</style>\n" + s[i:]
    open(path, "w", encoding="utf-8").write(s)
