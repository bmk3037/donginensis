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
        ko=('제어반은 설비의 두뇌입니다', '센서는 눈, 제어반은 두뇌, 모터와 펌프는 근육에 빗댄 그림', [('눈 · 센서', '상태를 봅니다'), ('두뇌 · 제어반', '판단합니다'), ('근육 · 모터', '움직입니다')]),
        en=('The control panel is the brain', 'Sensors shown as an eye, the control panel as a brain, the motor and pump as muscle', [('Eye · sensors', 'See'), ('Brain · control panel', 'Decides'), ('Muscle · motor', 'Moves')])),
    'record': dict(page='equipment-data-collection.html', kicker='What', before='</section>', cols='1fr 1.18fr', img=[('record', '5/data-before-after.png', 215, 870)],
        ko=('손으로 적던 일을 제어반이 합니다', '왼쪽은 작업자가 펌프를 돌며 점검표에 적는 모습, 오른쪽은 제어반이 자동으로 기록해 자리에서 보는 모습', [('손으로 기록', '돌아다니며 적습니다'), ('자동으로 기록', '자리에서 봅니다')]),
        en=('The panel writes it down for you', 'Left: a worker writes pump readings on a check sheet. Right: the control panel records them and they are viewed at a desk', [('By hand', 'Walk around and write'), ('Automatic', 'See it at your desk')])),
    'direct': dict(page='cloudlink.html', kicker='How', before='<div class="sfig rv" id="clflow">', cols='', img=[('direct-1', '2/courier-vs-direct.png', 112, 492), ('direct-2', '2/courier-vs-direct.png', 542, 922)],
        ko=('제어반이 서버로 바로 보냅니다', '', [('수집용 PC를 쓰면', '정해진 시간에 가지러 옵니다. 그 사이 알람은 놓칠 수 있습니다.'), ('클라우드링크는', '바로 보냅니다.')],
            ['사람이 손수레로 상자를 나르는 사이 빨간 상자 하나가 제어반 옆에 남은 모습', '제어반에서 서버까지 이어진 파란 길로 상자가 끊김 없이 가는 모습']),
        en=('Sent straight to the server', '', [('With a collection PC', 'It comes at set times. Alarms in between can be missed.'), ('With CloudLink', 'Sent right away.')],
            ['A person carries boxes on a cart while one red box is left beside the control panel', 'Boxes run without a break on a blue track from the control panel to the server'])),
    'checkup': dict(page='manufacturing.html', kicker='Benefits', before='<div class="aiw">', cols='1.05fr .9fr 1.05fr', img=[('checkup', '4/motor-checkup.png', 165, 985)],
        ko=('모터도 건강검진이 필요합니다', '모터에 청진기를 대고, 심전도 같은 기록과 제어반이 이어진 그림', [('측정', '온도·전류·진동을 잽니다'), ('비교', '평소와 같은지 봅니다'), ('기록', '24시간 남깁니다')]),
        en=('Motors need check-ups too', 'A stethoscope on a motor, a heartbeat-like record and a control panel connected to it', [('Measure', 'Temperature, current, vibration'), ('Compare', 'With normal'), ('Record', '24 hours a day')])),
    'learn': dict(page='ai-predictive-maintenance.html', kicker='Data', before='</section>', cols='2.2fr 1fr', img=[('learn', '2/one-of-many.png', 300, 800)],
        ko=('평소와 다른 하나를 찾습니다', '모터에서 나온 똑같은 파란 기록 카드들 사이에서 돋보기가 빨간 기록 한 장을 찾은 그림', [('평소 기록', 'AI가 먼저 배웁니다'), ('다른 기록 <em>실증 중</em>', 'AI가 찾아냅니다')]),
        en=('Find the one that is different', 'Among identical blue record cards from a motor, a magnifying glass finds one red record', [('Normal records', 'AI learns these first'), ('Different <em>In pilot</em>', 'AI finds it')])),
    'bridge': dict(page='partner.html', kicker='Partnership Model', before='<!--wd:model-->', cols='1.15fr .8fr 1.15fr', img=[('bridge', '3/ot-it-bridge.png', 235, 900)],
        ko=('현장과 IT를 하나로 잇습니다', '공장 현장과 IT 사무실을 파란 다리가 잇고 데이터 상자가 건너가는 그림', [('현장 · 동인엔시스', '설비를 맡습니다'), ('표준 API', '데이터가 오갑니다'), ('플랫폼 · 귀사', '서비스를 맡습니다')]),
        en=('We connect the plant and IT', 'A blue bridge joins a factory floor and an IT office, with data boxes crossing it', [('Plant · us', 'Equipment'), ('Standard API', 'Data'), ('Platform · you', 'Service')])),
}
CSS = ('<style>.exf{position:relative;margin:32px 0 0;background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden}.exf-h{margin:0;padding:20px 26px;font-size:20px;font-weight:800;line-height:1.4;letter-spacing:-.02em;color:#0A2A55}'
       '.exf-i{background:#EEF2F7}.exf img{display:block;width:100%;max-width:940px;height:auto;margin:0 auto}.exf-c{display:grid;gap:0;max-width:940px;margin:0 auto;padding:18px 0 22px}.exf-c div{padding:0 22px;text-align:center}.exf-c div+div{border-left:1px solid var(--line)}'
       '.exf dt{margin:0;font-size:17px;font-weight:800;line-height:1.4;color:#1857A5}.exf dd{margin:4px 0 0;font-size:15.5px;line-height:1.55;color:var(--ink)}'
       '.exf dt em{display:inline-block;font-style:normal;font-size:12.5px;font-weight:700;color:#0A2A55;border:1px solid #1857A5;border-radius:4px;padding:1px 6px;margin-left:4px;vertical-align:1px}'
       '.exf-r{padding:14px 26px 12px}.exf-r dt{display:inline;margin-right:10px}.exf-r dd{display:inline;margin:0}.exf-i+.exf-r{border-top:1px solid var(--line)}'
       '.exf-n{position:absolute;top:24px;right:26px;margin:0;font-size:13px;line-height:1.6;color:var(--sub)}.prod-grid+.wrap .exf{margin-top:44px}'
       '@media (max-width:900px){.exf-n{position:static;padding:10px 16px 12px;text-align:center}.exf-c{padding-bottom:2px}}'
       '@media (max-width:640px){.exf-h{padding:16px 16px 14px;font-size:18px}.exf-c{padding:14px 0 2px}.exf-c div{padding:0 8px}.exf dt{font-size:14.5px}.exf dd{font-size:13.5px;line-height:1.5}.exf-r{padding:12px 16px 10px}.exf-r dt,.exf-r dd{display:block;margin:0}}</style>')


