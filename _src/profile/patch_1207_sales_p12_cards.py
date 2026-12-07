"""영업용 회사소개서 12쪽 01·02·04·05 카드 사진 교체 (2026.12.07)
01 전기 설계(다른 업체 성능곡선이 섞인 도면) · 04 공장검사(배터리 랙) 등을 제어반 제작 회사 장면의 생성 사진으로('연출 이미지' 표기).
  python _src/profile/patch_1207_sales_p12_cards.py <p1.png> <p2.png> <p4.png> <p5.png>     (각 4:3)
하는 일: ① sales/svc_design.jpg · svc_wire.jpg · svc_fat.jpg · svc_install.jpg(생성기용) ② PDF 12쪽 그림 4개(카드 가운데만 보임, 양옆은 흐린 늘림)
          ③ img/sales-motion/p12_ph1·2·4·5.webp, p12.webp
"""
import sys, os
import pymupdf as fitz
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
FONT = ROOT + '/_src/profile/fonts/Pretendard-Bold.otf'
PDF = ROOT + '/files/DONG-IN-ENSIS_Profile-2026_KR.pdf'
CARD_W, CARD_T, CARD_B = 242.0, 244.0, 444.0     # 카드 사진 칸(pt)
# (카드 순번, 생성기 파일, PDF 그림 크기, 모션 층 번호)
JOBS = [('svc_design.jpg', (1071, 769), 1), ('svc_wire.jpg', (768, 510), 2),
        ('svc_fat.jpg', (1400, 680), 4), ('svc_install.jpg', (807, 708), 5)]
srcs = sys.argv[1:5]; assert len(srcs) == 4
doc = fitz.open(PDF); pg = doc[11]

def labeled(path):
    im = Image.open(path).convert('RGB'); W, H = im.size
    vw = int(round(H * 404 / 334)); vx = (W - vw) // 2
    d = ImageDraw.Draw(im, 'RGBA'); th = int(H * 0.040); f = ImageFont.truetype(FONT, th); t = '연출 이미지'
    tw = d.textlength(t, font=f); pad = int(H * 0.018)
    x1 = W - vx - int(W * 0.018); y1 = H - int(H * 0.022); x0 = x1 - tw - pad * 2; y0 = y1 - th - pad * 1.2
    d.rounded_rectangle((x0, y0, x1, y1), radius=pad, fill=(10, 42, 85, 190)); d.text((x0 + pad, y0 + pad * 0.45), t, font=f, fill=(255, 255, 255, 255))
    return im, vx, vw

for (svc, (iw, ih), n), sp in zip(JOBS, srcs):
    im, vx, vw = labeled(sp); W, H = im.size
    im.save(f'{ROOT}/_src/profile/sales/{svc}', quality=90, optimize=True)
    vis = im.crop((vx, 0, vx + vw, H))
    vis.resize((404, 334), Image.LANCZOS).save(f'{ROOT}/img/sales-motion/p12_ph{n}.webp', quality=86, method=6)
    xs = [i[0] for i in pg.get_images(full=True) if (i[2], i[3]) == (iw, ih)]
    assert xs, (svc, iw, ih)
    r = pg.get_image_rects(xs[0])[0]
    sx, sy = iw / r.width, ih / r.height
    cx = (r.x0 + r.x1) / 2
    box = (int(round((cx - CARD_W / 2 - r.x0) * sx)), int(round((CARD_T - r.y0) * sy)),
           int(round((cx + CARD_W / 2 - r.x0) * sx)), int(round((CARD_B - r.y0) * sy)))
    canvas = vis.resize((iw, ih)).filter(ImageFilter.GaussianBlur(18))
    canvas.paste(vis.resize((box[2] - box[0], box[3] - box[1]), Image.LANCZOS), (box[0], box[1]))
    tmp = f'{ROOT}/_src/profile/out/p12_{n}.jpg'; os.makedirs(os.path.dirname(tmp), exist_ok=True)
    canvas.save(tmp, quality=90, optimize=True)
    for x in xs: pg.replace_image(x, filename=tmp)
    print('ok', svc, xs, box)
doc.save(PDF + '.new', garbage=1, deflate=True); doc.close(); os.replace(PDF + '.new', PDF)
doc = fitz.open(PDF)
pm = doc[11].get_pixmap(matrix=fitz.Matrix(4 / 3, 4 / 3), alpha=False)
Image.frombytes('RGB', (pm.width, pm.height), pm.samples).save(ROOT + '/img/sales-motion/p12.webp', quality=86, method=6)
doc[11].get_pixmap(matrix=fitz.Matrix(2, 2)).save('C:/Users/admin/AppData/Local/Temp/claude/s/565174980756/scratchpad/p12_cards_after.png')
print('done')
