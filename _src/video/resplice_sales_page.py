"""PDF의 한 쪽만 다시 뽑아 sales.html(모션판)에 끼우기 (2026.12.07)
  python _src/video/resplice_sales_page.py <쪽번호> [<쪽번호> ...]
PDF 쪽을 고친 뒤, 그 쪽의 움직임 층(img/sales-motion/pNN*.webp)과 sales.html 안 시간표 자료만 바꾼다. 나레이션·다른 쪽은 그대로.
(전체를 다시 만드는 --site 는 나레이션 음성을 다시 받을 수 있어 쓰지 않음)
"""
import sys, re, json, os, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build_sales_motion as B
import pymupdf as fitz
ROOT = B.SITE
pages = [int(a) for a in sys.argv[1:]]
doc = fitz.open(B.PDF)
tmp = f'{HERE}/out/resplice'; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
new = {p: B.export_page(doc, p, tmp) for p in pages}
c = open(f'{ROOT}/sales.html', encoding='utf-8', newline='').read()
m = re.search(r'var D=(\{.*?\});\s*\r?\nvar V=', c, re.S); D = json.loads(m.group(1))
for p, d in new.items():
    i = [k for k, x in enumerate(D['pages']) if x['p'] == p]; assert len(i) == 1
    D['pages'][i[0]] = d
    for f in os.listdir(f'{ROOT}/img/sales-motion'):
        if re.match(rf'p{p:02d}(_|\.)', f): os.remove(f'{ROOT}/img/sales-motion/{f}')
    for f in os.listdir(tmp):
        if re.match(rf'p{p:02d}(_|\.)', f): shutil.copy(f'{tmp}/{f}', f'{ROOT}/img/sales-motion/{f}')
c = c[:m.start(1)] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + c[m.end(1):]
open(f'{ROOT}/sales.html', 'w', encoding='utf-8', newline='').write(c)
print('spliced', pages)
