"""2026.12.06 고객용 문서 최신화.

  - 전송 방식: 'MQTT / TLS' 처럼 MQTT만 쓰던 곳 → 'MQTT · HTTPS' (TLS는 암호화로 남김)
  - OPC UA 표기 삭제(동인은 OPC UA를 쓰지 않음 — PLC가 MQTT·HTTPS로 고객 형식에 맞춰 직접 보냄)
  - 특허: 대표 확인(2026.12.06) '전부 등록 5건' → 회사소개서 국문·영문 6·10·11쪽

쓰는 법: python _src/profile/patch_1206_protocol.py <작업이름> <입력 pdf> <출력 pdf>
  작업이름: KR EN SALES SF01 SF02 DS01 AV01 AV02 IN01 DIO
  방식은 patch_wording.py와 같음(옛 글줄을 바탕색으로 지우고 Chrome 조각을 원래 기준선에 얹음, garbage=1).
"""
import sys, os, pymupdf as fitz
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import patch_wording as W

WT = {'Regular': 400, 'Medium': 500, 'SemiBold': 600, 'Bold': 700, 'ExtraBold': 800}


def line_rect(page, text, n=0):
    """글줄 중 text로 시작하는 줄의 bbox·크기·색·굵기·글꼴·첫 글자 기준선. text가 Rect면 그 자리의 글."""
    hits = []
    for b in page.get_text('rawdict')['blocks']:
        if b['type']: continue
        for l in b['lines']:
            chars = [c for s in l['spans'] for c in s['chars']]
            t = ''.join(c['c'] for c in chars).replace(chr(160), ' ').strip()
            if isinstance(text, fitz.Rect):
                chars = [c for c in chars if fitz.Rect(c['bbox']).intersects(text) and c['c'].strip() and c['c'] != chr(160)]
                if not chars: continue
                bb = fitz.Rect(text)
            elif not t.startswith(text): continue
            else: bb = fitz.Rect(l['bbox'])
            c0 = next(c for c in chars if c['c'].strip() and c['c'] != chr(160))
            s = next(s for s in l['spans'] if c0 in s['chars'])
            wt = next((v for k, v in sorted(WT.items(), key=lambda kv: -len(kv[0])) if s['font'].endswith(k)), None)
            hits.append((bb, s['size'], '#%06X' % s['color'], wt, s['font'], c0['origin']))
    if len(hits) <= n: raise SystemExit(f'못 찾음: {text}')
    return hits[n]


def put(page, olds, news, weight=None, center=False, font=None, bg_pt=None, size=None, color=None, Wd=900):
    """olds: 지울 글줄(앞부분 글자), news: 새 글줄들."""
    rs = [line_rect(page, o) for o in olds]
    r0, sz, col, wt, fn, org = rs[0]
    sz = size or sz; col = color or col; wt = weight or wt or 400
    lh = (rs[1][0].y0 - r0.y0) if len(rs) > 1 else 1.2
    css = f'.t{{font-family:{font}}}' if font else ''
    rects = [r[0] for r in rs]
    ox, oy = org
    bg = W.bg_at(page, *bg_pt) if bg_pt else W.bg_at(page, rects[0].x0 - 3, rects[0].y0 + 1)
    lpt = lh if lh > 3 else lh * sz
    H = lpt * len(news) + sz * 0.6
    body = f'<div class="t" style="font-size:{sz}pt;font-weight:{wt};color:{col};line-height:{lpt}pt">' + '<br>'.join(news) + '</div>'
    snip = W.chrome_pdf(body, Wd, H, css)
    sx, sy = W.first_origin(snip[0])
    X0 = ox - sx
    if center:   # 새 글 폭을 재서 옛 글 가운데에 맞춤
        tb = fitz.Rect()
        for b in snip[0].get_text('dict')['blocks']:
            if b['type'] == 0: tb |= fitz.Rect(b['bbox'])
        X0 = rects[0].x0 + (rects[0].width - tb.width) / 2 - tb.x0
    for r in rects:
        page.add_redact_annot(fitz.Rect(r.x0 - 1.5, r.y0 - 1, r.x1 + 1.5, r.y1 + 1), fill=bg)
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
    pr = snip[0].rect   # 크롬이 쪽 높이를 반올림하므로 실제 크기로 1:1 얹음(비율 다르면 가운데로 밀림)
    page.show_pdf_page(fitz.Rect(X0, oy - sy, X0 + pr.width, oy - sy + pr.height), snip, 0)


