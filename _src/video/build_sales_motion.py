"""모션 영업용 소개서 (sales.html) 생성기 — profile.html(모션 회사소개서)과 같은 형식·플레이어로 영업용 소개서 PDF를 움직이게 한다.

쓰는 법:
  python _src/video/build_sales_motion.py            # → _src/video/out/sales_motion/ (시안)
  python _src/video/build_sales_motion.py --site     # → 홈페이지 sales.html · img/sales-motion/ · video/sales-narr_kr.mp3

- 원본: files/DONG-IN-ENSIS_Sales-Profile_KR.pdf (18쪽). PDF가 바뀌면 이 페이지도 다시 만든다.
- 나레이션 대본: _src/video/sales/script_kr.json (장면=쪽, 장면마다 문장 목록).
  녹음: _src/video/sales/tts/sNN_K.wav (장면 NN, 문장 K). 없으면 글자 수로 길이를 어림해 소리 없는 시안을 만든다.
- 쪽 연출은 PDF 구조에서 자동으로 잡는다: 왼쪽 위 빨간 줄+소제목 → 큰 제목 줄(아래에서 올라옴) → 카드(차례로 올라옴)
  → 사진(파란 막이 걷히며) → 카드 안 글 줄 · 카드 밖 글 줄(차례로). 어두운 바탕 위 글은 불투명 조각으로 다룬다.
- 표지(1쪽)는 글자를 지운 1쪽 그림 위에 HTML 제목을 얹는다(profile.html 표지와 같은 움직임).
- 필요한 것: Python 3, pymupdf, pillow, numpy, ffmpeg.
"""
import json, os, sys, html, glob, subprocess, shutil
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
try:
    import imageio_ffmpeg  # noqa: F401  (build_intro 가 씀)
except ImportError:                                  # 없으면 시스템 ffmpeg 로 대신
    import types; _m = types.ModuleType('imageio_ffmpeg'); _m.get_ffmpeg_exe = lambda: shutil.which('ffmpeg') or 'ffmpeg'; sys.modules['imageio_ffmpeg'] = _m
import build_motion as M
from build_profile_motion import pack, to_img, r1
import pymupdf as fitz

SITE = os.path.abspath(os.path.join(HERE, '..', '..'))
PDF = f'{SITE}/files/DONG-IN-ENSIS_Sales-Profile_KR.pdf'
SCRIPT = f'{HERE}/sales/script_kr.json'
TTS = f'{HERE}/sales/tts'
VER = '20261206p'
SC = M.SC
FF = shutil.which('ffmpeg') or 'ffmpeg'
FP = shutil.which('ffprobe') or 'ffprobe'   # FF 경로에 'ffmpeg' 폴더 이름이 들어 있을 수 있어 따로 찾는다
GAP_IN, GAP_SENT, GAP_OUT = 0.45, 0.35, 0.7      # 장면 시작 → 첫 문장, 문장 사이, 마지막 문장 → 다음 장면


def lum(c): return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


class SalesScene(M.PageScene):
    """photo 를 PDF 이미지(xref) 대신 쪽 렌더 조각으로 만든다(겹친 배지·글까지 그대로)."""
    def _prep(self, g, empty):
        if g['k'] == 'photo':
            b = g['box']; w, h = b[2] - b[0], b[3] - b[1]
            r = fitz.Rect(*g['r']); z = SC * 1.25
            pm = self.page.get_pixmap(matrix=fitz.Matrix(z, z), clip=r, alpha=False)
            g['raw'] = Image.frombytes('RGB', (pm.width, pm.height), pm.samples)
            g['P'] = M.px(g['r']); g['mask'] = M.rounded_mask(w, h, g.get('radius', 0) * SC + 0.01, 'all')
            return
        return super()._prep(g, empty)


def inside(a, b, tol=0.5):
    return a.x0 >= b.x0 - tol and a.y0 >= b.y0 - tol and a.x1 <= b.x1 + tol and a.y1 <= b.y1 + tol


