"""메인 첫 화면 영상 (video/hero_f*.mp4) — '설비를 제어하고, 데이터를 연결하다.' (19초 반복, 무음, 2026.12)

쓰는 법:  python3 _src/video/build_hero_slogan.py pc|m <사진 폴더> [--sheet]
  pc → video/hero_f.mp4 1600×900,  m → video/hero_f_m.mp4 720×1480 (사진은 아래 1100px, 위는 글자 자리로 어둡게)
  --sheet 이면 영상 대신 1초마다 정지 화면 모음(_시트.jpg)만 만든다.
- 사진 폴더의 L1~L6.png(코덱스로 생성한 16:9 1920×1080 실사풍 사진, 저장소에 올리지 않음)를 장면마다 천천히 움직이고 0.5초씩 겹쳐 잇는다.
- 사진 속 짙은 단색 화면 자리(HMI·사무실 모니터)에는 hero_ui.py가 그린 화면을 원근으로 붙인다(장갑 손가락은 밝기로 골라 앞에 남김).
  사진을 다시 만들면 화면 네 모서리 좌표(fx_L1·fx_L5·fx_L6)와 LED 자리(fx_L4)를 다시 맞춘다.
- 장면 시각은 국문 나레이션(hero_narr_kr.mp3) 문장 시작 1.2·6.2·12.6초에 맞췄다. 필요한 것: opencv-python, numpy, pillow, ffmpeg.

※ 2026-12-06(?v=6)부터 올라간 영상은 이 스크립트가 아니라 작업 폴더 `메인랜딩영상/render_v6.py`로 만들었다.
  사진 R1~R6(사진_v5)을 첫 장면으로 구글 플로우(Veo 3.1 Fast)에서 뽑은 8초 클립 6개(플로우클립/raw, 저장소에 올리지 않음)를
  장면마다 잘라 쓰고, 화면 합성은 같은 방식(남색 자리만 바꿈, R6 모니터는 프레임마다 추적). 장면 시각 0/3.7/7.1/9.75/12.45/15.15초.
"""
import os, sys, subprocess
import cv2, numpy as np
from PIL import Image
import hero_ui as ui

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODE = sys.argv[1] if len(sys.argv) > 1 else 'pc'
PHOTOS = sys.argv[2] if len(sys.argv) > 2 else '.'
OUT = os.path.join(ROOT, 'video', 'hero_f.mp4' if MODE == 'pc' else 'hero_f_m.mp4')
FPS, TOTAL, XF = 24, 19.0, 0.5
SW, SH = 1920, 1080
if MODE == 'pc':
    OW, OH, IW, IH, IY = 1600, 900, 1600, 900, 0
else:
    OW, OH, IW, IH, IY = 720, 1480, 720, 1100, 380      # 사진은 아래 1100px


def imread(p):
    return cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR)[..., ::-1].astype(np.float32)   # RGB


def pil2np(im):
    return np.asarray(im.convert('RGB'), np.float32)


# ───────── 화면 합성
class Screen:
    """사진 속 짙은 단색 화면 자리(quad: 왼위·오위·오아래·왼아래)에 ui 그림을 원근으로 붙인다."""
    def __init__(self, base, quad, uw, uh, occlude_thr=None, gain=.9, blur=.7, inset=1.5):
        self.quad = np.float32(quad)
        c = self.quad.mean(axis=0)
        q = self.quad + (c - self.quad) / np.linalg.norm(c - self.quad, axis=1, keepdims=True) * -inset   # 가장자리 살짝 밖까지
        self.M = cv2.getPerspectiveTransform(np.float32([[0, 0], [uw, 0], [uw, uh], [0, uh]]), q)
        x0, y0 = np.floor(q.min(axis=0)).astype(int) - 4
        x1, y1 = np.ceil(q.max(axis=0)).astype(int) + 4
        self.box = (max(0, x0), max(0, y0), min(SW, x1), min(SH, y1))
        bx0, by0, bx1, by1 = self.box
        T = np.float32([[1, 0, -bx0], [0, 1, -by0], [0, 0, 1]])
        self.Mb = T @ self.M
        self.uw, self.uh = uw, uh
        m = cv2.warpPerspective(np.ones((uh * 2, uw * 2), np.float32), self.Mb @ np.diag([.5, .5, 1]).astype(np.float32),
                                (bx1 - bx0, by1 - by0), flags=cv2.INTER_LINEAR)
        m = cv2.GaussianBlur(m, (0, 0), .8)
        if occlude_thr is not None:      # 화면 앞을 가리는 밝은 것(장갑 손가락)은 원래 사진을 남긴다
            g = base[by0:by1, bx0:bx1].mean(axis=2)
            occ = (g > occlude_thr).astype(np.uint8)
            occ = cv2.morphologyEx(occ, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
            occ = cv2.GaussianBlur(occ.astype(np.float32), (0, 0), .9)
            m = m * (1 - np.clip(occ, 0, 1))
        self.mask = m[..., None]
        self.gain, self.blur = gain, blur
        # 유리 반사: 위 왼쪽이 살짝 밝은 사선 그라데이션
        hh, ww = by1 - by0, bx1 - bx0
        yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
        self.glare = (np.clip(1 - (xx / ww * .6 + yy / hh), 0, 1) ** 2 * 18)[..., None]

    def apply(self, img, uiim):
        bx0, by0, bx1, by1 = self.box
        u = pil2np(uiim)
        w = cv2.warpPerspective(u, self.Mb, (bx1 - bx0, by1 - by0), flags=cv2.INTER_AREA if False else cv2.INTER_LINEAR)
        if self.blur:
            w = cv2.GaussianBlur(w, (0, 0), self.blur)
        w = w * self.gain + self.glare
        reg = img[by0:by1, bx0:bx1]
        img[by0:by1, bx0:bx1] = reg * (1 - self.mask) + w * self.mask
        return img


def glow(img, x, y, r, col, a):
    """작은 LED·표시등 빛."""
    if a <= 0:
        return img
    x0, y0, x1, y1 = int(x - r * 3), int(y - r * 3), int(x + r * 3) + 1, int(y + r * 3) + 1
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    d2 = ((xx - x) ** 2 + (yy - y) ** 2) / (r * r)
    k = (np.exp(-d2 * 1.6) * a)[..., None]
    img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - k * .5) + np.float32(col) * k
    return img


