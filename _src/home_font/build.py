"""메인 페이지용 작은 글꼴 만들기: chars.json(굵기별 글자) → css/fonts/home-<굵기>.woff2 + css/home-font.css
같은 이름(Pretendard)에 unicode-range로 얹으므로, 여기 없는 글자는 원래 CDN 조각에서 받는다(글자가 빠져도 화면은 정상).
메인 문구를 많이 바꾸면 collect.mjs → build.py를 다시 돌린다. 글꼴 원본: C:/Windows/Fonts/Pretendard-*.otf
쓰는 법: python build.py chars.json 버전
"""
import sys, json, os, types, subprocess, tempfile
try:
    import brotli
except ImportError:      # brotli 모듈이 없으면 node의 압축을 쓴다
    def _c(data, mode=2, **k):
        js = "const z=require('zlib');let b=[];process.stdin.on('data',d=>b.push(d)).on('end',()=>process.stdout.write(z.brotliCompressSync(Buffer.concat(b),{params:{[z.constants.BROTLI_PARAM_MODE]:2,[z.constants.BROTLI_PARAM_QUALITY]:11}})))"
        return subprocess.run(['node', '-e', js], input=data, stdout=subprocess.PIPE, check=True).stdout
    m = types.ModuleType('brotli'); m.compress = _c; m.MODE_FONT = 2; m.decompress = None; sys.modules['brotli'] = m
from fontTools import subset
from fontTools.ttLib import TTFont
NAME = {400: 'Regular', 500: 'Medium', 600: 'SemiBold', 700: 'Bold', 800: 'ExtraBold'}
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); ver = sys.argv[2]
chars = json.load(open(sys.argv[1], encoding='utf-8')); css = ['/* _src/home_font/build.py가 만든다. 손으로 고치지 않는다 */']
os.makedirs(os.path.join(root, 'css', 'fonts'), exist_ok=True)
def rng(cs):
    out = []; a = b = None
    for c in sorted(cs):
        if b is not None and c == b + 1: b = c; continue
        if a is not None: out.append((a, b))
        a = b = c
    out.append((a, b)); return ','.join(f'U+{x:x}' if x == y else f'U+{x:x}-{y:x}' for x, y in out)
for w, n in NAME.items():
    src = f'C:/Windows/Fonts/Pretendard-{n}.otf'; f = TTFont(src); cm = f.getBestCmap()
    # 580·660 같은 중간 굵기는 브라우저가 위쪽 가까운 굵기로 그린다(480·490은 500)
    cs = {ord(c) for k, v in chars.items() if (400 if int(k) <= 400 else min(x for x in list(NAME) + [9999] if x >= int(k))) == w for c in v} | set(range(0x20, 0x7f)); cs = {c for c in cs if c in cm}
    o = subset.Options(); o.layout_features = ['kern', 'liga', 'calt', 'ccmp', 'locl', 'mark', 'mkmk', 'tnum']; o.hinting = False; o.desubroutinize = False; o.flavor = 'woff2'; o.name_IDs = [0, 1, 2, 13, 14]
    s = subset.Subsetter(o); s.populate(unicodes=cs); s.subset(f); f.flavor = 'woff2'
    p = os.path.join(root, 'css', 'fonts', f'home-{w}.woff2'); f.save(p); print(w, len(cs), os.path.getsize(p))
    css.append(f"@font-face{{font-family:Pretendard;font-weight:{w};font-style:normal;font-display:swap;src:url(fonts/home-{w}.woff2?v={ver}) format('woff2');unicode-range:{rng(cs)}}}")
open(os.path.join(root, 'css', 'home-font.css'), 'w', encoding='utf-8', newline='\n').write('\n'.join(css) + '\n')