# ---- 표·칸·도식 대신 넣는 그림(대표 요청 2026.12.30) ----
# old: 그 자리에 있던 것(처음 한 번, 또는 페이지 생성기를 다시 돌린 뒤에 찾아 바꾼다). cards = 그림 카드 3개, cols = 그림 1장 + 아래 설명
SWAPS = {
    'problem': dict(page='index.html', old=['<div class="prob-grid">'], cards=['problem-1', 'problem-2', 'problem-3'],
        ko=[('새벽에 멈췄는데, 이유를 모릅니다', '고장 난 뒤에야 달려갑니다.', '', '밤에 멈춘 펌프를 손전등으로 살펴보는 작업자'),
            ('숙련자가 떠나면 노하우도 떠납니다', '감과 경험은 적혀 있지 않습니다.', '', '짐을 들고 떠나는 숙련자와 빈 공책을 든 젊은 작업자'),
            ('모터가 뜨거워져도 모릅니다', '기록이 없어 미리 막기 어렵습니다.', '', '빨갛게 달아오른 모터를 모르고 지나치는 작업자')],
        en=[('It stopped at night. Nobody knows why.', 'We only rush in after it breaks.', '', 'A worker checks a stopped pump at night with a flashlight'),
            ('The expert leaves. So does the know-how.', 'Experience was never written down.', '', 'A skilled worker leaves with a box while a young worker holds an empty notebook'),
            ('The motor overheats unnoticed.', 'With no records, it is hard to prevent.', '', 'A worker walks past a red-hot motor without noticing')]),
    'ways': dict(page='cloudlink.html', old=['<div class="dc-cmp rv"', '<ul class="dc-cmp-m rv"'], cards=['ways-1', 'ways-2', 'ways-3'], me=True,
        ko=[('각자 와서 묻습니다', '받을 곳마다 PLC에 접속합니다.', ('OPC UA로 수집', '사내 SCADA가 여러 장비를 읽을 때'), '여러 사람이 줄을 서서 제어반에 차례로 묻는 모습'),
            ('심부름꾼이 전해 줍니다', '중간 장비가 읽어서 나눠 줍니다.', ('게이트웨이·엣지 PC', '기존 PLC를 그대로 두고 모을 때'), '한 사람이 제어반에서 상자를 받아 사람들에게 전하는 모습'),
            ('한 번 말하면 모두 듣습니다', 'PLC가 바로 보냅니다. 중간 장비가 없습니다.', ('클라우드링크', '제어반을 새로 만들거나 바꿀 때'), '제어반에 이어진 확성기 소리를 여러 사람이 함께 듣는 모습')],
        en=[('Everyone comes and asks', 'Each system connects to the PLC.', ('OPC UA', 'In-house SCADA reads many devices'), 'People queue to ask the control panel one by one'),
            ('A messenger passes it on', 'A device in between reads and forwards.', ('Gateway or edge PC', 'You keep the existing PLCs'), 'One person carries a box from the panel to others'),
            ('Said once, everyone hears', 'The PLC sends it directly. No device in between.', ('CloudLink', 'You build or replace the panel'), 'Several people listen together to a megaphone wired to the panel')]),
    'know': dict(page='equipment-data-collection.html', old=['<div class="sfig rv" id="dcflow">', '<div class="dc-cmp rv"', '<ul class="dc-cmp-m rv"'], cards=['know-1', 'know-2', 'know-3'], me=True,
        ko=[('겉에서 재기만 합니다', '숫자만 압니다.', ('센서를 따로 붙일 때', '몇 대만 빨리 시험할 때'), '작업자가 모터 겉에 측정기를 대고 고개를 갸웃하는 모습'),
            ('전해 듣습니다', '들은 값만 압니다.', ('Edge 게이트웨이', '기존 제어반을 그대로 둘 때'), '동료가 전화로 불러 주는 값을 받아 적는 모습'),
            ('시키고, 결과도 적습니다', '값이 왜 바뀌었는지 압니다.', ('지능형 제어반', '제어반 신설·교체, AI까지 쓸 때'), '제어반 단추를 누르면서 공책에 결과를 적는 모습')],
        en=[('Only measures from outside', 'Knows the number only.', ('Add-on sensors', 'A quick test on a few machines'), 'A worker holds a meter to a motor, unsure what it means'),
            ('Only hears about it', 'Knows only what it is told.', ('Edge gateway', 'You keep the existing panel'), 'A colleague reads a value over the phone and it is written down'),
            ('Gives the order, writes the result', 'Knows why the value changed.', ('Intelligent Control Panel', 'New or replaced panel, and AI'), 'An operator presses a panel button and records the result')]),
    'gate': dict(page='manufacturing.html', old=['<div class="sfig rv">'], after='id="security"', cols='1.35fr 1fr 1fr', img=[('gate', 'G/one-way-gate.png', 130, 880)],
        ko=('데이터는 나가고, 조작은 못 들어옵니다', '벽 구멍으로 데이터 상자는 나가고, 자물쇠 달린 문 앞에서 바깥 사람은 막힌 그림', [('현장 제어반', '직접 판단하고 움직입니다'), ('잠긴 문', '밖에서 설비를 직접 못 움직입니다'), ('서버', '암호로 잠근 데이터만 받습니다')]),
        en=('Data goes out. Control stays in.', 'Data boxes leave through a hole in the wall while a person outside is stopped at a locked door', [('Panel on site', 'Decides and controls'), ('Locked door', 'No direct control from outside'), ('Server', 'Receives encrypted data only')])),
    'steps': dict(page='manufacturing.html', old=['<div class="opt-stack rv">'], cols='1fr 1fr 1fr', w=700, img=[('steps', 'E/steps-service.png', 40, 960)],
        ko=('제어반부터. 나머지는 필요할 때', '계단 세 칸에 제어반, 화면, 점검하는 사람이 차례로 놓인 그림', [('제어반', '1~2대부터 시작합니다'), ('화면 · 알람', '사무실과 휴대폰에서 봅니다'), ('유지관리', '함께 점검합니다')]),
        en=('Start with the panel. Add the rest when you need it.', 'Three steps with a control panel, a screen and a service engineer', [('Panel', 'Start with 1–2 machines'), ('Screen · alarms', 'See it at the office or on your phone'), ('Care', 'We check it with you')])),
    'pack': dict(page='smart-factory.html', old=['<div class="pkg-fig"'], cols='1fr 1fr 1fr', small=True, img=[('pack', 'E/steps-factory.png', 180, 960)],
        ko=('한 칸씩 올라갑니다', '계단 세 칸에 제어반, 서버와 화면, AI를 뜻하는 두뇌가 차례로 놓인 그림', [('Basic', '모으고 봅니다'), ('Standard', 'MES·ERP와 잇습니다'), ('AI Advanced <em>실증 중</em>', 'AI가 이상을 찾습니다')]),
        en=('One step at a time', 'Three steps with a control panel, a server with screens, and a brain for AI', [('Basic', 'Collect and see'), ('Standard', 'Link MES and ERP'), ('AI Advanced <em>In pilot</em>', 'AI finds what is odd')])),
    'ship': dict(page='integrated-control-system.html', old=['<div class="sfig rv">'], cols='1.5fr 1fr 1fr', img=[('ship', 'F/hybrid-ship.png', 120, 880)],
        ko=('엔진·모터·배터리를 제어반 하나로', '반으로 자른 배 안에서 엔진, 모터, 배터리가 제어반 하나에 이어진 그림', [('엔진 · 모터', '배를 움직입니다'), ('통합제어반', '상황에 맞게 바꿔 씁니다'), ('배터리', '전기를 담아 둡니다')]),
        en=('Engine, motor and battery on one panel', 'A ship cut open: engine, motor and battery all wired to one control panel', [('Engine · motor', 'Move the ship'), ('Integrated panel', 'Switches between them'), ('Battery', 'Stores the power')])),
}
CARDS = {'problem-1': 'A/night-stop.png', 'problem-2': 'A/expert-leaves.png', 'problem-3': 'A/hot-motor.png', 'ways-1': 'B/ask-each.png', 'ways-2': 'B/messenger.png', 'ways-3': 'B/speak-once.png',
         'know-1': 'C/outside-only.png', 'know-2': 'C/hears-it.png', 'know-3': 'C/orders-and-records.png'}
