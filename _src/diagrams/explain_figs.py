"""상세페이지 「이해 돕는 그림」 6장 — 어려운 말을 몸·택배·건강검진 같은 익숙한 것으로 보여 준다(대표 요청 2026.12.29).

  python3 _src/diagrams/explain_figs.py                    여섯 페이지(국문·영문)의 <!--EXF-->~<!--/EXF--> 칸을 채운다(없으면 정해 둔 자리에 새로 넣는다)
  python3 _src/diagrams/explain_figs.py --img <원본 폴더>   원본 그림에서 홈페이지용 webp까지 다시 만든다
페이지 생성기(_src/seo/build_*.py)로 페이지를 다시 만들면 이 칸이 빠지므로, 그 뒤에 이 파일을 한 번 더 돌린다(설비 데이터 수집·클라우드링크 생성기는 알아서 부른다).
그림은 챗지피티로 그렸고 그림 안에는 글자가 없다. 설명은 아래 FIGS에서 국문·영문으로 붙인다. 원본·주문서는 저장소 밖(홈페이지/상세페이지_이해그림_1229).
"""
import os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
V = 1
# 그림만 다시 그렸을 때 올린다. 2026.12.30 검수: 제어반 두 문 모두 손잡이는 왼쪽·경첩은 오른쪽, 열린 문 안쪽에는 화면의 뒷면, 전선은 바닥에 놓고 전선 구멍으로, 로봇은 틀에 고정
# 2027.01.01: 그림 속 화면이 선 하나뿐이라 실제 같은 운전 화면으로 바꿈(제어반·PC·노트북·휴대폰). 만드는 도구와 바꾸기 전 원본은 홈페이지/그림교체후보_1230/화면도구_0101, 고침_화면바꾸기전_0101
# 2027.01.01: 바닥·장비 사이 파란 전선을 20장에서 지움(대표: 전선은 안 보이게). 뜻이 있는 선은 남김(fan 엉킨 선, where-1 클라우드, 뽑힌 플러그, 정전 전력선, 배·충전소 단면). 도구는 홈페이지/그림교체후보_1230/전선지우기도구_0101
VER = {**dict.fromkeys('checkup'.split(), 5), **dict.fromkeys('aiwhy-1 base-2 dcwhy-1 dcwhy-3 gain-1 gain-2 gain-3 gate know-3 pack panel proc-3 record road-1 send-1 ups-2 ways-3 where-2'.split(), 4), **dict.fromkeys('aiwhy-2 base-1 bridge dcwhy-2 direct-1 direct-2 fan-1 fan-2 h2-1 h2-2 know-2 proc-4 send-2 ship steps ways-1 ways-2'.split(), 3), **dict.fromkeys('base-3 know-1 learn motion-3 platform proc-1 proc-2 road-3 road-4 ups-1 where-1'.split(), 2)}
# 2027.01.02: 네 장은 인버터·PLC를 슈나이더 실제 모습(ATV930·M262L)으로, panel은 떼어 놓은 눈·팔 대신 사람으로 다시 그림(대표). 완성본이 img/explain에 바로 있으므로 --img로 다시 만들지 않는다. 원본: 그림교체후보_1230/인버터PLC_0102/새그림/ex
DONE = ('panel', 'platform', 'proc-2', 'road-4'); VER.update(dict.fromkeys(DONE, '20270102n'))
def v(n): return VER.get(n, V)
NOTE = dict(ko='이해를 돕기 위한 그림입니다.', en='Illustration for explanation.')
# 이름: 페이지, 소제목(kicker), 넣을 자리, 칸 비율, 그림 [(파일, 원본, 위, 아래)], 국문·영문 (제목, 그림 설명, [(이름, 설명)])
FIGS = {
    'panel': dict(page='control-panel-manufacturing.html', kicker='Panel Types', before='<div class="ptype rv">', cols='1fr 1fr 1fr', img=[('panel', '1/panel-brain.png', 70, 940)],
        ko=('제어반은 설비의 두뇌입니다', '센서 앞에서 돋보기로 살피는 사람, 두뇌가 놓인 제어반, 펌프 밸브를 돌리는 사람 그림', [('눈 · 센서', '상태를 봅니다'), ('두뇌 · 제어반', '판단합니다'), ('근육 · 모터', '움직입니다')]),
        en=('The control panel is the brain', 'A person inspecting a sensor with a magnifier, a control panel with a brain above it, and a person turning a pump valve', [('Eye · sensors', 'See'), ('Brain · control panel', 'Decides'), ('Muscle · motor', 'Moves')])),
    'record': dict(page='equipment-data-collection.html', kicker='What', before='</section>', cols='1fr 1.18fr', img=[('record', '5/data-before-after.png', 215, 870)],
        ko=('손으로 적던 일을 제어반이 합니다', '왼쪽은 작업자가 펌프를 돌며 점검표에 적는 모습, 오른쪽은 제어반이 자동으로 기록해 자리에서 보는 모습', [('손으로 기록', '돌아다니며 적습니다'), ('자동으로 기록', '자리에서 봅니다')]),
        en=('The panel writes it down for you', 'Left: a worker writes pump readings on a check sheet. Right: the control panel records them and they are viewed at a desk', [('By hand', 'Walk around and write'), ('Automatic', 'See it at your desk')])),
    'direct': dict(page='cloudlink.html', kicker='How', before='<div class="sfig rv" id="clflow">', cols='', img=[('direct-1', '2/courier-vs-direct.png', 112, 492), ('direct-2', '2/courier-vs-direct.png', 542, 922)],
        ko=('제어반이 서버로 바로 보냅니다', '', [('수집용 PC를 쓰면', '정해진 시간에 가지러 옵니다. 그 사이 알람은 놓칠 수 있습니다.'), ('클라우드링크는', '바로 보냅니다.')],
            ['사람이 손수레로 상자를 나르는 사이 빨간 상자 하나가 제어반 옆에 남은 모습', '제어반에서 서버까지 이어진 파란 길로 상자가 끊김 없이 가는 모습']),
        en=('Sent straight to the server', '', [('With a collection PC', 'It comes at set times. Alarms in between can be missed.'), ('With CloudLink', 'Sent right away.')],
            ['A person carries boxes on a cart while one red box is left beside the control panel', 'Boxes run without a break on a blue track from the control panel to the server'])),
    'checkup': dict(page='manufacturing.html', kicker='Benefits', before='<div class="aiw">', cols='1.05fr .9fr 1.05fr', img=[('checkup', '6/motor-checkup.png', 165, 985)],
        ko=('모터도 건강검진이 필요합니다', '모터에 청진기를 대고, 평소와 달라진 운전 기록 화면과 제어반이 나란히 있는 그림', [('측정', '온도·전류·진동을 잽니다'), ('비교', '평소와 같은지 봅니다'), ('기록', '24시간 남깁니다')]),
        en=('Motors need check-ups too', 'A stethoscope on a motor, a screen showing a change in its operating record, and a control panel', [('Measure', 'Temperature, current, vibration'), ('Compare', 'With normal'), ('Record', '24 hours a day')])),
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
# 글은 바꾸기 전 표·칸·도식에 있던 설명을 그대로 옮긴 것이다(대표 요청 2026.12.30: 「그림에 기존 설명은 그대로 붙이는 게 낫다」). 줄여 쓰지 않는다.
# cards 글: (작은 이름, 제목, 설명 또는 [(항목, 내용)…], 그림 설명) · img 글: (제목, 그림 설명, [(이름, 설명, [항목…])…], 덧붙임)
SWAPS = {
    'problem': dict(page='index.html', old=['<div class="prob-grid">'], cards=['problem-1', 'problem-2', 'problem-3'],
        ko=[('ISSUE 01', '새벽에 멈춘 설비,<br>원인은 아무도 모릅니다', '고장이 난 뒤에야 출동하고, 정지 시간만큼 생산 손실이 쌓입니다.', '밤에 멈춘 펌프를 손전등으로 살펴보는 작업자'),
            ('ISSUE 02', '숙련자가 떠나면<br>설비 노하우도 사라집니다', '소리와 감으로 판단하던 경험은 기록으로 남지 않습니다.', '짐을 들고 떠나는 숙련자와 빈 공책을 든 젊은 작업자'),
            ('ISSUE 03', '과열·과부하 징후가<br>기록되지 않습니다', '온도·전류·진동의 변화를 추적할 이력이 없어 예방이 어렵습니다.', '빨갛게 달아오른 모터를 모르고 지나치는 작업자')],
        en=[('ISSUE 01', 'Equipment stops at dawn,<br>and no one knows why', 'Crews respond only after a failure, and lost production grows with every hour of downtime.', 'A worker checks a stopped pump at night with a flashlight'),
            ('ISSUE 02', 'When experts retire,<br>their know-how leaves too', 'Judgment based on sound and experience is never recorded.', 'A skilled worker leaves with a box while a young worker holds an empty notebook'),
            ('ISSUE 03', 'Signs of overheating and overload<br>go unrecorded', 'Without a history of temperature, current and vibration, prevention is difficult.', 'A worker walks past a red-hot motor without noticing')]),
    'ways': dict(page='cloudlink.html', old=['<div class="dc-cmp rv"', '<ul class="dc-cmp-m rv"'], cards=['ways-1', 'ways-2', 'ways-3'], me=True,
        ko=[('OPC UA로 수집', '각자 와서 묻습니다', [('데이터 흐름', '수집 프로그램이 접속해 읽음'), ('중간 장비', '외부 서버로 보낼 때 수집 PC를 두는 경우가 많음'), ('받을 시스템이 늘 때', '시스템마다 PLC에 접속'), ('데이터 형식', 'OPC UA 규격'), ('이럴 때 맞음', '사내 SCADA가 여러 장비를 같은 규격으로 읽을 때')], '여러 사람이 줄을 서서 제어반에 차례로 묻는 모습'),
            ('게이트웨이·엣지 PC', '심부름꾼이 전해 줍니다', [('데이터 흐름', '게이트웨이가 읽어서 전달'), ('중간 장비', '게이트웨이 또는 산업용 PC'), ('받을 시스템이 늘 때', '게이트웨이가 나눠 줌'), ('데이터 형식', '제품마다 다름'), ('이럴 때 맞음', '기존 PLC 여러 대를 그대로 두고 모을 때')], '한 사람이 제어반에서 상자를 받아 사람들에게 전하는 모습'),
            ('클라우드링크', '한 번 말하면 모두 듣습니다', [('데이터 흐름', 'PLC가 직접 전송'), ('중간 장비', '없음'), ('받을 시스템이 늘 때', 'PLC는 한 번만 보내고 브로커가 나눠 줌(MQTT)'), ('데이터 형식', 'JSON · XML'), ('이럴 때 맞음', '제어반을 새로 만들거나 바꾸고, 서버로 바로 보낼 때')], '제어반 옆 확성기 소리를 여러 사람이 함께 듣는 모습')],
        en=[('Collecting over OPC UA', 'Everyone comes and asks', [('Data flow', 'A collection program connects and reads'), ('Device in between', 'Often a collection PC when sending to an external server'), ('When systems are added', 'Each system connects to the PLC'), ('Data format', 'OPC UA specification'), ('Best for', 'In-house SCADA reading many devices in one standard')], 'People queue to ask the control panel one by one'),
            ('Gateway or edge PC', 'A messenger passes it on', [('Data flow', 'The gateway reads and forwards'), ('Device in between', 'Gateway or industrial PC'), ('When systems are added', 'The gateway passes data on'), ('Data format', 'Varies by product'), ('Best for', 'Collecting from several existing PLCs left as they are')], 'One person carries a box from the panel to others'),
            ('CloudLink', 'Said once, everyone hears', [('Data flow', 'The PLC sends directly'), ('Device in between', 'None'), ('When systems are added', 'The PLC sends once and a broker passes it on (MQTT)'), ('Data format', 'JSON or XML'), ('Best for', 'New or replacement panels sending straight to a server')], 'Several people listen together to a megaphone beside the panel')]),
    'know': dict(page='equipment-data-collection.html', old=['<div class="sfig rv" id="dcflow">', '<div class="dc-cmp rv"', '<ul class="dc-cmp-m rv"'], cards=['know-1', 'know-2', 'know-3'], me=True,
        ko=[('① 센서를 따로 붙여 수집', '겉에서 재기만 합니다', [('아는 것', '센서 값만'), ('보내는 방식', '센서가 수신기로 보냄'), ('추가 장비', '센서·수신기'), ('불편', '값이 대부분 업체 플랫폼에 따로 쌓여 MES로 다시 옮겨야 함<br>지령을 몰라 이상인지 부하 탓인지 구분 어려움'), ('이럴 때 맞음', '몇 대만 빨리 시험할 때')], '작업자가 모터 겉에 측정기를 대고 고개를 갸웃하는 모습'),
            ('② Edge 게이트웨이', '전해 듣습니다', [('아는 것', '읽어 온 값만'), ('보내는 방식', '게이트웨이가 읽어 감(대부분)'), ('추가 장비', '게이트웨이 PC'), ('불편', '남이 짠 PLC 주소를 찾아 하나씩 연결<br>읽는 주기 사이 짧은 알람은 놓칠 수 있음<br>게이트웨이 PC 장애·보안 관리'), ('이럴 때 맞음', '기존 제어반을 그대로 둘 때')], '동료가 전화로 불러 주는 값을 받아 적는 모습'),
            ('③ 지능형 제어반', '시키고, 결과도 적습니다', [('아는 것', '값 + 지령·상태·알람'), ('보내는 방식', '제어하는 PLC가 직접 보냄(MQTT·HTTPS)'), ('추가 장비', '없음'), ('장점', '지령과 결과가 같은 시각에 함께 기록<br>게이트웨이·수신기 없음<br>제어반 하나로 관리'), ('이럴 때 맞음', '제어반 신설·교체, AI까지 쓸 때')], '제어반 단추를 누르면서 공책에 결과를 적는 모습')],
        en=[('① Add-on sensors', 'Only measures from outside', [('Knows', 'Sensor values only'), ('Sends', 'Sensor → its receiver'), ('Extra devices', 'Sensors, receiver'), ('Cons', 'Data mostly stays on a vendor platform and needs a second hop to the MES<br>Faults look like load changes'), ('Best for', 'A quick trial on a few machines')], 'A worker holds a meter to a motor, unsure what it means'),
            ('② Edge gateway', 'Only hears about it', [('Knows', 'Values it reads only'), ('Sends', 'Gateway polls the PLC (usually)'), ('Extra devices', 'Gateway PC'), ('Cons', 'PLC addresses mapped one by one<br>Short alarms between polls can be missed<br>Gateway PC upkeep and security'), ('Best for', 'Keeping the existing panel as is')], 'A colleague reads a value over the phone and it is written down'),
            ('③ Intelligent Control Panel', 'Gives the order, writes the result', [('Knows', 'Values + commands, status, alarms'), ('Sends', 'The PLC pushes directly (MQTT·HTTPS)'), ('Extra devices', 'None'), ('Pros', 'Commands and results logged at the same moment<br>No gateway or receiver<br>One panel to manage'), ('Best for', 'New or replacement panels, using data for AI')], 'An operator presses a panel button and records the result')]),
    'gate': dict(page='manufacturing.html', old=['<div class="sfig rv">'], after='id="security"', cols='1fr 1fr 1fr', img=[('gate', 'G/one-way-gate.png', 130, 880)],
        ko=('데이터는 나가고, 조작은 못 들어옵니다', '벽 구멍으로 데이터 상자는 나가고, 자물쇠 달린 문 앞에서 바깥 사람은 막힌 그림',
            [('고객 현장 · 지능형 제어반', 'PLC 제어 · 데이터 수집', ['<i>01</i>인터록 · 최종 제어는 현장 PLC가 보유']),
             ('나가는 길', 'MQTT · HTTPS', ['<i>02</i>TLS 암호화 전송', '클라우드형도 LTE로 사내망과 분리 가능', '서버는 설비를 직접 제어하지 않음']),
             ('클라우드 또는 고객사 서버', 'DataHub 저장 · 관리', ['<i>03</i>온프레미스형은 외부 인터넷 없이 운영', '<i>04</i>대시보드 · API(고객 · 파트너 시스템)는 계정 · 권한별 접속'])]),
        en=('Data goes out. Control stays in.', 'Data boxes leave through a hole in the wall while a person outside is stopped at a locked door',
            [('Customer site · Intelligent Control Panel', 'PLC control · data', ['<i>01</i>Interlocks and final control stay with the site PLC']),
             ('The way out', 'MQTT · HTTPS', ['<i>02</i>TLS encrypted', 'Cloud option can use LTE, separate from plant network', 'The server never controls machines']),
             ('Cloud or your own server', 'DataHub storage · management', ['<i>03</i>On-premise option runs with no internet', '<i>04</i>Dashboard · API (customer · partner) with per-account access'])])),
    'steps': dict(page='manufacturing.html', old=['<div class="opt-stack rv">'], cols='1fr 1fr 1fr', w=880, img=[('steps', 'E/steps-service.png', 40, 960)],
        ko=('제어반부터. 나머지는 필요할 때', '계단 세 칸에 제어반, 화면, 점검하는 사람이 차례로 놓인 그림',
            [('제어반 구축 <em>여기서 시작</em>', '설비를 제어하면서 데이터를 모으는 제어반을 설치합니다.', ['신규 설치·교체', 'PLC·시운전', '1~2대부터']),
             ('데이터 서비스 <em>필요하면 추가</em>', '모은 데이터를 저장하고 화면과 알람으로 보여 드립니다.', ['대시보드', '이상 징후 알람', 'MES 연동(API)']),
             ('유지관리 <em>필요하면 추가</em>', '도입 후에도 설비 상태와 알람 기준을 함께 관리합니다.', ['원격 상태 확인', '정기 점검', '현장 대응'])]),
        en=('Start with the panel. Add the rest when you need it.', 'Three steps with a control panel, a screen and a service engineer',
            [('Panel build <em>Start here</em>', 'We install a panel that controls your machines and collects their data.', ['New or replacement', 'PLC · commissioning', 'From 1–2 machines']),
             ('Data services <em>Add if needed</em>', 'Collected data is stored and shown as dashboards and alarms.', ['Dashboard', 'Early-warning alarms', 'MES link (API)']),
             ('Maintenance <em>Add if needed</em>', 'After installation, we keep managing status and alarm settings with you.', ['Remote checks', 'Regular inspection', 'On-site support'])])),
    'pack': dict(page='smart-factory.html', old=['<div class="pkg-fig"'], cols='1fr 1fr 1fr', w=880, solo=True, img=[('pack', 'E/steps-factory.png', 180, 960)],   # solo: 옆에 있던 연출 사진을 빼고 한 줄로 넓게(그림과 사진이 어울리지 않음)
        ko=('필요한 만큼 단계적으로', '계단 세 칸에 제어반, 서버와 화면, AI를 뜻하는 두뇌가 차례로 놓인 그림',
            [('Basic', '처음 도입하는 기업', ['설비 데이터 수집', '모니터링 · 알람']), ('Standard', 'MES·ERP 연계 기업', ['데이터 표준화', 'DataHub · API', 'MES · ERP 연계']),
             ('AI Advanced', '제조 AI 활용 기업', ['AI 이상감지 <em>실증(PoC) 중</em>', '디지털트윈 연계'])]),
        en=('Grow one step at a time', 'Three steps with a control panel, a server with screens, and a brain for AI',
            [('Basic', 'First smart factory', ['Equipment data', 'Monitoring · alarms']), ('Standard', 'Need MES/ERP links', ['Data standards', 'DataHub · API', 'MES · ERP link']),
             ('AI Advanced', 'Using manufacturing AI', ['AI anomaly detection <em>In pilot (PoC)</em>', 'Digital twin link'])])),
    'ship': dict(page='integrated-control-system.html', old=['<div class="sfig rv">'], cols='1.1fr 1.2fr 1fr', img=[('ship', 'F/hybrid-ship.png', 120, 880)],
        ko=('여러 동력원을 하나의 제어로 — 하이브리드 추진 선박', '반으로 자른 배 안에서 엔진, 모터, 배터리가 제어반 하나에 이어진 그림',
            [('엔진 · 모터', '', ['디젤엔진: 발전 · 추진', '전기모터: 추진', '상황에 맞는 동력원으로 운항']), ('통합제어반', '하나의 제어로 묶음', ['운항 상황에 따라 동력원 전환', '감시 화면: 추진·전력 상태를 한 화면에']), ('배터리', '', ['충전 · 방전'])],
            ('같은 통합 제어 방식으로', [('LNG 연료가스', 'FGSS·BOG 압축기'), ('수소추진선박', '연료전지·수소탱크'), ('산업 플랜트', '생산라인 전체')])),
        en=('Many power sources, one control — hybrid propulsion vessels', 'A ship cut open: engine, motor and battery all wired to one control panel',
            [('Engine · motor', '', ['Diesel engine: power · propulsion', 'Electric motor: propulsion', 'Runs on the right power source']), ('Integrated panel', 'One control for all', ['Switches power source by voyage', 'Monitoring: propulsion and power on one screen']), ('Battery', '', ['Charge · discharge'])],
            ('Same integrated control for', [('LNG fuel gas', 'FGSS · BOG compressor'), ('Hydrogen vessels', 'Fuel cell · H2 tank'), ('Industrial plants', 'Whole lines')]))),
    # ---- 2차 4곳(대표 요청 2026.12.30 「4곳 만들어줘」). 글은 있던 칸 그대로 ----
    'gain': dict(page='manufacturing.html', old=['<div class="aiw">'], cards=['gain-1', 'gain-2', 'gain-3'],
        ko=[('01 · RECORD', '설비 상태가 24시간 기록됩니다', '모터 온도·전류·진동·회전속도를 자동으로 기록합니다.', '모터와 펌프 옆 제어반에서 낮밤 없이 기록지가 이어져 나오는 그림'),
            ('02 · ALARM', '이상 징후를 먼저 알려드립니다', '기준을 벗어나면 알람으로 알려, 고장&nbsp;전에 대응합니다.', '제어반의 빨간 종이 울리고, 작업자가 휴대폰 알림을 보고 공구함을 들고 오는 그림'),
            ('03 · ONE PANEL', '제어반 교체와 데이터 구축을 한 번에', '별도 수집장비 없이 제어반 1면으로 제어와 수집을 함께 합니다.', '제어반 하나가 왼쪽 펌프와 오른쪽 화면을 함께 맡는 그림')],
        en=[('01 · RECORD', 'Equipment condition recorded 24/7', 'Motor temperature, current, vibration and speed are logged automatically.', 'A control panel beside a motor-pump prints a record day and night'),
            ('02 · ALARM', 'Early warning of anomalies', 'Alarms fire when values leave your limits, so you act before a failure.', 'A red bell on the panel rings and a worker with a toolbox checks the alert on a phone'),
            ('03 · ONE PANEL', 'Panel replacement and data in one step', 'One panel handles control and data, with no extra collection hardware.', 'One control panel serving both a pump and a screen')]),
    'dcwhy': dict(page='equipment-data-collection.html', old=['<div class="aiw">'], cards=['dcwhy-1', 'dcwhy-2', 'dcwhy-3'],
        ko=[('01 · ANY SIGNAL', '설비가 달라도 하나로', '수집 방식 5종(Modbus·EtherNet/IP·EtherCAT·하드와이어·Socket)으로 설비마다 다른 신호를 지능형 제어반 하나가 받습니다.', '서로 다른 설비 다섯 대를 제어반 하나가 맡는 그림'),
            ('02 · NO GAPS', '끊겨도 빠지지 않는 기록', '통신이 끊긴 동안의 측정값은 제어반에 보관했다가, 연결이 돌아오면 자동으로 다시 보냅니다.', '다리가 들려 길이 끊긴 동안 데이터 상자가 제어반 쪽에 줄지어 기다리는 그림'),
            ('03 · SECURE', '암호화해서 MES까지', 'MQTT·HTTPS를 TLS로 암호화해 DataHub에 표준 구조로 저장하고, API로 MES·ERP·AI에 전달합니다.', '자물쇠로 잠근 상자가 서버로 가서 가지런히 쌓이고 옆 책상의 화면 세 대로 보는 그림')],
        en=[('01 · ANY SIGNAL', 'Different machines, one panel', 'Five collection methods (Modbus, EtherNet/IP, EtherCAT, hard-wired, Socket) let one Intelligent Control Panel read signals from different machines.', 'Five different machines served by one control panel'),
            ('02 · NO GAPS', 'Records without gaps', 'Readings taken while the link is down are stored in the panel and resent automatically when the connection returns.', 'Data boxes wait in line at the panel while a drawbridge is up'),
            ('03 · SECURE', 'Encrypted all the way to MES', 'MQTT and HTTPS with TLS encryption deliver data to the DataHub in a standard structure, then to MES, ERP and AI through an API.', 'Padlocked boxes travel to a server, are stored in order and reach three screens')]),
    'where': dict(page='manufacturing.html', old=['<div class="opt-where rv">'], pair=['where-1', 'where-2'],
        ko=('또는', [('클라우드형', '동인엔시스 클라우드에 연결', ['서버 없이 바로 시작', '웹·모바일로 확인', '여러 공장 한 화면'], '공장 두 곳의 데이터가 자물쇠 달린 구름으로 모이고 노트북과 휴대폰으로 보는 그림'),
                     ('온프레미스형', '고객사 서버·사내망에 설치', ['외부 인터넷 없이 운영', '보유 서버 활용 가능', '보안 정책이 엄격한 현장'], '공장 안에 제어반, 서버, PC가 함께 있고 바깥 인터넷 선은 뽑혀 있는 그림')]),
        en=('or', [('Cloud', 'Connect to DONG-IN ENSIS cloud', ['No server to install', 'Web and mobile access', 'All plants on one screen'], 'Data from two factories goes to one padlocked cloud and is viewed on a laptop and phone'),
                   ('On-premise', 'Install on your own server', ['No external internet', 'Use your own server', 'Strict security sites'], 'Panel, server and PC stand together inside the factory while the internet cable outside is unplugged')])),
    'road': dict(page='ai-predictive-maintenance.html', old=['<div class="proc-grid rv"'], five=['road-1', 'road-2', 'road-3', 'road-4', 'road-5'], solo=True,   # solo: 단계와 상관없던 송풍기실 연출 사진을 뺀다
        ko=[('STEP 1 · 도입 가능', '데이터 수집', '지능형 제어반으로 운전 데이터 24시간 기록', '펌프 옆에 놓인 제어반'), ('STEP 2 · 도입 가능', '기준값 알람', '기준을 벗어나면 대시보드로 <span style="white-space:nowrap">경고·알람</span>', '기준선을 넘은 눈금 기둥과 빨간 종'),
            ('STEP 3 · 실증 중', 'AI 이상 탐지', '비지도 학습으로 정상 패턴과 다른 이상 찾기', '두뇌와 돋보기가 기록에서 빨간 물결 하나를 찾은 모습'), ('STEP 4 · 실증 중', '엣지 AI 판단', '학습한 결과를 PLC(M262L)로 보내 현장에서 즉시 판단', '모터 옆 PLC(M262L) 위에 놓인 작은 두뇌'),
            ('STEP 5 · 실증 중', '에너지 절감 제어', '최적 운전값을 PLC로 되돌려 전력 5% 이상 절감 목표', '모터 옆에서 점점 작아지는 번개 모양 셋')],
        en=[('STEP 1 · Available', 'Data collection', 'Operating data recorded 24/7 by the Intelligent Control Panel', 'A control panel beside a pump'), ('STEP 2 · Available', 'Threshold alarms', 'Warnings and alarms on the dashboard', 'A gauge past its limit line and a red bell'),
            ('STEP 3 · Pilot', 'AI anomaly detection', 'Unsupervised learning finds departures from normal', 'A brain and a magnifying glass find one red wave in a record'), ('STEP 4 · Pilot', 'Edge AI decisions', 'Trained results sent to the PLC (M262L) for instant decisions on site', 'A small brain on a PLC (M262L) beside a motor'),
            ('STEP 5 · Pilot', 'Energy&#8209;saving control', 'Optimized setpoints back to the PLC, aiming for 5%+ power saving', 'Three lightning bolts getting smaller beside a motor')]),
    # ---- 3차 8곳(대표 요청 2026.12.30 「8곳 모두와 아이콘」). 새로 끼우는 것(before)과 도식을 갈음하는 것(old). 나머지는 아래 INTO ----
    'ups': dict(page='inverter.html', before='<ul class="feat"', after='id="ups"', cards=['ups-1', 'ups-2'], norv=True,
        ko=[('UPS가 없으면', '정전되면 설비가 멈춥니다', 'PLC·제어반·서버가 갑자기 꺼져 설비가 멈추거나 데이터가 사라집니다.', '전깃줄이 끊겨 제어반 화면이 꺼지고 펌프가 멈춘 모습'),
            ('UPS가 있으면', '배터리가 바로 이어받습니다', '정전이나 순간 전압 강하가 생겨도 배터리에 저장한 전기로 일정 시간 전원을 이어 줍니다.', '전깃줄이 끊겨도 UPS 배터리가 제어반과 펌프에 전기를 이어 주는 모습')],
        en=[('Without a UPS', 'An outage stops the equipment', 'PLCs, control panels and servers shut off suddenly, equipment stops or data is lost.', 'The power line is cut, the panel screens are dark and the pump has stopped'),
            ('With a UPS', 'Batteries take over at once', 'In an outage or a voltage dip, the UPS keeps power running for a set time from its batteries.', 'The power line is cut but the UPS batteries keep the panel and the pump running')]),
    'h2': dict(page='hydrogen-control-system.html', old=['<div class="sfig rv" id="h2scope">'], cards=['h2-1', 'h2-2'], head=dict(ko='수소 설비별 제어 범위', en='Hydrogen control scope by facility'),
        ko=[('충전소 설비 제어', '액화수소충전소', [('제어 대상', '펌프, 열매체유 순환 장비'), ('제어', 'VFD · PLC · UPS<br>제어시스템 · 전력제어'), ('감시', '실시간 감시<br>에너지 절감 · 설비 보호 · 안전 관리')], '액화수소충전소의 탱크, 펌프, 순환 장비, 충전기가 제어반 하나에 이어진 그림'),
            ('시스템통합제어', '수소추진선박', [('제어 대상', '연료전지, 수소탱크, 추진모터'), ('제어', '통합 제어반<br>하나의 제어로 묶음'), ('감시', '통합 감시<br>운전 · 전력 데이터 수집')], '반으로 자른 수소추진선 안에서 연료전지, 수소탱크, 추진모터가 제어반 하나에 이어진 그림')],
        en=[('Station control', 'Liquid H2 station', [('Equipment', 'Pumps, thermal oil circulation'), ('Control', 'VFD · PLC · UPS<br>Control and power control'), ('Monitoring', 'Real-time monitoring<br>Energy saving · protection · safety')], 'Tank, pump, circulation unit and dispenser of a liquid hydrogen station wired to one control panel'),
            ('Integrated control', 'Hydrogen vessel', [('Equipment', 'Fuel cell, H2 tank, propulsion motor'), ('Control', 'Integrated panel<br>One control for all'), ('Monitoring', 'Integrated monitoring<br>Operating and power data')], 'A hydrogen vessel cut open: fuel cell, hydrogen tanks and motor wired to one control panel')]),
    # 대표 「그림이 뭔가 맘에 안드니 검토」(2026.12.30): 두 쪽이 다 네 갈래라 차이가 안 보여, 접속 수를 큰 숫자로
    'fan': dict(page='cloudlink.html', old=['<div class="sfig rv" id="clfan">'], cards=['fan-1', 'fan-2'], me=True, head=dict(ko='사내 시스템이 늘어날 때', en='When more in-house systems need the data'),
        ko=[('시스템마다 PLC에 접속', '시스템이 늘면 PLC 접속도 늘어남', [('PLC 접속', '<strong>4개</strong>하나 늘면 5개'), ('연결', 'PLC → 웹 모니터링, 데이터베이스, MES·ERP, 분석 시스템')], '제어반 하나에 굵은 선 네 개가 엉켜 꽂혀 있고, 다섯째 장비를 든 사람이 또 선을 꽂으러 오는 그림'),
            ('클라우드링크 + MQTT 브로커', 'PLC는 한 번만 보냄', [('PLC 접속', '<strong>1개</strong>하나 늘어도 1개'), ('연결', 'PLC(클라우드링크) → 브로커(사내&nbsp;서버) → 웹&nbsp;모니터링, 데이터베이스, MES·ERP, 분석&nbsp;시스템')], '제어반에서 파란 선 하나만 나와 파란 분배 상자로 가고, 상자에서 다섯 장비로 가지런히 나뉘는 그림')],
        en=[('Each system connects to the PLC', 'More systems mean more PLC connections', [('PLC links', '<strong>4</strong>one more system makes 5'), ('Path', 'PLC → web screens, database, MES or ERP, analytics')], 'Four thick cables tangle into one control panel while a worker brings a fifth device to plug in'),
            ('CloudLink with an MQTT broker', 'The PLC sends only once', [('PLC links', '<strong>1</strong>one more system, still 1'), ('Path', 'PLC (CloudLink) → broker (in&#8209;house&nbsp;server) → web screens, database, MES or ERP, analytics')], 'One blue cable leaves the panel for a blue distribution box, which feeds five devices in order')]),
    'platform': dict(page='index.html', before='<div class="pf-two">', stack='platform',
        ko=('PLC와 인버터 등 모양이 다른 기기들 위에 파란 판 하나가 놓이고, 그 위 화면 셋이 운전 상태를 보여 주는 그림',
            [('같은 화면 <em>시연 중</em>', '현장 · 사무실 · 휴대폰'), ('윗단 · 표준 플랫폼', '데이터와 화면을 같은 방식으로'), ('아랫단 · 멀티 벤더 부품', '고객이 원하는 브랜드로')]),
        en=('A PLC, a drive and other devices below, one blue platform on top, and three screens showing operating status',
            [('Same screen <em>in demo</em>', 'On site · office · phone'), ('Top layer · standard platform', 'Data and screens managed the same way'), ('Base layer · multi-vendor', 'The brands you choose')])),
}
# 글은 그대로 두고 그 칸의 도식·아이콘 자리에 그림만 넣는 곳. after: 이 말 뒤에서 찾는다 · grid: 칸 묶음 · more: 도식 안에 있던 글 한 줄
INTO = {
    'base': dict(page='company.html', after='id="foundation"', grid='<div class="aiw">', kind='pt', img=['base-1', 'base-2', 'base-3'],
        ko=['공장에서 제어반을 배선하고 검사하는 작업자들', '수소충전소와 선박 앞에 놓인 제어반', '모터 시험 장치와 배 모형 앞에서 데이터를 보는 연구원들'],
        en=['Workers wiring and testing control panels in a workshop', 'A control panel in front of a hydrogen station and a ship', 'Researchers studying data beside a motor test rig and a ship model']),
    'aiwhy': dict(page='ai-predictive-maintenance.html', after='하는 AI</span>', after_en='that builds the panel</span>', grid='<div class="aiw">', kind='pt', img=['aiwhy-1', 'aiwhy-2', 'aiwhy-3'],
        ko=['모터에 붙인 센서 셋과 제어반 옆으로 데이터 상자가 쌓이는 그림', 'AI를 뜻하는 두뇌가 제어반에 알려 주고, 제어반이 펌프를 움직이는 그림', '서랍 넷 가운데 빨간 불이 켜진 하나만 빼서 바꾸는 작업자'],
        en=['Three sensors on a motor, a control panel, and data boxes stacking up beside it', 'A brain for AI advises the control panel, and the panel runs the pump', 'A technician swaps the one drawer module with a red lamp while the others stay in'],
        more=dict(ko=['모터의 온도·진동·전류 → 제어반 PLC → 운전&nbsp;데이터 24시간&nbsp;기록', 'AI 분석(최적 운전값 찾기) → 현장 PLC → 설비·모터 → 데이터는 다시&nbsp;AI로', 'VFD 네 대 중 한 대에 고장 징후 → 해당 모듈만 교체, 나머지는 계속&nbsp;운전'],
                  en=['Motor temperature, vibration, current → panel PLC → data logged 24/7', 'AI analytics (optimal setpoints) → site PLC → equipment → data back to&nbsp;AI', 'Fault sign on one of four VFDs → swap this module only, the rest keep&nbsp;running'])),
    'motion': dict(page='plc-schneider-motion.html', after='Line-up</div>', grid='<div class="mo-line rv">', kind='mo', img=['motion-1', 'motion-2', 'motion-3'],
        ko=['서보 모터 하나로 상자를 앞뒤로 옮기는 작은 기계', '서보 모터 네 개가 함께 움직이는 기계', '로봇 세 대가 상자를 집는 긴 고속 라인'], en=['', '', '']),
    'send': dict(page='cloudlink.html', after='Transport</div>', grid='<div class="cl-two rv">', kind='cl', img=['send-1', 'send-2'],
        ko=['제어반 옆 안테나가 방송하듯 보내고 라디오 세 대가 함께 받는 그림', '창구에서 자물쇠 달린 봉투 하나를 내고 접수증을 받는 그림'],
        en=['A mast beside the panel broadcasts and three radios receive it together', 'One locked envelope handed over at a counter, with a receipt given back']),
    'proc': dict(page='index.html', after='Process</div>', grid='<div class="proc-grid', kind='proc', img=['proc-1', 'proc-2', 'proc-3', 'proc-4'],
        ko=['태블릿을 들고 펌프를 살펴보는 기술자', '제어반 안을 배선하는 기술자', '서버와 운전 현황 화면이 나란히 놓인 모습', '제어반 단추를 눌러 펌프를 돌려 보는 기술자'],
        en=['An engineer with a tablet inspects a pump', 'A technician wires a control panel', 'A server beside a screen showing the operating status', 'An engineer starts the pump from the control panel']),
}
INTO['dcproc'] = dict(INTO['proc'], page='equipment-data-collection.html')
# 옛 도식 안에 있던 글(기존 장비 3종, 암호화, 외부 연결 없음 등)은 설명 아래 한 줄로 남긴다
MORE = {
    'gain': dict(ko=['모터 → 지능형 제어반 → 운전 기록(0~24시 자동)', '진동·온도·전류가 기준값을 넘으면 → 담당자&nbsp;휴대폰에 경고', '기존 제어반 + 수집장비 + 게이트웨이(장비 3종·배선&nbsp;따로) → 지능형 제어반 1면'],
                 en=['Motor → smart panel → run log, 0 to 24 h', 'Vibration, temp or current over the limit → alert on your phone', 'Control panel + data logger + gateway (3 devices, separate wiring) → one smart panel']),
    'dcwhy': dict(ko=['설비마다 다른 신호 → 지능형 제어반 하나로 모두 받음', '통신 끊김 → 제어반에 보관 → 복구되면 재전송', '지능형 제어반 → DataHub(표준화·저장) → MES·ERP, 대시보드·AI'],
                  en=['Different signals → one panel reads them all', 'Link lost → kept in the panel → resent on recovery', 'Intelligent panel → DataHub (stored) → MES&nbsp;·&nbsp;ERP, dashboard&nbsp;·&nbsp;AI']),
    'where': dict(ko=['공장 A·B → 암호화 → 클라우드 → 웹·모바일', '고객사 사내망 안에서 제어반 → 사내 서버 → 사내 PC, 외부&nbsp;연결&nbsp;없음'],
                  en=['Plants A and B → encrypted → cloud → web · mobile', 'Inside the customer network: panel → server → office PC, no internet']),
}
STACK = (110, 910)   # 메인 층 그림을 위아래로 자르는 자리
CARDS = {'problem-1': 'A/night-stop.png', 'problem-2': 'A/expert-leaves.png', 'problem-3': 'A/hot-motor.png', 'ways-1': 'B/ask-each.png', 'ways-2': 'B/messenger.png', 'ways-3': 'B/speak-once.png',
         'know-1': 'C/outside-only.png', 'know-2': 'C/hears-it.png', 'know-3': 'C/orders-and-records.png',
         'gain-1': 'H/record-day-night.png', 'gain-2': 'H/warn-first.png', 'gain-3': 'H/one-panel-two-jobs.png', 'dcwhy-1': 'I/five-into-one.png', 'dcwhy-2': 'I/drawbridge.png', 'dcwhy-3': 'I/locked-parcels.png', 'where-1': 'J/cloud.png', 'where-2': 'J/own-server.png',
         'road-1': 'K/k1-collect.png', 'road-2': 'K/k2-alarm.png', 'road-3': 'K/k3-ai-find.png', 'road-4': 'K/k4-edge.png', 'road-5': 'K/k5-saving.png',
         'ups-1': 'L/ups-without.png', 'ups-2': 'L/ups-with.png', 'h2-1': 'M/h2-station.png', 'h2-2': 'M/h2-ship.png', 'base-1': 'O/base-factory.png', 'base-2': 'O/base-field.png', 'base-3': 'O/base-lab.png',
         'aiwhy-1': 'P/ai-source.png', 'aiwhy-2': 'P/ai-decides.png', 'aiwhy-3': 'P/ai-drawer.png', 'motion-1': 'Q/motion-1.png', 'motion-2': 'Q/motion-2.png', 'motion-3': 'Q/motion-3.png',
         'fan-1': 'U/fan-direct.png', 'fan-2': 'U/fan-hub.png',
         'send-1': 'R/send-broadcast.png', 'send-2': 'R/send-counter.png', 'proc-1': 'S/s1-survey.png', 'proc-2': 'S/s2-build.png', 'proc-3': 'S/s3-server.png', 'proc-4': 'S/s4-start.png'}
CSS = CSS.replace('</style>', '.ex3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin:40px 0 0;padding:0;list-style:none}.ex3 li{background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden}.ex3 li.me{outline:2px solid #1857A5;outline-offset:-1px}'
    '.ex3 img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;background:#EEF2F7}.ex3 div{padding:18px 22px 22px}.ex3 b{display:block;margin:0 0 4px;font-size:15px;font-weight:700;color:#1857A5}.ex3 h3{margin:0;font-size:20px;font-weight:800;line-height:1.4;letter-spacing:-.02em;color:#0A2A55}'
    '.ex3 p{margin:8px 0 0;font-size:16px;line-height:1.6;color:var(--ink)}.ex3-n{margin:12px 0 0;font-size:13px;color:var(--sub)}'
    # 항목 줄: 세 카드의 같은 항목이 같은 높이에 오게 한다(subgrid, 모르는 브라우저에서는 그냥 차례로 놓인다)
    '.ex3 .r{padding:11px 22px;border-top:1px solid var(--line);font-size:15.5px;line-height:1.55;color:var(--ink)}.ex3 .r i{display:block;font-style:normal;font-size:13.5px;font-weight:700;color:#1857A5}.ex3 .r:last-child{padding-bottom:20px}'
    '@supports (grid-template-rows:subgrid){@media (min-width:901px){.ex3.rw{row-gap:0}.ex3.rw li{display:grid;grid-row:span 7;grid-template-rows:subgrid;row-gap:0}}}'
    '@media (max-width:900px){.ex3{grid-template-columns:1fr;gap:14px;margin-top:28px}.ex3 div{padding:14px 18px 16px}.ex3 h3{font-size:18px}.ex3 p{margin-top:6px;font-size:15px}.ex3 .r{display:grid;grid-template-columns:92px 1fr;gap:0 12px;padding:9px 18px;font-size:15px}.ex3 .r i{padding-top:1px;text-wrap:balance}.ex3 .r:last-child{padding-bottom:16px}}'
    '@media (min-width:641px) and (max-width:900px){.ex3:not(.rw) li{display:grid;grid-template-columns:42% 1fr;align-items:center}.ex3.rw li{display:grid;grid-template-columns:42% 1fr;background:linear-gradient(90deg,#EEF2F7 42%,#fff 42%)}.ex3.rw img{grid-row:1/8;align-self:center}.ex3.rw li>div{grid-column:2}}'
    # 그림 1장 아래 원래 설명을 항목까지 붙일 때
    '.exf.rx .exf-c{padding:24px 0 26px}.exf.rx .exf-c div{text-align:left}.exf.rx dd{color:var(--ink)}.exf.rx dd.s{color:var(--sub)}.exf.rx ul{margin:10px 0 0;padding:0;list-style:none}.exf.rx li{position:relative;margin:6px 0 0;padding-left:24px;font-size:15.5px;line-height:1.55}'
    '.exf.rx li:before{content:"";position:absolute;left:5px;top:.32em;width:5px;height:10px;border:solid #1857A5;border-width:0 2px 2px 0;transform:rotate(45deg)}.exf.rx li.n{padding-left:34px}.exf.rx li.n:before{display:none}.exf.rx li i{position:absolute;left:0;top:.22em;font-style:normal;font-size:12px;line-height:1.5;font-weight:700;color:#1857A5;border:1px solid #1857A5;border-radius:4px;padding:0 4px}'
    '.exf.rx li em{display:inline-block;font-style:normal;font-size:12.5px;font-weight:700;color:#0A2A55;border:1px solid #1857A5;border-radius:4px;padding:0 6px;margin-left:2px}'
    '.exf-m{display:grid;grid-template-columns:auto 1fr 1fr 1fr;gap:6px 24px;align-items:baseline;max-width:940px;margin:0 auto;padding:18px 22px 24px;border-top:1px solid var(--line);font-size:15px;line-height:1.55}.exf-m b{color:#0A2A55}.exf-m span b{display:block;color:#1857A5}'
    '@media (max-width:640px){.exf.rx .exf-c{grid-template-columns:1fr!important;padding:4px 0 8px}.exf.rx .exf-c div{padding:16px 18px}.exf.rx .exf-c div+div{border-left:0;border-top:1px solid var(--line)}.exf.rx dt{font-size:16.5px}.exf.rx dd,.exf.rx li{font-size:15px}.exf-m{grid-template-columns:1fr;padding:16px 18px}.exf-m span b{display:inline;margin-right:8px}}'
    '.ex3 p.o,.ex2 p.o{margin:14px 0 0;padding-top:12px;border-top:1px solid var(--line);font-size:14.5px;line-height:1.6;color:var(--sub)}@media (min-width:901px){.ex3.fx li,.ex3.fx div{display:flex;flex-direction:column}.ex3.fx div{flex:1}.ex3.fx p:not(.o){margin-bottom:14px}.ex3.fx p.o{margin-top:auto;min-height:59px}}'
    # 둘 중 하나 고르기(클라우드형 / 온프레미스형)
    '.ex2 .opt-w{display:block;padding:0;border-radius:10px;overflow:hidden}.ex2 img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;background:#EEF2F7}.ex2 .t{padding:20px 24px 24px}.ex2 .opt-wt{font-size:15px}.ex2 .opt-w h4{font-size:20px;font-weight:800;color:#0A2A55}.ex2 .opt-chips span{font-size:14px}'
    '@media (min-width:641px) and (max-width:900px){.ex2 .opt-w{display:grid;grid-template-columns:46% 1fr;align-items:center;background:linear-gradient(90deg,#EEF2F7 46%,#fff 46%)}.ex3.fx li{background:linear-gradient(90deg,#EEF2F7 42%,#fff 42%)}}'
    # 다섯 단계: PC는 그림 아래 글, 태블릿·휴대폰은 그림 왼쪽·글 오른쪽으로 차례로
    '.ex5.proc-grid{grid-template-columns:repeat(5,minmax(0,1fr));margin-top:36px}.ex5 .proc-item{padding:0}.ex5 img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;background:#EEF2F7}.ex5 .t{padding:18px 18px 24px}.ex5 .t .w{color:#1857A5}.ex5 .t h4{font-weight:800;color:#0A2A55}.ex5 .t p{font-size:15px;line-height:1.6;color:var(--ink)}'
    '@media (max-width:900px){.ex5.proc-grid{grid-template-columns:1fr!important}.ex5 .proc-item{display:grid;grid-template-columns:38% 1fr;align-items:center;background:linear-gradient(90deg,#EEF2F7 38%,#fff 38%);border-left:0;border-top:1px solid var(--line)}.ex5 .proc-item:first-child{border-top:0}.ex5 .t{padding:14px 16px}.ex5 .t h4{margin:3px 0 4px;font-size:17px}}'
    # 3차: 두 장 나란히(.du) · 층 그림(.exk) · 글은 두고 그림만 넣은 칸(.px, .ph) · 네 단계(.ex4)
    '.ex3.du{grid-template-columns:1fr 1fr;margin-top:30px}@media (min-width:641px){.ex3.du li{display:flex;flex-direction:column;background:#fff}.ex3.du li>div{grid-column:auto}.ex3.du .r{display:grid;grid-template-columns:92px 1fr;gap:0 12px}}@media (max-width:640px){.ex3.du{grid-template-columns:1fr}}.ex-h{margin:44px 0 -8px;font-size:22px;font-weight:800;letter-spacing:-.02em;color:#0A2A55}'
    '.ex3 .r strong{margin-right:10px;font-size:26px;font-weight:800;line-height:1.2;letter-spacing:-.02em;color:#5B6B7F;vertical-align:-2px}.ex3 .me .r strong{color:#1857A5}'
    '.exk{display:grid;grid-template-columns:minmax(0,1fr) 300px;margin:36px 0 0;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden}.exk img{display:block;width:100%;height:100%;object-fit:cover;background:#EEF2F7}.exk ol{list-style:none;margin:0;padding:0;display:grid;grid-template-rows:43fr 20fr 37fr}'
    '.exk li{display:flex;flex-direction:column;justify-content:center;padding:0 24px;border-top:1px solid var(--line)}.exk li:first-child{border-top:0}.exk b{font-size:18px;font-weight:800;line-height:1.4;color:#1857A5}.exk span{margin-top:3px;font-size:15.5px;line-height:1.5;color:var(--ink)}.exk em{display:inline-block;font-style:normal;font-size:12.5px;font-weight:700;color:#0A2A55;border:1px solid #1857A5;border-radius:4px;padding:0 6px;margin-left:2px;vertical-align:1px}'
    '.exk .u{background:#1857A5}.exk .u b,.exk .u span{color:#fff}.exk+.ex3-n+.pf-two{margin-top:20px}@media (max-width:900px){.exk{grid-template-columns:1fr;margin-top:26px}.exk ol{display:block}.exk li{padding:12px 18px}.exk b{font-size:16.5px}.exk span{font-size:15px}}'
    '.pt-fig.ph{padding:0;background:#EEF2F7}.pt-fig.ph img,.px>img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;background:#EEF2F7}.pt-body p.o{margin:-6px 0 16px;padding-top:12px;border-top:1px solid var(--line);font-size:14.5px;line-height:1.6;color:var(--sub)}'
    '.mo-card.px,.cl-two article.px{padding:0;overflow:hidden}.mo-card .t{padding:22px 24px 24px}.cl-two .t{padding:22px 28px 26px}.ex5.ex4.proc-grid{grid-template-columns:repeat(4,minmax(0,1fr))}'
    '@media (min-width:641px) and (max-width:1000px){.pt-card:has(.ph){display:grid;grid-template-columns:42% 1fr;align-items:center;background:linear-gradient(90deg,#EEF2F7 42%,#fff 42%)}.pt-fig.ph{border-bottom:0}}'
    '@media (min-width:641px) and (max-width:900px){.mo-card.px{display:grid;grid-template-columns:42% 1fr;align-items:center;background:linear-gradient(90deg,#EEF2F7 42%,#fff 42%)}}@media (max-width:640px){.cl-two .t,.mo-card .t{padding:16px 18px 20px}}</style>')


def col(name, text, items=None):
    """그림 아래 한 칸: 이름, 설명, (있으면) 항목들"""
    if items is None: return f'<div><dt>{name}</dt><dd>{text}</dd></div>'
    li = ''.join(f'<li{" class=" + chr(34) + "n" + chr(34) if x.startswith("<i>") else ""}>{x}</li>' for x in items)
    return f'<div><dt>{name}</dt>' + (f'<dd class="s">{text}</dd>' if text else '') + f'<dd><ul>{li}</ul></dd></div>'


def figure(name, lang, f=None):
    f = f or FIGS[name]; t = f[lang]; pre = '../' if lang == 'en' else ''
    def im(i, alt):
        n, _, a, b = f['img'][i]
        return f'<div class="exf-i"><img src="{pre}img/explain/{n}.webp?v={v(n)}" alt="{alt}" width="1536" height="{b - a}" loading="lazy"></div>'
    if f['cols']:
        body = im(0, t[1]) + f'<dl class="exf-c" style="grid-template-columns:{f["cols"]}">' + ''.join(col(*x) for x in t[2]) + '</dl>'
        if len(t) > 3: body += f'<div class="exf-m"><b>{t[3][0]}</b>' + ''.join(f'<span><b>{a}</b>{b}</span>' for a, b in t[3][1]) + '</div>'
    else:
        body = ''.join(f'<dl class="exf-r"><dt>{a}</dt><dd>{b}</dd></dl>' + im(i, t[3][i]) for i, (a, b) in enumerate(t[2]))
    if f.get('w'): body = body.replace('<img ', f'<img style="max-width:{f["w"]}px" ', 1).replace('style="grid', f'style="max-width:{f["w"]}px;grid', 1)   # 키가 큰 그림은 폭을 줄인다
    return f'<figure class="exf{" rx" if f["cols"] and len(t[2][0]) > 2 else ""} rv" id="easy-{name}"><p class="exf-h">{t[0]}</p>{body}<figcaption class="exf-n">{NOTE[lang]}</figcaption></figure>'


def three(name, lang):
    f = SWAPS[name]; pre = '../' if lang == 'en' else ''; out = ''; rows = isinstance(f[lang][0][2], list)
    for i, (tag, h, p, alt) in enumerate(f[lang]):
        out += (f'<li{" class=" + chr(34) + "me" + chr(34) if f.get("me") and i == len(f["cards"]) - 1 else ""}><img src="{pre}img/explain/{f["cards"][i]}.webp?v={v(f["cards"][i])}" alt="{alt}" width="960" height="640" loading="lazy"><div><b>{tag}</b><h3>{h}</h3>'
                + ('</div>' + ''.join(f'<div class="r"><i>{a}</i><span>{b}</span></div>' for a, b in p) if rows else f'<p>{p}</p>' + (f'<p class="o">{MORE[name][lang][i]}</p>' if name in MORE else '') + '</div>') + '</li>')
    k = (' rw' if rows else ' fx' if name in MORE else '') + (' du' if len(f['cards']) == 2 else ''); rv = '' if f.get('norv') else ' rv'
    head = f'<p class="ex-h{rv}">{f["head"][lang]}</p>' if f.get('head') else ''
    return f'{head}<ul class="ex3{k}{rv}" id="easy-{name}">{out}</ul><p class="ex3-n{rv}">{NOTE[lang]}</p>'


def stack(name, lang):
    """층 그림 하나와 오른쪽 세 층 이름(위에서부터)"""
    f = SWAPS[name]; pre = '../' if lang == 'en' else ''; alt, rows = f[lang]
    return (f'<figure class="exk rv" id="easy-{name}"><img src="{pre}img/explain/{f["stack"]}.webp?v={v(f["stack"])}" alt="{alt}" width="1536" height="800" loading="lazy"><ol>'
            + ''.join(f'<li{" class=" + chr(34) + "u" + chr(34) if i == 1 else ""}><b>{a}</b><span>{b}</span></li>' for i, (a, b) in enumerate(rows)) + f'</ol></figure><p class="ex3-n rv">{NOTE[lang]}</p>')


def into(name, lang, s):
    """INTO: 칸 안의 글은 그대로 두고 도식·아이콘 자리만 그림으로 바꾼다(여러 번 돌려도 같다)"""
    f = INTO[name]; pre = '../' if lang == 'en' else ''; a = s.index(f['after_en'] if lang == 'en' and 'after_en' in f else f['after'])
    a, b = cut(s, f['grid'], a); g = s[a:b]; n = 0; small = f['kind'] == 'proc'
    def im():
        nonlocal n; n += 1
        return f'<img src="{pre}img/explain/{f["img"][n - 1]}.webp?v={v(f["img"][n - 1])}" alt="{f[lang][n - 1]}" width="{640 if small else 960}" height="{427 if small else 640}" loading="lazy">'
    if f['kind'] == 'pt':
        at = 0
        while '<div class="pt-fig' in g[at:]:
            i, j = cut(g, '<div class="pt-fig', at); h = f'<div class="pt-fig ph">{im()}</div>'; g = g[:i] + h + g[j:]; at = i + len(h)
        if 'more' in f:
            it = iter(f['more'][lang]); g = re.sub(r'(<p class="pt-one">.*?</p>)(?:<p class="o">.*?</p>)?', lambda m: f'{m.group(1)}<p class="o">{next(it)}</p>', g, flags=re.S)
    else:
        tag, cls, body = dict(mo=('div', 'mo-card', r'<small>.*?</ul>'), cl=('article', '', r'<h3>.*?</p>'), proc=('div', 'proc-item', r'<div class="w">.*?</div><h4>.*?</h4><p>.*?</p>'))[f['kind']]
        new = f'<{tag} class="{(cls + " px").strip() if not small else cls}">'; old = f'<{tag} class="{cls}">' if cls else f'<{tag}>'
        g = re.sub(rf'(?:{new}<img[^>]*><div class="t">({body})</div>|{old}(?:<div class="cic"[^>]*><svg.*?</svg></div>)?({body}))</{tag}>', lambda m: f'{new}{im()}<div class="t">{m.group(1) or m.group(2)}</div></{tag}>', g, flags=re.S)
        if small: g = re.sub(r'^<div class="proc-grid(?: ex5 ex4)? rv"', '<div class="proc-grid ex5 ex4 rv"', g)
    assert n == len(f['img']), (name, lang, n)
    mark = f'<!--EXI:{name}-->'; note = f'<!--EXN--><p class="ex3-n rv">{NOTE[lang]}</p><!--/EXN-->'
    tail = re.sub(r'^<!--EXN-->.*?<!--/EXN-->', '', s[b:], flags=re.S); head = s[:a]
    return head + ('' if head.endswith(mark) else mark) + g + note + tail


def pair(name, lang):
    f = SWAPS[name]; pre = '../' if lang == 'en' else ''; word, two = f[lang]
    box = [f'<div class="opt-w"><img src="{pre}img/explain/{f["pair"][i]}.webp?v={v(f["pair"][i])}" alt="{alt}" width="960" height="640" loading="lazy"><div class="t"><span class="opt-wt">{tag}</span><h4>{h}</h4><div class="opt-chips">'
           + ''.join(f'<span>{x}</span>' for x in chips) + f'</div><p class="o">{MORE[name][lang][i]}</p></div></div>' for i, (tag, h, chips, alt) in enumerate(two)]
    return f'<div class="opt-where ex2 rv" id="easy-{name}">{box[0]}<div class="opt-or">{word}</div>{box[1]}</div><p class="ex3-n rv">{NOTE[lang]}</p>'


def five(name, lang):
    f = SWAPS[name]; pre = '../' if lang == 'en' else ''
    return f'<div class="proc-grid ex5 rv" id="easy-{name}">' + ''.join(
        f'<div class="proc-item"><img src="{pre}img/explain/{f["five"][i]}.webp?v={v(f["five"][i])}" alt="{alt}" width="640" height="427" loading="lazy"><div class="t"><div class="w">{w}</div><h4>{h}</h4><p>{p}</p></div></div>'
        for i, (w, h, p, alt) in enumerate(f[lang])) + f'</div><p class="ex3-n rv">{NOTE[lang]}</p>'


def draw(name, lang):
    f = SWAPS[name]
    return three(name, lang) if 'cards' in f else pair(name, lang) if 'pair' in f else five(name, lang) if 'five' in f else stack(name, lang) if 'stack' in f else figure(name, lang, f)


def cut(s, start, frm=0):
    """start로 여는 태그부터 짝이 맞는 닫는 태그까지의 자리"""
    i = s.index(start, frm); tag = re.match(r'<(\w+)', start).group(1); d = 0
    for m in re.finditer(rf'<(/?){tag}\b[^>]*>', s[i:]):
        d += -1 if m.group(1) else 1
        if not d: return i, i + m.end()
    raise ValueError(start)


def apply(pages=None):
    todo = {}
    for name, f in list(FIGS.items()) + list(SWAPS.items()) + list(INTO.items()): todo.setdefault(f['page'], []).append(name)
    for page, names in todo.items():
        if pages and page not in pages: continue
        for lang, p in (('ko', page), ('en', 'en/' + page)):
            q = os.path.join(ROOT, p)
            if not os.path.exists(q): continue   # 모션 제어는 국문만 있다
            s = open(q, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
            s = re.sub(r'<style>\.exf\{.*?</style>', '', s, flags=re.S)
            for name in names:
                if name in FIGS:
                    f = FIGS[name]; h = f'<!--EXF-->{figure(name, lang)}<!--/EXF-->'; s, n = re.subn(r'<!--EXF-->.*?<!--/EXF-->', lambda m: h, s, flags=re.S)
                    if not n:
                        i = s.index(f['before'], s.index(f'<div class="kicker">{f["kicker"]}</div>'))
                        s = s[:i] + (f'  <div class="wrap">{h}</div>{nl}' if f['before'] == '</section>' else f'{h}{nl}    ') + s[i:]
                elif name in INTO: s = into(name, lang, s)
                else:
                    f = SWAPS[name]; h = f'<!--EXS:{name}-->{draw(name, lang)}<!--/EXS-->'
                    s, n = re.subn(rf'<!--EXS:{name}-->.*?<!--/EXS-->', lambda m: h, s, flags=re.S)
                    if not n:
                        frm = s.index(f['after']) if f.get('after') else 0; a = s.index(f['before'], frm) if f.get('before') else cut(s, f['old'][0], frm)[0]
                        for o in f.get('old', []):
                            i, j = cut(s, o, frm)
                            while s[j:j + 1] in ' \r\n' and s[j:j + 1]: j += 1
                            s = s[:i] + s[j:]
                        s = s[:a] + h + nl + '    ' + s[a:]
                    if f.get('solo'):
                        i = s.index(f'<!--EXS:{name}-->'); a, b = s.rfind('<section', 0, i), s.index('</section>', i)
                        s = s[:a] + re.sub(r'\s*<figure class="prod-img rv"[^>]*>.*?</figure>', '', s[a:b], flags=re.S).replace('class="wrap prod-grid"', 'class="wrap"') + s[b:]
            i = re.search(r'<!--EX[FSI][^>]*-->', s).end(); s = s[:i] + CSS + s[i:]
            open(q, 'w', encoding='utf-8', newline='').write(s); print('이해 그림', ' '.join(names), p)


def tight(pic, size=(960, 640)):
    """카드 그림: 가운데 물건을 크게 보이게 3:2로 잘라 960×640으로(가장자리 여백 5%)"""
    from PIL import Image
    import numpy as np
    x = np.asarray(pic).astype(int); m = np.abs(x - [238, 242, 247]).max(2) > 26; W, H = pic.size
    xs = np.where(m.mean(0) > .012)[0]; ys = np.where(m.mean(1) > .012)[0]; l, r, t, b = xs[0], xs[-1], ys[0], ys[-1]
    w = min(W, max(1060, (r - l) * 1.13, (b - t) * 1.2 * 1.5)); h = w / 1.5
    cx = min(max((l + r) / 2, w / 2), W - w / 2); cy = min(max((t + b) / 2 - h * .02, h / 2), H - h / 2)
    return pic.crop((round(cx - w / 2), round(cy - h / 2), round(cx + w / 2), round(cy + h / 2))).resize(size, Image.LANCZOS)


def images(src):
    """바탕색을 #EEF2F7로 맞추고 위아래 빈 곳을 잘라 webp로 저장"""
    from PIL import Image
    import numpy as np
    os.makedirs(os.path.join(ROOT, 'img', 'explain'), exist_ok=True)
    old = '--old' in sys.argv   # 2026.12.30부터 원본 폴더가 둘: 상세페이지_이해그림_1229(FIGS, --old) · 그림교체후보_1230(SWAPS)
    for f in (FIGS.values() if old else [dict(img=[(n, p, 0, 1024)]) for n, p in CARDS.items()] + [x for x in SWAPS.values() if 'img' in x] + [dict(img=[('platform', 'N/platform.png', *STACK)])]):
        for n, file, a, b in f['img']:
            if '--only' in sys.argv and not n.startswith(tuple(sys.argv[sys.argv.index('--only') + 1].split(','))): continue
            if n in DONE: continue
            fix = os.path.join(src, '고침', n + '.png')   # 원본을 고친 판이 있으면 그것을 쓴다(손잡이 옮기기: 그림교체후보_1230/move_handle.py)
            x = np.asarray(Image.open(fix if os.path.exists(fix) else os.path.join(src, file)).convert('RGB')).astype(float)
            bg = np.median(np.concatenate([x[:60].reshape(-1, 3), x[-40:].reshape(-1, 3)]), 0)
            g = np.array([238, 242, 247]) / bg; w = np.clip((x[..., 2] - x[..., 0]) / max(bg[2] - bg[0], 1), 0, 1)[..., None]   # 흰 물건은 색을 틀지 않고 밝기만 올린다
            x = np.clip(x * (w * g + (1 - w) * g.mean()), 0, 255)
            # 양옆 끝을 칸 바탕색(#EEF2F7)과 똑같이 맞춘다 — 넓은 화면에서 그림 옆에 줄이 안 보이게
            t = np.array([238, 242, 247.]); W = x.shape[1]; r = np.clip(1 - np.arange(W) / 220, 0, 1) ** 1.5
            for side in (r, r[::-1]):
                e = np.median(x[:, :5] if side is r else x[:, -5:], 1); k = np.ones(61) / 61
                e = np.stack([np.convolve(np.pad(e[:, c], 30, 'edge'), k, 'valid') for c in range(3)], 1)
                x = np.clip(x * (1 + (t / e - 1)[:, None] * side[None, :, None]), 0, 255)
            o = os.path.join(ROOT, 'img', 'explain', n + '.webp'); pic = Image.fromarray(x[a:b].round().astype('uint8')); (tight(pic, (640, 427)) if n.startswith(('road', 'proc')) else pic.resize((960, 640), Image.LANCZOS) if n.startswith('fan') else tight(pic) if n in CARDS else pic).save(o, quality=84, method=6); print(n, bg.round(), os.path.getsize(o) // 1024, 'KB')


if __name__ == '__main__':
    # --only 이름,이름: 그 이름으로 시작하는 그림만 다시 만든다
    if '--img' in sys.argv: images(sys.argv[sys.argv.index('--img') + 1])
    apply()
