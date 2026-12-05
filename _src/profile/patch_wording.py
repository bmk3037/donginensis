"""홈페이지 검수 2차(2026.12.05) 표현을 PDF에도 맞춤.

  - 40+ 'CE·UL 인증 솔루션' → 'CE·UL 인증 프로젝트' (영문 'certified solutions' → 'certified projects')
  - '35년간 제어반을 만든 회사가' → '35년 제어 한길을 걸어온 회사가' (영문 'After 35 years in industrial control')
  - 수소 특허 범위: '액화수소충전소 제어시스템 특허 5건' → '수소 인프라·선박 제어 특허 등록 2건 · 출원 3건'
  - IT 파트너 제안서 7쪽 '해외 생산라인 공급' → '생산라인 제어시스템 공급'(7개국에 한국 포함, 영업용과 같게)

쓰는 법: python _src/profile/patch_wording.py KR|EN|PARTNER <입력 pdf> <출력 pdf>
  - 옛 글자를 바탕색으로 지우고 Chrome으로 그린 새 글 조각을 원래 글줄의 기준선(baseline)에 맞춰 얹는다.
    PDF에 직접 글을 쓰면 쪽 안의 같은 이름 서브셋 글꼴을 써서 글자가 깨지므로 이 방식을 쓴다(patch_leadtime.py와 같은 방식).
  - 조각 PDF는 바탕을 칠하지 않으므로(투명) 아래·옆 글줄을 덮지 않는다.
  - garbage=1로 저장해 xref 번호를 유지한다(모션판이 xref로 사진을 찾음).
"""
import os, sys, subprocess, tempfile, pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = 'file:///' + (HERE + '/fonts').replace(chr(92), '/')
CH = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
INK, SUB, BLUE = '#111B2E', '#5A6577', '#1857A5'


def chrome_pdf(body, W, H, css=''):
    T = tempfile.mkdtemp(); hp = os.path.join(T, 's.html'); sp = os.path.join(T, 's.pdf')
    faces = ''.join(f'@font-face{{font-family:P;font-weight:{w};src:url({FONT}/Pretendard-{n}.otf)}}'
                    for w, n in [(400, 'Regular'), (600, 'SemiBold'), (700, 'Bold'), (800, 'ExtraBold')])
    open(hp, 'w', encoding='utf-8').write(
        f'<html><head><meta charset="utf-8"><style>{faces}@page{{size:{W}pt {H}pt;margin:0}}'
        f'html,body{{margin:0;background:transparent;-webkit-print-color-adjust:exact;print-color-adjust:exact;font-family:P}}'
        f'.t{{position:absolute;left:0;top:0;white-space:nowrap}}{css}</style></head><body>{body}</body></html>')
    subprocess.run([CH, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=2000', f'--print-to-pdf={sp}',
                    'file:///' + hp.replace(chr(92), '/')], check=True, capture_output=True)
    return fitz.open(sp)


def first_origin(page):
    """쪽에서 첫 글자의 (x, 기준선 y)."""
    for b in page.get_text('rawdict')['blocks']:
        if b['type'] != 0: continue
        for l in b['lines']:
            for s in l['spans']:
                for c in s['chars']:
                    if c['c'].strip(): return c['origin']
    raise SystemExit('조각에 글자가 없음')


def old_origin(page, rect):
    """옛 글 자리(rect) 안 첫 글자의 기준선."""
    for b in page.get_text('rawdict', clip=rect)['blocks']:
        if b['type'] != 0: continue
        for l in b['lines']:
            for s in l['spans']:
                for c in s['chars']:
                    if c['c'].strip() and fitz.Rect(c['bbox']).intersects(rect): return c['origin']
    raise SystemExit(f'옛 글을 못 찾음 {rect}')


def find(page, text, n=0):
    rs = page.search_for(text)
    if len(rs) <= n: raise SystemExit(f'못 찾음: {text}')
    return rs[n]


def bg_at(page, x, y):
    c = page.get_pixmap(clip=fitz.Rect(x, y, x + 1, y + 1)).pixel(0, 0)
    return tuple(v / 255 for v in c)