CSS = CSS.replace('</style>', '.ex3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin:40px 0 0;padding:0;list-style:none}.ex3 li{background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden}.ex3 li.me{outline:2px solid #1857A5;outline-offset:-1px}'
    '.ex3 img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;background:#EEF2F7}.ex3 div{padding:18px 22px 22px}.ex3 b{display:block;margin:0 0 4px;font-size:15px;font-weight:700;color:#1857A5}.ex3 h3{margin:0;font-size:20px;font-weight:800;line-height:1.4;letter-spacing:-.02em;color:#0A2A55}'
    '.ex3 p{margin:6px 0 0;font-size:16px;line-height:1.55;color:var(--ink)}.ex3 p.w{margin-top:12px;padding-top:12px;border-top:1px solid var(--line);font-size:14.5px;color:var(--sub)}.ex3 p.w i{font-style:normal;font-weight:700;color:#0A2A55;margin-right:8px}.ex3-n{margin:12px 0 0;font-size:13px;color:var(--sub)}'
    '.exf.sm .exf-n{position:static;padding:0 16px 12px;text-align:center}.exf.sm .exf-c{padding-bottom:6px}.exf.sm .exf-c div{padding:0 8px}.exf.sm dt{font-size:15.5px}.exf.sm dd{font-size:14px}'
    '@media (max-width:900px){.ex3{grid-template-columns:1fr;gap:14px;margin-top:28px}.ex3 div{padding:14px 18px 16px}.ex3 h3{font-size:18px}.ex3 p{margin-top:4px;font-size:15px}.ex3 p.w{margin-top:10px;padding-top:10px}}'
    '@media (min-width:641px) and (max-width:900px){.ex3 li{display:grid;grid-template-columns:42% 1fr;align-items:center}}</style>')
