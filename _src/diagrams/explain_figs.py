"""상세페이지 「이해 돕는 그림」 6장 — 어려운 말을 몸·택배·건강검진 같은 익숙한 것으로 보여 준다(대표 요청 2026.12.29).

  python3 _src/diagrams/explain_figs.py                    여섯 페이지(국문·영문)의 <!--EXF-->~<!--/EXF--> 칸을 채운다(없으면 정해 둔 자리에 새로 넣는다)
  python3 _src/diagrams/explain_figs.py --img <원본 폴더>   원본 그림에서 홈페이지용 webp까지 다시 만든다
페이지 생성기(_src/seo/build_*.py)로 페이지를 다시 만들면 이 칸이 빠지므로, 그 뒤에 이 파일을 한 번 더 돌린다(설비 데이터 수집·클라우드링크 생성기는 알아서 부른다).
그림은 챗지피티로 그렸고 그림 안에는 글자가 없다. 설명은 아래 FIGS에서 국문·영문으로 붙인다. 원본·주문서는 저장소 밖(홈페이지/상세페이지_이해그림_1229).
"""
import os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
V = 1
NOTE = dict(ko='이해를 돕기 위한 그림입니다.', en='Illustration for explanation.')
# 이름: 페이지, 소제목(kicker), 넣을 자리, 칸 비율, 그림 [(파일, 원본, 위, 아래)], 국문·영문 (제목, 그림 설명, [(이름, 설명)])
FIGS = {
    'panel': dict(page='control-panel-manufacturing.html', kicker='Panel Types', before='<div class="ptype rv">', cols='1fr 1fr 1fr', img=[('panel', '1/panel-brain.png', 70, 940)],
        ko=('제어반은 설비의 두뇌입니다', '센서는 눈, 제어반은 두뇌, 모터와 펌프는 근육에 빗댄 그림', [('눈 · 센서', '온도와 압력을 잽니다'), ('두뇌 · 제어반', 'PLC가 판단해 지령을 내립니다'), ('근육 · 모터', '지령대로 펌프를 돌립니다')]),
        en=('The control panel is the brain of your equipment', 'Sensors shown as an eye, the control panel as a brain, the motor and pump as muscle', [('Eye · sensors', 'Measure temperature and pressure'), ('Brain · control panel', 'The PLC decides and gives commands'), ('Muscle · motor', 'Drives the pump as commanded')])),
    'record': dict(page='equipment-data-collection.html', kicker='What', before='</section>', cols='1fr 1.18fr', img=[('record', '5/data-before-after.png', 215, 870)],
        ko=('적으러 다니던 일이, 저절로 남습니다', '왼쪽은 작업자가 펌프를 돌며 점검표에 적는 모습, 오른쪽은 제어반이 자동으로 기록해 자리에서 보는 모습', [('손으로 기록', '돌아다니며 눈으로 읽고 점검표에 적습니다'), ('자동으로 기록', '제어반이 24시간 기록하고, 자리에서 그래프로 봅니다')]),
        en=('From walking rounds to automatic records', 'Left: a worker writes pump readings on a check sheet. Right: the control panel records them and they are viewed at a desk', [('By hand', 'Walk around, read the gauge, write it down'), ('Automatic', 'The panel records 24 hours a day; see the graph at your desk')])),
    'direct': dict(page='cloudlink.html', kicker='How', before='<div class="sfig rv" id="clflow">', cols='', img=[('direct-1', '2/courier-vs-direct.png', 112, 492), ('direct-2', '2/courier-vs-direct.png', 542, 922)],
        ko=('가지러 오길 기다리지 않고, 바로 보냅니다', '', [('수집용 PC를 둘 때', '정해진 간격마다 가지러 옵니다. 그 사이에 지나간 알람은 놓칠 수 있습니다.'), ('클라우드링크', 'PLC가 서버로 바로 보냅니다. 중간 장비가 없습니다.')],
            ['사람이 손수레로 상자를 나르는 사이 빨간 상자 하나가 제어반 옆에 남은 모습', '제어반에서 서버까지 이어진 파란 길로 상자가 끊김 없이 가는 모습']),
        en=('No waiting for pickup: sent straight away', '', [('With a collection PC', 'It comes to collect at set intervals. An alarm that passes in between can be missed.'), ('CloudLink', 'The PLC sends straight to the server. No device in between.')],
            ['A person carries boxes on a cart while one red box is left beside the control panel', 'Boxes run without a break on a blue track from the control panel to the server'])),
    'checkup': dict(page='manufacturing.html', kicker='Benefits', before='<div class="aiw">', cols='1.05fr .9fr 1.05fr', img=[('checkup', '4/motor-checkup.png', 165, 985)],
        ko=('사람은 건강검진, 모터는 운전 기록', '모터에 청진기를 대고, 심전도 같은 기록과 제어반이 이어진 그림', [('측정', '센서가 온도·전류·진동을 잽니다'), ('비교', '평소와 달라진 곳을 찾습니다'), ('기록', '제어반이 24시간 기록합니다')]),
        en=('People get check-ups; motors get operating records', 'A stethoscope on a motor, a heartbeat-like record and a control panel connected to it', [('Measure', 'Sensors read temperature, current and vibration'), ('Compare', 'See what differs from normal'), ('Record', 'The panel keeps it 24 hours a day')])),
    'learn': dict(page='ai-predictive-maintenance.html', kicker='Data', before='</section>', cols='2.2fr 1fr', img=[('learn', '2/one-of-many.png', 300, 800)],
        ko=('평소 모습을 배우고, 다른 하나를 찾습니다', '모터에서 나온 똑같은 파란 기록 카드들 사이에서 돋보기가 빨간 기록 한 장을 찾은 그림', [('평소 기록', '정상일 때의 운전 기록으로 배웁니다'), ('이상 탐지 <em>실증 중</em>', '평소와 다른 신호를 찾습니다')]),
        en=('Learn what is normal, then find the one that differs', 'Among identical blue record cards from a motor, a magnifying glass finds one red record', [('Normal records', 'It learns from records of normal running'), ('Anomaly detection <em>In pilot</em>', 'It finds the signal that differs')])),
    'bridge': dict(page='partner.html', kicker='Partnership Model', before='<!--wd:model-->', cols='1.15fr .8fr 1.15fr', img=[('bridge', '3/ot-it-bridge.png', 235, 900)],
        ko=('현장과 플랫폼 사이, 다리 하나로 잇습니다', '공장 현장과 IT 사무실을 파란 다리가 잇고 데이터 상자가 건너가는 그림', [('공장 현장 · 동인엔시스', '제어반·PLC·센서를 맡습니다'), ('표준 API', '같은 형식으로 건넙니다'), ('플랫폼 · 협력사', 'MES·AI를 맡습니다')]),
        en=('One bridge between the plant and your platform', 'A blue bridge joins a factory floor and an IT office, with data boxes crossing it', [('Plant floor · DONG-IN ENSIS', 'Panels, PLCs and sensors'), ('Standard API', 'Always the same format'), ('Platform · partner', 'MES and AI')])),
}
CSS = ('<style>.exf{margin:32px 0 0;background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden}.exf-h{margin:0;padding:20px 26px;font-size:20px;font-weight:800;line-height:1.4;letter-spacing:-.02em;color:#0A2A55}'
       '.exf img{display:block;width:100%;height:auto}.exf-c{display:grid;gap:0;margin:0;padding:18px 0 6px}.exf-c div{padding:0 22px;text-align:center}.exf-c div+div{border-left:1px solid var(--line)}'
       '.exf dt{margin:0;font-size:17px;font-weight:800;line-height:1.4;color:#1857A5}.exf dd{margin:4px 0 0;font-size:15.5px;line-height:1.55;color:var(--ink)}'
       '.exf dt em{display:inline-block;font-style:normal;font-size:12.5px;font-weight:700;color:#0A2A55;border:1px solid #1857A5;border-radius:4px;padding:1px 6px;margin-left:4px;vertical-align:1px}'
       '.exf-r{padding:14px 26px 12px}.exf-r dt{display:inline;margin-right:10px}.exf-r dd{display:inline;margin:0}.exf-r+img+.exf-r{border-top:1px solid var(--line)}'
       '.exf-n{margin:0;padding:8px 26px 14px;font-size:13px;color:var(--sub);text-align:center}.exf-r~.exf-n{text-align:left;padding-top:12px}.prod-grid+.wrap .exf{margin-top:44px}'
       '@media (max-width:640px){.exf-h{padding:16px 16px 14px;font-size:18px}.exf-c{padding:14px 0 4px}.exf-c div{padding:0 8px}.exf dt{font-size:14.5px}.exf dd{font-size:13.5px;line-height:1.5}.exf-r{padding:12px 16px 10px}.exf-r dt,.exf-r dd{display:block;margin:0}.exf-n{padding:8px 16px 12px}}</style>')


