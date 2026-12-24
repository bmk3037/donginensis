"""움직이는 통합 회사소개서 (company-profile.html) 생성기 — 홈페이지 회사소개서(2026.12.13~).

쓰는 법:
  REC_DIR=<녹음 폴더> python3 _src/video/build_company_profile.py --site   # 녹음으로 시간표·나레이션 mp3 새로 만듦
  python3 _src/video/build_company_profile.py --site                      # 저장된 시간표(timeline_kr.json)와 지금 mp3 그대로, 그림만 다시
  (--site 를 빼면 _src/video/out/company_profile/ 에 시안)

- 원본 PDF: files/DONG-IN-ENSIS_Company-Profile-2026_KR.pdf (25쪽, _src/profile/build_profile_merged.py 로 만듦)
- 대본: _src/video/company-profile/script_kr.json (쪽마다 문장 목록)
- 녹음: 쪽마다 한 파일 NN.mp3(01~25, 대표가 타입캐스트로 녹음, 저장소에 안 올림). 앞뒤 무음은 잘라 쓰고, 두 문장인 쪽은
  녹음 속 쉼 위치에서 자막을 나눈다(쉼이 뚜렷하지 않으면 글자 수 비율). 25쪽(마무리)은 01.mp3 첫 문장 「설비를 제어하고, 데이터를 연결하다.」를 다시 쓴다
  (예전 마무리였던 견적 의뢰 쪽 녹음 대신, 대표 요청 2026.12.13). 새로 녹음하면 REC_SRC 에서 25를 빼면 된다.
- 시간표는 timeline_kr.json 에 저장해 두어, 녹음 없이도 그림만 다시 만들 수 있다.
- 2026.12.15 대본 v3(쪽맞춤): 쪽마다 화면에 보이는 내용을 읽도록 다시 쓰고, 타입캐스트 '필재' 1.0배로 문장마다 녹음해 붙임(4분 1초).
  timeline_kr.json 의 쪽마다 marks = [[쪽 시작 기준 초, [x0,y0,x1,y1] (1920×1080)]] 는 말에 맞춰 뜨는 빨간 강조 상자.
  나레이션 화면에서는 사진이 쪽 길이 동안 한 방향으로 천천히 다가오고(narr_motion), 표지는 손대지 않는다.
  REC_DIR 로 다시 녹음하면 marks 가 빠지므로, 그때는 저장된 timeline_kr.json 의 marks 를 옮겨 붙인다.
- 쪽 연출·플레이어는 build_sales_motion.py(쪽 구조 자동 연출) · profile_motion_template.html 을 그대로 쓴다. 나레이션 화면은 쪽 전체를 바로 보여 준다.
"""
import json, os, re, sys, glob, shutil, subprocess

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build_sales_motion as BS
import pymupdf as fitz
from PIL import Image

SITE = BS.SITE
PDF_REL = 'files/DONG-IN-ENSIS_Company-Profile-2026_KR.pdf'
BS.PDF = f'{SITE}/{PDF_REL}'
SCRIPT = f'{HERE}/company-profile/script_kr.json'
TIMELINE = f'{HERE}/company-profile/timeline_kr.json'
IMG = 'img/company-profile'
AUDIO = 'video/company-profile-narr_kr.mp3'
PAGE = 'company-profile.html'
OG = 'img/og_company_profile.jpg'
VER = '20261215b'
REC_SRC = {25: ('01', 1)}          # 쪽 → (녹음 파일, 그 파일의 몇 번째 문장만) — 25쪽은 01.mp3 첫 문장
GAP_IN, GAP_OUT, GAP_END = 0.45, 0.7, 2.8   # 마지막 쪽은 끝난 뒤에도 잠시 머문다
FF, FP = BS.FF, BS.FP
r1 = BS.r1