WHEN = dict(ko='이럴 때', en='Best for')


def figure(name, lang, f=None):
    f = f or FIGS[name]; t = f[lang]; pre = '../' if lang == 'en' else ''
    def im(i, alt):
        n, _, a, b = f['img'][i]
        return f'<div class="exf-i"><img src="{pre}img/explain/{n}.webp?v={V}" alt="{alt}" width="1536" height="{b - a}" loading="lazy"></div>'
    if f['cols']:
        body = im(0, t[1]) + f'<dl class="exf-c" style="grid-template-columns:{f["cols"]}">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in t[2]) + '</dl>'
    else:
        body = ''.join(f'<dl class="exf-r"><dt>{a}</dt><dd>{b}</dd></dl>' + im(i, t[3][i]) for i, (a, b) in enumerate(t[2]))
    if f.get('w'): body = body.replace('<img ', f'<img style="max-width:{f["w"]}px" ', 1).replace('style="grid', f'style="max-width:{f["w"]}px;grid', 1)   # 키가 큰 그림은 폭을 줄인다
    return f'<figure class="exf{" sm" if f.get("small") else ""} rv" id="easy-{name}"><p class="exf-h">{t[0]}</p>{body}<figcaption class="exf-n">{NOTE[lang]}</figcaption></figure>'


