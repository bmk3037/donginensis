"""회사소개서 본문(base) 특허 건수 바로잡기 — 2026.12.05 대외 발송 검토 반영

'특허 5건 등록'은 사실과 다름: 등록 2건(제10-2964558호 · 제10-2964564호, 2026.05.08) + 출원 3건 (build_hydrogen.py 기준).
같은 줄의 글자를 지우고(배경은 그대로) 같은 글꼴·크기·색으로 기준선에 맞춰 다시 쓴다. 이미 고친 쪽은 건너뛴다.
대상: base/profile_base_KR.pdf · base/profile_base_EN.pdf → 이후 build_profile_refs(_en).py로 files/ 다시 만듦.
  실행: python3 patch_patents.py
"""
import os
import pymupdf as fitz

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = f'{HERE}/fonts/Pretendard-Regular.otf'
FIX = {
    'KR': [(6, '액화수소충전소 제어시스템 특허 5건 등록', '수소 제어·전력 특허 등록 2건 · 출원 3건'),
           (10, '특허 5건 · 수소전문기업', '특허 등록 2건 · 수소전문기업'),
           (11, '제어시스템 특허 5건 · 수소전문기업', '특허 등록 2건 · 출원 3건 · 수소전문기업')],
    'EN': [(6, '5 registered patents on LH2 station control', 'Hydrogen control patents: 2 granted · 3 pending'),
           (10, '5 patents · Hydrogen Specialized Co.', '2 patents · Hydrogen Specialized Co.'),
           (11, '5 control system patents · Hydrogen Specialized', 'Patents: 2 granted · 3 pending · Hydrogen Specialized')],
}

for lang, items in FIX.items():
    path = f'{HERE}/base/profile_base_{lang}.pdf'; d = fitz.open(path); n = 0
    for pno, old, new in items:
        pg = d[pno - 1]
        S = [s for b in pg.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['text'].strip() == old]
        if not S: continue
        s = S[0]; r = fitz.Rect(s['bbox'])
        pg.add_redact_annot(fitz.Rect(r.x0 - 0.5, r.y0 + 1, r.x1 + 1, r.y1 - 1), fill=False)
        pg.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
        c = s['color']; col = ((c >> 16) / 255, ((c >> 8) & 255) / 255, (c & 255) / 255)
        pg.insert_text(fitz.Point(*s['origin']), new, fontsize=s['size'], fontname='PR', fontfile=FONT, color=col)
        n += 1; print(lang, pno, old, '→', new)
    if n:
        d.save(path + '.tmp', garbage=4, deflate=True); d.close(); os.replace(path + '.tmp', path)
