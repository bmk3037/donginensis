"""웹 SCADA · 웹 HMI 페이지 만들기 (web-scada.html · en/web-scada.html)

쓰는 법: python3 _src/seo/build_web_scada.py
- 대표 요청(2027.01.02): SCADA·HMI를 대신하는 웹 화면과 서버 구축, 디지털트윈, AI를 한 쪽에서 설명한다. 그림 위주.
- 부품은 build_answer_pages.py(make·block)와 site_parts.py를 그대로 쓴다. 여기서는 시연 화면 칸(demo)과 휴대폰용 그림이 따로 있는 칸(fig2)만 더한다.
- 가상 공장 3D는 js/factory-ui.js(틀·글) · js/factory.js(3D) · js/factory-sim.js(흐름 계산). 제어반·모터 모형은 files/twin/testbench_01.glb.
- 시연 화면은 js/web-scada.js · css/web-scada.css. 모의 데이터이고 실제 설비와 연결하지 않는다. 고치면 아래 V를 올린다.
- 단계 표시: 웹 감시 화면 = 도입 가능, 웹 운전 화면 = 시연 중, 디지털트윈 = 시연 중, AI 이상 탐지 = 실증 중, 3D 시뮬레이션 = 시연 중(가상 공장).
  고객사에서 쓰기 시작하면 대표 확인 후 표시를 바꾼다. 고객사·협력사 이름과 금액은 적지 않는다.
- 사무실·휴대폰 화면은 보기 전용으로 설명한다(서버가 설비를 직접 제어하지 않는다는 다른 페이지 설명과 같게).
"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build_answer_pages as ap
import site_parts as sp

V = '1'
THREE = '{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.169.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.169.0/examples/jsm/"}}'   # digital-twin.html과 같은 판
PAGE = 'web-scada.html'
E, G = 'img/explain/', 'img/guide/'
ap.DAY = '2027-01-02'

P = dict(
    og=G + 'og_web-scada.jpg',
    ko=dict(
        title='웹 SCADA·웹 HMI | 감시 화면과 서버 구축 | 동인엔시스',
        desc='웹 SCADA는 설비 감시 화면을 웹 브라우저로 여는 방식입니다. 동인엔시스가 제어반 데이터 수집, 서버 구축, 현장·사무실·휴대폰 화면을 함께 만듭니다. 시연 화면을 직접 눌러 보세요.',
        keywords='웹 SCADA, 웹 HMI, SCADA 구축, 설비 감시 화면, HMI 교체, 공장 서버 구축, 온프레미스, 디지털트윈, 설비 모니터링, 부산, 동인엔시스',
        name='웹 SCADA · 웹 HMI 구축', crumb='웹 SCADA · 웹 HMI', kick='Web SCADA · Web HMI', h1='설비 모니터링·웹 SCADA<br><span class="rl">화면과 서버를 함께 만듭니다.</span>',
        key=('설비 상태를 현장, 사무실, 휴대폰에서 같은 화면으로 봅니다.', '데이터를 모으는 제어반부터 서버와 화면까지 맡습니다.'),
        cta='우리 설비 화면 문의하기 →', demo='시연 화면 눌러 보기', opt='웹 SCADA·HMI', ft='웹 SCADA·HMI<br><span class="b">문의</span>',
        fl='감시할 설비와 지금 쓰는 화면을 알려 주세요. 화면과 서버를 어떻게 나눌지 함께 봅니다.',
        secs=[
            ('What Changes', '그 PC 앞에 가지 않아도<br><span class="b">설비가 보입니다</span>',
             '<b>웹 SCADA는 설비 감시 화면을 전용 프로그램 대신 웹 브라우저로 여는 방식입니다. 웹 HMI는 현장에서 설비를 조작하는 화면을 같은 방식으로 만든 것입니다.</b> 동인엔시스는 제어반이 보낸 운전 데이터를 서버에 쌓고, 권한을 받은 사람이 있는 자리에서 같은 화면을 보게 만듭니다.',
             [('cards', [(E + 'web-pc.webp', '화면이 PC 한 대에만 있으면', '상태를 보려면 그 자리로 가야 합니다', '작업자 세 명이 모니터 한 대 앞에 모여 들여다보는 모습'),
                         (E + 'web-any.webp', '웹 화면이면', '제어반 앞, 사무실, 휴대폰에서 같은 화면을 봅니다', '제어반 화면, 사무실 모니터, 휴대폰에 같은 감시 화면이 떠 있는 모습')], sp.NOTE['ko'])]),
            ('Live Demo', '펌프실 감시 화면을<br><span class="b">직접 눌러 보세요</span>',
             '모의 데이터로 움직이는 시연입니다. 「이상 상황 만들어 보기」를 누르면 온도가 오르고, 알람이 뜨고, 확인한 시각까지 기록에 남습니다.',
             [('demo',), ('note', '실제 화면은 현장 설비와 하시는 일에 맞춰 새로 만듭니다. 설비 종류와 대수만 알려 주셔도 검토를 시작합니다.'), ('cta', '우리 설비 화면 상담하기 →')]),
            ('Two Screens', '보는 화면과 조작하는 화면을<br><span class="b">나눠서 만듭니다</span>',
             '사무실과 휴대폰에서는 보기만 하고, 조작은 현장 판넬 PC에서 합니다. 설비를 보호하는 인터록과 최종 제어 권한은 언제나 현장 PLC에 있습니다.',
             [('cards', [(G + 'web-office.jpg', '감시 화면 · SCADA가 하던 일 <small class="ws-st">도입 가능</small>', '공정도, 추세, 알람, 보고서를 웹으로 보고 기록을 내려받습니다', '사무실에서 담당자가 큰 모니터로 공장 전체 화면을 보는 모습'),
                         (G + 'web-hmi.jpg', '운전 화면 · HMI가 하던 일 <small class="ws-st">시연 중</small>', '제어반 문에 단 판넬 PC에 웹 화면을 띄워 현장에서 조작합니다', '제어반 문에 달린 판넬 PC의 운전 단추를 손가락으로 누르는 모습')], sp.SHOT['ko'])]),
            ('Server', '화면 뒤에서 일하는<br><span class="b">서버까지 만듭니다</span>',
             '서버는 제어반이 보낸 값을 받아 쌓고, 화면에 보여 주고, 다른 시스템에 넘겨줍니다.',
             [('fig2', '서버가 하는 네 가지 일', E + 'web-server', '네 칸짜리 서버 장 안에서 파란 데이터 상자가 들어오고, 선반에 쌓이고, 화면에 보이고, 밖으로 나가는 모습',
               [('받기', '제어반의 M262L이 암호화해 보낸 값을 받습니다'), ('쌓기', '설비별로 정리해 정해 둔 기간만큼 보관합니다'), ('보여 주기', '웹 화면과 알람으로 바로 알립니다'), ('넘겨주기', 'MES·ERP가 쓰도록 API로 내보냅니다')]),
              ('cards', [(E + 'web-house.webp', '사내 서버형', '데이터를 회사 안에 두고 외부 인터넷 없이 운영합니다. 쓰시던 서버를 활용할 수 있습니다', '공장 건물 안에 제어반과 서버, 사무용 책상이 함께 있는 그림'),
                         (E + 'web-cloud.webp', '클라우드형', '서버를 사지 않고 시작합니다. 여러 공장을 한 화면에서 봅니다', '구름 속 서버와 공장 세 곳, 제어반 옆에서 휴대폰과 노트북으로 보는 그림')], sp.NOTE['ko'])]),
            ('Next Layer', '같은 데이터 위에<br><span class="b">3D와 AI를 얹습니다</span>',
             '데이터가 서버에 쌓이면 화면은 계속 늘릴 수 있습니다. 어디까지 와 있는지 단계마다 적었습니다.',
             [('fig2', '감시 화면에서 3D 시뮬레이션까지', E + 'web-next', '받침대 네 개에 감시 화면, 제어반과 펌프의 3D 모형, 그 위에 파란 두뇌가 뜬 모형, 반투명한 예측 모형이 차례로 놓인 그림',
               [('웹 감시 화면 <em>도입 가능</em>', '지금 상태와 지난 기록을 봅니다'), ('디지털트윈 <em>시연 중</em>', '3D 모형에서 이상한 설비를 바로 찾습니다'), ('AI 이상 탐지 <em>실증 중</em>', '평소와 다른 움직임을 먼저 알아챕니다'), ('3D 시뮬레이션 <em>시연 중</em>', '조건을 바꾸면 어떻게 될지 미리 봅니다')]),
              ('links', [('ai-predictive-maintenance.html', 'AI 예지보전 안내 →')])]),
            ('Virtual Factory', '가상 공장을 돌려 보고<br><span class="b">조건도 바꿔 보세요</span>',
             '포장, 비전 검사, 로봇 적재, 자동창고가 이어진 공장을 3D로 옮겼습니다. 이상이 생기면 어느 설비인지 바로 보이고, 속도를 바꾸면 어디가 막히는지 미리 알 수 있습니다.',
             [('factory', '가상 스마트공장 3D 화면. 포장기, 컨베이어, 비전 검사, 적재 로봇, 무인운반차, 자동창고와 제어반이 한 건물 안에 있는 모습'),
              ('note', '시연용으로 꾸민 가상 공장이며 모의 데이터로 움직입니다. 실제로 만들 때는 고객사의 설비 배치와 측정값으로 만듭니다.'),
              ('links', [('digital-twin.html', '시험설비 디지털트윈 열기 →'), ('#inquiry', '우리 공장도 3D로 만들 수 있는지 묻기 →')])]),
            ('Where to Start', '지금 쓰는 시스템에 맞춰<br><span class="b">필요한 곳부터 시작합니다</span>', '',
             [('icons', [('server', 'SCADA나 MES가 있으면', '그대로 쓰시면 됩니다. 저희는 설비 데이터를 모아 API나 MQTT로 넘겨드립니다'), ('gauge', '감시 화면이 없거나 낡았으면', '웹 감시 화면과 서버부터 만듭니다. 설비 한두 대로 먼저 시작할 수 있습니다'), ('cpu', '제어반도 바꿀 때가 됐으면', '지능형 제어반을 함께 만듭니다. 현장 분석부터 시운전까지 표준 10~12주입니다')]),
              ('note', '기존 PLC의 통신 방식과 서버 사양은 현장 분석 때 확인합니다. 기간은 현장 조건에 따라 달라질 수 있습니다.')]),
        ],
        faq=[
            ('웹 SCADA란 무엇인가요?', 'SCADA는 여러 설비의 상태를 한곳에서 보고 기록하는 감시 시스템입니다. 웹 SCADA는 그 화면을 웹 브라우저로 엽니다. 보는 PC마다 전용 프로그램을 깔지 않아도 되고, 권한이 있으면 사무실 PC와 휴대폰에서도 같은 화면을 볼 수 있습니다.'),
            ('인터넷이 없는 공장에서도 쓸 수 있나요?', '네. 사내 서버형은 고객사 서버와 사내망에 설치해 외부 인터넷 없이 운영합니다. 이때 휴대폰은 사내 무선망에 연결된 곳에서 볼 수 있습니다.'),
            ('휴대폰으로 설비를 켜고 끌 수 있나요?', '사무실과 휴대폰 화면은 보기 전용으로 만듭니다. 조작은 현장 판넬 PC에서 하고, 인터록과 최종 제어 권한은 현장 PLC에 있습니다. 웹 운전 화면은 현재 시연 단계입니다.'),
            ('서버나 통신이 멈추면 설비도 멈추나요?', '아닙니다. 설비 제어는 현장 PLC가 계속합니다. 끊긴 동안의 측정값은 정해 둔 저장 용량 안에서 제어반에 보관했다가, 연결이 돌아오면 다시 보냅니다.'),
            ('비용은 무엇으로 정해지나요?', '감시할 값의 개수, 화면 수, 접속하는 사람 수, 서버를 둘 곳에 따라 달라집니다. 설비 목록과 지금 쓰는 화면 사진만 보내 주셔도 검토를 시작할 수 있습니다.'),
            ('지금 쓰는 SCADA나 HMI를 꼭 바꿔야 하나요?', '아닙니다. 잘 쓰고 계신 시스템은 그대로 두셔도 됩니다. 동인엔시스는 설비 데이터를 모아 API나 MQTT로 넘겨드리고, 화면이 없거나 바꿀 때가 된 곳만 웹 화면으로 만듭니다.'),
        ],
        links=[('equipment-data-collection.html', '설비 데이터 수집 →'), ('smart-control-panel.html', '지능형 제어반이란? →'), ('cloudlink.html', '동인엔시스 클라우드링크 →'), ('smart-factory.html', '스마트공장 구축 →')]),
    en=dict(
        title='Web SCADA and Web HMI with Server Setup | DONG-IN ENSIS',
        desc='Web SCADA opens plant monitoring screens in a browser. DONG-IN ENSIS builds the data collection, server and screens for site, office and phone. Try the demo.',
        keywords='web SCADA, web HMI, SCADA replacement, HMI replacement, plant monitoring screen, on-premises server, digital twin, equipment monitoring, Busan, DONG-IN ENSIS',
        name='Web SCADA and web HMI', crumb='Web SCADA · Web HMI', kick='Web SCADA · Web HMI', h1='Equipment Monitoring · Web SCADA<br><span class="rl">Screens and server, built together.</span>',
        key=('See your equipment on the same screen on site, in the office and on a phone.', 'We build it all, from the panel that collects the data to the server and screens.'),
        cta='Ask about screens for your plant →', demo='Try the demo screen', opt='Web SCADA / HMI', ft='Web SCADA / HMI<br><span class="b">inquiry</span>',
        fl='Tell us which equipment you want to monitor and which screens you use today. We will look at how to divide the screens and the server.',
        secs=[
            ('What Changes', 'See your equipment<br><span class="b">without walking to one PC</span>',
             '<b>Web SCADA opens plant monitoring screens in a web browser instead of a dedicated program. Web HMI does the same for the screen operators use to run equipment on site.</b> DONG-IN ENSIS stores the operating data sent by the control panel on a server, and people with access see the same screen wherever they are.',
             [('cards', [(E + 'web-pc.webp', 'When the screen lives on one PC', 'You have to go there to check the status', 'Three workers crowd around a single monitor'),
                         (E + 'web-any.webp', 'With a web screen', 'The same screen at the panel, in the office and on a phone', 'The same monitoring screen on a control panel, an office monitor and a phone')], sp.NOTE['en'])]),
            ('Live Demo', 'A pump room screen<br><span class="b">you can try yourself</span>',
             'This demo runs on simulated data. Press “Try a fault”: the temperature rises, an alarm appears, and the time you acknowledge it is recorded.',
             [('demo',), ('note', 'Your own screens are designed around your equipment and your work. The type and number of machines are enough to start a review.'), ('cta', 'Talk about screens for your plant →')]),
            ('Two Screens', 'Watching and operating<br><span class="b">are kept apart</span>',
             'Office and phone screens are view-only. Operation stays at the panel PC on site. Interlocks and final control authority always remain with the on-site PLC.',
             [('cards', [(G + 'web-office.jpg', 'Monitoring screen · the SCADA job <small class="ws-st">Available</small>', 'View process, trends, alarms and reports on the web, and download the records', 'A plant engineer watches the whole plant on a large office monitor'),
                         (G + 'web-hmi.jpg', 'Operating screen · the HMI job <small class="ws-st">In demo</small>', 'A web screen on the panel PC in the cabinet door, operated on site', 'A finger presses the start button on the panel PC in a control panel door')], sp.SHOT['en'])]),
            ('Server', 'We also build the server<br><span class="b">behind the screens</span>',
             'The server receives and stores the values sent by the control panel, shows them on screen and passes them to other systems.',
             [('fig2', 'Four jobs of the server', E + 'web-server', 'A server cabinet with four bays: blue data cubes arrive, are stored on shelves, are shown on a monitor and leave again',
               [('Receive', 'Takes in data sent encrypted by the M262L in the panel'), ('Store', 'Sorted by machine and kept for the period you set'), ('Show', 'Web screens and alarms, right away'), ('Pass on', 'Sent to MES and ERP through an API')]),
              ('cards', [(E + 'web-house.webp', 'In-house server', 'Your data stays on site and the system runs without external internet. You can use a server you already own', 'A control panel, a server rack and an office desk together inside one factory building'),
                         (E + 'web-cloud.webp', 'Cloud', 'Start without buying a server. See several plants on one screen', 'A server inside a cloud, three factories, and a worker beside a control panel viewing on a phone and a laptop')], sp.NOTE['en'])]),
            ('Next Layer', '3D and AI are added<br><span class="b">on the same data</span>',
             'Once the data is on the server, more screens can follow. Each step below shows how far we are today.',
             [('fig2', 'From monitoring screen to 3D simulation', E + 'web-next', 'Four pedestals: a monitoring screen, a 3D model of a panel and pump, the same model with a blue brain above it, and a model with a translucent preview behind it',
               [('Web monitoring <em>Available</em>', 'See the current status and past records'), ('Digital twin <em>In demo</em>', 'Spot the machine in trouble on a 3D model'), ('AI anomaly detection <em>In pilot</em>', 'Spots unusual behavior early'), ('3D simulation <em>In demo</em>', 'Preview what happens when conditions change')]),
              ('links', [('ai-predictive-maintenance.html', 'AI predictive maintenance →')])]),
            ('Virtual Factory', 'Run a virtual factory<br><span class="b">and change the conditions</span>',
             'Packing, vision inspection, robot palletizing and an automated warehouse, connected in 3D. When something goes wrong you see which machine it is. Change the speed and you see where boxes will back up.',
             [('factory', 'A virtual smart factory in 3D: packing machine, conveyors, vision inspection, palletizing robot, AGVs, automated warehouse and control panel in one building'),
              ('note', 'A virtual plant made for this demo, running on simulated data. A real one is built from your equipment layout and measured values.'),
              ('links', [('digital-twin.html', 'Open the test bench digital twin →'), ('#inquiry', 'Ask about a 3D view of your plant →')])]),
            ('Where to Start', 'Start where you need it,<br><span class="b">around what you already use</span>', '',
             [('icons', [('server', 'Already have SCADA or MES?', 'Keep using it. We collect the equipment data and pass it on by API or MQTT'), ('gauge', 'No monitoring screen, or an old one?', 'We start with web monitoring and a server. One or two machines are enough to begin'), ('cpu', 'Replacing the control panel too?', 'We build an Intelligent Control Panel with it: 10–12 weeks as standard, from site survey to commissioning')]),
              ('note', 'We check how your PLC communicates and your server specifications during the site survey. Timing depends on site conditions.')]),
        ],
        faq=[
            ('What is web SCADA?', 'SCADA is a monitoring system that shows and records the status of many machines in one place. Web SCADA opens those screens in a web browser. No dedicated program is needed on each PC, and people with access can see the same screen on an office PC or a phone.'),
            ('Does it work in a plant without internet?', 'Yes. The in-house type is installed on your server and network and runs without external internet. Phones can view it where they are connected to your in-house Wi-Fi.'),
            ('Can I start and stop equipment from a phone?', 'Office and phone screens are view-only. Operation is done at the panel PC on site, and interlocks and final control authority stay with the PLC. The web operating screen is currently in demo.'),
            ('If the server or network stops, does the equipment stop?', 'No. The on-site PLC keeps controlling the equipment. Values measured during the outage are kept in the control panel, within the storage set for it, and sent again once the connection returns.'),
            ('What determines the cost?', 'The number of values to monitor, the number of screens and users, and where the server is placed. A list of equipment and photos of your current screens are enough to begin a review.'),
            ('Do I have to replace my current SCADA or HMI?', 'No. Keep the systems that work well for you. DONG-IN ENSIS collects the equipment data and passes it on by API or MQTT, and builds web screens only where there is none or where one is due for replacement.'),
        ],
        links=[('equipment-data-collection.html', 'Equipment data collection →'), ('smart-control-panel.html', 'What is an Intelligent Control Panel? →'), ('cloudlink.html', 'DONG-IN ENSIS CloudLink →'), ('smart-factory.html', 'Smart factory →')]),
)

ap.FORM[PAGE, 'ko'] = ('감시할 설비와 대수, PLC 기종, 지금 쓰는 SCADA·HMI, 서버를 둘 곳(사내·클라우드), 희망 일정 등을 자유롭게 적어 주십시오.', '화면 구성, 서버 방식, 예상 일정')
ap.FORM[PAGE, 'en'] = ('Equipment to monitor and how many, PLC model, current SCADA or HMI, where the server should be (in-house or cloud), preferred schedule, etc.', 'Screen layout, server type, expected schedule')

_block = ap.block


def block(b, lang, up):
    k = b[0]
    if k == 'demo':
        t = '이 시연 화면은 자바스크립트가 켜져 있어야 보입니다.' if lang == 'ko' else 'This demo needs JavaScript to run.'
        return f'<div id="ws-demo" class="ws"><noscript>{t}</noscript></div>'
    if k == 'fig2':   # 큰 그림 하나 + 아래 네 칸 설명. 휴대폰에서는 두 칸씩 두 줄로 쌓은 그림(-m)을 쓴다
        _, title, src, alt, caps = b
        h = sp.exf(title, src + '.webp', alt, caps, sp.NOTE[lang], up)
        i, j = h.index('<img '), h.index('</div><dl')
        return h[:i] + f'<picture><source media="(max-width:640px)" srcset="{up}{src}-m.webp">' + h[i:j] + '</picture>' + h[j:]
    if k == 'factory':   # 가상 공장 3D. 불러오기 전에는 같은 장면의 그림이 보인다
        return f'<div id="ws-fac" class="ws">{sp.img(G + ("web-factory.webp" if lang == "ko" else "web-factory-en.webp"), b[1], up)}</div>'
    if k == 'links': return '<div class="dc-links rv">' + ''.join(f'<a href="{u}" class="btn btn-line">{t}</a>' for u, t in b[1]) + '</div>'
    return _block(b, lang, up)


ap.block = block
ap.CSS = ap.CSS.replace('</style>', '.ws-st{display:inline-block;margin-left:6px;padding:1px 7px;border:1px solid #1857A5;border-radius:4px;font-size:13px;font-weight:700;letter-spacing:0;color:#0A2A55;vertical-align:2px}</style>')


def finish(lang):
    """시연 화면 파일을 잇고, 첫 화면에 시연으로 가는 단추를 넣는다"""
    en = lang == 'en'; up = '../' if en else ''; f = f'{ap.ROOT}/{"en/" if en else ""}{PAGE}'
    s = open(f, encoding='utf-8').read()
    def once(a, b):
        nonlocal s
        assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
    once('</head>', f'<link rel="stylesheet" href="{up}css/web-scada.css?v={V}">\n</head>')
    once('</body>', f'<script src="{up}js/web-scada.js?v={V}" defer></script>\n<script type="importmap">{THREE}</script>\n<script type="module" src="{up}js/factory-ui.js?v={V}"></script>\n</body>')
    i = s.index('<div class="kicker">Virtual Factory</div>'); j = s.rindex('<section class="sec', 0, i); s = s[:j] + '<section id="factory" ' + s[j + 9:]
    once(f'<a href="#inquiry" class="btn btn-white">{P[lang]["cta"]}</a>', f'<a href="#inquiry" class="btn btn-white">{P[lang]["cta"]}</a>\n      <a href="#demo" class="btn btn-ghost">{P[lang]["demo"]}</a>')
    i = s.index('<div class="kicker">Live Demo</div>'); j = s.rindex('<section class="sec', 0, i)
    s = s[:j] + '<section id="demo" ' + s[j + 9:]
    open(f, 'w', encoding='utf-8', newline='\n').write(s)


if __name__ == '__main__':
    for lang in ('ko', 'en'): ap.make(PAGE, P, lang); finish(lang)
    subprocess.run([sys.executable, f'{ap.ROOT}/_src/seo/head_extras.py'], check=True)