def dur(f):
    return float(subprocess.run([FP, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)


def silences(f):
    o = subprocess.run([FF, '-i', f, '-af', 'silencedetect=noise=-38dB:d=0.2', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', o)]
    en = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', o)]
    return list(zip(st, en + [None] * (len(st) - len(en))))


def speech_span(f):
    D = dur(f); sil = silences(f); a, b = 0.0, D
    for s, e in sil:
        if s <= 0.02 and e: a = e
        if e is None or e >= D - 0.02: b = min(b, s)
    inner = [(s, e) for s, e in sil if e and s > a + 0.3 and e < b - 0.3]
    return a, b, inner


def split_points(sents, a, b, inner):
    """문장 사이 경계 [(앞 문장 끝, 뒤 문장 시작)] — 녹음 기준 초"""
    n = [len(x.replace(' ', '')) for x in sents]; tot = sum(n); acc = 0; out = []
    for k in range(len(sents) - 1):
        acc += n[k]; guess = a + (b - a) * acc / tot
        if inner:
            s, e = min(inner, key=lambda x: abs((x[0] + x[1]) / 2 - guess))
            if abs((s + e) / 2 - guess) < (b - a) * 0.25:
                out.append((s, e)); continue
        out.append((guess, guess))
    return out


def timeline_from_recordings(script, rec, viddir):
    t = 0.0; tl = []; parts = []
    for si, sents in enumerate(script):
        pno = si + 1
        if pno in REC_SRC:
            name, nth = REC_SRC[pno]; f = f'{rec}/{name}.mp3'
            a, b, inner = speech_span(f)
            src_sents = script[int(name) - 1]
            bounds = [(a, a)] + split_points(src_sents, a, b, inner) + [(b, b)]
            a, b = bounds[nth - 1][1], bounds[nth][0]; inner = []
        else:
            f = f'{rec}/{pno:02d}.mp3'
            a, b, inner = speech_span(f)
        start = t; ta = t + GAP_IN; sp = b - a
        parts.append((f, a, b, ta))
        cues = []; prev = 0.0
        bounds = split_points(sents, a, b, inner) if len(sents) > 1 else []
        for k, sx in enumerate(sents):
            end = (bounds[k][0] - a) if k < len(bounds) else sp
            cues.append([r1(ta + prev), r1(ta + end), sx])
            prev = (bounds[k][1] - a) if k < len(bounds) else sp
        t = ta + sp + (GAP_END if pno == len(script) else GAP_OUT)
        tl.append(dict(start=r1(start), dur=r1(t - start), cues=cues, p=pno))
    total = t
    ins = sum([['-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', f] for f, a, b, _ in parts], [])
    fc = [f'[{i}:a]aresample=44100,adelay={int(ta * 1000)}|{int(ta * 1000)}[n{i}]' for i, (_, _, _, ta) in enumerate(parts)]
    fc.append(''.join(f'[n{i}]' for i in range(len(parts))) + f'amix=inputs={len(parts)}:normalize=0:dropout_transition=0,apad=whole_dur={total:.3f},loudnorm=I=-16:LRA=9:TP=-1.5[a]')
    subprocess.run([FF, '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[a]', '-t', f'{total:.3f}', '-ac', '1', '-ar', '44100',
                    '-c:a', 'libmp3lame', '-b:a', '64k', f'{viddir}/{os.path.basename(AUDIO)}'], check=True)
    json.dump(dict(total=r1(total), timeline=tl), open(TIMELINE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return tl, total


def slides_html(pages, total):
    n = len(pages); out = []
    mm = f'{int(total // 60)}분 {int(total % 60)}초'   # 재생기 m:ss 와 같게 버림
    for pg in pages:
        p = pg['p']
        if p == 1:
            out.append(f'''<section class="sl cover" id="p1" data-p="1">
  <div class="stage cvr">
    <img class="bgv" src="{IMG}/cover.webp?v={VER}" width="1920" height="1080" alt="" aria-hidden="true" decoding="async" fetchpriority="high">
    <img class="lg2 an a-logo" src="img/logo_white.png" alt="(주)동인엔시스" width="600" height="110">
    <p class="kk an a-kk">COMPANY PROFILE 2026</p>
    <h1 class="tt"><span class="ln"><span class="an a-t1">설비를 제어하고,</span></span><span class="ln"><span class="an a-t2">데이터를 연결하다.</span></span></h1>
    <span class="cap">연출 이미지</span>
    <button type="button" class="go an a-go" data-narr>▶ 나레이션과 함께 보기 · {mm}</button>
  </div>
  <p class="pn">1 / {n}</p>
</section>''')
            continue
        lazy = '' if p <= 3 else ' loading="lazy"'
        out.append(f'<section class="sl" id="p{p}" data-p="{p}"><div class="stage"><img class="full" src="{IMG}/p{p:02d}.webp?v={VER}" width="1920" height="1080" alt="회사소개서 {p}쪽"{lazy} decoding="async"></div><p class="pn">{p} / {n}</p></section>')
    return '\n'.join(out), mm


def og_image(outdir):
    """공유 미리보기 1200×630 — 표지(1쪽)를 가운데로 잘라"""
    pm = fitz.open(BS.PDF)[0].get_pixmap(matrix=fitz.Matrix(1200 / 1440 * 1.2, 1200 / 1440 * 1.2), alpha=False)
    im = Image.frombytes('RGB', (pm.width, pm.height), pm.samples)
    W, H = im.size; im = im.resize((int(W / 1.2), int(H / 1.2)), Image.LANCZOS)
    top = (im.height - 630) // 2
    im.crop((0, top, 1200, top + 630)).save(f'{outdir}/{OG}', quality=88)


def narr_motion(t):
    """나레이션 화면: 사진은 쪽 길이 동안 한 방향으로 천천히 밀고, 쪽 전체도 아주 조금 밀고, 말에 맞춰 빨간 강조 상자(marks). 표지는 그대로."""
    def rep(a, b):
        if t.count(a) != 1: raise SystemExit(f'narr_motion: 템플릿에서 못 찾음 {a[:40]}')
        return t.replace(a, b)
    t = rep('.cnt{', '.cam{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:50% 50%}\n'
            '.mk{position:absolute;border:4px solid #E5392B;border-radius:16px;box-shadow:0 0 0 7px rgba(229,57,43,.13),0 10px 30px rgba(229,57,43,.18);pointer-events:none;visibility:hidden}\n.cnt{')
    t = rep('function makeCanvas(pg,fast){', 'function makeCanvas(pg,fast,NAR){')
    t = rep("im.style.transform='scale('+(1+.12*Math.exp(-Math.max(0,u-Dd)/tau))+')'});",
            "im.style.transform='scale('+(NAR?1+.075*cl(t/NAR.dur):1+.12*Math.exp(-Math.max(0,u-Dd)/tau))+')'});")
    t = rep("  return {el:cv,update:function(t){for(var i=0;i<items.length;i++)items[i](t)},swap:swap+.25}}",
            """  if(NAR){var cam=mk('div','cam');while(cv.firstChild)cam.appendChild(cv.firstChild);cv.appendChild(cam);
    var MK=NAR.marks||[];MK.forEach(function(m,k){var b=m[1],P=8,e=mk('div','mk',cam),a=m[0],z=MK[k+1]?Math.min(a+2.8,MK[k+1][0]+.12):a+2.8;
      e.style.left=(b[0]-P)+'px';e.style.top=(b[1]-P)+'px';e.style.width=(b[2]-b[0]+2*P)+'px';e.style.height=(b[3]-b[1]+2*P)+'px';
      items.push(function(t){var u=(t-a)/.32,o=Math.min(cl(u),1-cl((t-z)/.35));if(o<=0){vis(e,0);return}vis(e,1);e.style.opacity=o;e.style.transform='scale('+(1+.05*(1-out3(u)))+')'})});
    items.push(function(t){cam.style.transform='scale('+(1+.03*cl(t/NAR.dur))+')'})}
  return {el:cv,update:function(t){for(var i=0;i<items.length;i++)items[i](t)},swap:swap+.25}}""")
    t = rep("var cv=makeCanvas(byP[it.p],'count');w.appendChild(cv.el);", "var cv=makeCanvas(byP[it.p],'count',it);w.appendChild(cv.el);")
    return t


def build(outdir, rec):
    script = json.load(open(SCRIPT, encoding='utf-8'))
    doc = fitz.open(BS.PDF); assert doc.page_count == len(script), (doc.page_count, len(script))
    imgdir = f'{outdir}/{IMG}'; viddir = f'{outdir}/video'
    os.makedirs(imgdir, exist_ok=True); os.makedirs(viddir, exist_ok=True)
    for f in glob.glob(f'{imgdir}/*.webp'): os.remove(f)
    # 표지 배경: 예전 회사소개서 표지와 같은 사진(글자 없는 원본)에 HTML 로고·제목을 얹는다(대표 요청 2026.12.13)
    shutil.copy(f'{SITE}/img/profile-motion/cover.webp', f'{imgdir}/cover.webp')
    pages = []
    for pno in range(1, doc.page_count + 1):
        pages.append(BS.export_page(doc, pno, imgdir)); print(f'  p{pno:02d}', len(pages[-1].get('layers', [])), '요소')
    if rec:
        timeline, total = timeline_from_recordings(script, rec, viddir)
    else:
        saved = json.load(open(TIMELINE, encoding='utf-8')); timeline, total = saved['timeline'], saved['total']
        if not os.path.exists(f'{outdir}/{AUDIO}'):
            raise SystemExit(f'{AUDIO} 가 없습니다. REC_DIR 로 녹음 폴더를 주세요.')
    c0 = timeline[0]; s0 = c0['cues'][0]; t2 = s0[0] + (s0[1] - s0[0]) * 0.47
    timeline[0] = dict(start=c0['start'], dur=c0['dur'], cues=c0['cues'], cover=True, kicker='COMPANY PROFILE 2026',
                       title=['설비를 제어하고,', '데이터를 연결하다.'], tl=[r1(max(0.85, s0[0] - 0.05)), r1(max(1.3, t2 - 0.05))])
    data = dict(ver=VER, total=r1(total), pages=pages, timeline=timeline)
    tpl = open(f'{HERE}/profile_motion_template.html', encoding='utf-8').read()
    slides, mm = slides_html(pages, total)
    rep = [
        ("var V='?v='+D.ver, B='img/profile-motion/'", f"var V='?v='+D.ver, B='{IMG}/'"),
        ("new Audio('video/profile-narr_kr.mp3'+V)", f"new Audio('{AUDIO}'+V)"),
        ('content="(주)동인엔시스 회사소개서 — 지능형 제어반, 적용 분야, 제조기업·IT기업 협업, 주요 실적. 나레이션과 함께 움직이는 회사소개서로 볼 수 있습니다."',
         'content="35년 산업제어 경험으로 제어반을 직접 설계·제작하는 (주)동인엔시스 회사소개서. 지능형 제어반, 도입 방법, 적용 분야와 선박·에너지·플랜트 실적까지 나레이션과 함께 봅니다."'),
        ('content="(주)동인엔시스 회사소개서 2026 — 설비를 제어하고, 데이터를 연결하다"', 'content="(주)동인엔시스 회사소개서 2026 | 설비를 제어하고, 데이터를 연결하다"'),
        ('content="지능형 제어반, 적용 분야, 제조기업·IT기업 협업, 주요 실적까지 23장. 나레이션과 함께 움직이는 회사소개서로 보세요."',
         f'content="지능형 제어반과 선박·에너지·플랜트 제어 실적까지 {len(pages)}쪽. 나레이션과 함께 보는 움직이는 회사소개서입니다."'),
        ('https://donginensis.com/profile.html', f'https://donginensis.com/{PAGE}'),
        ('https://donginensis.com/img/og_profile.jpg?v=20261205', f'https://donginensis.com/{OG}?v={VER}'),
        ('<span class="ttl">회사소개서 2026 · 지능형 제어반</span>', '<span class="ttl">회사소개서 2026</span>'),
        ('<small>2분 30초</small>', f'<small>{mm}</small>'),
        ('files/DONG-IN-ENSIS_Company-Profile_KR.pdf', PDF_REL),
        ('표지 영상과 일부 그림은 이해를 돕기 위한 연출 이미지입니다.', '일부 그림은 이해를 돕기 위한 연출 이미지입니다.'),
        ("gtag('event','profile_narration_open')", "gtag('event','company_profile_narration_open')"),
    ]
    for a, b in rep:
        if a not in tpl: raise SystemExit(f'템플릿에서 못 찾음: {a[:50]}')
        tpl = tpl.replace(a, b)
    html_out = tpl.replace('/*DATA*/null', json.dumps(data, ensure_ascii=False, separators=(',', ':'))).replace('<!--SLIDES-->', slides)
    html_out = narr_motion(html_out)
    open(f'{outdir}/{PAGE}', 'w', encoding='utf-8').write(html_out)
    og_image(outdir)
    sz = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(imgdir) for f in fs)
    print(f'-> {outdir}/{PAGE} | 그림 {sz / 1e6:.1f} MB | 길이 {total:.1f}초')


if __name__ == '__main__':
    site = '--site' in sys.argv
    out = SITE if site else f'{HERE}/out/company_profile'
    if not site:
        os.makedirs(out, exist_ok=True)
        for f in ('img/logo_white.png', 'img/logo_color.png', 'favicon.ico', 'favicon-32.png', PDF_REL, AUDIO):
            os.makedirs(os.path.dirname(f'{out}/{f}') or out, exist_ok=True); shutil.copy(f'{SITE}/{f}', f'{out}/{f}')
    build(out, os.environ.get('REC_DIR'))