def word(page, old, new, after=None, font=None, weight=400):
    """한 줄 끝의 낱말만 바꿈(▼ 화살표 줄 등). after: 같은 줄에서 앞 글자로 자리 확인."""
    r = W.find(page, old)
    put_rect(page, r, new, font=font, weight=weight)


def put_rect(page, r, new, font=None, weight=400):
    sp = None
    for b in page.get_text('dict', clip=r)['blocks']:
        if b['type']: continue
        for l in b['lines']:
            for s in l['spans']:
                if s['text'].strip(): sp = s
    sz, col = sp['size'], '#%06X' % sp['color']
    ox, oy = W.old_origin(page, r)
    bg = W.bg_at(page, r.x1 + 2, r.y0 + 1)
    css = f'.t{{font-family:{font}}}' if font else ''
    H = sz * 1.8
    snip = W.chrome_pdf(f'<div class="t" style="font-size:{sz}pt;font-weight:{weight};color:{col}">{new}</div>', 300, H, css)
    sx, sy = W.first_origin(snip[0])
    page.add_redact_annot(fitz.Rect(r.x0 - .5, r.y0 - .5, r.x1 + 1, r.y1 + .5), fill=bg)
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
    pr = snip[0].rect
    page.show_pdf_page(fitz.Rect(ox - sx, oy - sy, ox - sx + pr.width, oy - sy + pr.height), snip, 0)


def kr(d):
    put(d[5], ['특허 등록 2 · 출원 3'], ['특허 등록 5'], weight=600, center=True)
    put(d[6], ['MQTT / TLS 데이터 전송'], ['MQTT · HTTPS 데이터 전송'])
    put(d[6], ['PLC에서 MQTT로', '통신 구간을 보호'], ['PLC에서 MQTT·HTTPS로 운전 데이터를 보내고', 'TLS로 통신 구간을 보호합니다.'])
    put(d[7], ['MQTT / TLS'], ['MQTT · HTTPS'], center=True)
    put(d[8], ['현장과 클라우드(또는'], ['현장과 클라우드(또는 고객사 서버) 사이 MQTT·HTTPS 통신 구간을 TLS로 암호화합니다.'])
    put(d[9], ['특허 등록 2건 · 수소전문기업'], ['특허 등록 5건 · 수소전문기업'])
    put(d[10], ['특허 등록 2건 · 출원 3건'], ['특허 등록 5건 · 수소전문기업'])


def en(d):
    put(d[5], ['Patents: 2 granted'], ['Patents: 5 granted'], weight=600, center=True)
    put(d[6], ['MQTT / TLS transmission'], ['MQTT · HTTPS transmission'])
    put(d[6], ['The PLC sends operating', 'protected by TLS.'], ['The PLC sends operating data over MQTT', 'or HTTPS, protected by TLS.'])
    put(d[7], ['MQTT / TLS'], ['MQTT · HTTPS'], center=True)
    put(d[8], ['MQTT traffic between', 'TLS.'], ['MQTT and HTTPS traffic between the site and the cloud (or customer server)', 'is encrypted with TLS.'])
    put(d[9], ['2 patents · Hydrogen'], ['5 patents · Hydrogen Specialized Co.'])
    put(d[10], ['Patents: 2 granted · 3 pending'], ['Patents: 5 granted · Hydrogen Specialized'])


