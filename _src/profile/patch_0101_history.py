"""회사 이력 문구를 연혁에 맞춤 (대표 요청 2027.1.1): python3 _src/profile/patch_0101_history.py

연혁은 1991년 제어기기 공급으로 시작, 2006년 제어시스템 설계·제작 시작이다. 그래서 「1991년부터 제어반을 직접 설계·제작」이라고 쓰지 않고
「35년 산업제어 경험으로 제어반을 직접 설계·제작」이라고 쓴다(홈페이지는 2026.12.24, 소개서는 이 파일로 고침).
- 통합본 2쪽 · 영업용 2쪽: 큰 제목 (글 원본은 build_sales.py glance())
- 예전 회사소개서 2쪽(국문·영문)과 그 본문 원본(base/): 소개 문단
글자만 지우고 같은 글꼴(Pretendard)·크기·자간으로 다시 쓴다. 파일 뒤에 덧붙여 저장(saveIncr)해 저장소 기록이 커지지 않게 한다. 이미 고친 파일은 건너뛴다.
"""
import io, os
import pymupdf as fitz
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.abspath(os.path.join(HERE, '..', '..'))
INK, BLUE, GRAY = 0x111b2e, 0x1857a5, 0x5a6577
HEAD = [('35년 산업제어 경험으로, 제어반을', INK), ('직접 설계하고 직접 만듭니다', BLUE)]
JOBS = [  # (파일, 쪽, 옛 글의 표시, 지울 칸, 글꼴, 크기, 자간, 새 글)
    ('files/DONG-IN-ENSIS_Company-Profile-2026_KR.pdf', 2, '1991년부터, 제어반을', (80, 106, 700, 214), 'ExtraBold', 44, -0.5, HEAD),
    ('files/DONG-IN-ENSIS_Profile-2026_KR.pdf', 2, '1991년부터, 제어반을', (80, 106, 700, 214), 'ExtraBold', 44, -0.5, HEAD),
]
KR = [('동인엔시스는 35년 산업제어 경험으로 산업·선박 현장의 제어반을 직접 설계·제작합니다. 그', GRAY)]
EN = [('With 35 years in industrial control, DONG-IN ENSIS designs and builds control', GRAY), ('panels for industrial and marine sites. We now make Intelligent Control Panels', GRAY)]
for f in ('files/DONG-IN-ENSIS_Company-Profile_KR.pdf', '_src/profile/base/profile_base_KR.pdf'): JOBS.append((f, 2, '1991년부터 산업', (80, 347, 760, 369), 'Regular', 18, None, KR))
for f in ('files/DONG-IN-ENSIS_Company-Profile_EN.pdf', '_src/profile/base/profile_base_EN.pdf'): JOBS.append((f, 2, 'Since 1991, DONG-IN ENSIS has', (80, 339, 760, 391), 'Regular', 18, None, EN))


def small_font(weight, chars):
    """쓰는 글자만 담은 작은 TTF를 만든다. Pretendard OTF를 그대로 넣으면 붙임표(-)처럼 안의 글자 번호가 어긋난 글자가 그려지지 않는다"""
    src = TTFont(f'{HERE}/fonts/Pretendard-{weight}.otf'); gs, cm, upm = src.getGlyphSet(), src.getBestCmap(), src['head'].unitsPerEm
    cs = sorted(set(chars)); name = {c: f'u{ord(c):04X}' for c in cs}; glyf, hmtx = {'.notdef': TTGlyphPen(None).glyph()}, {'.notdef': (upm // 2, 0)}
    for c in cs:
        p = TTGlyphPen(None); gs[cm[ord(c)]].draw(Cu2QuPen(p, upm / 2000, reverse_direction=True)); glyf[name[c]] = p.glyph(); hmtx[name[c]] = (src['hmtx'][cm[ord(c)]][0], 0)
    fb = FontBuilder(upm, isTTF=True); fb.setupGlyphOrder(list(glyf)); fb.setupCharacterMap({ord(c): name[c] for c in cs}); fb.setupGlyf(glyf)
    fb.setupHorizontalMetrics({k: (w, getattr(fb.font['glyf'][k], 'xMin', 0) or 0) for k, (w, _) in hmtx.items()})
    asc, desc = src['hhea'].ascent, src['hhea'].descent
    fb.setupHorizontalHeader(ascent=asc, descent=desc); fb.setupNameTable(dict(familyName='Pretendard', styleName=weight)); fb.setupOS2(sTypoAscender=asc, sTypoDescender=desc); fb.setupPost()
    b = io.BytesIO(); fb.save(b); return b.getvalue()


def run():
    for path, pno, mark, box, weight, size, ls, lines in JOBS:
        d = fitz.open(f'{SITE}/{path}'); pg = d[pno - 1]
        if mark not in pg.get_text(): print('건너뜀(이미 고침)', path); continue
        r = fitz.Rect(box); old = []
        for b in pg.get_text('rawdict')['blocks']:
            for l in b.get('lines', []):
                if fitz.Rect(l['bbox']).intersects(r) and abs(l['spans'][0]['size'] - size) < .6:
                    ch = [c for s in l['spans'] for c in s['chars']]; old.append((round(ch[0]['origin'][1], 2), ch))
        ys = {}
        for y, ch in old: ys.setdefault(round(y), []).extend(ch)
        rows = [sorted(v, key=lambda c: c['origin'][0]) for _, v in sorted(ys.items())][:len(lines)]; assert len(rows) == len(lines), (path, len(rows))
        fb = small_font(weight, ''.join(t for t, _ in lines)); F = fitz.Font(fontbuffer=fb); sz = max(s['size'] for b in pg.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if fitz.Rect(s['bbox']).intersects(r) and abs(s['size'] - size) < .6)
        if ls is None:   # 원본 줄의 자간을 재서 그대로 쓴다
            full = fitz.Font(fontfile=f'{HERE}/fonts/Pretendard-{weight}.otf'); ch = rows[0]; w = sum(full.glyph_advance(ord(c['c'])) * sz for c in ch[:-1]); ls = (ch[-1]['origin'][0] - ch[0]['origin'][0] - w) / (len(ch) - 1)
        pg.add_redact_annot(r, fill=False); pg.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
        pg.insert_font(fontname='hist', fontbuffer=fb)
        for (txt, col), ch in zip(lines, rows):
            x, y = ch[0]['origin']
            for c in txt:
                pg.insert_text((x, y), c, fontname='hist', fontsize=sz, color=((col >> 16) / 255, (col >> 8 & 255) / 255, (col & 255) / 255)); x += F.glyph_advance(ord(c)) * sz + ls
            print(f'  {path} p{pno} 자간 {ls:.2f} 줄 끝 {x:.0f}')
        pm = pg.get_pixmap(clip=r, colorspace=fitz.csGRAY); ink = sum(1 for v in pm.samples if v < 170) / len(pm.samples)
        if ink < 0.02: raise SystemExit(f'새 글이 그려지지 않음: {path} ({ink:.3f})')
        d.saveIncr(); d.close()


if __name__ == '__main__': run()