def center_in(a, b):
    c = fitz.Point((a.x0 + a.x1) / 2, (a.y0 + a.y1) / 2); return b.contains(c)


def auto_groups(page, full):
    """쪽 구조 → 연출 묶음 (쪽 좌표)"""
    W, H = page.rect.width, page.rect.height
    def bgat(r):                                       # r(쪽 좌표) 바로 바깥 색
        b = M.ibox(M.px(r)); x0, y0, x1, y1 = b; parts = []
        if y0 >= 2: parts.append(full[y0 - 2:y0, x0:x1].reshape(-1, 3))
        if y1 + 2 <= full.shape[0]: parts.append(full[y1:y1 + 2, x0:x1].reshape(-1, 3))
        if x0 >= 2: parts.append(full[y0:y1, x0 - 2:x0].reshape(-1, 3))
        if x1 + 2 <= full.shape[1]: parts.append(full[y0:y1, x1:x1 + 2].reshape(-1, 3))
        return np.median(np.concatenate(parts), axis=0)
    lines, imgs = [], []
    for b in page.get_text('dict')['blocks']:
        if b['type'] == 1:
            r = fitz.Rect(b['bbox']) & page.rect
            if r.width < W * 0.95: imgs.append(r)
            continue
        for l in b['lines']:
            t = ''.join(s['text'] for s in l['spans']).strip()
            if t: lines.append(dict(r=fitz.Rect(l['bbox']), t=t, size=max(s['size'] for s in l['spans'])))
    draws = [x for x in page.get_drawings() if x.get('fill') and x['rect'].width < W * 0.95]
    # 머리(오른쪽 위 로고·빨간 점)와 바닥(쪽 번호 줄)은 그대로 둔다
    static = lambda r: r.y0 < 66 and r.x0 > 1100 or r.y0 > 760
    G = []
    # ① 소제목: 빨간 줄 + 글
    kick = [x['rect'] for x in draws if abs(x['rect'].y0 - 81) < 2 and x['rect'].height < 5 and x['rect'].x0 < 90]
    used = set()
    if kick:
        G.append(dict(k='ink', r=tuple(kick[0] + (-0.5, -0.5, 0.5, 0.5)), a='wipe', t=0.12, d=0.35))
        for i, L in enumerate(lines):
            if L['r'].y0 < 100 and L['r'].x0 < 140 and L['r'].x0 > 110:
                G.append(dict(k='ink', r=(L['r'].x0 - 2, L['r'].y0 - 3, L['r'].x1 + 4, L['r'].y1 + 3), a='rise', t=0.28, d=0.5, dy=10)); used.add(i)
    # ② 큰 제목 줄
    ti = 0
    for i, L in enumerate(lines):
        if L['size'] >= 38 and L['r'].y0 < 240 and i not in used:
            r = L['r']; G.append(dict(k='ink', r=(r.x0 - 2, r.y0 - 1, r.x1 + 6, r.y1 + 3), a='maskup', t=0.35 + 0.12 * ti, d=0.75)); ti += 1; used.add(i)
    t_body = 0.35 + 0.12 * ti + 0.35
    # ③ 카드: 채운 사각형 중 다른 사각형 안에 들지 않은 것
    cand = [x['rect'] for x in draws if x['rect'].width >= 40 and x['rect'].height >= 20]
    cand = [r for r in cand if not static(r)]
    uniq = []
    for r in cand:
        if not any(abs(r.x0 - u.x0) < 1 and abs(r.y0 - u.y0) < 1 and abs(r.x1 - u.x1) < 1 and abs(r.y1 - u.y1) < 1 for u in uniq): uniq.append(r)
    cards = [r for r in uniq if not any(o is not r and inside(r, o) and o.get_area() > r.get_area() * 1.02 for o in uniq)]
    # 서로 맞닿은 테두리 사각형(빨간 테두리 등)은 겹침 → 큰 것만
    cards.sort(key=lambda r: (round(r.y0 / 40), r.x0))
    big = [r for r in imgs if r.width >= 120 and r.height >= 90 and not static(r)]
    photos = []
    n = len(cards); step = min(0.12, 1.4 / max(n, 1)); t = t_body
    for ci, cr in enumerate(cards):
        dark = lum(bgat_inner(full, cr)) < 0.45
        G.append(dict(k='card', r=(cr.x0, cr.y0, cr.x1, cr.y1), a='rise', t=t, d=0.5, dy=22))
        ph = [r for r in big if center_in(r, cr)]
        tt = t + 0.4
        for r in ph:
            G.append(dict(k='photo', r=(r.x0, r.y0, r.x1, r.y1), t=tt, D=0.42)); photos.append(r); tt += 0.12
        if not dark:
            ex = [(r.x0, r.y0, r.x1, r.y1) for r in ph]
            inner_dark = [u for u in uniq if u is not cr and inside(u, cr) and lum(bgat_inner(full, u)) < 0.45]
            ex += [(u.x0, u.y0, u.x1, u.y1) for u in inner_dark]
            rows = ITEMS.bands((cr.x0, cr.y0, cr.x1, cr.y1), ex)
            G += M.stagger(rows, tt, min(0.06, 0.8 / max(len(rows), 1)), d=0.5, dy=10)
        for i, L in enumerate(lines):
            if center_in(L['r'], cr): used.add(i)
        t += step
    # ④ 카드 밖 사진
    t_img = t_body + 0.2
    loose = [r for r in big if not any(center_in(r, c) for c in cards)]
    loose.sort(key=lambda r: (round(r.y0 / 40), r.x0))
    for j, r in enumerate(loose):
        G.append(dict(k='photo', r=(r.x0, r.y0, r.x1, r.y1), t=t_img + 0.12 * j, D=0.45)); photos.append(r)
    for i, L in enumerate(lines):
        if any(center_in(L['r'], r) for r in photos): used.add(i)
    # 작은 그림(로고 등)은 카드 밖이면 살짝 나타나게
    for r in imgs:
        if r in big or static(r) or any(center_in(r, c) for c in cards): continue
        G.append(dict(k='card', r=(r.x0, r.y0, r.x1, r.y1), a='fade', t=t_body + 0.3, d=0.6, z=2))
    # ⑤ 카드 밖 글 줄
    rest = [L for i, L in enumerate(lines) if i not in used and not static(L['r'])]
    rest.sort(key=lambda L: (round(L['r'].y0 / 6), L['r'].x0))
    st = min(0.06, 1.8 / max(len(rest), 1))
    for j, L in enumerate(rest):
        r = L['r']; R = (r.x0 - 2, r.y0 - 2, r.x1 + 3, r.y1 + 2)
        dark = lum(bgat(R)) < 0.45
        tl = t_body + 0.15 + st * j if r.y0 < 700 else t_body + 1.2
        G.append(dict(k='ink', r=R, a='rise', t=tl, d=0.5, dy=10))
    for g in G:                                        # 어두운 바탕 위 글은 곱하기로 안 되므로 불투명 조각으로
        if g['k'] == 'ink' and lum(bgat(g['r'])) < 0.45: g['k'] = 'card'; g['z'] = 3
    return G