def figure(name, lang):
    f = FIGS[name]; t = f[lang]; pre = '../' if lang == 'en' else ''
    def im(i, alt):
        n, _, a, b = f['img'][i]
        return f'<img src="{pre}img/explain/{n}.webp?v={V}" alt="{alt}" width="1536" height="{b - a}" loading="lazy">'
    if f['cols']:
        body = im(0, t[1]) + f'<dl class="exf-c" style="grid-template-columns:{f["cols"]}">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in t[2]) + '</dl>'
    else:
        body = ''.join(f'<dl class="exf-r"><dt>{a}</dt><dd>{b}</dd></dl>' + im(i, t[3][i]) for i, (a, b) in enumerate(t[2]))
    return f'<!--EXF-->{CSS}<figure class="exf rv" id="easy-{name}"><p class="exf-h">{t[0]}</p>{body}<figcaption class="exf-n">{NOTE[lang]}</figcaption></figure><!--/EXF-->'


def apply(pages=None):
    for name, f in FIGS.items():
        if pages and f['page'] not in pages: continue
        for lang, p in (('ko', f['page']), ('en', 'en/' + f['page'])):
            q = os.path.join(ROOT, p); s = open(q, encoding='utf-8', newline='').read(); h = figure(name, lang)
            s, n = re.subn(r'<!--EXF-->.*?<!--/EXF-->', lambda m: h, s, flags=re.S)
            if not n:
                i = s.index(f['before'], s.index(f'<div class="kicker">{f["kicker"]}</div>')); nl = '\r\n' if '\r\n' in s else '\n'
                s = s[:i] + (f'  <div class="wrap">{h}</div>{nl}' if f['before'] == '</section>' else f'{h}{nl}    ') + s[i:]
            open(q, 'w', encoding='utf-8', newline='').write(s); print('이해 그림', name, p)


