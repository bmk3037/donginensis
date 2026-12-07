"""영업용 회사소개서 14쪽 지능형 제어반 사진 교체 (2026.12.07)
제어반 2도어(HMI 달림) + 전선관으로 모터·펌프 2대(부하)에 연결된 사진.
  python _src/profile/patch_1207_sales_p14.py <새사진.png>
하는 일: ① sales/icp_panel.jpg 교체(생성기용) ② PDF 14쪽 그림 교체
(모션판 쪽 다시 뽑기는 _src/video/resplice_sales_page.py 14)
"""
import sys, os
import pymupdf as fitz
from PIL import Image
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
im = Image.open(sys.argv[1]).convert('RGB')
assert im.size == (1200, 1343), im.size
jp = ROOT + '/_src/profile/sales/icp_panel.jpg'
im.save(jp, quality=90, optimize=True)
PDF = ROOT + '/files/DONG-IN-ENSIS_Profile-2026_KR.pdf'
doc = fitz.open(PDF); pg = doc[13]
xr = [i[0] for i in pg.get_images(full=True) if (i[2], i[3]) == (1200, 1343)]
assert xr, xr
for x in xr:                       # 다시 실행하면 같은 크기 그림이 둘이 될 수 있어 모두 바꿈
    pg.replace_image(x, filename=jp)
doc.save(PDF + '.new', garbage=1, deflate=True); doc.close(); os.replace(PDF + '.new', PDF)
print('ok')
