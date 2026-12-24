# 자료실 HTML 통일 (2026-12-06)
# 자료실(resources.html, en/resources.html)의 PDF 자료를 모두 HTML로 열리게 만든다.
#  - 회사 문서 4종(리플렛·모션·IT파트너·기술제안서): 표준 v3 단일 HTML을 files/html/ 에 넣고 위쪽에 "자료실 · PDF 내려받기" 버튼을 붙인다
#  - 나머지 PDF: 쪽마다 그림(webp)으로 바꿔 files/view/<이름>.html (영문 화면 <이름>_en.html) 로 보여 준다. 원본 PDF는 내려받기 버튼으로 유지
#  - 로고·봉투 인쇄 파일은 디자인 원본이라 PDF 그대로 둔다
# 실행: python _src/viewer/build_viewer.py "<회사문서_HTML 폴더>"   (회사 문서 HTML 원본 위치)
import re, sys, os, html, pathlib, shutil
import pymupdf
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
DOCS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
SKIP = ('files/brand/', 'Envelope')
REAL = {  # PDF → 표준 v3 단일 HTML 원본
    'files/DONG-IN-ENSIS_Intelligent-Control-Panel_Leaflet_KR.pdf': '동인엔시스_지능형제어반_리플렛_261206.html',
    'files/DONG-IN-ENSIS_Schneider-Motion-Solution_KR.pdf': '동인엔시스_슈나이더_모션솔루션_소개_공개용_261206.html',
    'files/DONG-IN-ENSIS_IT-Partner-Proposal_KR.pdf': '동인엔시스_IT파트너_제안서_261206.html',
    'files/DONG-IN-ENSIS_Technical-Proposal-Sample_KR.pdf': '동인엔시스_지능형제어반_턴키_기술제안서_샘플_261206.html',
}
ROW = re.compile(r'(<a class="rrow"[^>]*?href=")((?:\.\./)?)(files/[^"?]+\.pdf)("[^>]*><span class="ty">)PDF(</span><span class="tx"><b>)(.*?)(</b><small>)([^<]*)(</small>)', re.S)

def slug(p):
    s = pathlib.Path(p).stem
    return re.sub(r'-+', '-', re.sub(r'[^A-Za-z0-9-]+', '-', s)).strip('-')

def render(pdf, sl):
    d = pymupdf.open(ROOT / pdf); out = ROOT / 'files/view/img' / sl
    if out.exists(): shutil.rmtree(out)
    out.mkdir(parents=True)
    pages = []
    for i, pg in enumerate(d):
        land = pg.rect.width > pg.rect.height
        W = 1600 if land else 1240
        pm = pg.get_pixmap(matrix=pymupdf.Matrix(W / pg.rect.width, W / pg.rect.width))
        im = Image.frombytes('RGB', (pm.width, pm.height), pm.samples)
        f = 'p%02d.webp' % (i + 1); im.save(out / f, 'WEBP', quality=80, method=6)
        pages.append((f, im.width, im.height))
    return pages, land

CSS = ('*{box-sizing:border-box;margin:0}body{background:#E9EEF4;font-family:Pretendard,"Malgun Gothic",sans-serif;color:#111B2E}'
       '.vb{position:sticky;top:0;z-index:5;display:flex;align-items:center;gap:18px;padding:12px 22px;background:#0A2A55;color:#fff;box-shadow:0 2px 10px rgba(0,0,0,.18)}'
       '.vb .lg img{height:22px;display:block}.vb .t{min-width:0;flex:1}.vb .t b{display:block;font-size:16px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
       '.vb .t small{display:block;font-size:12.5px;color:rgba(255,255,255,.75);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
       '.vb .act{display:flex;gap:8px;flex:none}.vb .act a{font-size:13.5px;font-weight:700;text-decoration:none;padding:8px 14px;border-radius:18px;white-space:nowrap}'
       '.b1{background:#fff;color:#0A2A55}.b2{color:#fff;border:1px solid rgba(255,255,255,.5)}'
       'main{padding:26px 16px 60px;display:flex;flex-direction:column;align-items:center;gap:22px}'
       'figure{width:100%;max-width:var(--mw)}figure img{width:100%;height:auto;display:block;background:#fff;box-shadow:0 4px 18px rgba(10,42,85,.16)}'
       'figcaption{text-align:center;font-size:12px;color:#55657A;margin-top:7px}'
       '@media (max-width:640px){.vb{flex-wrap:wrap;gap:8px 12px;padding:10px 14px}.vb .t{order:3;flex-basis:100%}.vb .act{margin-left:auto}.b2{display:none}}'
       '@media print{.vb{display:none}main{padding:0;gap:0}figure{max-width:none;page-break-after:always}figure img{box-shadow:none}figcaption{display:none}}')

