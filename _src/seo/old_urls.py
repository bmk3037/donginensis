"""예전 홈페이지 주소 → 새 페이지 연결: python3 _src/seo/old_urls.py

검색에 남아 있는 예전 주소(/sub/company.php 등)가 404라 검색 점수와 손님을 잃고 있었다(2026.12.24 확인).
깃허브 페이지는 서버 이동(301)을 못 하므로, 같은 이름의 폴더에 바로 넘기는 index.html을 둔다(구글은 0초 이동을 주소 이전으로 본다).
sitemap에는 넣지 않는다. 새로 찾은 예전 주소는 MAP에 더하고 다시 돌린다.
"""
import os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
MAP = {'shop': '', 'index.php': '', 'sub/company.php': 'company.html', 'sub/history.php': 'company.html', 'sub/solution_01.php': 'control-panel-manufacturing.html'}
MAP.update({f'sub/brand_0{n}.php': 'inverter.html' for n in range(1, 7)})
n = 0
for pre, ko in (('', True), ('en/', False)):
    for old, new in MAP.items():
        if not ko and old == 'index.php': continue
        url = f'https://donginensis.com/{pre}{new}'
        d = f'{ROOT}/{pre}{old}'; os.makedirs(d, exist_ok=True)
        msg = '새 페이지로 이동합니다' if ko else 'Moved to the new page'
        open(d + '/index.html', 'w', encoding='utf-8').write(
            f'<!DOCTYPE html>\n<html lang="{"ko" if ko else "en"}"><head><meta charset="UTF-8"><title>{msg} | {"동인엔시스" if ko else "DONG-IN ENSIS"}</title>'
            f'<meta http-equiv="refresh" content="0;url={url}"><link rel="canonical" href="{url}"><script>location.replace("{url}"+location.search)</script></head>'
            f'<body><p><a href="{url}">{msg}</a></p></body></html>\n'); n += 1
print('연결한 예전 주소', n)
