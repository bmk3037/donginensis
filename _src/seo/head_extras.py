"""페이지 <head>에 검색·속도용 정보를 넣는다: python3 _src/seo/head_extras.py

- 첫 화면 사진 미리 받기(preload). 휴대폰은 작은 WebP(img/hero-m/, 없으면 만듦), PC는 원래 사진
- 글꼴 서버 미리 연결(preconnect)
- 마지막 수정일(WebPage dateModified) — sitemap.xml의 lastmod를 그대로 씀. 보도자료는 자체 날짜가 있어 제외
사진 짝은 css/visual-03.css의 [data-scene="…"] --photo에서 읽는다. 다시 돌려도 <!--HX--> 구간만 바뀐다.
페이지를 새로 만들거나 첫 화면 사진·sitemap 날짜를 바꾼 뒤 돌린다(build_data_collection.py는 끝에 자동으로 돌림).
"""
import glob, html, json, os, re
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
CSS = ROOT + '/css/visual-03.css'
START, END = '/* HERO-M:START 휴대폰용 첫 화면 사진 (_src/seo/head_extras.py가 만듦) */', '/* HERO-M:END */'


def photos():
    s = open(CSS, encoding='utf-8').read()
    base = re.sub(re.escape(START) + '.*?' + re.escape(END), '', s, flags=re.S)
    m = dict(re.findall(r'^\[data-scene="([^"]+)"\] \.sub-hero\{--photo:url\("\.\./([^"]+)"\)\}', base, re.M))
    os.makedirs(ROOT + '/img/hero-m', exist_ok=True)
    small, rules = {}, []
    for scene, src in m.items():
        name = os.path.splitext(os.path.basename(src))[0] + '.webp'
        out = f'{ROOT}/img/hero-m/{name}'
        if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(f'{ROOT}/{src}'):
            im = Image.open(f'{ROOT}/{src}').convert('RGB')
            if im.height > 640: im = im.resize((round(im.width * 640 / im.height), 640), Image.LANCZOS)
            im.save(out, 'WEBP', quality=60, method=6)
        small[scene] = f'img/hero-m/{name}'
        rules.append(f' [data-scene="{scene}"] .sub-hero{{--photo:url("../img/hero-m/{name}")}}')
    block = START + '\n@media(max-width:767px){\n' + '\n'.join(rules) + '\n}\n' + END
    # 원래 사진 규칙 바로 뒤에 두어야 휴대폰에서 이 규칙이 이긴다
    last = list(re.finditer(r'^\[data-scene="[^"]+"\] \.sub-hero\{--photo:.*$', base, re.M))[-1].end()
    new = base[:last] + '\n' + block + re.sub(r'^\n+', '\n', base[last:])
    if new != s: open(CSS, 'w', encoding='utf-8').write(new)
    return m, small


def main():
    big, small = photos()
    lastmod = dict(re.findall(r'<loc>https://donginensis\.com/([^<]*)</loc>\s*<lastmod>([^<]+)</lastmod>', open(ROOT + '/sitemap.xml', encoding='utf-8').read()))
    n = 0
    for f in sorted(glob.glob(ROOT + '/*.html') + glob.glob(ROOT + '/en/*.html')):
        rel = os.path.relpath(f, ROOT); key = re.sub(r'index\.html$', '', rel)
        if key not in lastmod: continue
        s = open(f, encoding='utf-8').read(); o = s
        s = re.sub(r'<!--HX-->.*?<!--/HX-->\n?', '', s, flags=re.S)
        up = '../' if rel.startswith('en/') else ''
        x = ['<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>', '<link rel="preconnect" href="https://cdn.jsdelivr.net">']
        scene = re.search(r'<body[^>]*data-scene="([^"]+)"', s)
        if scene and scene.group(1) in big and 'sub-hero has-video' not in s:
            c = scene.group(1)
            x.append(f'<link rel="preload" as="image" href="{up}{small[c]}" type="image/webp" media="(max-width:767px)" fetchpriority="high">')
            x.append(f'<link rel="preload" as="image" href="{up}{big[c]}" media="(min-width:768px)" fetchpriority="high">')
        if '"NewsArticle"' not in s:
            t = html.unescape(re.search(r'<title>([^<]*)</title>', s).group(1))
            url = 'https://donginensis.com/' + key
            x.append('<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': t,
                     'dateModified': lastmod[key], 'inLanguage': 'en' if up else 'ko', 'publisher': {'@id': 'https://donginensis.com/#organization'}}, ensure_ascii=False, separators=(',', ':')) + '</script>')
        m = re.search(r'<meta name="viewport"[^>]*>\n?', s)
        s = s[:m.end()] + '<!--HX-->' + ''.join(x) + '<!--/HX-->\n' + s[m.end():]
        if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
    print('고친 쪽', n)


if __name__ == '__main__':
    main()