def page(pdf, title, sub, pages, land, en):
    sl = slug(pdf); up = '../../'
    L = (('Resources', 'Download PDF', 'page', 'en/resources.html', 'en') if en else ('자료실', 'PDF 내려받기', '쪽', 'resources.html', 'ko'))
    figs = ''.join('<figure><img src="img/%s/%s" width="%d" height="%d" alt="%s %d%s" %s><figcaption>%d / %d</figcaption></figure>'
                   % (sl, f, w, h, html.escape(title), i + 1, ' ' + L[2] if en else L[2], 'loading="eager"' if i < 2 else 'loading="lazy"', i + 1, len(pages))
                   for i, (f, w, h) in enumerate(pages))
    return ('<!doctype html><html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' + ('<meta name="robots" content="noindex">' if sl.startswith('DI-IMS') else '') +
            '<title>%s | (주)동인엔시스 %s</title><meta name="description" content="%s">'
            '<link rel="icon" href="%sfavicon.ico" sizes="48x48"><link rel="icon" type="image/png" href="%sfavicon-32.png" sizes="32x32">'
            '<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">'
            '<style>%s</style></head><body style="--mw:%dpx">'
            '<header class="vb"><a class="lg" href="%s%s"><img src="%simg/logo_white.png" alt="(주)동인엔시스"></a>'
            '<div class="t"><b>%s</b><small>%s</small></div>'
            '<div class="act"><a class="b2" href="%s%s">← %s</a><a class="b1" href="%s%s" download>%s</a></div></header>'
            '<main>%s</main></body></html>') % (
        L[4], html.escape(title), L[0], html.escape(sub), up, up, CSS, 1200 if land else 900,
        up, 'en/' if en else 'index.html', up, html.escape(title), html.escape(sub),
        up, L[3], L[0], up, pdf, L[1], figs)

TOOLBAR = ('<style>.dz-bar{position:fixed;top:14px;right:16px;z-index:40;display:flex;gap:8px;font-family:Pretendard,"Malgun Gothic",sans-serif}'
           '.dz-bar a{font-size:13px;font-weight:700;text-decoration:none;padding:8px 14px;border-radius:18px;background:#0A2A55;color:#fff;box-shadow:0 3px 10px rgba(0,0,0,.2)}'
           '.dz-bar a.w{background:#fff;color:#0A2A55}body.pm .dz-bar{display:none}@media print{.dz-bar{display:none!important}}</style>'
           '<div class="dz-bar"><a class="w" href="../../resources.html">← 자료실</a><a href="../%s" download>PDF 내려받기</a></div></body>')

def main():
    done = {}
    for res, en in (('resources.html', False), ('en/resources.html', True)):
        s = (ROOT / res).read_text(encoding='utf-8')
        def fix(m):
            pdf = m.group(3)
            if any(k in pdf for k in SKIP): return m.group(0)
            title = re.sub('<[^>]+>', '', m.group(6)).replace('NEW', '').strip(); sub = html.unescape(m.group(8))
            if pdf in REAL:
                name = pathlib.Path(pdf).stem + '.html'
                if pdf not in done and DOCS:
                    t = (DOCS / REAL[pdf]).read_text(encoding='utf-8')
                    i = t.rfind('</body>'); t = t[:i] + TOOLBAR % pathlib.Path(pdf).name + t[i + 7:]
                    (ROOT / 'files/html').mkdir(exist_ok=True); (ROOT / 'files/html' / name).write_text(t, encoding='utf-8')
                    done[pdf] = 1
                href = 'files/html/' + name
            else:
                if pdf not in done: done[pdf] = render(pdf, slug(pdf))
                pages, land = done[pdf]
                fn = slug(pdf) + ('_en' if en else '') + '.html'
                (ROOT / 'files/view' / fn).write_text(page(pdf, title, sub, pages, land, en), encoding='utf-8')
                href = 'files/view/' + fn
            small = re.sub(r'(^|\s·\s)PDF(?=\s·|$)', '', sub).strip(' ·')
            add = ' · PDF download included' if en else ' · PDF 내려받기 포함'
            if add.strip(' ·') not in small: small += add
            return m.group(1) + m.group(2) + href + m.group(4) + 'HTML' + m.group(5) + m.group(6) + m.group(7) + html.escape(small, quote=False) + m.group(9)
        s2, n = ROW.subn(fix, s)
        (ROOT / res).write_text(s2, encoding='utf-8', newline='') if False else open(ROOT / res, 'w', encoding='utf-8', newline='').write(s2)
        print(res, n, 'rows')

main()
