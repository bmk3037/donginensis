"""스마트공장 페이지 첫 칸 배경 영상 — 실사 사진 5장에 천천히 움직이는 카메라만 (파란 선·빛 효과 없음).
python3 _src/video/build_sf_page_video.py <출력폴더> <사진폴더>   (사진 원본은 저장소 밖: 바탕화면 스마트공장_랜딩영상/assets)
→ sf_hero.mp4(1600x900) · sf_hero_m.mp4(720x1280) · 포스터 jpg 2장, 20초 반복(끝 0.6초가 첫 장면으로 넘어감)
사진(s1h·s1v 수기 점검, s2 문 연 제어반, s3 2면 제어반+펌프, s4 태블릿 점검, s6 공장 전경)
카메라 칸은 (중심x, 중심y, 폭) 원본 픽셀 기준. s2는 오른쪽 벽 상자(x>1440), s6은 왼쪽 기계 상자(x<700)가 안 보이게 잡음.
"""
import os, sys, subprocess
import cv2, numpy as np

OUT, A = sys.argv[1], sys.argv[2]
FPS, DUR, XF = 25, 20.0, 0.6
STARTS = [0, 4, 8, 12, 16]

PC = [  # (사진, 시작 칸, 끝 칸) — 칸 = (cx, cy, w), 높이는 화면 비율로
    ('s1h.png', (1110, 560, 1680), (1230, 545, 1380)),
    ('s2.png',  (620, 560, 1240),  (700, 540, 1150)),
    ('s3.png',  (800, 690, 1600),  (880, 620, 1440)),
    ('s4.png',  (800, 600, 1600),  (900, 620, 1400)),
    ('s6.png',  (1310, 600, 1220), (1395, 620, 1050)),
]
M = [
    ('s1v.png', (540, 960, 1069),  (560, 1040, 928)),
    ('s2.png',  (700, 600, 619),   (760, 560, 534)),
    ('s3.png',  (900, 750, 731),   (1000, 760, 647)),
    ('s4.png',  (420, 600, 647),   (760, 620, 591)),
    ('s6.png',  (1638, 560, 562),  (1650, 620, 461)),
]


def load(n):
    return cv2.imdecode(np.fromfile(os.path.join(A, n), np.uint8), cv2.IMREAD_COLOR)


def frame(img, r, W, H):
    cx, cy, w = r
    h = w * H / W
    ih, iw = img.shape[:2]
    w = min(w, iw); h = min(h, ih); w = h * W / H if w * H / W > h else w
    x0 = float(np.clip(cx - w / 2, 0, iw - w)); y0 = float(np.clip(cy - h / 2, 0, ih - h))
    s = W / w
    Mx = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
    return cv2.warpAffine(img, Mx, (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


def scene_at(sc, imgs, i, lt, W, H):
    n, a, b = sc[i]
    u = min(max(lt / (4 + XF), 0), 1)
    r = tuple(a[k] + (b[k] - a[k]) * u for k in range(3))
    return frame(imgs[n], r, W, H).astype(np.float32)


def render(sc, W, H, name):
    imgs = {n: load(n) for n, _, _ in sc}
    path = os.path.join(OUT, name + '.mp4')
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'slow', '-crf', '25', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', path], stdin=subprocess.PIPE)
    for f in range(int(DUR * FPS)):
        t = f / FPS
        i = max(k for k, s in enumerate(STARTS) if s <= t)
        img = scene_at(sc, imgs, i, t - STARTS[i], W, H)
        nxt_t = STARTS[i + 1] if i + 1 < len(STARTS) else DUR
        if t > nxt_t - XF:   # 다음 장면(마지막이면 첫 장면의 0초)으로 넘어감
            k = (t - (nxt_t - XF)) / XF
            k = k * k * (3 - 2 * k)
            j = (i + 1) % len(STARTS)
            img = img * (1 - k) + scene_at(sc, imgs, j, 0 if j == 0 else t - STARTS[j], W, H) * k
        out = np.clip(img, 0, 255).astype(np.uint8)
        if f == 0:
            cv2.imencode('.jpg', out, [cv2.IMWRITE_JPEG_QUALITY, 80])[1].tofile(os.path.join(OUT, name + '_poster.jpg'))
        p.stdin.write(out.tobytes())
    p.stdin.close(); p.wait()
    print(path, os.path.getsize(path) // 1024, 'KB')


os.makedirs(OUT, exist_ok=True)
render(PC, 1600, 900, 'sf_hero')
render(M, 720, 1280, 'sf_hero_m')