def sales(d):
    put(d[13], ['MQTT · TLS'], ['MQTT · HTTPS'], weight=700, center=True)
    put(d[14], ['MQTT/TLS 연결'], ['MQTT·HTTPS · DataHub · 대시보드 설정'])


def sf01(d):
    put(d[2], ['Modbus TCP, Modbus RTU, MQTT, OPC UA'], ['Modbus TCP, Modbus RTU, MQTT, HTTPS, Ethernet 기반 산업통신'])
    word(d[3], 'OPC UA', 'HTTPS')


def ds01(d):
    put(d[1], ['Modbus TCP/RTU, MQTT, OPC UA'], ['Modbus TCP/RTU, MQTT, HTTPS, Ethernet 기반 산업통신'])
    word(d[4], 'OPC UA', 'HTTPS')


def sf02(d):
    put(d[2], ['(Modbus·MQTT·OPC UA)'], ['(Modbus·MQTT·HTTPS)'])
    put(d[5], ['TCP/RTU·MQTT·OPC UA)'], ['TCP/RTU·MQTT·HTTPS)'])
    put(d[6], ['PLC·VFD·Sensor·Gateway 연결', 'UA 연계'], ['PLC·VFD·Sensor·Gateway 연결, MQTT/Modbus/', 'HTTPS 연계'])


def av01(d):
    word(d[2], 'TLS', 'HTTPS')
    put(d[4], [W.find(d[4], 'TLS 암호화 기반 MQTT 전송')], ['TLS 암호화 기반 MQTT·HTTPS 전송'])


def av02(d):
    word(d[2], 'TLS', 'HTTPS', font="'Malgun Gothic'")
    put(d[3], ['설비 제어 권한은 현장 PLC 유지', '송 · 저장 위치'],
        ['설비 제어 권한은 현장 PLC 유지(AI는 설비를 직접 제어하지 않음) · TLS 암호화', 'MQTT·HTTPS 전송 · 저장 위치(클라우드/고객 서버) 선택 · 계정별 접근권한 관리'],
        font="'Malgun Gothic'")


def in01(d):
    put(d[0], ['별도 엣지 장비 없이', '전송합니다.'], ['별도 엣지 장비 없이 MQTT·HTTPS 암호화 통신으로 서버에', '바로 전송합니다.'], weight=400)


def dio(d):
    p = d[0]
    put(p, ['MQTT · TLS'], ['MQTT·HTTPS'], weight=700, center=True)
    put(p, ['OPC UA → Modbus TCP'], ['Modbus TCP → 전용'], weight=400, center=True)
    put(p, ['지능형 제어반의 PLC가'], ['지능형 제어반의 PLC가 설비를 제어하면서 운전 데이터를 수집하고, MQTT·HTTPS로 클라우드 · 고객사 서버에 전송합니다. 통신 구간은 TLS로 암호화됩니다.'], weight=400)
    put(p, ['기존 · 타사 PLC(미쓰비시'], ['기존 · 타사 PLC(미쓰비시 · LS · 지멘스 등)는 데이터를 읽기만 하며, Modbus TCP 또는 제조사 전용 프로토콜(게이트웨이) 중 현장에 맞는 방식을 정합니다. 기종과'], weight=400)
    put(d[1], ['현장–클라우드 구간 TLS'], ['현장–클라우드 구간 TLS 암호화 통신 (MQTT · HTTPS)'], weight=400)


if __name__ == '__main__':
    job, src, dst = sys.argv[1:4]
    d = fitz.open(src)
    {'KR': kr, 'EN': en, 'SALES': sales, 'SF01': sf01, 'SF02': sf02, 'DS01': ds01, 'AV01': av01, 'AV02': av02,
     'IN01': in01, 'DIO': dio}[job](d)
    d.save(dst, garbage=1, deflate=True); print('ok', job, dst)