# ───────── 장면
BASE = {}


def base(name):
    if name not in BASE:
        BASE[name] = imread(os.path.join(PHOTOS, f'{name}.png'))
    return BASE[name]


SCR = {}


def fx_L1(img, tl):
    if 'L1' not in SCR:
        SCR['L1'] = Screen(base('L1'), [[1071, 254], [1640, 163], [1641, 595], [1066, 607]], 800, 480, occlude_thr=70, blur=.6)
    return SCR['L1'].apply(img, ui.hmi(tl + .5, press=1.5))


def fx_L4(img, tl):
    # 이더넷 포트 통신 LED(빠르게 깜빡) + 입출력 모듈 LED 몇 개(데이터가 오가는 느낌)
    tick = int((tl + 10) * 10)
    for j, (x, y) in enumerate([(1061, 551), (1112, 551)]):
        r = np.random.default_rng(tick * 7 + j)
        img = glow(img, x, y, 4.2, (130, 255, 140), 1.0 if r.random() > .3 else .2)
        img = glow(img, x + 20, y, 4.2, (255, 190, 70), .9 if r.random() > .55 else .1)
    io = [(1388, 480), (1388, 496), (1388, 516), (1460, 463), (1460, 480), (1528, 463), (1602, 480), (1424, 480)]
    for j, (x, y) in enumerate(io):
        r = np.random.default_rng(int((tl + 10) * 4) * 31 + j)
        if r.random() > .45:
            img = glow(img, x, y, 2.6, (170, 255, 120), .9)
    return img


def fx_L5(img, tl):
    if 'L5' not in SCR:
        SCR['L5'] = Screen(base('L5'), [[1038, 221], [1733, 172], [1701, 708], [1005, 630]], 1600, 900, gain=.86, blur=.8)
    return SCR['L5'].apply(img, ui.dash(tl + .5))


def fx_L6(img, tl):
    """선박 기관실 제어반(L6a): 두 문 HMI에 운전 화면, 초록 운전등이 켜져 있다."""
    if 'L6' not in SCR:
        SCR['L6'] = [Screen(base('L6a'), q, 800, 480, gain=.85, blur=.8, inset=.5)
                     for q in ([[1058, 244], [1156, 238], [1157, 308], [1057, 313]], [[1366, 227], [1471, 221], [1471, 297], [1365, 302]])]
    u = ui.hmi(tl + 20, state='run')
    for sc in SCR['L6']:
        img = sc.apply(img, u)
    for x, y in ((1093, 397), (1402, 392)):      # 초록 운전등
        img = glow(img, x, y, 7, (90, 255, 120), .55)
    return img


SCENES = [  # (사진, 시작, PC 카메라(시작→끝), 모바일 카메라(시작→끝), 효과)
    # 카메라: (중심x, 중심y, 확대) — 확대 1이면 사진을 화면에 꽉 맞춤
    ('L1', 0.0, ((1150, 560, 1.04), (1210, 540, 1.13)), ((1330, 560, 1.0), (1360, 540, 1.08)), fx_L1),
    ('L2', 3.7, ((1000, 540, 1.10), (920, 540, 1.10)), ((1300, 560, 1.0), (1240, 560, 1.0)), None),
    ('L3', 7.1, ((960, 580, 1.10), (960, 500, 1.10)), ((1290, 560, 1.0), (1290, 520, 1.04)), None),
    ('L4', 9.75, ((900, 540, 1.10), (1010, 540, 1.10)), ((1180, 560, 1.0), (1260, 560, 1.0)), fx_L4),
    ('L6a', 12.9, ((1000, 560, 1.0), (1060, 540, 1.08)), ((1040, 600, 1.0), (1120, 580, 1.0)), fx_L6),
    ('L5', 14.65, ((960, 540, 1.03), (1030, 500, 1.12)), ((1330, 520, 1.0), (1370, 470, 1.08)), fx_L5),
]


