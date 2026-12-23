"""SEO·GEO·AEO 매일 검수: python3 _src/seo/daily_check.py <기록 폴더(저장소 밖)>

사이트 점검(저장소) + 실제 사이트 상태 + 네이버 노출(검색어마다 3번 표본)을 재고, 지난 기록과 달라진 것만 추려 보여 준다.
네이버 결과는 볼 때마다 바뀌므로 순위가 아니라 「3번 중 몇 번 나왔나」로 본다. 기록(json)은 저장소에 넣지 않는다.
"""
from concurrent.futures import ThreadPoolExecutor
import datetime, glob, html, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SITE = 'https://donginensis.com'
UA_M = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148 Safari/604.1'
QUERIES = ['동인엔시스', '지능형 제어반', '설비 데이터 수집', '스마트공장 데이터 수집', 'PLC 데이터 수집', '설비 모니터링',
           '제어반 제작', '자동제어반', 'plc 제어반', '예지보전 시스템', '스마트공장 공급기업', '이튼 UPS', 'UPS 교체', '슈나이더 인버터']
BOTS = ['Googlebot', 'Yeti', 'GPTBot', 'OAI-SearchBot', 'ClaudeBot', 'PerplexityBot']


def get(url, ua='Mozilla/5.0', n=2):
    for k in range(n):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': ua}), timeout=20)
            return r.status, r.read().decode('utf-8', 'ignore')
        except urllib.error.HTTPError as e:
            return e.code, ''
        except Exception:
            time.sleep(2)
    return 0, ''


def last(cmd):
    p = subprocess.run([sys.executable] + cmd, cwd=ROOT, capture_output=True, text=True)
    return p.stdout.strip().splitlines()


def naver(q):
    """3번 중 (우리 블로그 글이 나온 횟수, 홈페이지가 나온 횟수, 결과를 읽은 횟수)"""
    blog = site = ok = 0
    for _ in range(3):
        st, s = get('https://m.search.naver.com/search.naver?query=' + urllib.parse.quote(q), UA_M)
        if st == 200 and len(s) > 50000:
            ok += 1
            blog += bool(re.search(r'blog\.naver\.com/donginensis/\d+', s))
            site += bool(re.search(r'href="https?://(www\.)?donginensis\.com', s))
        time.sleep(1)
    return [blog, site, ok]


def main(out):
    os.makedirs(out, exist_ok=True)
    today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%d')
    r = {'날짜': today}
    r['SEO 목표 검색어(국문)'] = last(['_src/seo/check_seo.py'])[-1]
    r['SEO 목표 검색어(영문)'] = last(['_src/seo/check_seo.py', 'en'])[-1]
    r['사이트 점검'] = ' / '.join(last(['_src/seo/audit_site.py'])[-2:])
    r['국문·영문 짝'] = [x.strip() for x in last(['_src/check_ko_en.py']) if x.strip().startswith('-')]
    _, sm = get(SITE + '/sitemap.xml')
    urls = re.findall(r'<loc>([^<]+)</loc>', sm)
    with ThreadPoolExecutor(6) as ex:
        bad = [f'{st} {u}' for u, st in zip(urls, ex.map(lambda u: get(u)[0], urls)) if st != 200]
    r['사이트맵 주소'] = len(urls); r['안 열리는 주소'] = bad
    r['검색 로봇 차단'] = [b for b in BOTS if get(SITE + '/', b + '/1.0')[0] != 200]
    st, ll = get(SITE + '/llms.txt'); r['llms.txt'] = f'{st}, {len(ll)}자'
    broken = []
    for f in sorted(glob.glob(ROOT + '/*.html') + glob.glob(ROOT + '/en/*.html')):
        for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', open(f, encoding='utf-8').read(), re.S):
            try: json.loads(m)
            except ValueError: broken.append(os.path.relpath(f, ROOT))
    r['깨진 구조화 데이터'] = broken
    _, rss = get('https://rss.blog.naver.com/donginensis.xml')
    r['블로그 최신 글'] = [html.unescape(re.sub(r'<!\[CDATA\[|\]\]>', '', t)) for t in re.findall(r'<item>.*?<title>(.*?)</title>', rss, re.S)[:3]]
    with ThreadPoolExecutor(3) as ex:   # 네이버에는 한꺼번에 3개까지만
        r['네이버'] = dict(zip(QUERIES, ex.map(naver, QUERIES)))

    old = sorted(p for p in glob.glob(out + '/daily_*.json') if today not in p)
    prev = json.load(open(old[-1], encoding='utf-8')) if old else None
    json.dump(r, open(f'{out}/daily_{today}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for k, v in r.items():
        if k != '네이버': print(f'{k}: {v if v or v == 0 else "없음"}')
    print('\n네이버(휴대폰) 3번 중 나온 횟수 — 블로그 / 홈페이지')
    for q, (b, s, ok) in r['네이버'].items():
        p = (prev or {}).get('네이버', {}).get(q)
        print(f'  {q}: {b} / {s}' + ('' if ok == 3 else f' (읽은 횟수 {ok})') + (f'   ← 지난번 {p[0]} / {p[1]}' if p and p[:2] != [b, s] else ''))
    if prev:
        print(f'\n지난 기록({prev["날짜"]})과 달라진 것')
        ch = [f'  {k}: {prev.get(k)} → {v}' for k, v in r.items() if k not in ('날짜', '네이버') and prev.get(k) != v]
        print('\n'.join(ch) or '  없음')


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    main(sys.argv[1])
