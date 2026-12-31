"""질문에 바로 답하는 페이지 3개 만들기 (국문·영문)

쓰는 법: python3 _src/seo/build_answer_pages.py
- 대표 요청(2026.12.31): SEO·AEO·GEO 95점 목표. 전용 페이지가 없던 질문만 만든다.
  smart-control-panel.html = 「지능형 제어반이란」 / plc-mqtt.html = 「PLC 데이터를 MQTT로 서버에 보내는 방법」 / ups-replacement.html = 「UPS 교체」·「이튼 UPS」
- 내용은 홈페이지에 이미 있는 사실만 쓴다. AI 이상 탐지는 「실증 중」, 이튼·APC UPS는 「취급」(공식 파트너 아님), 「UPS 수리」는 쓰지 않는다.
  M262 적용 사례의 고객사 이름은 적지 않는다. M262 밖의 지원 PLC 기종도 적지 않는다.
- 첫 문단은 질문의 답부터 쓰고, 뜻을 설명하는 문장에 회사 이름을 넣는다(AI가 문장을 가져갈 때 이름이 함께 나오게).
- 검색어 나누기(2026.12.31): 「지능형 제어반」 1순위는 메인(index.html)이 맡고, smart-control-panel.html은 「지능형 제어반이란」(뜻을 묻는 검색)을 맡는다.
  그래서 이 페이지로 오는 링크 글자는 「지능형 제어반이란?」으로, 이 페이지에서 메인 제품 칸으로 가는 링크 글자는 「동인엔시스 지능형 제어반」으로 쓴다.
- 머리말·메뉴·문의 양식·바닥글은 build_data_collection.py의 shell()이 만든다. 메뉴에는 넣지 않고 관련 페이지에서 연결한다.
"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'diagrams'))
from build_data_collection import shell, ROOT

DAY = '2026-12-31'
BASE = 'https://donginensis.com/'
# Tabler 아이콘(MIT)
IC = json.load(open(os.path.join(HERE, 'answer_icons.json'), encoding='utf-8'))
E, G = 'img/explain/', 'img/guide/'
NOTE = {'ko': '이해를 돕기 위한 그림입니다.', 'en': 'Illustration for explanation.'}
SHOT = {'ko': '이해를 돕기 위한 연출 이미지', 'en': 'Staged images for illustration'}

PAGES = {}

# ───────────────────────── 1. 지능형 제어반이란
PAGES['smart-control-panel.html'] = dict(
    og='img/panel/og_panel.jpg',
    ko=dict(
        title='지능형 제어반이란? 일반 제어반과 다른 점 | 동인엔시스',
        desc='지능형 제어반이란? 동인엔시스의 지능형 제어반은 PLC로 모터·펌프를 제어하면서 운전 데이터까지 모아 서버나 클라우드로 보내는 제어반입니다. 일반 제어반과 다른 점을 그림으로 설명합니다.',
        keywords='지능형 제어반이란, 지능형 제어반, 스마트 제어반, 일반 제어반, 제어반 데이터 수집, PLC 제어반, 설비 모니터링, 예지보전, 부산, 동인엔시스',
        name='지능형 제어반', crumb='지능형 제어반이란', kick='Intelligent Control Panel', h1='지능형 제어반이란?<br><span class="rl">움직이고, 기록합니다.</span>',
        key=('동인엔시스의 지능형 제어반은 PLC로 설비를 제어하면서 운전 데이터까지 모아 보냅니다.', '설비가 멈춘 뒤에도 멈추기 전을 볼 수 있습니다.'),
        cta='우리 설비에 맞는지 묻기 →', opt='지능형 제어반', ft='지능형 제어반<br><span class="b">문의</span>',
        fl='어떤 설비를 제어하는지, 지금 무엇이 불편한지 알려 주세요. 지능형 제어반이 맞는지, 일반 제어반으로 충분한지 함께 봅니다.',
        secs=[
            ('What', '지능형 제어반은<br><span class="b">무엇을 하나요</span>',
             '<b>동인엔시스의 지능형 제어반은 PLC로 모터·펌프 같은 설비를 제어하면서, 온도·전류·진동 같은 운전 데이터까지 직접 모아 서버나 클라우드로 보내는 제어반입니다.</b> 설비를 제어하는 PLC가 데이터도 보내므로 수집 게이트웨이나 산업용 PC를 따로 두지 않습니다. 측정값이 기준을 벗어나면 담당자에게 알려 줍니다.',
             [('fig', E + 'panel.webp', '센서는 눈, 제어반은 두뇌, 모터와 펌프는 근육에 빗댄 그림', [('눈 · 센서', '온도·전류·진동을 잽니다'), ('두뇌 · 제어반', 'PLC가 판단하고 기록합니다'), ('근육 · 모터와 펌프', '지시대로 움직입니다')])]),
            ('Difference', '일반 제어반과<br><span class="b">무엇이 다른가요</span>',
             '일반 제어반도 PLC로 운전 순서를 정하고 위험할 때 설비를 멈춥니다. 구성에 따라 기록도 합니다. 뒤떨어진 제품이 아닙니다. 지능형 제어반은 <b>기록하고, 보내고, 알리는 일</b>까지 처음부터 함께 갖춘 제어반입니다.',
             [('fig', E + 'record.webp', '왼쪽은 작업자가 펌프를 돌며 점검표에 적는 모습, 오른쪽은 제어반이 자동으로 기록해 자리에서 보는 모습', [('사람이 적는 현장', '돌아다니며 점검표에 적습니다'), ('지능형 제어반을 둔 현장', '제어하면서 스스로 기록하고, 자리에서 봅니다')]),
              ('icons', [('database', '기록', '운전 값과 상태를 24시간 남깁니다'), ('device-mobile', '원격 확인', '사무실 PC와 휴대폰으로 봅니다'), ('bell', '알림', '기준을 넘으면 담당자에게 알립니다'), ('plug-connected', '연결', 'MES·ERP에 API로 넘깁니다')])]),
            ('Fit', '이런 현장에<br><span class="b">맞습니다</span>', '',
             [('cards', [(E + 'problem-1.webp', '밤에 멈추면 원인을 모르는 설비', '멈추기 전의 기록이 남습니다', '밤에 멈춘 펌프를 손전등으로 살펴보는 작업자'), (E + 'problem-2.webp', '숙련자의 감에 기대는 설비', '값과 기준으로 판단합니다', '짐을 들고 떠나는 숙련자와 빈 공책을 든 젊은 작업자'), (E + 'problem-3.webp', '과열을 뒤늦게 아는 설비', '온도와 전류의 변화를 먼저 봅니다', '빨갛게 달아오른 모터를 모르고 지나치는 작업자')], NOTE['ko']),
              ('note', '<b>일반 제어반으로 충분한 곳도 있습니다.</b> 멈춰도 생산에 영향이 적고, 바로 바꿔 쓸 예비품이 있고, 기록할 일이 없는 설비라면 굳이 지능형으로 하지 않아도 됩니다.')]),
            ('Process', '표준 10~12주,<br><span class="b">이렇게 진행합니다</span>', '',
             [('cards', [(G + 'motor-sensor.jpg', '현장 분석 · 1주', '설비와 잴 값을 정합니다', '모터에 센서를 단 모습'), ('img/panel/panel-workshop-wiring.jpg', '제어반 제작 · 5주', '설계·배선하고 공장에서 검사합니다', '작업장에서 제어반을 배선하는 모습'), (G + 'office-dashboard.jpg', '서버 구성 · 2주', '저장할 곳과 화면을 준비합니다', '사무실 화면에 설비 데이터가 나오는 모습'), ('img/plc/plc-commissioning.jpg', '시운전 · 2~4주', '현장에서 돌리며 기준값을 맞춥니다', '현장에서 제어반을 시운전하는 모습')], SHOT['ko'] + ' · 기간은 현장 조건에 따라 달라질 수 있습니다.')]),
        ],
        faq=[
            ('지능형 제어반이란 무엇인가요?', '동인엔시스의 지능형 제어반은 PLC로 모터·펌프 같은 설비를 제어하면서 온도·전류·진동 같은 운전 데이터까지 직접 모아 서버나 클라우드로 보내는 제어반입니다. 측정값이 기준을 벗어나면 담당자에게 알려 줍니다.'),
            ('일반 제어반과 지능형 제어반은 무엇이 다른가요?', '일반 제어반도 운전 순서를 정하고 위험할 때 설비를 멈추며, 구성에 따라 기록도 합니다. 동인엔시스의 지능형 제어반은 네 가지를 처음부터 함께 갖춥니다. 운전 값을 24시간 기록하고, 사무실이나 휴대폰에서 보게 하고, 기준값을 넘으면 알리고, MES 같은 시스템에 데이터를 넘깁니다.'),
            ('지능형 분전반과 같은 말인가요?', '아닙니다. 분전반은 들어온 전기를 여러 회로로 나눠 보내는 함이고, 제어반은 모터·펌프 같은 설비를 켜고 끄고 조절하는 함입니다. 지능형 분전반은 주로 전기 사용량과 회로 상태를 살피고, 지능형 제어반은 설비 운전과 그 기록을 맡습니다.'),
            ('지능형 제어반은 표준으로 정해진 말인가요?', '업계 전체가 합의한 표준 정의는 없습니다. 회사마다 조금씩 다르게 씁니다. 이 페이지의 설명은 동인엔시스가 만드는 지능형 제어반을 기준으로 합니다.'),
            ('지금 쓰는 제어반을 꼭 바꿔야 하나요?', '꼭 그렇지는 않습니다. 기존 PLC의 운전 로직은 그대로 두고 통신으로 값만 읽는 방법도 있습니다. 제어반이 낡았다면 교체하면서 함께 시작하는 편이 간단합니다. 어느 쪽이 맞는지는 현장 분석에서 정합니다. <a href="equipment-data-collection.html">설비 데이터 수집 방법 보기 →</a>'),
            ('어떤 데이터를 기록하나요?', '모터 권선온도, 베어링 온도, 회전속도, 전압·전류·전력량, 진동, 대기 온습도, 운전·정지 상태를 기록합니다. 센서와 통신 환경에 따라 항목이 달라집니다.'),
            ('AI가 고장을 미리 알려 주나요?', '운전 기록과 기준값 알림은 도입하면 바로 쓸 수 있습니다. 정상 운전 패턴을 배워 이상을 찾는 AI는 현장에서 실증 중입니다. <a href="ai-predictive-maintenance.html">AI 예지보전 현황 보기 →</a>'),
            ('서버나 통신이 끊기면 설비도 멈추나요?', '아닙니다. 서버는 설비를 직접 제어하지 않습니다. 통신이 끊겨도 현장 PLC가 설비를 계속 움직입니다. 그동안의 값은 정해 둔 저장 용량 안에서 제어반에 보관했다가, 연결되면 다시 보냅니다.'),
        ],
        links=[('index.html#product', '동인엔시스 지능형 제어반 →'), ('manufacturing.html', '제조기업 도입 안내 →'), ('control-panel-manufacturing.html', '제어반 제작 →'), ('equipment-data-collection.html', '설비 데이터 수집 →'), ('plc-mqtt.html', 'PLC MQTT 전송 방법 →')]),
    en=dict(
        title='What Is an Intelligent Control Panel? | DONG-IN ENSIS',
        desc='An Intelligent Control Panel runs motors and pumps with a PLC and sends operating data to a server or the cloud. See how it differs from a conventional panel.',
        keywords='intelligent control panel, smart control panel, conventional control panel, PLC control panel, equipment data, equipment monitoring, predictive maintenance, Busan, DONG-IN ENSIS',
        name='Intelligent Control Panel', crumb='What is an Intelligent Control Panel?', kick='Intelligent Control Panel', h1='What is an Intelligent<br>Control Panel? <span class="rl">It runs and records.</span>',
        key=('The DONG-IN ENSIS Intelligent Control Panel controls equipment with a PLC and also collects and sends its operating data.', 'After a stop, you can see what happened before it.'),
        cta='Ask if it fits your equipment →', opt='Intelligent Control Panel', ft='Intelligent Control Panel<br><span class="b">inquiry</span>',
        fl='Tell us which equipment you run and what is inconvenient today. We will check whether you need an intelligent panel or whether a conventional one is enough.',
        secs=[
            ('What', 'What does an Intelligent<br><span class="b">Control Panel do?</span>',
             '<b>The DONG-IN ENSIS Intelligent Control Panel is a control panel that runs equipment such as motors and pumps with a PLC and also collects operating data such as temperature, current and vibration, sending it straight to a server or the cloud.</b> The PLC that controls the equipment also sends the data, so no separate collection gateway or industrial PC is needed. When a reading goes out of range, the person in charge is notified.',
             [('fig', E + 'panel.webp', 'Sensors shown as an eye, the control panel as a brain, the motor and pump as muscle', [('Eye · sensors', 'Measure temperature, current, vibration'), ('Brain · control panel', 'The PLC decides and records'), ('Muscle · motor and pump', 'Move as instructed')])]),
            ('Difference', 'How is it different from<br><span class="b">a conventional panel?</span>',
             'A conventional PLC panel also manages sequences and stops equipment when it is unsafe, and some record data as well. It is not an inferior product. An intelligent panel is built from the start to <b>record, send and alert</b> too.',
             [('fig', E + 'record.webp', 'Left: a worker writes pump readings on a check sheet. Right: the control panel records them and they are viewed at a desk', [('Records written by hand', 'Someone walks around with a check sheet'), ('With an Intelligent Control Panel', 'It controls and records, and you view it at your desk')]),
              ('icons', [('database', 'Records', 'Values and status, 24 hours a day'), ('device-mobile', 'Remote view', 'On an office PC or a phone'), ('bell', 'Alerts', 'When a threshold is crossed'), ('plug-connected', 'Connects', 'To MES and ERP through an API')])]),
            ('Fit', 'Where it<br><span class="b">makes sense</span>', '',
             [('cards', [(E + 'problem-1.webp', 'Stops at night, cause unknown', 'The record before the stop remains', 'A worker checks a stopped pump at night with a flashlight'), (E + 'problem-2.webp', 'Relies on one expert', 'Judge by values and thresholds', 'A skilled worker leaves with a box while a young worker holds an empty notebook'), (E + 'problem-3.webp', 'Overheating found too late', 'See temperature and current change first', 'A worker walks past a red-hot motor without noticing')], NOTE['en']),
              ('note', '<b>Sometimes a conventional panel is enough.</b> If a stop hardly affects production, a spare is ready to swap in, and there is nothing to record, you do not need an intelligent panel.')]),
            ('Process', 'A standard project<br><span class="b">takes 10 to 12 weeks</span>', '',
             [('cards', [(G + 'motor-sensor.jpg', 'Site survey · 1 week', 'Decide the equipment and what to measure', 'A sensor mounted on a motor'), ('img/panel/panel-workshop-wiring.jpg', 'Panel build · 5 weeks', 'Design, wire and test in our factory', 'Wiring a control panel in the workshop'), (G + 'office-dashboard.jpg', 'Server setup · 2 weeks', 'Prepare storage and screens', 'Equipment data on an office screen'), ('img/plc/plc-commissioning.jpg', 'Commissioning · 2 to 4 weeks', 'Run on site and set the thresholds', 'Commissioning a control panel on site')], SHOT['en'] + '. Timelines vary with site conditions.')]),
        ],
        faq=[
            ('What is an Intelligent Control Panel?', 'The DONG-IN ENSIS Intelligent Control Panel is a control panel that runs equipment such as motors and pumps with a PLC and also collects operating data such as temperature, current and vibration, sending it to a server or the cloud. When a reading goes out of range, the person in charge is notified.'),
            ('How is it different from a conventional control panel?', 'A conventional panel also manages sequences and stops equipment when it is unsafe, and some record data. The DONG-IN ENSIS Intelligent Control Panel is built with four things from the start: it records operating values around the clock, shows them in the office or on a phone, alerts you when a threshold is crossed, and passes data to systems such as MES.'),
            ('Is it the same as a smart distribution board?', 'No. A distribution board splits incoming power into circuits. A control panel starts, stops and adjusts equipment such as motors and pumps. A smart distribution board mainly watches power use and circuit status; an Intelligent Control Panel handles equipment operation and its records.'),
            ('Is it a standardized term?', 'There is no single definition agreed across the industry, and companies use the term a little differently. This page describes the Intelligent Control Panel built by DONG-IN ENSIS.'),
            ('Do we have to replace our current panel?', 'Not always. The control logic of an existing PLC can stay as it is while its values are read over communication. If the panel is old, it is simpler to start when you replace it. We decide which fits during the site survey. <a href="equipment-data-collection.html">See equipment data collection →</a>'),
            ('What data does it record?', 'Motor winding and bearing temperature, speed, voltage, current, energy, vibration, ambient temperature and humidity, and run/stop status. Items vary with the sensors and connections at the site.'),
            ('Does AI predict failures?', 'Records and threshold alerts work from the start. AI that learns normal operation and finds anomalies is in a field pilot. <a href="ai-predictive-maintenance.html">See AI predictive maintenance →</a>'),
            ('Does equipment stop if the server or network goes down?', 'No. The server does not control the equipment. The site PLC keeps running it. Values are stored in the panel within its set capacity and sent again once the connection returns.'),
        ],
        links=[('index.html#product', 'Our Intelligent Control Panel →'), ('manufacturing.html', 'For manufacturers →'), ('control-panel-manufacturing.html', 'Control panel manufacturing →'), ('equipment-data-collection.html', 'Equipment data collection →'), ('plc-mqtt.html', 'PLC data over MQTT →')]),
)

# ───────────────────────── 2. PLC 데이터를 MQTT로 보내는 방법
JSON_KO = '{\n  "equipment_id": "PUMP-01",\n  "timestamp": "2026-10-07T09:30:00+09:00",\n  "status": "warning",\n  "motor_current": 31.6,\n  "bearing_temp": 48.2,\n  "vibration": 4.8\n}'
PAGES['plc-mqtt.html'] = dict(
    og='img/plc/og_plc.jpg',
    ko=dict(
        title='PLC 데이터를 MQTT로 서버에 보내는 방법 | 게이트웨이 없이 | 동인엔시스',
        desc='MQTT를 지원하는 PLC는 게이트웨이 없이 브로커에 직접 접속해 운전 데이터를 서버로 보낼 수 있습니다. PLC 확인부터 JSON 구성, TLS 설정, 시운전까지 네 단계로 설명합니다.',
        keywords='PLC MQTT, PLC 데이터 MQTT 전송, PLC 서버 전송, 게이트웨이 없이, MQTT 브로커, PLC JSON, TLS, OPC UA, 클라우드링크, 동인엔시스',
        name='PLC MQTT 데이터 전송', kick='PLC → MQTT → Server', h1='PLC 데이터를 MQTT로<br><span class="rl">서버에 바로 보내는 방법</span>',
        key=('MQTT를 지원하는 PLC라면 게이트웨이 없이 직접 보낼 수 있습니다.', '준비는 네 단계입니다.'),
        cta='우리 PLC로 되는지 묻기 →', opt='PLC MQTT 전송', ft='PLC MQTT 전송<br><span class="b">문의</span>',
        fl='지금 쓰는 PLC 기종과 보낼 데이터, 데이터를 받을 곳을 알려 주세요. 직접 보낼 수 있는지 확인해 드립니다.',
        secs=[
            ('Answer', '게이트웨이 없이<br><span class="b">보낼 수 있나요</span>',
             '<b>네. PLC가 MQTT를 지원하면 게이트웨이 없이 PLC가 MQTT 브로커에 직접 접속해 운전 데이터를 보낼 수 있습니다.</b> 브로커는 서버 쪽에서 메시지를 받아 필요한 시스템에 나눠 주는 프로그램입니다. 동인엔시스는 PLC 안에서 돌아가는 통신 프로그램 「동인엔시스 클라우드링크」로 운전 데이터를 브로커에 보냅니다.',
             [('fig', E + 'direct-1.webp', '사람이 손수레로 상자를 나르는 사이 빨간 상자 하나가 제어반 옆에 남은 모습', [('정해진 때에만 읽어 가면', '읽는 사이에 생겼다 사라진 짧은 알람은 놓칠 수 있습니다.')]),
              ('fig', E + 'direct-2.webp', '제어반에서 서버까지 이어진 파란 길로 상자가 끊김 없이 가는 모습', [('알람이 생긴 때 바로 보내면', 'PLC가 그 자리에서 서버로 보냅니다. 통신이 끊겼을 때 다시 보내는 방법도 함께 정합니다.')])]),
            ('How', '네 단계로<br><span class="b">준비합니다</span>', '',
             [('icons', [('cpu', '1. PLC 확인', '기종과 펌웨어가 MQTT와 TLS를 지원하는지 봅니다'), ('list-details', '2. 보낼 값 정하기', '항목·단위·주기를 정해 JSON 같은 형식으로 묶습니다'), ('lock', '3. 접속 설정', '브로커 주소와 토픽, 인증, TLS 암호화를 넣습니다'), ('checklist', '4. 시운전 확인', '서버에 들어온 값과 PLC 제어 주기를 봅니다')]),
              ('code', '보내는 데이터 예시 (JSON)', JSON_KO, '토픽 예시', 'factory1/pump-01/status', '토픽은 우편함 주소와 같습니다. 받는 시스템은 필요한 토픽만 골라 받습니다. 구조를 보여 주기 위한 예시이며, 항목 이름과 단위, 진동을 재는 기준은 받는 시스템에 맞춰 정합니다.')]),
            ('Compare', '다른 방법이<br><span class="b">나을 때도 있습니다</span>', '',
             [('cards', [(E + 'ways-1.webp', 'OPC UA로 읽어 가기', '사내 SCADA가 여러 장비를 같은 규격으로 볼 때', '여러 사람이 줄을 서서 제어반에 묻는 모습'), (E + 'ways-2.webp', '게이트웨이 두기', '기존 PLC 여러 대를 그대로 두고 모을 때', '한 사람이 제어반에서 상자를 받아 다른 사람들에게 전하는 모습'), (E + 'ways-3.webp', 'PLC가 MQTT로 보내기', '제어반을 새로 만들거나 바꾸고, 받을 곳이 여럿일 때', '제어반에 이어진 확성기 소리를 여러 사람이 함께 듣는 모습')], NOTE['ko'])]),
            ('Reference', '실제로 이렇게<br><span class="b">보내고 있습니다</span>',
             'PLC 한 대가 기계의 운전 데이터를 모으고, 클라우드링크가 HTTPS·MQTT로 원격 서버에 바로 보냈습니다.',
             [('num', [('1<small>대</small>', '제어기 슈나이더 M262'), ('0<small>대</small>', '추가한 게이트웨이·산업용 PC')])]),
        ],
        faq=[
            ('PLC 데이터를 게이트웨이 없이 MQTT로 서버에 보내려면 어떻게 하나요?', 'PLC가 MQTT를 지원하면 PLC가 브로커에 직접 접속해 보내면 됩니다. ① PLC 기종과 펌웨어가 MQTT를 지원하는지 확인합니다. ② 보낼 항목·단위·주기를 정해 JSON으로 묶습니다. ③ 브로커 주소·포트와 토픽, 인증, TLS 암호화를 설정합니다. ④ 시운전에서 서버에 들어온 값과 PLC 제어 주기를 확인합니다.'),
            ('MQTT 브로커란 무엇인가요?', 'PLC가 보낸 메시지를 받아, 받겠다고 등록한 시스템들에 나눠 주는 프로그램입니다. 사내 서버에 둘 수도 있고 클라우드에 둘 수도 있습니다. PLC는 한 번만 보내면 되므로 받을 시스템이 늘어도 PLC 접속은 늘지 않습니다.'),
            ('MQTT를 지원하지 않는 PLC는 어떻게 하나요?', '기존 PLC의 운전 로직은 그대로 두고, 제어반에 둔 다른 PLC가 값을 읽기 전용으로 받아 대신 보냅니다. 기존 PLC가 여러 대라면 게이트웨이가 나을 수도 있어, 대수와 통신 방식을 보고 정합니다.'),
            ('MQTT와 HTTPS 중 무엇을 써야 하나요?', '받는 쪽에 맞춥니다. 여러 설비의 값을 계속 보내고 여러 시스템이 함께 받으려면 MQTT가, 이미 있는 웹 서버나 API로 보내려면 HTTPS가 알맞습니다.'),
            ('공장 방화벽을 열어야 하나요?', '밖에서 들어오는 길은 보통 열지 않아도 됩니다. PLC가 안에서 밖으로 접속하기 때문입니다. 밖으로 나가는 통신은 허용해야 하므로, 받을 서버 주소와 포트를 전산 담당자와 미리 정합니다.'),
            ('통신이 끊긴 동안의 데이터는 사라지나요?', '정해 둔 저장 용량 안에서는 사라지지 않습니다. 동인엔시스 지능형 제어반은 끊긴 동안의 값을 제어반에 보관했다가 연결이 돌아오면 다시 보냅니다. 얼마나 오래 보관할지는 저장장치와 기록 주기에 맞춰 정합니다.'),
            ('통신 때문에 설비 제어가 느려지지 않나요?', '설계할 때 제어와 통신을 나눕니다. 제어 로직은 우선순위가 높은 작업으로, 데이터 전송은 그보다 낮은 작업으로 둡니다. 제어 주기는 시운전에서 확인합니다.'),
            ('MQTT로 보내기 어려운 데이터도 있나요?', '초당 수천 번 재는 진동 파형이나 영상은 PLC가 모으기 어렵습니다. 전용 장비로 모아 처리하고, 요약한 값만 MQTT로 보내는 구성이 알맞습니다.'),
        ],
        links=[('cloudlink.html', '동인엔시스 클라우드링크 →'), ('equipment-data-collection.html', '설비 데이터 수집 →'), ('smart-control-panel.html', '지능형 제어반이란 →'), ('plc-programming.html', 'PLC 프로그램 개발 →')]),
    en=dict(
        title='How to Send PLC Data over MQTT Without a Gateway | DONG-IN ENSIS',
        desc='A PLC that supports MQTT can send operating data to your server without a gateway. Four steps: check the PLC, build the JSON, set TLS and commission.',
        keywords='PLC MQTT, send PLC data over MQTT, PLC to server, without gateway, MQTT broker, PLC JSON, TLS, OPC UA, CloudLink, DONG-IN ENSIS',
        name='PLC data over MQTT', kick='PLC → MQTT → Server', h1='How to send PLC data<br>over MQTT <span class="rl">straight to a server</span>',
        key=('A PLC that supports MQTT can send data itself, with no gateway.', 'It takes four steps.'),
        cta='Ask if your PLC can do it →', opt='PLC data over MQTT', ft='PLC data over MQTT<br><span class="b">inquiry</span>',
        fl='Tell us your PLC model, the data you want to send and where it should go. We will check whether it can be sent directly.',
        secs=[
            ('Answer', 'Can it be done<br><span class="b">without a gateway?</span>',
             '<b>Yes. If the PLC supports MQTT, it can connect to the MQTT broker and send operating data itself, without a gateway.</b> The broker is a program on the server side that receives messages and passes them to the systems that need them. DONG-IN ENSIS sends operating data to the broker with CloudLink, a communication program that runs inside the PLC.',
             [('fig', E + 'direct-1.webp', 'A person carries boxes on a cart while one red box is left beside the control panel', [('Read only at set times', 'Short alarms that come and go between reads can be missed.')]),
              ('fig', E + 'direct-2.webp', 'Boxes run without a break on a blue track from the control panel to the server', [('Sent by the PLC as it happens', 'The PLC sends an alarm right away. We also plan how to resend after a connection loss.')])]),
            ('How', 'Four steps<br><span class="b">to prepare</span>', '',
             [('icons', [('cpu', '1. Check the PLC', 'Do the model and firmware support MQTT and TLS?'), ('list-details', '2. Choose the values', 'Set items, units and intervals, and pack them in a format such as JSON'), ('lock', '3. Set the connection', 'Broker address, topic, authentication and TLS'), ('checklist', '4. Commission', 'Check the values at the server and the PLC cycle time')]),
              ('code', 'Example payload (JSON)', JSON_KO, 'Example topic', 'factory1/pump-01/status', 'A topic works like a mailbox address. Each system picks only the topics it needs. This is an example of the structure; item names, units and the vibration measurement basis follow the receiving system.')]),
            ('Compare', 'Other ways are<br><span class="b">sometimes better</span>', '',
             [('cards', [(E + 'ways-1.webp', 'Read over OPC UA', 'When in-house SCADA reads many devices in one standard', 'People queue to ask the control panel'), (E + 'ways-2.webp', 'Use a gateway', 'When collecting from several existing PLCs left as they are', 'One person carries a box from the panel to others'), (E + 'ways-3.webp', 'PLC sends over MQTT', 'For new or replacement panels with several receiving systems', 'Several people listen together to a megaphone wired to the panel')], NOTE['en'])]),
            ('Reference', 'We already<br><span class="b">send data this way</span>',
             'One PLC collected the operating data of a machine, and CloudLink sent it straight to a remote server over HTTPS and MQTT.',
             [('num', [('1', 'Controller: Schneider M262'), ('0', 'Added gateways or industrial PCs')])]),
        ],
        faq=[
            ('How do we send PLC data to a server over MQTT without a gateway?', 'If the PLC supports MQTT, it connects to the broker and sends the data itself. (1) Check that the PLC model and firmware support MQTT. (2) Decide the items, units and intervals, and arrange them as JSON. (3) Set the broker address, port, topic, authentication and TLS encryption. (4) During commissioning, check the values at the server and the PLC cycle time.'),
            ('What is an MQTT broker?', 'It is a program that receives messages from the PLC and passes them to every system that subscribed. It can run on an in-house server or in the cloud. The PLC sends once, so adding receiving systems does not add PLC connections.'),
            ('What if our PLC does not support MQTT?', 'Its control logic stays as it is, and another PLC in the panel reads the values (read-only) and sends them instead. With several existing PLCs a gateway may be the better choice, so we decide after checking the number of units and their protocols.'),
            ('Should we use MQTT or HTTPS?', 'It depends on the receiving side. MQTT suits continuous data from many machines received by several systems. HTTPS suits sending to a web server or API you already have.'),
            ('Do we have to open the plant firewall?', 'Usually not for incoming traffic, because the PLC connects from inside to outside. Outgoing traffic must be allowed, so agree on the server address and port with your IT team first.'),
            ('Is data lost while the connection is down?', 'Not within the set storage capacity. Our Intelligent Control Panel keeps the values in the panel and sends them again once the connection returns. How long they are kept depends on the storage device and the logging interval.'),
            ('Does communication slow down equipment control?', 'We separate control and communication in the design. Control logic runs as a high-priority task and data transfer as a lower one. Cycle time is checked during commissioning.'),
            ('Is there data that does not suit MQTT?', 'Vibration waveforms sampled thousands of times per second, or video, are hard for a PLC to collect. It is better to collect and process them on dedicated equipment and send only the summary values over MQTT.'),
        ],
        links=[('cloudlink.html', 'DONG-IN ENSIS CloudLink →'), ('equipment-data-collection.html', 'Equipment data collection →'), ('smart-control-panel.html', 'What is an Intelligent Control Panel? →'), ('plc-programming.html', 'PLC programming →')]),
)

# ───────────────────────── 3. UPS 교체 · 이튼 UPS
U = 'img/ups/'
PAGES['ups-replacement.html'] = dict(
    og=U + 'og.jpg',
    ko=dict(
        title='UPS 교체 시기와 순서 | 이튼 UPS 고르는 법 | 동인엔시스',
        desc='UPS 배터리는 보통 3~5년 쓰면 교체를 검토합니다. 배터리만 바꿀지 본체까지 바꿀지, UPS 교체 5단계와 이튼 UPS 고르는 법을 설명합니다. 부산 동인엔시스가 교체와 설치·시운전을 맡습니다.',
        keywords='UPS 교체, UPS 배터리 교체, UPS 교체 시기, 이튼 UPS, Eaton UPS, APC UPS, 무정전전원장치, 산업용 UPS, 제어반 UPS, 부산, 동인엔시스',
        name='UPS 교체 · 이튼 UPS 공급', kick='UPS Replacement', h1='UPS 교체,<br><span class="rl">언제 어떻게 하나요</span>',
        key=('배터리는 보통 3~5년 쓰면 교체를 검토합니다.', '이튼·슈나이더(APC) UPS의 교체와 설치·시운전을 맡습니다.'),
        cta='UPS 교체 문의하기 →', opt='UPS 교체', ft='UPS 교체<br><span class="b">문의</span>',
        fl='UPS 모델명과 연결된 장비, 버텨야 하는 시간을 알려 주세요. 배터리만 바꿀지 본체를 바꿀지 함께 검토합니다.',
        secs=[
            ('When', '배터리만 바꿀까,<br><span class="b">본체까지 바꿀까</span>',
             '<b>UPS 교체는 배터리와 본체를 나눠 정합니다. 널리 쓰는 납축전지 배터리는 보통 3~5년 쓰면 교체를 검토하고, 본체는 단종됐거나 고장이 되풀이되거나 용량이 모자랄 때 바꿉니다.</b> 버티는 시간이 짧아졌다면 충전 상태와 부하부터 확인합니다. 더운 전기실이나 바람이 안 통하는 제어반 안에서는 배터리가 더 빨리 약해집니다.',
             [('cards', [(U + 'ups-battery.jpg', '배터리만 바꿔도 되는 때', '본체와 충전은 정상이고 부하도 그대로인데, 버티는 시간만 짧아졌을 때', '기술자가 UPS에 새 배터리 묶음을 밀어 넣는 모습'), (U + 'ups-check.jpg', '본체까지 바꾸는 편이 나은 때', '단종돼 부품이 없거나, 부하가 늘었거나, 고장 경보가 되풀이될 때', '기술자가 UPS 상태를 보며 점검표에 적는 모습')], SHOT['ko'])]),
            ('Why', '공장에서 UPS가<br><span class="b">지키는 것</span>',
             '큰 모터보다 PLC와 화면, 통신 장비의 전원을 지킵니다. 정전 신호와 정지 순서를 함께 넣어 두면 설비를 차례로 멈출 시간을 벌 수 있습니다.',
             [('cards', [(E + 'ups-1.webp', 'UPS가 없으면', '정전되면 제어까지 함께 꺼집니다', '정전으로 제어반 화면이 꺼지고 작업자가 설비를 살피는 모습'), (E + 'ups-2.webp', 'UPS가 있으면', '배터리가 바로 이어받습니다', '정전에도 배터리로 제어반 화면이 켜져 있는 모습')], NOTE['ko'])]),
            ('Process', 'UPS 교체<br><span class="b">다섯 단계</span>', '',
             [('icons', [('clipboard-list', '1. 적기', '모델명·용량·설치한 해와 연결된 장비를 적습니다'), ('clock', '2. 시간 정하기', '정전 때 몇 분을 버텨야 하는지 정합니다'), ('ruler-2', '3. 자리 보기', '크기, 바람, 배선, 차단기를 확인합니다'), ('calendar-event', '4. 바꾸기', '생산이 쉬는 시간에 바꿉니다. 프로그램은 미리 백업합니다'), ('bolt', '5. 시험하기', '배터리로 넘어가는지, 필요한 시간을 버티는지 봅니다')]),
              ('note', '<b>배터리는 전원을 꺼도 전기가 남아 있습니다.</b> 감전과 합선 위험이 있어 전기 자격과 경험이 있는 사람이 작업해야 합니다. 떼어 낸 배터리는 정해진 방법으로 처리합니다.')]),
            ('Eaton UPS', '이튼 UPS 고르는 법,<br><span class="b">세 가지부터 정합니다</span>', '',
             [('icons', [('gauge', '용량', 'VA와 W를 둘 다 봅니다. 하나라도 넘으면 과부하입니다'), ('battery-3', '버틸 시간', '연결한 장비가 전기를 많이 쓸수록 짧아집니다. 제조사의 부하별 시간표로 확인합니다'), ('wave-sine', '방식', '멈추면 피해가 큰 제어 설비는 온라인 방식을 먼저 검토합니다')]),
              ('note', '모터와 히터는 제어용 UPS에 함부로 함께 물리지 않습니다. 모터는 켜질 때 큰 전류가 흐르고 히터는 전기를 계속 많이 써서, 정작 지켜야 할 PLC가 버티지 못할 수 있습니다.')]),
        ],
        faq=[
            ('UPS 교체는 언제 해야 하나요?', '널리 쓰는 납축전지 배터리는 보통 3~5년 쓰면 교체를 검토합니다. 배터리 경고가 뜨거나 버티는 시간이 짧아졌다면 충전 상태와 부하를 확인한 뒤 배터리를 바꿉니다. 기종이 단종됐거나, 용량이 모자라거나, 본체에서 고장 경보가 되풀이되면 UPS 본체 교체를 검토합니다.'),
            ('UPS 교체 때 설비를 세워야 하나요?', 'UPS 뒤에 연결된 장비의 전기가 끊길 수 있어, 생산이 쉬는 시간에 맞추는 것이 기본입니다. UPS 본체를 떼어 낼 수 있는 정비용 우회 회로(유지보수 바이패스)가 있으면 끄지 않고 바꿀 수도 있습니다. 가능한지는 기종과 배선을 보고 정합니다.'),
            ('이튼 UPS는 어떻게 고르나요?', '용량, 버틸 시간, 방식을 먼저 정합니다. 용량은 연결할 장비의 VA와 W를 더해 여유를 두고, 버틸 시간은 정전 때 할 일에 맞춥니다. 방식은 상시상용(오프라인), 라인 인터랙티브, 온라인(이중변환) 가운데 고릅니다. 이 셋이 정해지면 이튼 UPS 후보가 몇 개로 줄어듭니다.'),
            ('다른 회사 UPS를 이튼 UPS로 바꿀 수 있나요?', '전압과 용량, 단자, 설치 공간, 정전 신호 방식이 맞으면 바꿀 수 있습니다. 정전 신호를 PLC에서 쓰고 있다면 배선과 프로그램도 함께 확인합니다.'),
            ('정전 신호는 왜 필요한가요?', 'UPS가 배터리로 넘어간 것을 PLC가 알아야 정해 둔 순서대로 정지를 시작할 수 있습니다. 밸브처럼 정지에 필요한 장치의 전원도 함께 봅니다. 신호는 접점이나 통신으로 받으며, 통신 카드가 따로 필요한지 주문 전에 확인합니다.'),
            ('동인엔시스는 어떤 UPS를 다루나요?', '이튼(Eaton)과 슈나이더 일렉트릭(APC) UPS를 취급합니다. 공급과 설치·시운전, 오래된 UPS와 배터리 교체, 제어반에 넣어 함께 납품하는 일을 맡습니다. SK E&amp;S 액화수소충전소에 인버터·PLC·UPS 제어시스템을 공급했습니다. <a href="inverter.html#ups">UPS 공급 보기 →</a>'),
            ('견적을 받으려면 무엇이 필요한가요?', '기존 UPS의 명판 사진, 연결된 장비 목록, 버텨야 하는 시간, 놓을 자리의 크기를 보내 주시면 됩니다. 모두 없어도 명판 사진부터 보내 주세요. 메일은 dongin@donginmne.com입니다.'),
        ],
        links=[('inverter.html#ups', '인버터·PLC·UPS 공급 →'), ('control-panel-manufacturing.html', '제어반 제작 →'), ('hydrogen-control-system.html', '액화수소충전소 적용 사례 →')]),
    en=dict(
        title='UPS Replacement & Choosing an Eaton UPS | DONG-IN ENSIS',
        desc='UPS batteries are usually reviewed for replacement after 3 to 5 years. Battery or whole unit, the five steps of UPS replacement, and how to choose an Eaton UPS.',
        keywords='UPS replacement, UPS battery replacement, Eaton UPS, APC UPS, industrial UPS, control panel UPS, Busan, Korea, DONG-IN ENSIS',
        name='UPS replacement and Eaton UPS supply', kick='UPS Replacement', h1='UPS replacement:<br><span class="rl">when and how</span>',
        key=('Batteries are usually reviewed for replacement after 3 to 5 years.', 'We replace, install and commission Eaton and Schneider (APC) UPS units.'),
        cta='Ask about UPS replacement →', opt='UPS replacement', ft='UPS replacement<br><span class="b">inquiry</span>',
        fl='Tell us the UPS model, what it powers and how long it must hold. We will check whether to replace the battery or the whole unit.',
        secs=[
            ('When', 'Replace the battery,<br><span class="b">or the whole unit?</span>',
             '<b>Decide on the battery and the UPS unit separately. Common lead-acid batteries are usually reviewed for replacement after 3 to 5 years; the unit is replaced when it is discontinued, keeps failing or no longer has enough capacity.</b> If backup time has become shorter, check charging and load first. Batteries weaken sooner in hot electrical rooms and in panels with poor airflow.',
             [('cards', [(U + 'ups-battery.jpg', 'When replacing the battery is enough', 'The unit and charging are sound and the load is unchanged, but backup time is shorter', 'An engineer slides a new battery pack into a UPS'), (U + 'ups-check.jpg', 'When to replace the unit', 'Parts are discontinued, the load has grown, or fault alarms keep returning', 'An engineer notes the UPS status on a check sheet')], SHOT['en'])]),
            ('Why', 'What a UPS protects<br><span class="b">in a plant</span>',
             'It keeps the PLC, screens and network devices powered rather than large motors. With an outage signal and a stop sequence in place, it buys time to stop equipment in order.',
             [('cards', [(E + 'ups-1.webp', 'Without a UPS', 'Control shuts off with the power', 'The panel screens go dark in an outage and a worker checks the machine'), (E + 'ups-2.webp', 'With a UPS', 'The battery takes over at once', 'The panel screens stay on from the battery during an outage')], NOTE['en'])]),
            ('Process', 'Five steps of<br><span class="b">UPS replacement</span>', '',
             [('icons', [('clipboard-list', '1. Write it down', 'Model, capacity, year installed and connected devices'), ('clock', '2. Set the time', 'Decide how many minutes it must hold in an outage'), ('ruler-2', '3. Check the space', 'Size, airflow, wiring and breaker'), ('calendar-event', '4. Replace', 'Do it while production is down. Back up programs first'), ('bolt', '5. Test', 'Check that it switches to battery and holds for the time you need')]),
              ('note', '<b>Batteries stay live even when the power is off.</b> There is a risk of shock and short circuit, so the work must be done by qualified, experienced electricians. Dispose of old batteries by the required procedure.')]),
            ('Eaton UPS', 'Choosing an Eaton UPS:<br><span class="b">settle three things first</span>', '',
             [('icons', [('gauge', 'Capacity', 'Check both VA and W. Exceeding either is an overload'), ('battery-3', 'Backup time', 'The more power the devices use, the shorter it is. Check the maker’s runtime chart'), ('wave-sine', 'Type', 'For control equipment that must not stop, consider online first')]),
              ('note', 'Do not add motors or heaters to a control-power UPS without checking. Motors draw a large starting current and heaters use a lot of power continuously, so the PLC you want to protect may not hold.')]),
        ],
        faq=[
            ('When should a UPS be replaced?', 'Common lead-acid batteries are usually reviewed for replacement after 3 to 5 years. If a battery warning appears or backup time gets shorter, check charging and load, then replace the battery. Consider replacing the unit if it is discontinued, lacks capacity or keeps raising fault alarms.'),
            ('Does equipment have to stop during UPS replacement?', 'Devices behind the UPS can lose power, so the work is normally done while production is down. With a maintenance bypass that isolates the UPS, it may be possible without shutting down. That depends on the model and wiring.'),
            ('How do we choose an Eaton UPS?', 'Settle capacity, backup time and type first. Add up the VA and W of the devices and leave a margin. Match backup time to what must be done in an outage. Choose between standby (offline), line-interactive and online (double conversion). Once these are set, only a few Eaton UPS models remain.'),
            ('Can we replace another brand with an Eaton UPS?', 'Yes, if the voltage, capacity, terminals, space and outage signal match. If the PLC uses the outage signal, check the wiring and program as well.'),
            ('Why is the outage signal needed?', 'The PLC must know the UPS has switched to battery so it can start the planned stop sequence. Also check the power of devices needed for the stop, such as valves. The signal comes by contact or communication; check before ordering whether a separate card is needed.'),
            ('Which UPS brands do you handle?', 'We work with Eaton and Schneider Electric (APC) UPS units: supply, installation, commissioning, replacement of ageing units and batteries, and UPS built into control panels. We supplied the drive, PLC and UPS control system for an SK E&amp;S liquid hydrogen station. <a href="inverter.html#ups">See UPS supply →</a>'),
            ('What do you need for a quotation?', 'A photo of the nameplate, a list of connected devices, the backup time you need and the size of the space. If you do not have everything, start with the nameplate photo. Email dongin@donginmne.com.'),
        ],
        links=[('inverter.html#ups', 'Inverter, PLC and UPS supply →'), ('control-panel-manufacturing.html', 'Control panel manufacturing →'), ('hydrogen-control-system.html', 'Liquid hydrogen station project →')]),
)

CSS = ('<style>.ap-lead{max-width:900px;margin:22px 0 0;font-size:19px;line-height:1.8;color:var(--ink)}.ap-lead b{color:#0A2A55}'
       '.ap-fig{margin:34px 0 0;border:1px solid var(--line);border-radius:10px;overflow:hidden;background:#fff}.ap-fig .im{background:#EEF2F7;display:flex;justify-content:center}.ap-fig img{display:block;width:100%;max-width:1000px;height:auto}'
       '.ap-fig ul{list-style:none;margin:0;padding:20px 26px 22px;display:grid;gap:18px 26px}.ap-fig .n2{grid-template-columns:1fr 1fr}.ap-fig .n3{grid-template-columns:repeat(3,1fr)}'
       '.ap-fig b,.ap-ph b,.ap-ic b{display:block;font-size:20px;line-height:1.4;color:#0A2A55}.ap-fig span,.ap-ph span,.ap-ic span{display:block;margin-top:4px;font-size:16.5px;line-height:1.6;color:var(--ink)}'
       '.ap-row{display:grid;gap:24px;margin-top:34px}.ap-2{grid-template-columns:1fr 1fr}.ap-3{grid-template-columns:repeat(3,1fr)}.ap-4{grid-template-columns:repeat(4,1fr)}.ap-5{grid-template-columns:repeat(5,1fr)}'
       '.ap-ph{margin:0;min-width:0}.ap-ph img{display:block;width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:10px;margin-bottom:14px;background:#EEF2F7}'
       '.ap-ic>div{border-top:2px solid #1857A5;padding-top:18px}.ap-ic svg{display:block;width:38px;height:38px;color:#1857A5;margin-bottom:12px}'
       '.ap-note{margin:26px 0 0;padding:18px 0 0;border-top:1px solid var(--line);font-size:17px;line-height:1.75;color:var(--ink)}.ap-fine{margin:16px 0 0;font-size:14.5px;line-height:1.7;color:var(--sub)}'
       '.ap-code{display:grid;grid-template-columns:1.15fr 1fr;gap:28px;margin-top:36px;align-items:start}.ap-code h3{margin:0 0 10px;font-size:18px;color:#0A2A55}.ap-code pre{margin:0;padding:20px 22px;border:1px solid var(--line);border-radius:10px;background:#fff;font:15px/1.7 Consolas,Menlo,monospace;color:#0A2A55;overflow-x:auto}.ap-code p{margin:16px 0 0;font-size:16px;line-height:1.75;color:var(--ink)}'
       '.ap-num{display:grid;grid-template-columns:repeat(3,1fr);margin-top:34px;border-top:2px solid #1857A5}.ap-num.n2{grid-template-columns:1fr 1fr}.ap-num div{padding:26px 24px 8px 0}.ap-num div+div{padding-left:28px;border-left:1px solid var(--line)}.ap-num b{display:block;font-size:56px;line-height:1.15;color:#1857A5}.ap-num small{font-size:22px;margin-left:4px}.ap-num span{display:block;margin-top:6px;font-size:17px;line-height:1.6;color:var(--ink)}'
       '.dc-links{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}.sec.ap-s{padding-top:0}'
       '@media (max-width:900px){.ap-4,.ap-5{grid-template-columns:1fr 1fr}.ap-code{grid-template-columns:1fr}.ap-num b{font-size:42px}}'
       '@media (max-width:640px){.ap-lead{font-size:17px}.ap-2,.ap-3,.ap-num,.ap-num.n2{grid-template-columns:1fr}.ap-fig .n2,.ap-fig .n3{grid-template-columns:1fr;gap:12px}.ap-fig ul{padding:16px 18px 18px}.ap-ic{grid-template-columns:1fr!important;gap:18px}.ap-ic>div{display:grid;grid-template-columns:38px 1fr;column-gap:14px;padding-top:16px}.ap-ic svg{grid-row:1/3;margin:0}.ap-3 .ap-ph,.ap-4 .ap-ph{display:grid;grid-template-columns:42% 1fr;gap:16px;align-items:center}.ap-3 .ap-ph img,.ap-4 .ap-ph img{margin:0}.ap-4:not(.ap-ic){grid-template-columns:1fr}.ap-fig b,.ap-ph b,.ap-ic b{font-size:18px}.ap-fig span,.ap-ph span,.ap-ic span{font-size:15.5px}.ap-num div,.ap-num div+div{padding:18px 0;border-left:0;border-bottom:1px solid var(--line)}}'
       '</style>')


# 문의 양식 안내 글(페이지 내용에 맞게): (빈칸 안내, 검토 내용)
FORM = {
    ('plc-mqtt.html', 'ko'): ('PLC 기종, 보낼 값, 받을 곳(사내 서버·클라우드·MES), 희망 일정 등을 자유롭게 적어 주십시오.', 'PLC 지원 여부, 전송 방식, 예상 일정'),
    ('plc-mqtt.html', 'en'): ('PLC model, values to send, where they should go (in-house server, cloud, MES), preferred schedule, etc.', 'PLC support, sending method, expected schedule'),
    ('ups-replacement.html', 'ko'): ('기존 UPS 모델명, 연결된 장비, 버텨야 하는 시간, 지금 증상, 희망 일정 등을 자유롭게 적어 주십시오.', '배터리·본체 교체 범위, 필요한 용량, 예상 일정'),
    ('ups-replacement.html', 'en'): ('Existing UPS model, connected devices, backup time needed, current symptoms, preferred schedule, etc.', 'Battery or unit replacement, required capacity, expected schedule'),
}


def pic(src, alt, up):
    from PIL import Image
    w, h = Image.open(f'{ROOT}/{src}').size
    return f'<img src="{up}{src}" width="{w}" height="{h}" alt="{alt}" loading="lazy">'


def block(b, lang, up):
    k = b[0]
    if k == 'fig':
        _, src, alt, caps = b
        return f'<figure class="ap-fig rv"><div class="im">{pic(src, alt, up)}</div><figcaption><ul class="n{len(caps)}">' + ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in caps) + '</ul></figcaption></figure>'
    if k == 'cards':
        _, items, fine = b
        return f'<div class="ap-row ap-{len(items)} rv">' + ''.join(f'<figure class="ap-ph">{pic(s, a, up)}<figcaption><b>{t}</b><span>{d}</span></figcaption></figure>' for s, t, d, a in items) + f'</div>\n    <p class="ap-fine">{fine}</p>'
    if k == 'icons':
        svg = lambda n: f'<svg viewBox="0 0 24 24" aria-hidden="true">{IC[n]}</svg>'
        return f'<div class="ap-row ap-ic ap-{len(b[1])} rv">' + ''.join(f'<div>{svg(i)}<b>{t}</b><span>{d}</span></div>' for i, t, d in b[1]) + '</div>'
    if k == 'note': return f'<p class="ap-note rv">{b[1]}</p>'
    if k == 'num': return f'<div class="ap-num n{len(b[1])} rv">' + ''.join(f'<div><b>{a}</b><span>{t}</span></div>' for a, t in b[1]) + '</div>'
    if k == 'code':
        _, h, code, h2, topic, txt = b
        return f'<div class="ap-code rv"><div><h3>{h}</h3><pre>{code}</pre></div><div><h3>{h2}</h3><pre>{topic}</pre><p>{txt}</p></div></div>'
    raise ValueError(k)


def body(X, lang, faq_html):
    up = '../' if lang == 'en' else ''
    tel = ('<a href="tel:0518623668" class="btn btn-ghost">전화 상담 051-862-3668</a>' if lang == 'ko' else '<a href="tel:+82518623668" class="btn btn-ghost">Call +82-51-862-3668</a>')
    o = f'''<section class="sub-hero">
  <div class="wrap">
    <div class="kicker">{X['kick']}</div>
    <h1>{X['h1']}</h1>
    <p class="hero-key"><span>{X['key'][0]}</span> <span>{X['key'][1]}</span></p>
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:34px">
      <a href="#inquiry" class="btn btn-white">{X['cta']}</a>
      {tel}
    </div>
  </div>
</section>

'''
    for i, (k, h, lead, blocks) in enumerate(X['secs']):
        o += (f'<section class="sec{" ap-s" if i else ""}">\n  <div class="wrap">\n    <div class="rv">\n      <div class="kicker">{k}</div>\n      <h2 class="h2">{h}</h2>'
              + (f'\n      <p class="ap-lead">{lead}</p>' if lead else '') + '\n    </div>\n    ' + '\n    '.join(block(b, lang, up) for b in blocks) + '\n  </div>\n</section>\n\n')
    fh = '자주 묻는 질문' if lang == 'ko' else 'Frequently asked questions'
    return o + (f'<section class="sec">\n  <div class="wrap">\n    <div class="rv">\n      <div class="kicker">FAQ</div>\n      <h2 class="h2">{fh}</h2>\n    </div>\n    <div class="faq rv">{faq_html}</div>\n    <div class="dc-links rv">'
                + ''.join(f'<a href="{u}" class="btn btn-line">{t}</a>' for u, t in X['links']) + '</div>\n  </div>\n</section>')


def make(page, P, lang):
    X = P[lang]; en = lang == 'en'
    url = BASE + ('en/' if en else '') + page
    L = dict(lang=lang, src=('en/' if en else '') + 'smart-factory.html', out=('en/' if en else '') + page, title=X['title'], desc=X['desc'], keywords=X['keywords'],
             og_locale='en_US' if en else 'ko_KR', site='DONG-IN ENSIS' if en else '동인엔시스', svc_name=X['name'], area='South Korea' if en else '대한민국',
             crumb=[('Home', BASE + 'en/') if en else ('홈', BASE), (X.get('crumb', X['name']), url)], form_type=X['opt'], form_title=X['ft'], form_lead=X['fl'])
    art = {'@context': 'https://schema.org', '@type': 'TechArticle', 'headline': X['title'].split(' | ')[0], 'description': X['desc'], 'inLanguage': lang, 'mainEntityOfPage': url,
           'image': BASE + P['og'], 'datePublished': DAY, 'dateModified': DAY, 'author': {'@type': 'Organization', 'name': L['site'], 'url': BASE}, 'publisher': {'@id': BASE + '#organization'}}
    css = CSS + f'\n<script type="application/ld+json">{json.dumps(art, ensure_ascii=False, separators=(",", ":"))}</script>'
    _, top, faq_html, bottom = shell(L, X['faq'], page=page, css=css, og=P['og'])
    s = top + body(X, lang, faq_html) + '\n' + bottom
    first = re.search(r'<label><input type="checkbox" name="interest"', s)
    assert first, '관심 분야 선택지를 찾지 못함'
    if f'value="{X["opt"]}"' not in s:
        s = s[:first.start()] + f'<label><input type="checkbox" name="interest" value="{X["opt"]}" checked> {X["opt"]}</label>' + s[first.start():]
    if (page, lang) in FORM:
        ph, rv = FORM[page, lang]
        s, a = re.subn(r'(<textarea id="message" name="message" placeholder=")[^"]*', lambda m: m.group(1) + ph, s)
        s, b = re.subn(r'(<b>(?:검토 내용|We review)</b>)[^<]*', lambda m: m.group(1) + rv, s)
        assert a == b == 1, (a, b)
    open(f'{ROOT}/{L["out"]}', 'w', encoding='utf-8', newline='\n').write(s)
    print('->', L['out'], len(s), '제목', len(X['title']), '설명', len(X['desc']))


if __name__ == '__main__':
    for page, P in PAGES.items():
        for lang in ('ko', 'en'): make(page, P, lang)
    subprocess.run([sys.executable, f'{ROOT}/_src/seo/head_extras.py'], check=True)