def camera(img, cx, cy, z):
    """사진(1920×1080)에서 (cx,cy) 중심, 확대 z인 영역을 IW×IH로 소수점 위치까지 잘라 낸다."""
    ch = SH / z
    cw = ch * IW / IH
    if cw > SW / 1.0 and MODE == 'pc':
        cw = SW / z; ch = cw * IH / IW
    cx = min(max(cx, cw / 2), SW - cw / 2)
    cy = min(max(cy, ch / 2), SH - ch / 2)
    s = IW / cw
    M = np.float32([[s, 0, -(cx - cw / 2) * s], [0, s, -(cy - ch / 2) * s]])
    if s < .95:     # 줄일 때는 미리 흐려 계단 현상을 막는다
        img = cv2.GaussianBlur(img, (0, 0), .45 / s)
    return cv2.warpAffine(img, M, (IW, IH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


def lerp(a, b, u):
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


STARTS = [s[1] for s in SCENES]
ENDS = STARTS[1:] + [TOTAL]


def shot(i, t):
    name, st, pcam, mcam, fx = SCENES[i]
    s0 = st - XF
    u_t = (t - s0) % TOTAL if i == 0 else t - s0
    dur = ENDS[i] - s0
    u = min(max(u_t / dur, 0), 1)
    img = base(name).copy()
    if fx:
        img = fx(img, u_t - XF)
    a, b = pcam if MODE == 'pc' else mcam
    return camera(img, *lerp(a, b, u))


# 보정: 장면들 톤을 맞추고 가장자리를 살짝 어둡게
def grade_map():
    yy, xx = np.mgrid[0:IH, 0:IW].astype(np.float32)
    d = ((xx / IW - .55) ** 2 * 1.2 + (yy / IH - .5) ** 2) ** .5
    return (1 - np.clip(d - .35, 0, 1) * .35)[..., None]


VIG = None


def grade(a):
    global VIG
    if VIG is None:
        VIG = grade_map()
    g = a.mean(axis=2, keepdims=True)
    a = g + (a - g) * .9                      # 채도 조금 낮춤
    a = (a - 128) * 1.04 + 126                # 대비 살짝
    a = a * np.float32([.98, 1.0, 1.03])      # 살짝 차가운 쪽
    return a * VIG


def frame(t):
    k = max(i for i in range(len(SCENES)) if STARTS[i] <= t)
    a = shot(k, t)
    if t > ENDS[k] - XF:
        w = (t - (ENDS[k] - XF)) / XF; w = w * w * (3 - 2 * w)
        a = a * (1 - w) + shot((k + 1) % len(SCENES), t) * w
    a = grade(a)
    if MODE == 'pc':
        return np.clip(a + .5, 0, 255).astype(np.uint8)
    out = np.empty((OH, OW, 3), np.float32)
    out[:] = (2, 7, 26)
    fade = np.clip(np.arange(IH, dtype=np.float32) / 320, 0, 1)[:, None, None]
    fade = fade * fade * (3 - 2 * fade)
    out[IY:] = out[IY:] * (1 - fade) + a * fade
    return np.clip(out + .5, 0, 255).astype(np.uint8)


def main():
    if '--sheet' in sys.argv:          # 1초마다 정지 화면 모음
        ims = [Image.fromarray(frame(t)) for t in np.arange(0, TOTAL, 1.0)]
        tw = 400 if MODE == 'pc' else 180
        th = int(ims[0].height * tw / ims[0].width)
        cols = 5 if MODE == 'pc' else 10
        sheet = Image.new('RGB', (tw * cols, th * ((len(ims) + cols - 1) // cols)), 'black')
        for i, im in enumerate(ims):
            sheet.paste(im.resize((tw, th), Image.LANCZOS), ((i % cols) * tw, (i // cols) * th))
        os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), exist_ok=True); p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', os.path.basename(OUT).replace('.mp4', '_시트.jpg')); sheet.save(p, quality=88); print(p); return
    crf = os.environ.get('CRF', '27' if MODE == 'pc' else '29')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-',
           '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', crf, '-pix_fmt', 'yuv420p',
           '-x264-params', 'aq-mode=3:keyint=72', '-movflags', '+faststart', OUT]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(round(TOTAL * FPS)):
        a = frame(fi / FPS)
        if fi == 0:
            Image.fromarray(a).save(OUT.replace('.mp4', '_poster.jpg'), quality=82, optimize=True, progressive=True)
        p.stdin.write(a.tobytes())
    p.stdin.close(); p.wait()
    print(OUT, round(os.path.getsize(OUT) / 1e6, 2), 'MB')


if __name__ == '__main__':
    main()
