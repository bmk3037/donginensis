"""영업용 회사소개서 16쪽 '회사 개요' 건물 사진 칸 다시 그리기 (2026.12.07)
예전: 세로 건물 사진을 contain으로 넣어 양옆에 남색 띠가 보이고, 사진 속에 WHAT WE DO 글이 구워져 있어 모션판에서 같은 글 띠가 두 번 덧칠되었음.
이제: 사진을 칸 가득(cover) 채우고 아래로 갈수록 짙은 음영 위에 글을 올림. 그 칸만 크롬으로 그려 PDF 16쪽에 끼움.
  python _src/profile/patch_1207_sales_p16.py
"""
import os, subprocess, uuid
import pymupdf as fitz
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PDF = ROOT + '/files/DONG-IN-ENSIS_Profile-2026_KR.pdf'
CH = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
OUT = ROOT + '/_src/profile/out'; os.makedirs(OUT, exist_ok=True)

doc = fitz.open(PDF); pg = doc[15]
card = [dr['rect'] for dr in pg.get_drawings() if dr.get('fill') and abs(dr['rect'].width - 474) < 3 and dr['rect'].height > 500]
R = card[0]; w, h = R.width, R.height

F = ROOT + '/_src/profile/fonts'
html = f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:P;src:url(file:///{F}/Pretendard-Regular.otf);font-weight:400}}
@font-face{{font-family:P;src:url(file:///{F}/Pretendard-SemiBold.otf);font-weight:600}}
@font-face{{font-family:P;src:url(file:///{F}/Pretendard-Bold.otf);font-weight:700}}
@font-face{{font-family:P;src:url(file:///{F}/Pretendard-ExtraBold.otf);font-weight:800}}
html,body{{margin:0;background:transparent;font-family:P}}
.c{{position:relative;width:{w:.2f}px;height:{h:.2f}px;border-radius:12px;overflow:hidden;background:#0A2A55}}
.c img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 28%}}
.o{{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(180deg,rgba(10,42,85,0) 0%,rgba(10,42,85,.6) 36%,rgba(10,42,85,.88) 100%);color:#fff;padding:64px 22px 18px;text-shadow:0 1px 3px rgba(0,0,0,.4)}}
.t{{font-size:11.5px;font-weight:800;color:#BFD3EC;letter-spacing:1px}}
.o p{{margin:6px 0 0;font-size:16.5px;font-weight:700;line-height:1.5}}
.o p.s{{font-size:12.5px;font-weight:400;color:#E3EDF9;margin-top:8px}}
</style><div class="c"><img src="file:///{ROOT}/img/sites/hq-ns-tower.jpg">
<div class="o"><div class="t">WHAT WE DO</div><p>고객 설비에 맞는 제어반을 설계하고,<br>직접 제작해 현장 시운전까지 책임집니다.</p>
<p class="s">설비를 제어하고, 데이터를 연결하다. · 친환경기술연구소 엔에스타워 (부산 양정동)</p></div></div>'''
hp = OUT + '/p16_card.html'; open(hp, 'w', encoding='utf-8').write(html)
png = OUT + '/p16_card.png'
ud = OUT + '/ch_' + uuid.uuid4().hex[:6]
subprocess.run([CH, '--headless=new', '--disable-gpu', '--user-data-dir=' + ud, '--allow-file-access-from-files',
                '--hide-scrollbars', '--default-background-color=00000000', '--force-device-scale-factor=3',
                f'--window-size={int(w) + 1},{int(h) + 1}', '--virtual-time-budget=4000',
                '--screenshot=' + png, 'file:///' + hp.replace('\\', '/')], capture_output=True)

# 예전 칸(사진·글·남색 바탕)을 지우고 새 그림을 올림 — 글이 남아 겹쳐 검색되지 않도록 redaction 사용
pg.add_redact_annot(fitz.Rect(R.x0 - 1, R.y0 - 1, R.x1 + 1, R.y1 + 1), fill=(1, 1, 1))
pg.apply_redactions(images=1, graphics=1)
pg.insert_image(R, filename=png)
doc.save(PDF + '.new', garbage=1, deflate=True); doc.close(); os.replace(PDF + '.new', PDF)
print('ok', R)
