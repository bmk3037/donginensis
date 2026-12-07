"""영업용 회사소개서 12쪽 '03 · SOFTWARE PLC · HMI 프로그램' 사진 교체 (2026.12.07)
예전 사진은 선박 성능측정 프로그램 화면 캡처였음 → PLC 래더 + HMI를 다루는 엔지니어 사진(생성 이미지, '연출 이미지' 표기).
  python _src/profile/patch_1207_sales_p12.py <새사진.png>
하는 일: ① sales/svc_sw.jpg 교체(생성기용) ② files/DONG-IN-ENSIS_Profile-2026_KR.pdf 12쪽 그림 교체
          ③ img/sales-motion/p12.webp · p12_ph3.webp 교체 (모션판)
"""
import sys, os
import pymupdf as fitz
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = sys.argv[1]
VX = int(sys.argv[2]) if len(sys.argv) > 2 else None   # 카드에 보일 부분(1.21:1)의 왼쪽 시작 x (기본: 가운데)
FONT = ROOT + '/_src/profile/fonts/Pretendard-Bold.otf'

im = Image.open(SRC).convert('RGB')                      # 4:3
W, H = im.size
d = ImageDraw.Draw(im, 'RGBA')
f = ImageFont.truetype(FONT, int(H * 0.040))
t = '연출 이미지'
tw = d.textlength(t, font=f); th = int(H * 0.040)
vw = int(round(H * 404 / 334)); vx = VX if VX is not None else (W - vw) // 2
cropx = W - (vx + vw)                                    # 카드에 보이는 부분의 오른쪽 바깥 여백
pad = int(H * 0.018)
x1 = W - cropx - int(W * 0.018); y1 = H - int(H * 0.022)
x0 = x1 - tw - pad * 2; y0 = y1 - th - pad * 1.2
d.rounded_rectangle((x0, y0, x1, y1), radius=pad, fill=(10, 42, 85, 190))
d.text((x0 + pad, y0 + pad * 0.45), t, font=f, fill=(255, 255, 255, 255))
im.save(ROOT + '/_src/profile/sales/svc_sw.jpg', quality=90, optimize=True)

# 카드에 보이는 부분(404:334) — 모션판 사진 층
vis = im.crop((vx, 0, vx + vw, H))
vis.resize((404, 334), Image.LANCZOS).save(ROOT + '/img/sales-motion/p12_ph3.webp', quality=86, method=6)

# PDF 그림(1400x758, 가운데만 카드에 보임): 가운데에 보이는 부분, 양옆은 흐린 늘림
CW, CH = 1400, 758
cw = int(round(CH * vw / H))
canvas = vis.resize((CW, CH)).filter(ImageFilter.GaussianBlur(18))
canvas.paste(vis.resize((cw, CH), Image.LANCZOS), ((CW - cw) // 2, 0))
tmp = ROOT + '/_src/profile/out/svc_sw_pdf.jpg'
os.makedirs(os.path.dirname(tmp), exist_ok=True)
canvas.save(tmp, quality=90, optimize=True)

PDF = ROOT + '/files/DONG-IN-ENSIS_Profile-2026_KR.pdf'
doc = fitz.open(PDF)
pg = doc[11]
xr = [i[0] for i in pg.get_images(full=True) if (i[2], i[3]) == (1400, 758)]
assert xr, xr
for x in xr:                       # 다시 실행하면 같은 크기 그림이 둘이 될 수 있어 모두 바꿈
    pg.replace_image(x, filename=tmp)
doc.save(PDF + '.new', garbage=1, deflate=True)
doc.close()
os.replace(PDF + '.new', PDF)

doc = fitz.open(PDF)
pm = doc[11].get_pixmap(matrix=fitz.Matrix(4 / 3, 4 / 3), alpha=False)
Image.frombytes('RGB', (pm.width, pm.height), pm.samples).save(ROOT + '/img/sales-motion/p12.webp', quality=86, method=6)
print('ok', pm.width, pm.height)