def three(name, lang):
    f = SWAPS[name]; pre = '../' if lang == 'en' else ''; out = ''
    for i, (h, p, tag, alt) in enumerate(f[lang]):
        out += (f'<li{" class=" + chr(34) + "me" + chr(34) if f.get("me") and i == 2 else ""}><img src="{pre}img/explain/{f["cards"][i]}.webp?v={V}" alt="{alt}" width="960" height="640" loading="lazy"><div>'
                + (f'<b>{tag[0]}</b>' if tag else '') + f'<h3>{h}</h3><p>{p}</p>' + (f'<p class="w"><i>{WHEN[lang]}</i>{tag[1]}</p>' if tag else '') + '</div></li>')
    return f'<ul class="ex3 rv" id="easy-{name}">{out}</ul><p class="ex3-n rv">{NOTE[lang]}</p>'


def cut(s, start, frm=0):
    """start로 여는 태그부터 짝이 맞는 닫는 태그까지의 자리"""
    i = s.index(start, frm); tag = re.match(r'<(\w+)', start).group(1); d = 0
    for m in re.finditer(rf'<(/?){tag}\b[^>]*>', s[i:]):
        d += -1 if m.group(1) else 1
        if not d: return i, i + m.end()
    raise ValueError(start)


def apply(pages=None):
    todo = {}
    for name, f in list(FIGS.items()) + list(SWAPS.items()): todo.setdefault(f['page'], []).append(name)
    for page, names in todo.items():
        if pages and page not in pages: continue
        for lang, p in (('ko', page), ('en', 'en/' + page)):
            q = os.path.join(ROOT, p); s = open(q, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
            s = re.sub(r'<style>\.exf\{.*?</style>', '', s, flags=re.S)
            for name in names:
                if name in FIGS:
                    f = FIGS[name]; h = f'<!--EXF-->{figure(name, lang)}<!--/EXF-->'; s, n = re.subn(r'<!--EXF-->.*?<!--/EXF-->', lambda m: h, s, flags=re.S)
                    if not n:
                        i = s.index(f['before'], s.index(f'<div class="kicker">{f["kicker"]}</div>'))
                        s = s[:i] + (f'  <div class="wrap">{h}</div>{nl}' if f['before'] == '</section>' else f'{h}{nl}    ') + s[i:]
                else:
                    f = SWAPS[name]; h = f'<!--EXS:{name}-->{three(name, lang) if "cards" in f else figure(name, lang, f)}<!--/EXS-->'
                    s, n = re.subn(rf'<!--EXS:{name}-->.*?<!--/EXS-->', lambda m: h, s, flags=re.S)
                    if not n:
                        frm = s.index(f['after']) if f.get('after') else 0; a, _ = cut(s, f['old'][0], frm)
                        for o in f['old']:
                            i, j = cut(s, o, frm)
                            while s[j:j + 1] in ' \r\n' and s[j:j + 1]: j += 1
                            s = s[:i] + s[j:]
                        s = s[:a] + h + nl + '    ' + s[a:]
            i = re.search(r'<!--EX[FS][^>]*-->', s).end(); s = s[:i] + CSS + s[i:]
            open(q, 'w', encoding='utf-8', newline='').write(s); print('이해 그림', ' '.join(names), p)


def tight(pic):
    """카드 그림: 가운데 물건을 크게 보이게 3:2로 잘라 960×640으로(가장자리 여백 5%)"""
    from PIL import Image
    import numpy as np
    x = np.asarray(pic).astype(int); m = np.abs(x - [238, 242, 247]).max(2) > 26; W, H = pic.size
    xs = np.where(m.mean(0) > .012)[0]; ys = np.where(m.mean(1) > .012)[0]; l, r, t, b = xs[0], xs[-1], ys[0], ys[-1]
    w = min(W, max(1060, (r - l) * 1.13, (b - t) * 1.2 * 1.5)); h = w / 1.5
    cx = min(max((l + r) / 2, w / 2), W - w / 2); cy = min(max((t + b) / 2 - h * .02, h / 2), H - h / 2)
    return pic.crop((round(cx - w / 2), round(cy - h / 2), round(cx + w / 2), round(cy + h / 2))).resize((960, 640), Image.LANCZOS)


def images(src):
    """바탕색을 #EEF2F7로 맞추고 위아래 빈 곳을 잘라 webp로 저장"""
    from PIL import Image
    import numpy as np
    os.makedirs(os.path.join(ROOT, 'img', 'explain'), exist_ok=True)
    old = '--old' in sys.argv   # 2026.12.30부터 원본 폴더가 둘: 상세페이지_이해그림_1229(FIGS, --old) · 그림교체후보_1230(SWAPS)
    for f in (FIGS.values() if old else [dict(img=[(n, p, 0, 1024)]) for n, p in CARDS.items()] + [x for x in SWAPS.values() if 'img' in x]):
        for n, file, a, b in f['img']:
            x = np.asarray(Image.open(os.path.join(src, file)).convert('RGB')).astype(float)
            bg = np.median(np.concatenate([x[:60].reshape(-1, 3), x[-40:].reshape(-1, 3)]), 0)
            g = np.array([238, 242, 247]) / bg; w = np.clip((x[..., 2] - x[..., 0]) / max(bg[2] - bg[0], 1), 0, 1)[..., None]   # 흰 물건은 색을 틀지 않고 밝기만 올린다
            x = np.clip(x * (w * g + (1 - w) * g.mean()), 0, 255)
            # 양옆 끝을 칸 바탕색(#EEF2F7)과 똑같이 맞춘다 — 넓은 화면에서 그림 옆에 줄이 안 보이게
            t = np.array([238, 242, 247.]); W = x.shape[1]; r = np.clip(1 - np.arange(W) / 220, 0, 1) ** 1.5
            for side in (r, r[::-1]):
                e = np.median(x[:, :5] if side is r else x[:, -5:], 1); k = np.ones(61) / 61
                e = np.stack([np.convolve(np.pad(e[:, c], 30, 'edge'), k, 'valid') for c in range(3)], 1)
                x = np.clip(x * (1 + (t / e - 1)[:, None] * side[None, :, None]), 0, 255)
            o = os.path.join(ROOT, 'img', 'explain', n + '.webp'); pic = Image.fromarray(x[a:b].round().astype('uint8')); (tight(pic) if n in CARDS else pic).save(o, quality=84, method=6); print(n, bg.round(), os.path.getsize(o) // 1024, 'KB')


if __name__ == '__main__':
    if '--img' in sys.argv: images(sys.argv[sys.argv.index('--img') + 1])
    apply()