def text_patch(page, old_rects, lines, size, weight, color, lh=1.2, bg_pt=None, wipe_pad=2, W=700):
    """old_rects 자리의 글을 지우고 lines(여러 줄이면 줄 간격 lh)를 첫 글자 기준선에 맞춰 얹음."""
    ox, oy = old_origin(page, old_rects[0])
    bg = bg_at(page, *bg_pt) if bg_pt else (1, 1, 1)
    lpt = lh if lh > 3 else lh * size           # lh: 3 이하면 글자 크기 배수, 크면 pt
    H = lpt * len(lines) + size * 0.6
    body = f'<div class="t" style="font-size:{size}pt;font-weight:{weight};color:{color};line-height:{lpt}pt">' + '<br>'.join(lines) + '</div>'
    snip = chrome_pdf(body, W, H)
    sx, sy = first_origin(snip[0])
    for r in old_rects:
        page.add_redact_annot(fitz.Rect(r.x0 - wipe_pad, r.y0 - wipe_pad, r.x1 + wipe_pad, r.y1 + wipe_pad), fill=bg)
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
    page.show_pdf_page(fitz.Rect(ox - sx, oy - sy, ox - sx + W, oy - sy + H), snip, 0)


def kr(d):
    p = d[1]   # 2쪽 회사 개요
    text_patch(p, [find(p, '35년간 제어반을 만든 회사가,')], ['35년 제어 한길을 걸어온 회사가,'], 48, 800, INK)
    text_patch(p, [find(p, 'CE·UL 인증 솔루션')], ['CE·UL 인증 프로젝트'], 14.2, 400, SUB, W=200)


def en(d):
    p = d[1]
    r1, r2, r3 = find(p, 'After 35 years of building'), find(p, 'control panels, we are turning'), find(p, 'them into data infrastructure.')
    text_patch(p, [r1, r2], ['After 35 years in industrial', 'control, we are turning panels'], 43.5, 800, INK, lh=r2.y0 - r1.y0)
    text_patch(p, [r3], ['into data infrastructure.'], 43.5, 800, BLUE)
    text_patch(p, [find(p, 'CE·UL certified solutions')], ['CE·UL certified projects'], 14.2, 400, SUB, W=200)


def partner(d):
    p = d[6]   # 7쪽 Why DONG-IN ENSIS (글자마다 Type3 글꼴 → 찾기로 자리를 잡음)
    text_patch(p, [find(p, '35년간 제어반을 만든 회사가')], ['35년 제어 한길을 걸어온 회사가'], 44, 800, INK)
    text_patch(p, [find(p, '해외 생산라인 공급')], ['생산라인 제어시스템 공급'], 14, 700, INK, W=200)
    a, b = find(p, '수소 제어·전력 기술'), find(p, '특허 5건 등록')
    text_patch(p, [a, b], ['수소 인프라·선박 제어', '특허 등록 2건 · 출원 3건'], 11.5, 400, '#BED3EC', lh=b.y0 - a.y0, bg_pt=(a.x0 - 6, a.y0 - 4), W=180)
    # 알약(pill): 글이 길어져 알약째 다시 그림
    r = find(p, '액화수소충전소 제어시스템 특허 5건 (특허청)')
    pill = fitz.Rect(r.x0 - 12, r.y0 - 6, r.x1 + 12, r.y1 + 6)
    for dr in p.get_drawings():
        if dr['rect'].intersects(r) and dr['rect'].width < 400: pill = fitz.Rect(dr['rect'])
    p.add_redact_annot(pill + (-1, -1, 1, 1), fill=(1, 1, 1))
    p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED)
    W, H = 420, pill.height
    snip = chrome_pdf(f'<span class="t pl">수소 인프라·선박 제어 특허 등록 2건 · 출원 3건 (특허청)</span>', W, H,
                      f'.pl{{display:inline-block;box-sizing:border-box;height:{H}pt;line-height:{H}pt;padding:0 12pt;border-radius:{H / 2}pt;'
                      f'background:#EAF1FA;color:#0F3F7E;font-size:12.5pt;font-weight:600}}')
    p.show_pdf_page(fitz.Rect(pill.x0, pill.y0, pill.x0 + W, pill.y0 + H), snip, 0)


if __name__ == '__main__':
    L, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
    d = fitz.open(src)
    {'KR': kr, 'EN': en, 'PARTNER': partner}[L](d)
    d.save(dst, garbage=1, deflate=True); print('ok', dst)
