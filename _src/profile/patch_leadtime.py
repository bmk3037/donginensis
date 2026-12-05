"""회사소개서 국·영문 20쪽 '표준 구축 기간' 9~15주 → 10~12주 (단계 합계 1+5+2+2~4주에 맞춤, 홈페이지와 같게 · 2026.12.05).

쓰는 법: python _src/profile/patch_leadtime.py KR|EN <입력 pdf> <출력 pdf>
  - 20쪽에서 옛 글 조각만 지우고(바탕색으로 채움) Chrome으로 그린 새 글 조각을 같은 자리에 얹는다(일정 막대·눈금은 그대로).
    PDF에 직접 글을 쓰면 쪽 안의 같은 이름 서브셋 글꼴을 써서 '~'·'–'가 깨지므로 이 방식을 쓴다.
  - base/profile_base_*.pdf와 files/ 배포본에 적용. garbage=1로 저장해 xref 번호를 유지한다(모션판이 xref로 사진을 찾음).
"""
import os, sys, subprocess, tempfile, pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = 'file:///' + (HERE + '/fonts').replace(chr(92), '/')
CH = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
L, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
OLD, NEW = {'KR': ('9 ~ 15주', '10 ~ 12주'), 'EN': ('9–15 weeks', '10–12 weeks'), 'PARTNER': ('9~15주', '10~12주')}[L]   # PARTNER: IT 파트너 제안서 3쪽
d = fitz.open(src); hit = 0


def spans(p):
    for b in p.get_text('dict')['blocks']:
        if b['type'] != 0: continue
        for l in b['lines']:
            for s in l['spans']:
                if s['text'].replace(chr(160), ' ').strip() == OLD: yield s
    if L == 'PARTNER':                                 # 글자마다 Type3 글꼴로 쪼개진 PDF → 찾기로 자리를 잡음
        for r in p.search_for(OLD): yield dict(bbox=tuple(r), color=0x1857A5, size=26.0)


for p in d:
    for s in spans(p):
                r = fitz.Rect(s['bbox']); c = s['color']
                pm = p.get_pixmap(clip=fitz.Rect(r.x1 + 22, r.y0 + 2, r.x1 + 24, r.y0 + 4)); bg = pm.pixel(0, 0)
                W, H = r.width + 30, r.height + 4; box = fitz.Rect(r.x0, r.y0 - 2, r.x0 + W, r.y0 - 2 + H)
                T = tempfile.mkdtemp(); hp = os.path.join(T, 'lt.html'); sp = os.path.join(T, 'lt.pdf')
                open(hp, 'w', encoding='utf-8').write(
                    f'<html><head><meta charset="utf-8"><style>@font-face{{font-family:P;src:url({FONT}/Pretendard-ExtraBold.otf)}}@page{{size:{W}px {H}px;margin:0}}'
                    f'html,body{{margin:0;background:rgb{bg};-webkit-print-color-adjust:exact;print-color-adjust:exact}}'
                    f'div{{font:{s["size"]}px/{H}px P;color:#{c:06x};white-space:nowrap}}</style></head><body><div>{NEW}</div></body></html>')
                subprocess.run([CH, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=2000', f'--print-to-pdf={sp}', 'file:///' + hp.replace(chr(92), '/')], check=True, capture_output=True)
                p.add_redact_annot(box, fill=tuple(v / 255 for v in bg))
                p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
                p.show_pdf_page(box, fitz.open(sp), 0)
                hit += 1
assert hit == 1, hit
d.save(dst, garbage=1, deflate=True); print('ok', dst)
