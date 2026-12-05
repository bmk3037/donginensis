"""회사소개서 6쪽 '세 가지 기반' 카드에 홈페이지 회사소개와 같은 설명 그림(fab · field · rnd, _src/seo/why_diagrams.py)을 넣는다 (2026.12.05).

쓰는 법: python _src/profile/patch_p6_diagrams.py KR|EN <입력 pdf> <출력 pdf>
  - 6쪽 카드 영역의 옛 글·카드 도형을 지우고(redaction) Chrome으로 그린 새 카드 3장을 벡터 그대로 얹는다. 나머지 쪽은 그대로.
  - base/profile_base_KR·EN.pdf 와 files/ 배포본에 적용했다. 다시 돌려도 영역을 지우고 다시 얹으므로 결과가 같다.
  - 필요한 것: pymupdf, Chrome(헤드리스), fonts/Pretendard.
"""
import sys, os, subprocess, pymupdf as fitz
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, R + r'\_src\seo'); import why_diagrams as W
FONT = 'file:///' + (R + r'\_src\profile\fonts').replace(chr(92), '/')
CH = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
L, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
lang = 'ko' if L == 'KR' else 'en'
TX = {'KR': [('fab', '01 · MANUFACTURING', '직접 설계하고, 직접 제작합니다', '제어반 설계부터 제작·배선·PLC 프로그램·공장검사·현장 시운전까지 자체 수행합니다.'),
             ('field', '02 · FIELD EXPERIENCE', '까다로운 현장을 제어해 왔습니다', '안전 기준이 높은 수소·선박·플랜트 현장에서 제어시스템을 구축하고 검증해 왔습니다.'),
             ('rnd', '03 · R&amp;D', '데이터와 예측제어를 연구합니다', '친환경기술연구소를 중심으로 국가·지역 R&amp;D와 산학협력을 수행하고 있습니다.')],
      'EN': [('fab', '01 · MANUFACTURING', 'We design and build in-house', 'Design, build, wiring, PLC programming, factory testing and commissioning, all in-house.'),
             ('field', '02 · FIELD EXPERIENCE', 'We control demanding sites', 'Control systems built and verified at hydrogen, marine and plant sites with strict safety rules.'),
             ('rnd', '03 · R&amp;D', 'We research predictive control', 'Our research center leads national and regional R&amp;D and industry-academia work.')]}
BOX = (82.5, 304, 1357.5, 636) if L == 'KR' else (82.5, 304, 1357.5, 660)   # 바꿀 영역(쪽 좌표) — 카드 3장 (영문 원래 카드가 더 김)
FH = 172 if L == 'KR' else 194
cards = ''.join(f'<div class="c"><div class="f">{W.svg(n, lang, "p6" + n)}</div><div class="b"><div class="k">{k}</div><h3>{h}</h3><p>{p}</p></div></div>' for n, k, h, p in TX[L])
html = f'''<html><head><meta charset="utf-8"><style>
@font-face{{font-family:P;src:url({FONT}/Pretendard-Regular.otf);font-weight:400}}
@font-face{{font-family:P;src:url({FONT}/Pretendard-SemiBold.otf);font-weight:600}}
@font-face{{font-family:P;src:url({FONT}/Pretendard-Bold.otf);font-weight:700}}
@font-face{{font-family:P;src:url({FONT}/Pretendard-ExtraBold.otf);font-weight:800}}
@page{{size:{BOX[2] - BOX[0]}px {BOX[3] - BOX[1]}px;margin:0}}
html,body{{margin:0;background:#F5F6FA;font-family:P,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.w{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;width:{BOX[2] - BOX[0]}px;height:{BOX[3] - BOX[1]}px;box-sizing:border-box}}
.c{{background:#fff;border:1px solid #E2E7EE;border-radius:12px;overflow:hidden;display:flex;flex-direction:column}}
.f{{background:#F5F7FA;border-bottom:1px solid #E2E7EE;height:{FH}px;display:flex;align-items:center;justify-content:center}}
.f svg{{width:300px;height:auto;display:block;font-family:P,sans-serif}}
.b{{padding:18px 26px 0}} .k{{font-size:12.8px;font-weight:800;color:#1857A5;letter-spacing:.06em}}
h3{{margin:7px 0 8px;font-size:21px;font-weight:700;color:#111B2E;letter-spacing:-.01em}}
p{{margin:0;font-size:14.5px;line-height:1.6;color:#5A6577;word-break:keep-all}}
</style></head><body><div class="w">{cards}</div></body></html>'''
import tempfile; TMP = tempfile.mkdtemp()
tmp = os.path.join(TMP, f'p6fig_{L}.html'); open(tmp, 'w', encoding='utf-8').write(html)
snip = os.path.join(TMP, f'p6fig_{L}.pdf')
subprocess.run([CH, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=3000', f'--print-to-pdf={snip}', 'file:///' + tmp.replace(chr(92), '/')], check=True, capture_output=True)
d = fitz.open(src); p = d[5]; s = fitz.open(snip); assert s.page_count == 1, s.page_count
r = fitz.Rect(*BOX)
p.add_redact_annot(r + (-1, -1, 1, 1), fill=(245 / 255, 246 / 255, 250 / 255))
p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED, text=fitz.PDF_REDACT_TEXT_REMOVE)
p.show_pdf_page(r, s, 0)
d.save(dst, garbage=1, deflate=True); print('ok', dst)   # garbage 2 이상은 xref 번호가 바뀌어 모션판(build_motion.py, xref로 사진 지정)이 깨짐
