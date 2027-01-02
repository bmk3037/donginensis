"""지금 홈페이지가 쓰는 부품(그림 칸 exf · 카드 ex3 · 절차 칸 proc-grid · 사진 줄 photo-row · 숫자 why-grid)을 새 페이지에서도 그대로 쓰게 하는 도우미.

- 그림 칸·카드의 꾸밈 규칙은 manufacturing.html 안의 것(_src/diagrams/explain_figs.py가 넣음)을 만들 때마다 가져온다. 따로 베껴 두지 않아서 모양이 어긋나지 않는다.
- 사진 주소 뒤 번호(?v=N)도 다른 페이지가 쓰는 것과 같게 붙인다.
build_process_automation.py · build_answer_pages.py가 쓴다(대표 요청 2026.12.31: 새 페이지를 지금 페이지들과 일치시킬 것).
"""
import glob, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
NOTE = {'ko': '이해를 돕기 위한 그림입니다.', 'en': 'Illustration for explanation.'}
SHOT = {'ko': '이해를 돕기 위한 연출 이미지', 'en': 'Staged image for illustration'}
NEW = ('process-automation.html', 'smart-control-panel.html', 'plc-mqtt.html', 'ups-replacement.html', 'web-scada.html')


def _read(p): return open(f'{ROOT}/{p}', encoding='utf-8').read()


def style():
    s = [x for x in re.findall(r'<style>(.*?)</style>', _read('manufacturing.html'), re.S) if x.startswith('.exf{')]
    assert s, 'manufacturing.html에서 그림 칸 규칙을 찾지 못함'
    return s[0] + '.why-num b small{margin-left:3px;font-size:.5em;white-space:nowrap}@media (max-width:640px){.why-num{padding:22px 10px 20px}.why-num b small{display:block;margin:4px 0 2px}}.exf-i.pin{position:relative}.exf-i.pin>div{position:relative;max-width:940px;margin:0 auto}.sec .dc-links{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}@media (max-width:640px){.exf-c.m2{grid-template-columns:1fr 1fr!important;gap:14px 0}.exf-c.m2 div:nth-child(3){border-left:0}}'


_ver = None
def _v(src):
    global _ver
    if _ver is None:
        _ver = {}
        for f in glob.glob(ROOT + '/*.html'):
            if os.path.basename(f) in NEW: continue
            for p, v in re.findall(r'"(img/[^"?]+)\?v=([^"]+)"', open(f, encoding='utf-8').read()): _ver[p] = max(_ver.get(p, ''), v)
    return f'{src}?v={_ver[src]}' if src in _ver else src


def img(src, alt, up, lazy=True):
    from PIL import Image
    w, h = Image.open(f'{ROOT}/{src}').size
    return f'<img src="{up}{_v(src)}" alt="{alt}" width="{w}" height="{h}"' + (' loading="lazy"' if lazy else '') + '>'


def exf(title, src, alt, caps, note, up, pins=()):
    """큰 그림 하나 + 아래 가운데 정렬 설명. pins=[(가로%, 세로%)]를 주면 사진 위에 번호를 찍는다."""
    p = ''.join(f'<span class="pa-pin" style="left:{x}%;top:{y}%" aria-hidden="true">{i + 1}</span>' for i, (x, y) in enumerate(pins))
    im = f'<div class="exf-i pin"><div>{img(src, alt, up)}{p}</div></div>' if pins else f'<div class="exf-i">{img(src, alt, up)}</div>'
    c = ''.join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in caps)
    return f'<figure class="exf rv"><p class="exf-h">{title}</p>{im}<dl class="exf-c{" m2" if len(caps) == 4 else ""}" style="grid-template-columns:repeat({len(caps)},1fr)">{c}</dl><figcaption class="exf-n">{note}</figcaption></figure>'


def rows(title, items, note, up):
    """설명 한 줄 + 가로로 긴 그림을 위아래로 (클라우드링크 페이지와 같은 모양)"""
    return f'<figure class="exf rv"><p class="exf-h">{title}</p>' + ''.join(f'<dl class="exf-r"><dt>{t}</dt><dd>{d}</dd></dl><div class="exf-i">{img(s, a, up)}</div>' for s, t, d, a in items) + f'<figcaption class="exf-n">{note}</figcaption></figure>'


def ex3(items, note, up):
    """그림 카드 2장 또는 3장: (사진, 작은 글, 제목, 설명, 사진 설명)"""
    li = ''.join(f'<li>{img(s, a, up)}<div>' + (f'<b>{b}</b>' if b else '') + f'<h3>{h}</h3><p>{p}</p></div></li>' for s, b, h, p, a in items)
    return f'<ul class="ex3{" du" if len(items) == 2 else ""} rv">{li}</ul><p class="ex3-n rv">{note}</p>'


def proc(items, icons):
    """절차·항목 칸: (아이콘, 빨간 작은 글, 제목, 설명)"""
    n = len(items); st = '' if n == 4 else f' style="grid-template-columns:repeat(auto-fit,minmax({170 if n > 4 else 240}px,1fr))"'
    return f'<div class="proc-grid rv"{st}>' + ''.join(f'<div class="proc-item"><div class="cic" aria-hidden="true"><svg viewBox="0 0 24 24">{icons[i]}</svg></div>' + (f'<div class="w">{w}</div>' if w else '') + f'<h4>{h}</h4><p>{p}</p></div>' for i, w, h, p in items) + '</div>'


def photos(items, up):
    """사진 두 장 + 파란 띠 설명: (사진, 설명, 사진 설명)"""
    return '<div class="photo-row rv">' + ''.join(f'<figure class="prod-img">{img(s, a, up)}<figcaption>{c}</figcaption></figure>' for s, c, a in items) + '</div>'


def why(items): return f'<div class="why-grid rv" style="grid-template-columns:repeat({len(items)},1fr)">' + ''.join(f'<div class="why-num"><b>{b}</b><span>{t}</span></div>' for b, t in items) + '</div>'


def note(t): return f'<p class="proc-sum rv">{t}</p>'


def sec(cls, k, h, lead, inner):
    return (f'<section class="sec{" " + cls if cls else ""}">\n  <div class="wrap">\n    <div class="rv">\n      <div class="kicker">{k}</div>\n      <h2 class="h2">{h}</h2>' + (f'\n      <p class="lead">{lead}</p>' if lead else '') + f'\n    </div>\n    {inner}\n  </div>\n</section>\n\n')


def grays(n):
    """흰 바탕과 연회색 바탕을 번갈아: 마지막 칸은 늘 흰색(다음의 자주 묻는 질문이 연회색)"""
    return ['' if (n - 1 - i) % 2 == 0 else 'prob' for i in range(n)]