def bgat_inner(full, r):
    b = M.ibox(M.px((r.x0, r.y0, r.x1, r.y1))); x0, y0, x1, y1 = b
    edge = np.concatenate([full[y0 + 2:y0 + 5, x0 + 4:x1 - 4].reshape(-1, 3), full[y1 - 5:y1 - 2, x0 + 4:x1 - 4].reshape(-1, 3)])
    return np.median(edge, axis=0)


ITEMS = None


def export_page(doc, pno, outdir):
    global ITEMS
    page = doc[pno - 1]
    pm = page.get_pixmap(matrix=fitz.Matrix(SC, SC), alpha=False)
    full = Image.frombytes('RGB', (pm.width, pm.height), pm.samples)
    full.save(f'{outdir}/p{pno:02d}.webp', quality=86, method=6)
    d = dict(p=pno, w=full.width, h=full.height)
    if pno == 1: return d
    ITEMS = M.Items(page)
    F = np.asarray(full, dtype=np.float32) / 255.0
    G = auto_groups(page, F)
    ps = SalesScene(PDF, pno, G)
    to_img(ps.plate).save(f'{outdir}/p{pno:02d}_b.webp', quality=86, method=6)
    pieces, layers, nph = [], [], 0
    for g in ps.order:
        k = g['k']; L = dict(k=k, t=r1(g.get('t', 0)), d=r1(g.get('d', 0.6)), z=M.zof(g)); b = g['box']; L['box'] = list(b)
        if k == 'photo':
            nph += 1; fn = f'p{pno:02d}_ph{nph}.webp'; g['raw'].save(f'{outdir}/{fn}', quality=84, method=6)
            L.update(src=fn, place=[r1(v) for v in g['P']], radius=r1(g.get('radius', 0) * SC), corners='all', D=r1(g.get('D', 0.45)))
            layers.append(L); continue
        im = g['img']
        if k == 'ink': L['blend'] = 'multiply'
        for key in ('a', 'dy', 'dx'):
            if key in g: L[key] = g[key]
        L.setdefault('a', 'rise')
        L['_i'] = len(pieces); pieces.append((len(pieces), im)); layers.append(L)
    if pieces:
        atlas, pos = pack(pieces)
        atlas.save(f'{outdir}/p{pno:02d}_a.webp', lossless=True, method=6)
        for L in layers:
            if '_i' in L: L['src'] = list(pos[L.pop('_i')])
        d['atlas'] = True
    d.update(layers=layers, plate=True, end=r1(max([L['t'] + L['d'] * (2 if L['k'] == 'photo' else 1) for L in layers] + [0])))
    return d