def images(src):
    """바탕색을 #EEF2F7로 맞추고 위아래 빈 곳을 잘라 webp로 저장"""
    from PIL import Image
    import numpy as np
    os.makedirs(os.path.join(ROOT, 'img', 'explain'), exist_ok=True)
    for f in FIGS.values():
        for n, file, a, b in f['img']:
            x = np.asarray(Image.open(os.path.join(src, file)).convert('RGB')).astype(float)
            bg = np.median(np.concatenate([x[:60].reshape(-1, 3), x[-40:].reshape(-1, 3)]), 0)
            g = np.array([238, 242, 247]) / bg; w = np.clip((x[..., 2] - x[..., 0]) / max(bg[2] - bg[0], 1), 0, 1)[..., None]   # 흰 물건은 색을 틀지 않고 밝기만 올린다
            x = np.clip(x * (w * g + (1 - w) * g.mean()), 0, 255)
            o = os.path.join(ROOT, 'img', 'explain', n + '.webp'); Image.fromarray(x[a:b].round().astype('uint8')).save(o, quality=84, method=6); print(n, bg.round(), os.path.getsize(o) // 1024, 'KB')


if __name__ == '__main__':
    if '--img' in sys.argv: images(sys.argv[sys.argv.index('--img') + 1])
    apply()
