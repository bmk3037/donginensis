"""회사소개서 19쪽(제조기업) 태블릿 화면에 실제 설비 상태 모니터링 화면 합성 (2026.12.07)
예전: 태블릿에 색 선 3줄만 있어 데이터가 안 보임 → 값(전류·진동·베어링 온도·회전속도)·운전 중 표시·추이 그래프·점검 상태가 있는 화면으로.
  python _src/profile/patch_1207_cp19_tablet.py <합성된사진.png>   (합성은 scratchpad/tablet_comp.py 방식: 화면 그림을 원근 변환해 얹음)
하는 일: 회사소개서 국·영문 배포본과 base 원본(국·영문)의 19쪽 그림 교체, 모션판 profile.html 19쪽(p19.webp · p19_ph1.webp) 교체.
"""
import sys, os
import pymupdf as fitz
from PIL import Image
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
src = Image.open(sys.argv[1]).convert('RGB'); assert src.size == (1200, 900)
jp = ROOT + '/_src/profile/out/cp19_tablet.jpg'; os.makedirs(os.path.dirname(jp), exist_ok=True)
src.save(jp, quality=92, optimize=True)
T = [('files/DONG-IN-ENSIS_Company-Profile_KR.pdf', 18), ('files/DONG-IN-ENSIS_Company-Profile_EN.pdf', 18),
     ('_src/profile/base/profile_base_KR.pdf', 11), ('_src/profile/base/profile_base_EN.pdf', 11)]
for rel, pi in T:
    path = f'{ROOT}/{rel}'; doc = fitz.open(path); pg = doc[pi]
    xs = [i[0] for i in pg.get_images(full=True) if (i[2], i[3]) == (1200, 900)]
    assert xs, rel
    for x in xs: pg.replace_image(x, filename=jp)    # 같은 크기 그림이 겹쳐 있으면 모두
    doc.save(path + '.new', garbage=1, deflate=True); doc.close(); os.replace(path + '.new', path)
    print('ok', rel, xs)
# 모션판
src.resize((736, 552), Image.LANCZOS).save(ROOT + '/img/profile-motion/p19_ph1.webp', quality=86, method=6)
doc = fitz.open(f'{ROOT}/files/DONG-IN-ENSIS_Company-Profile_KR.pdf')
pm = doc[18].get_pixmap(matrix=fitz.Matrix(4 / 3, 4 / 3), alpha=False)
Image.frombytes('RGB', (pm.width, pm.height), pm.samples).save(ROOT + '/img/profile-motion/p19.webp', quality=86, method=6)
print('motion ok')
