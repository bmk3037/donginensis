"""통합 회사소개서(국문 25쪽) 만들기 — 회사소개서(23쪽) + 영업용 회사소개서(18쪽)에서 쪽을 골라 한 권으로 묶는다.

쓰는 법:  python3 _src/profile/build_profile_merged.py
  → files/DONG-IN-ENSIS_Company-Profile-2026_KR.pdf  (홈페이지 회사소개서, company-profile.html 의 PDF)

- 원본: files/DONG-IN-ENSIS_Company-Profile_KR.pdf(CP, 23쪽) · files/DONG-IN-ENSIS_Profile-2026_KR.pdf(SP, 18쪽).
  두 원본을 고치면(build_profile_refs.py · build_sales.py) 이 파일을 다시 만들고, 모션판(_src/video/build_company_profile.py)도 다시 만든다.
- 쪽 순서는 아래 PAGES. 표지는 SP 1쪽 배치에 CP 표지의 지능형 제어반 사진(원본 JPEG 그대로)을 넣는다(대표 요청 2026.12.13).
  마지막 쪽은 CP 23쪽(설비를 제어하고, 데이터를 연결하다 · QR) — 견적 의뢰 쪽(SP 18쪽)으로 끝내지 않는다(대표 요청 2026.12.13).
- 오른쪽 아래 쪽 번호는 새 순서로 다시 매긴다(숫자만 지우고 Pretendard 로 다시 씀).
- 저장은 garbage=3: 같은 원본에서 여러 번 끼워 넣어 겹친 글꼴·그림을 합친다. 모션판은 쪽 그림을 렌더해 쓰므로 그림 번호(xref)에 기대지 않는다.
"""
import os, pymupdf as fitz

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(HERE, '..', '..'))
CP_PDF = f'{SITE}/files/DONG-IN-ENSIS_Company-Profile_KR.pdf'
SP_PDF = f'{SITE}/files/DONG-IN-ENSIS_Profile-2026_KR.pdf'
OUT = f'{SITE}/files/DONG-IN-ENSIS_Company-Profile-2026_KR.pdf'
FONT = f'{HERE}/fonts/Pretendard-Regular.otf'

# (원본, 원본 쪽) — 나레이션 대본은 _src/video/company-profile/script_kr.json 의 같은 순서
PAGES = [
    ('sp', 1),   # 01 표지
    ('sp', 2),   # 02 한눈에 보기
    ('cp', 3),   # 03 대표 인사
    ('cp', 6),   # 04 세 가지 기반
    ('sp', 11),  # 05 사업 영역
    ('sp', 12),  # 06 설계부터 시운전까지
    ('sp', 13),  # 07 직접 제작·검사
    ('cp', 7),   # 08 지능형 제어반
    ('cp', 8),   # 09 작동 구조
    ('cp', 9),   # 10 보안 · 수집장비 추가 없음
    ('cp', 19),  # 11 제조기업
    ('sp', 15),  # 12 도입(10~12주)
    ('cp', 21),  # 13 IT기업 협업
    ('cp', 10),  # 14 적용 분야
    ('sp', 3),   # 15 대표 실적
    ('sp', 4), ('sp', 5), ('sp', 6), ('sp', 7), ('sp', 8),   # 16~20 실적
    ('sp', 9),   # 21 주요 납품 실적
    ('sp', 10),  # 22 고객사
    ('sp', 16),  # 23 회사 개요
    ('sp', 17),  # 24 연혁·인증
    ('cp', 23),  # 25 마무리
]


def cover_photo(cp):
    """CP 1쪽 배경 사진(지능형 제어반 · 펌프실) 원본 JPEG"""
    best = max(cp[0].get_images(full=True), key=lambda im: im[2] * im[3] if im[1] == 0 else 0)
    return cp.extract_image(best[0])['image']


def renumber(out):
    font = fitz.Font(fontfile=FONT)
    for i, page in enumerate(out):
        hit = None
        for b in page.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                for s in l['spans']:
                    r = fitz.Rect(s['bbox'])
                    if r.y0 > 760 and r.x0 > 1300 and s['text'].strip().isdigit():
                        hit = (r, s['color'])
        if not hit:
            continue
        r, col = hit
        pm = page.get_pixmap(clip=fitz.Rect(r.x0 - 30, r.y0 - 2, r.x0 - 26, r.y0 + 2))
        bg = tuple(c / 255 for c in pm.pixel(0, 0))
        page.add_redact_annot(fitz.Rect(1320, r.y0 - 1, 1362, r.y1 + 1), fill=bg)
        page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
        rgb = ((col >> 16) & 255) / 255, ((col >> 8) & 255) / 255, (col & 255) / 255
        page.insert_font(fontname='pret', fontfile=FONT)
        txt = f'{i + 1:02d}'
        page.insert_text((1357.9 - font.text_length(txt, 12), 778.0), txt, fontname='pret', fontsize=12, color=rgb)


def build():
    cp, sp = fitz.open(CP_PDF), fitz.open(SP_PDF)
    out = fitz.open()
    for src, pno in PAGES:
        out.insert_pdf(cp if src == 'cp' else sp, from_page=pno - 1, to_page=pno - 1)
    x0 = max(out[0].get_images(full=True), key=lambda im: im[2] * im[3])[0]
    out[0].replace_image(x0, stream=cover_photo(cp))
    renumber(out)
    out.subset_fonts()   # 쪽 번호용으로 넣은 Pretendard 전체 글꼴(1.6MB)과 원본의 전체 글꼴을 쓰는 글자만 남김
    out.set_metadata({'title': '(주)동인엔시스 회사소개서 2026', 'author': '(주)동인엔시스', 'subject': '설비를 제어하고, 데이터를 연결하다'})
    out.save(OUT, garbage=3, deflate=True)   # 두 원본에서 겹쳐 들어온 글꼴·그림을 하나로 (이 파일은 그림 번호를 쓰는 생성기가 없음)
    print(OUT, out.page_count, f'{os.path.getsize(OUT) / 1e6:.1f} MB')


if __name__ == '__main__':
    build()