def cover_bg(doc, out):
    """1쪽에서 소제목·제목 글자만 지운 그림 (사진·도형은 그대로)"""
    d2 = fitz.open(PDF); p = d2[0]
    for b in p.get_text('dict')['blocks']:
        if b['type'] != 0: continue
        for l in b['lines']:
            t = ''.join(s['text'] for s in l['spans']).strip()
            if l['spans'][0]['size'] >= 38 or t.replace(' ', '').startswith('COMPANYPROFILE'):
                p.add_redact_annot(fitz.Rect(l['bbox']) + (-1, -1, 1, 1))
    p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
    pm = p.get_pixmap(matrix=fitz.Matrix(SC, SC), alpha=False)
    Image.frombytes('RGB', (pm.width, pm.height), pm.samples).save(out, quality=88, method=6)


def audio_and_timeline(script, viddir, site):
    """문장 녹음(있으면) → 장면 시작·길이·자막 시각, 나레이션 mp3"""
    t = 0.0; timeline = []; parts = []; have = True
    for si, sents in enumerate(script):
        start = t; cues = []; tt = t + GAP_IN
        for k, s in enumerate(sents):
            f = f'{TTS}/s{si + 1:02d}_{k + 1}.wav'
            if os.path.exists(f):
                dur = float(subprocess.run([FP, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
                parts.append((f, tt))
            else:
                have = False; dur = len(s.replace(' ', '')) / 6.8
            cues.append([r1(tt), r1(tt + dur), s]); tt += dur + GAP_SENT
        t = tt - GAP_SENT + GAP_OUT
        timeline.append(dict(start=r1(start), dur=r1(t - start), cues=cues, p=si + 1))
    total = t
    if have and parts:
        ins = sum([['-i', f] for f, _ in parts], [])
        fc = [f'[{i}:a]adelay={int(a * 1000)}|{int(a * 1000)}[n{i}]' for i, (_, a) in enumerate(parts)]
        fc.append(''.join(f'[n{i}]' for i in range(len(parts))) + f'amix=inputs={len(parts)}:normalize=0:dropout_transition=0,apad=whole_dur={total:.3f},loudnorm=I=-16:LRA=9:TP=-1.5[a]')
        subprocess.run([FF, '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[a]', '-t', f'{total:.3f}', '-ac', '1', '-ar', '44100',
                        '-c:a', 'libmp3lame', '-b:a', '64k', f'{viddir}/sales-narr_kr.mp3'], check=True)
    return timeline, total, have


def slides_html(pages, cover_tl, total):
    n = len(pages); out = []
    mm = f'{int(total // 60)}분 {int(round(total % 60))}초'
    for pg in pages:
        p = pg['p']
        if p == 1:
            out.append(f'''<section class="sl cover" id="p1" data-p="1">
  <div class="stage cvr sales">
    <img class="bgv" src="img/sales-motion/cover.webp?v={VER}" width="1920" height="1080" alt="" aria-hidden="true" decoding="async" fetchpriority="high">
    <p class="kk an a-kk">COMPANY PROFILE 2026</p>
    <h1 class="tt"><span class="ln"><span class="an a-t1">설비를 제어하고,</span></span><span class="ln"><span class="an a-t2">데이터를 연결하다.</span></span></h1>
    <button type="button" class="go an a-go" data-narr>▶ 나레이션과 함께 보기 · {mm}</button>
  </div>
  <p class="pn">1 / {n}</p>
</section>''')
            continue
        lazy = '' if p <= 3 else ' loading="lazy"'
        out.append(f'<section class="sl" id="p{p}" data-p="{p}"><div class="stage"><img class="full" src="img/sales-motion/p{p:02d}.webp?v={VER}" width="1920" height="1080" alt="영업용 소개서 {p}쪽"{lazy} decoding="async"></div><p class="pn">{p} / {n}</p></section>')
    return '\n'.join(out), mm


COVER_CSS = '''
/* 영업용 표지: 1쪽 배치에 맞춘 위치 (쪽 좌표 1440×810 기준) */
.cvr.sales{background:#0a2a54}
.cvr.sales .bgv{animation:none}
.cvr.sales .kk{left:5.694%;top:27.9%;font-size:.972cqw;letter-spacing:.42cqw}
.cvr.sales .tt{left:5.6%;top:31.6%;font-size:4.167cqw;line-height:1.183;letter-spacing:-.06cqw}
.cvr.sales .go{left:5.694%;top:69.5%}
'''


def build(outdir):
    script = json.load(open(SCRIPT, encoding='utf-8'))
    doc = fitz.open(PDF); assert doc.page_count == len(script), (doc.page_count, len(script))
    imgdir = f'{outdir}/img/sales-motion'; viddir = f'{outdir}/video'
    os.makedirs(imgdir, exist_ok=True); os.makedirs(viddir, exist_ok=True)
    for f in glob.glob(f'{imgdir}/*.webp'): os.remove(f)
    cover_bg(doc, f'{imgdir}/cover.webp')
    pages = []
    for pno in range(1, doc.page_count + 1):
        pages.append(export_page(doc, pno, imgdir)); print(f'  p{pno:02d}', len(pages[-1].get('layers', [])), '요소')
    timeline, total, have = audio_and_timeline(script, viddir, outdir == SITE)
    c0 = timeline[0]; s0 = c0['cues'][0]
    t2 = s0[0] + (s0[1] - s0[0]) * 0.47
    timeline[0] = dict(start=c0['start'], dur=c0['dur'], cues=c0['cues'], cover=True, kicker='COMPANY PROFILE 2026',
                       title=['설비를 제어하고,', '데이터를 연결하다.'], tl=[r1(max(0.85, s0[0] - 0.05)), r1(max(1.3, t2 - 0.05))])
    data = dict(ver=VER, total=r1(total), pages=pages, timeline=timeline)
    tpl = open(f'{HERE}/profile_motion_template.html', encoding='utf-8').read()
    slides, mm = slides_html(pages, timeline[0], total)
    rep = [
        ("var V='?v='+D.ver, B='img/profile-motion/'", "var V='?v='+D.ver, B='img/sales-motion/'"),
        ("new Audio('video/profile-narr_kr.mp3'+V)", "new Audio('video/sales-narr_kr.mp3'+V)"),
        ("gtag('event','profile_narration_open')", "gtag('event','sales_narration_open')"),
        ('<title>(주)동인엔시스 회사소개서 2026</title>', '<title>(주)동인엔시스 영업용 회사소개서 2026</title>'),
        ('content="(주)동인엔시스 회사소개서 — 지능형 제어반, 적용 분야, 제조기업·IT기업 협업, 주요 실적. 나레이션과 함께 움직이는 회사소개서로 볼 수 있습니다."',
         'content="(주)동인엔시스 영업용 회사소개서 — 선박·LNG FGSS·에너지·플랜트·특수기계 제어시스템 실적과 지능형 제어반. 나레이션과 함께 움직이는 소개서로 볼 수 있습니다."'),
        ('content="(주)동인엔시스 회사소개서 2026 — 설비를 제어하고, 데이터를 연결하다"', 'content="(주)동인엔시스 영업용 회사소개서 2026 — 설비를 제어하고, 데이터를 연결하다"'),
        ('content="지능형 제어반, 적용 분야, 제조기업·IT기업 협업, 주요 실적까지 23장. 나레이션과 함께 움직이는 회사소개서로 보세요."',
         f'content="선박·에너지·플랜트·특수기계 제어 실적과 지능형 제어반까지 {len(pages)}장. 나레이션과 함께 움직이는 소개서로 보세요."'),
        ('https://donginensis.com/profile.html', 'https://donginensis.com/sales.html'),
        ('content="(주)동인엔시스 회사소개서 2026 표지"', 'content="(주)동인엔시스 영업용 회사소개서 2026 표지"'),
        ('<span class="ttl">회사소개서 2026 · 지능형 제어반</span>', '<span class="ttl">영업용 회사소개서 2026 · 주요 실적</span>'),
        ('<small>2분 30초</small>', f'<small>{mm}</small>'),
        ('files/DONG-IN-ENSIS_Company-Profile_KR.pdf', 'files/DONG-IN-ENSIS_Sales-Profile_KR.pdf'),
        ('>회사소개서 PDF 내려받기<', '>영업용 소개서 PDF 내려받기<'),
        ('표지 영상과 일부 그림은 이해를 돕기 위한 연출 이미지입니다.', '일부 그림은 이해를 돕기 위한 연출 이미지입니다.'),
        ('aria-label="나레이션과 함께 보는 회사소개서"', 'aria-label="나레이션과 함께 보는 영업용 회사소개서"'),
    ]
    for a, b in rep:
        cnt = tpl.count(a)
        if not cnt: raise SystemExit(f'템플릿에서 못 찾음: {a[:50]}')
        tpl = tpl.replace(a, b)
    tpl = tpl.replace('</style>\n</head>', COVER_CSS + '</style>\n</head>', 1)
    page_html = tpl.replace('/*DATA*/null', json.dumps(data, ensure_ascii=False, separators=(',', ':'))).replace('<!--SLIDES-->', slides)
    page_html = page_html.replace('img/og_profile.jpg', 'img/og_sales.jpg')
    open(f'{outdir}/sales.html', 'w', encoding='utf-8').write(page_html)
    sz = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(imgdir) for f in fs)
    print(f'-> {outdir}/sales.html | 그림 {sz / 1e6:.1f} MB | 길이 {total:.1f}초 | 녹음 {"있음" if have else "없음(어림 시각)"}')


if __name__ == '__main__':
    site = '--site' in sys.argv
    out = SITE if site else f'{HERE}/out/sales_motion'
    if not site:
        os.makedirs(out, exist_ok=True)
        for f in ('img/logo_white.png', 'img/logo_color.png', 'favicon.ico', 'favicon-32.png', 'files/DONG-IN-ENSIS_Sales-Profile_KR.pdf', 'img/og_profile.jpg'):
            if os.path.exists(f'{SITE}/{f}'):
                os.makedirs(os.path.dirname(f'{out}/{f}'), exist_ok=True); shutil.copy(f'{SITE}/{f}', f'{out}/{f}')
    build(out)
