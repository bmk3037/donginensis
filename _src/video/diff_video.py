"""「무엇이 다른가」 구슬 영상 칸 — 지능형 제어반과 기존 데이터 수집의 차이(95초, 대표 요청 2026.12.29).

넣는 곳(국문·영문): 메인 `#nogw` 비교 그림 아래 · 설비 데이터 수집 페이지 「무엇이 다른가요」.
  python3 _src/video/diff_video.py          메인 두 페이지의 <!--VDIFF:START-->~<!--VDIFF:END--> 를 다시 채운다
  python3 _src/seo/build_data_collection.py 설비 데이터 수집 페이지(이 파일의 block()을 가져다 쓴다)
파일: video/difference.mp4(H.264) · difference_av1.mp4(AV1) · difference_ko.vtt · difference_en.vtt · difference_poster.webp · difference_poster_en.webp
영상이나 자막을 바꾸면 V를 올린다. 화면 글자와 목소리는 국문 하나이고, 영문 페이지는 영문 자막을 기본으로 켠다.
영상 원본과 만든 자료는 저장소 밖(홍보영상/무엇이다른가_구슬영상)에 둔다.
"""
import json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
V = 1
T = dict(
    ko=dict(label='지능형 제어반과 기존 데이터 수집의 차이를 구슬로 보여 주는 95초 영상', tag='95초 영상',
            h='전류가 올랐습니다.<br>고장일까요, 정상일까요?', p='값만으로는 알 수 없고, 지령을 함께 봐야 알 수 있습니다. 데이터를 구슬로 바꿔 두 방식의 차이를 보여 드립니다.',
            li=[('v', '파란 구슬', '설비에서 온 값'), ('c', '쇠구슬', 'PLC가 내린 지령, 값이 바뀐 이유'), ('a', '빨간 구슬', '알람과 이상 신호')],
            n='이해를 돕기 위한 연출 영상이며, 수치는 예시입니다.', track='한국어 자막', other=('en', 'English')),
    en=dict(label='A 95-second video that uses marbles to show how the Intelligent Control Panel differs from conventional data collection', tag='95-second video',
            h='The current jumped.<br>A fault, or normal?', p='The value alone cannot tell you; you need the command behind it. This video turns data into marbles to show how the two approaches differ.',
            li=[('v', 'Blue marble', 'a value from the equipment'), ('c', 'Steel marble', 'a command from the PLC, the reason a value changed'), ('a', 'Red marble', 'an alarm or an abnormal reading')],
            n='Staged for explanation; figures are examples. Narration and on-screen text are in Korean, with English subtitles.', track='English', other=('ko', '한국어')),
)
CSS = ('<style>.vdiff{margin-top:28px;display:grid;grid-template-columns:minmax(0,1.9fr) minmax(0,1fr);background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden;color:var(--ink)}'
       '.vdiff video{display:block;width:100%;height:100%;aspect-ratio:16/9;background:#EDF1F6;object-fit:contain}'
       '.vdiff-t{padding:26px 28px;align-self:center}.vdiff-k{margin:0;font-size:14px;font-weight:800;color:#1857A5}'
       '.vdiff-t h3{margin:8px 0 0;font-size:23px;line-height:1.38;color:#0A2A55;letter-spacing:-.02em}.vdiff-t p.vdiff-p{margin:12px 0 0;font-size:15.5px;line-height:1.65;color:var(--ink)}'
       '.vdiff-t ul{list-style:none;margin:16px 0 0;padding:0}.vdiff-t li{display:grid;grid-template-columns:18px 1fr;gap:10px;align-items:start;padding:9px 0;border-top:1px solid var(--line);font-size:15px;line-height:1.5}'
       '.vdiff-t li i{width:16px;height:16px;border-radius:50%;margin-top:3px;background:#1857A5}.vdiff-t li.c i{background:linear-gradient(145deg,#F4F6F8 8%,#9AA5B3 52%,#DDE2E8)}.vdiff-t li.a i{background:#E83E30}'
       '.vdiff-t li b{color:#0A2A55;margin-right:6px}.vdiff-n{margin:12px 0 0;font-size:13px;line-height:1.55;color:var(--sub)}'
       '.arch .vdiff{border:0;box-shadow:0 18px 44px rgba(4,18,44,.22)}'
       '@media (max-width:980px){.vdiff{grid-template-columns:1fr}.vdiff video{height:auto}.vdiff-t{padding:20px 20px 22px}.vdiff-t h3{font-size:20px}}</style>')


def block(lang, lazy=False):
    t = T[lang]; pre = '../' if lang == 'en' else ''; post = 'difference_poster_en.webp' if lang == 'en' else 'difference_poster.webp'
    ol, on = t['other']
    li = ''.join(f'<li class="{c}"><i aria-hidden="true"></i><span><b>{a}</b>{b}</span></li>' for c, a, b in t['li'])
    ld = '' if lazy else '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'VideoObject', 'name': {'ko': '지능형 제어반과 기존 데이터 수집, 무엇이 다른가', 'en': 'Intelligent Control Panel vs conventional data collection'}[lang], 'description': t['p'],
        'thumbnailUrl': f'https://donginensis.com/video/{post}', 'uploadDate': '2026-12-29T00:00:00+09:00', 'duration': 'PT1M35S', 'contentUrl': 'https://donginensis.com/video/difference.mp4', 'inLanguage': 'ko'}, ensure_ascii=False, separators=(',', ':')) + '</script>'  # 구조화 데이터는 설비 데이터 수집 페이지에만
    return (f'{CSS}{ld}<div class="vdiff rv" id="difference"><video controls preload="none" playsinline width="1920" height="1080" {"data-promo-poster" if lazy else "poster"}="{pre}video/{post}?v={V}" aria-label="{t["label"]}">'
            f'<source src="{pre}video/difference_av1.mp4?v={V}" type="video/mp4; codecs=&quot;av01.0.08M.08, mp4a.40.2&quot;"><source src="{pre}video/difference.mp4?v={V}" type="video/mp4">'
            f'<track kind="captions" srclang="{lang}" label="{t["track"]}" src="{pre}video/difference_{lang}.vtt?v={V}"{" default" if lang == "en" else ""}><track kind="captions" srclang="{ol}" label="{on}" src="{pre}video/difference_{ol}.vtt?v={V}"></video>'
            f'<div class="vdiff-t"><p class="vdiff-k">{t["tag"]}</p><h3>{t["h"]}</h3><p class="vdiff-p">{t["p"]}</p><ul>{li}</ul><p class="vdiff-n">{t["n"]}</p></div></div>')


if __name__ == '__main__':
    for lang, f in (('ko', 'index.html'), ('en', 'en/index.html')):
        p = os.path.join(ROOT, f); s = open(p, encoding='utf-8', newline='').read()
        new = f'<!--VDIFF:START-->{block(lang, True)}<!--VDIFF:END-->'
        s2, n = re.subn(r'<!--VDIFF:START-->.*?<!--VDIFF:END-->', lambda m: new, s, flags=re.S)
        assert n == 1, (f, n)
        open(p, 'w', encoding='utf-8', newline='').write(s2); print(f, '영상 칸 채움')
