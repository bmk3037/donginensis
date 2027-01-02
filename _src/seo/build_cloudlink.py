"""동인엔시스 클라우드링크 전용 페이지 만들기 (cloudlink.html · 영문 en/cloudlink.html)

쓰는 법: python3 _src/seo/build_cloudlink.py
- 대표 요청(2026.12.25): 클라우드링크 = PLC에서 MQTT·HTTPS 방식으로 JSON·XML을 보내는 통신 프로그램. 고객사 프로젝트에 적용한 적이 있고, 지금 데이터를 보내는 고객사는 없다(대표 확인 2027.1.2). 「사용 중」이라고 쓰지 않는다.
- 이름은 늘 「동인엔시스 클라우드링크」로 처음 적는다(Mitel의 CloudLink와 구분).
- 「설비 데이터 수집」 검색어는 equipment-data-collection.html이 맡는다. 이 페이지는 「클라우드링크 · PLC MQTT · PLC HTTPS」만 노린다.
- 원격 데이터 수집 적용 사례(슈나이더 M262)는 고객사 이름 없이 쓴다(대표 요청 2026.12.29). 확인되지 않은 것은 쓰지 않는다: 그 밖의 지원 PLC 기종. OPC UA를 「완전히 대체」한다고 쓰지 않는다.
- 머리말·메뉴·문의 양식·바닥글은 build_data_collection.py의 shell()이 만든다. 메뉴에는 「설비 데이터 수집」 밑 하위 항목으로 들어 있다(2026.12.25).
"""
import html, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'diagrams'))
from build_data_collection import shell, ROOT, CSS as DC_CSS
from fig_cloudlink import figure, figure_fan

PAGE = 'cloudlink.html'
URL = f'https://donginensis.com/{PAGE}'
URL_EN = f'https://donginensis.com/en/{PAGE}'

KO = dict(
    lang='ko', src='smart-factory.html', out=PAGE,
    title='동인엔시스 클라우드링크 | PLC MQTT·HTTPS 데이터 전송',
    desc='동인엔시스 클라우드링크는 PLC 안에서 돌아가는 통신 프로그램입니다. 운전 데이터를 JSON·XML로 정리해 MQTT·HTTPS로 서버나 클라우드에 바로 보냅니다. 수집 게이트웨이가 필요 없습니다.',
    keywords='클라우드링크, 동인엔시스 클라우드링크, PLC MQTT, PLC HTTPS, PLC JSON, PLC XML, PLC 클라우드 연동, OPC UA, 게이트웨이, MES 연동, 동인엔시스',
    og_locale='ko_KR', site='동인엔시스', svc_name='동인엔시스 클라우드링크', area='대한민국',
    crumb=[('홈', 'https://donginensis.com/'), ('클라우드링크', URL)],
    form_type='클라우드링크', form_title='클라우드링크<br><span class="b">문의</span>',
    form_lead='지금 쓰는 PLC 기종과 보낼 데이터, 데이터를 받을 곳(서버·클라우드·MES)을 알려 주세요. 적용할 수 있는지 확인해 드립니다.',
)
EN = dict(
    lang='en', src='en/smart-factory.html', out=f'en/{PAGE}',
    title='CloudLink: PLC Data over MQTT & HTTPS | DONG-IN ENSIS',
    desc='DONG-IN ENSIS CloudLink runs inside the PLC and sends operating data as JSON or XML over MQTT or HTTPS straight to your server or cloud, with no gateway.',
    keywords='DONG-IN ENSIS CloudLink, PLC MQTT, PLC HTTPS, PLC JSON, PLC XML, PLC to cloud, OPC UA, gateway, MES integration',
    og_locale='en_US', site='DONG-IN ENSIS', svc_name='DONG-IN ENSIS CloudLink', area='South Korea',
    crumb=[('Home', 'https://donginensis.com/en/'), ('CloudLink', URL_EN)],
    form_type='CloudLink', form_title='CloudLink<br><span class="b">inquiry</span>',
    form_lead='Tell us your PLC model, the data to send and where it should go (server, cloud or MES). We will check whether CloudLink fits.',
)

FAQ_KO = [
    ('동인엔시스 클라우드링크란 무엇인가요?', '설비를 제어하는 PLC 안에서 돌아가는 동인엔시스의 통신 프로그램입니다. 운전 데이터를 JSON·XML로 정리해 MQTT·HTTPS로 사내 서버나 클라우드에 바로 보냅니다. 고객사의 원격 데이터 수집 프로젝트에 적용했습니다.'),
    ('PLC 데이터를 게이트웨이 없이 MQTT로 서버에 보내려면 어떻게 하나요?', 'PLC가 MQTT를 지원하면 PLC가 MQTT 브로커에 직접 접속해 보내면 됩니다. 순서는 네 단계입니다. ① PLC 기종과 펌웨어가 MQTT를 지원하는지 확인합니다. ② 보낼 항목·단위·주기를 정해 JSON 구조로 정리합니다. ③ 브로커 주소·포트와 인증 방식, TLS 암호화를 설정합니다. ④ 서버에 들어온 값과 PLC 제어 주기를 시운전에서 확인합니다. MQTT를 지원하지 않는 기존 PLC는 운전 로직을 그대로 두고, 제어반의 PLC가 값을 읽기 전용으로 받아 대신 보냅니다. <a href="plc-mqtt.html">MQTT로 보내는 방법 자세히 보기 →</a>'),
    ('OPC UA를 쓰지 않아도 되나요?', '네. 클라우드링크는 PLC가 서버로 직접 보내므로 외부 서버로 보내려고 OPC UA 수집 PC를 따로 둘 필요가 없습니다. 이미 사내 SCADA가 OPC UA로 여러 장비를 읽고 있다면 그 구성은 그대로 두고, 서버나 클라우드로 보낼 데이터에만 클라우드링크를 쓰는 방법도 검토할 수 있습니다.'),
    ('공장 내부 서버만 쓰는데, 최신 PLC에서 OPC UA로 바로 붙이면 되지 않나요?', '됩니다. 같은 공장 내부망이라면 최신 PLC의 OPC UA로 사내 서버에 직접 연결할 수 있습니다. 데이터를 받을 시스템이 한두 개라면 이 방법이 간단합니다. 웹 화면·데이터베이스·MES·분석 시스템처럼 받을 곳이 여럿이거나 나중에 외부로 넓힐 계획이 있다면, PLC가 한 번만 보내고 MQTT 브로커가 나눠 주는 클라우드링크 구조가 유리합니다.'),
    ('나중에 본사 관제나 클라우드로 넓히면 PLC 프로그램을 바꿔야 하나요?', '사내 MQTT 브로커를 두었다면 대부분 바꾸지 않아도 됩니다. PLC는 지금처럼 사내 브로커로 보내고, 브로커에서 본사나 클라우드로 이어 줍니다. 보낼 항목이나 주기를 늘릴 때는 PLC 프로그램을 고칩니다.'),
    ('외부에서 공장으로 들어오는 방화벽을 열어야 하나요?', '보통은 열지 않아도 됩니다. PLC가 안에서 밖으로 접속해 데이터를 보내는 방식이기 때문입니다. 밖으로 나가는 통신은 허용해야 하므로 받을 서버 주소와 포트를 고객사 보안 담당자와 미리 정합니다.'),
    ('클라우드링크가 맞지 않는 경우도 있나요?', '네. 초당 수천 번 재는 고속 진동 데이터나 영상처럼 큰 데이터는 전용 수집 장비(DAQ)가 맞습니다. 설비끼리 값을 주고받으며 제어하거나 기존 MES가 OPC UA를 표준으로 쓰는 경우에는 OPC UA가 알맞습니다.'),
    ('게이트웨이나 산업용 PC가 정말 없어도 되나요?', '네. 통신 프로그램이 PLC 안에서 돌아가 수집 게이트웨이나 산업용 PC가 필요 없습니다. 인터넷 연결에 쓰는 공유기·LTE 라우터 같은 통신 장비는 현장 네트워크에 따라 필요할 수 있습니다.'),
    ('MQTT와 HTTPS 중 무엇을 써야 하나요?', '받는 쪽에 맞춥니다. 여러 설비의 값을 계속 보내고 여러 시스템이 함께 받으려면 MQTT가, 이미 있는 웹 서버나 API로 보내려면 HTTPS가 알맞습니다.'),
    ('지금 쓰는 PLC에도 적용할 수 있나요?', 'PLC가 MQTT·HTTPS 통신을 지원하는지에 따라 다릅니다. 실제 적용 사례에서는 슈나이더 M262를 썼습니다. 기종과 펌웨어를 알려 주시면 확인해 드립니다. 바로 적용하기 어려운 기존 PLC는 운전 로직을 그대로 두고, 제어반의 PLC가 값을 읽기 전용으로 받아 대신 보냅니다.'),
    ('통신이 설비 제어에 영향을 주지 않나요?', '설계 단계에서 제어와 통신을 나눕니다. 제어 로직은 우선순위가 높은 작업으로, 데이터 전송은 그보다 낮은 작업으로 분리합니다. 통신량과 제어 주기는 시운전 단계에서 확인합니다.'),
    ('통신이 끊기면 데이터가 사라지나요?', '아닙니다. 통신이 끊겨도 설비 제어는 현장 PLC가 계속하고, 끊긴 동안의 측정값은 제어반에 보관했다가 연결이 복구되면 자동으로 다시 보냅니다.'),
    ('우리 MES가 받는 형식에 맞출 수 있나요?', '네. MES·서버가 받는 항목 이름과 단위, 전송 주기를 확인해 JSON·XML 구조를 맞춥니다. 받는 쪽의 연동 규격서가 있으면 검토가 빨라집니다.'),
]
FAQ_EN = [
    ('What is DONG-IN ENSIS CloudLink?', 'It is our communication program that runs inside the PLC controlling the equipment. It formats operating data as JSON or XML and sends it straight to your own server or the cloud over MQTT or HTTPS. It was deployed in a customer project for remote data collection.'),
    ('How do we send PLC data to a server over MQTT without a gateway?', 'If the PLC supports MQTT, it can connect to the MQTT broker and send the data itself. There are four steps. (1) Check that the PLC model and firmware support MQTT. (2) Decide the items, units and intervals, and arrange them as JSON. (3) Set the broker address, port, authentication and TLS encryption. (4) During commissioning, check the values arriving at the server and the PLC control cycle time. If an existing PLC does not support MQTT, its control logic stays as it is, and the PLC in our panel reads its values (read-only) and sends them instead. <a href="plc-mqtt.html">See how to send PLC data over MQTT →</a>'),
    ('Can we do without OPC UA?', 'Yes. With CloudLink the PLC sends to the server directly, so you do not need a separate OPC UA collection PC just to reach an external server. If your in-house SCADA already reads several devices over OPC UA, you can keep that setup and consider CloudLink only for data going to a server or the cloud.'),
    ('We only use an in-house server. Can we just connect a modern PLC over OPC UA?', 'Yes. Inside the same plant network, a modern PLC can connect directly to your server over OPC UA. If only one or two systems need the data, that is the simpler way. If web screens, a database, an MES and analytics all need it, or you plan to expand outside the plant later, CloudLink has the advantage: the PLC sends once and an MQTT broker passes the data on.'),
    ('If we later expand to headquarters or the cloud, must the PLC program change?', 'With an in-house MQTT broker, usually not. The PLC keeps sending to the in-house broker, and the broker links on to headquarters or the cloud. Adding items or changing intervals does require a PLC program change.'),
    ('Do we need to open the firewall to incoming connections?', 'Usually not, because the PLC connects from inside to outside to send its data. Outgoing traffic must be allowed, so we agree the server address and port with your security team in advance.'),
    ('Are there cases where CloudLink is not the right fit?', 'Yes. High-speed vibration sampled thousands of times per second, or large data such as video, needs dedicated acquisition equipment (DAQ). OPC UA is the better fit when machines exchange values to control each other, or when your MES already uses OPC UA as its standard.'),
    ('Is a gateway or industrial PC really unnecessary?', 'Yes. The communication program runs inside the PLC, so no collection gateway or industrial PC is needed. Depending on the site network, you may still need network equipment such as a router or LTE router for the internet connection.'),
    ('Should we use MQTT or HTTPS?', 'It depends on the receiving side. MQTT suits continuous data from many machines received by several systems. HTTPS suits sending to a web server or API you already have.'),
    ('Does it work with the PLC we use now?', 'It depends on whether the PLC supports MQTT or HTTPS communication. Our field deployment used a Schneider M262. Tell us the model and firmware and we will check. Where an existing PLC cannot run it, its control logic stays as it is, and the PLC in our panel reads its values (read-only) and sends them instead.'),
    ('Does communication affect equipment control?', 'Control and communication are separated at the design stage: control logic runs as a higher-priority task and data transfer as a lower one. Traffic and control cycle time are checked during commissioning.'),
    ('Is data lost if the connection drops?', 'No. The site PLC keeps controlling the equipment, and readings taken while offline are stored in the panel and resent automatically when the connection returns.'),
    ('Can you match the format our MES expects?', 'Yes. We check the field names, units and intervals your MES or server expects and match the JSON or XML structure. An interface specification from the receiving side speeds up the review.'),
]

JSON_EX = '''{
  "equipment_id": "PUMP-01",
  "timestamp": "2026-10-07T09:30:00+09:00",
  "status": "warning",
  "motor_current": 31.6,
  "bearing_temp": 48.2,
  "vibration": 4.8
}'''
XML_EX = '''<equipment id="PUMP-01">
  <timestamp>2026-10-07T09:30:00+09:00</timestamp>
  <status>warning</status>
  <motor_current unit="A">31.6</motor_current>
  <bearing_temp unit="°C">48.2</bearing_temp>
  <vibration unit="mm/s">4.8</vibration>
</equipment>'''

TX = {
    'ko': dict(
        h1='PLC에서 서버로 바로,<br><span class="rl">동인엔시스 클라우드링크</span>',
        key=('운전 데이터를 JSON·XML로 정리해 MQTT·HTTPS로 보냅니다.', '고객사 원격 데이터 수집에 적용했습니다.'),
        cta='클라우드링크 문의 →', tel='<a href="tel:0518623668" class="btn btn-ghost">전화 상담 051-862-3668</a>',
        what_h='클라우드링크란<br><span class="b">무엇인가요</span>',
        what_p='동인엔시스 클라우드링크는 설비를 제어하는 PLC 안에서 돌아가는 통신 프로그램입니다. PLC가 가진 운전 데이터를 정해진 형식으로 정리해 사내 서버나 클라우드에 직접 보냅니다. 서버로 보내려고 수집 게이트웨이나 산업용 PC를 따로 둘 필요가 없습니다.',
        feat=[('실행 위치', '설비를 제어하는 PLC 안'), ('데이터 형식', 'JSON · XML'), ('전송 방식', 'MQTT · HTTPS, 통신 구간은 TLS로 암호화'), ('받는 곳', '사내 서버 · 클라우드 · MES')],
        ex_t='보내는 데이터 예시', ex_c='구조를 보여 주기 위한 예시입니다. 항목 이름과 단위는 받는 시스템에 맞춥니다.',
        path_h='중간 장비 없이<br><span class="b">PLC가 직접 보냅니다</span>',
        path_p='외부 서버로 데이터를 보낼 때는 보통 PLC와 서버 사이에 수집 PC나 게이트웨이를 둡니다. 클라우드링크는 그 역할을 PLC 안에서 처리해, 설치하고 관리할 장비를 줄입니다.',
        case_h='원격 데이터 수집에<br><span class="b">클라우드링크를 적용했습니다</span>',
        case_tag='실제 적용 사례', case_t='수집장비 없이 PLC 하나로<br>원격 서버까지 직접 연결',
        case_p='PLC가 기계 운전 데이터를 모으고, 클라우드링크가 HTTPS·MQTT로 원격 진단·서비스 서버에 바로 보냈습니다.',
        case=[('1<small>대</small>', '제어기', 'Schneider M262'), ('0<small>대</small>', '추가 수집장비', '게이트웨이·산업용 PC 없음'), ('5<small>종</small>', '설비 쪽 수집 방식', 'Modbus · EtherNet/IP · EtherCAT · 하드와이어 · Socket')],
        cmp_h='OPC UA·게이트웨이와<br><span class="b">무엇이 다른가요</span>',
        cmp_p='세 방법은 맞는 자리가 다릅니다. 현장 구성과 데이터를 받을 곳을 보고 고르면 됩니다.',
        cols=['구분', 'OPC UA로 수집', '게이트웨이·엣지 PC', '클라우드링크'],
        rows=[('데이터 흐름', '수집 프로그램이 접속해 읽음', '게이트웨이가 읽어서 전달', 'PLC가 직접 전송'),
              ('중간 장비', '외부 서버로 보낼 때 수집 PC를 두는 경우가 많음', '게이트웨이 또는 산업용 PC', '없음'),
              ('받을 시스템이 늘 때', '시스템마다 PLC에 접속', '게이트웨이가 나눠 줌', 'PLC는 한 번만 보내고 브로커가 나눠 줌(MQTT)'),
              ('데이터 형식', 'OPC UA 규격', '제품마다 다름', 'JSON · XML'),
              ('이럴 때 맞음', '사내 SCADA가 여러 장비를 같은 규격으로 읽을 때', '기존 PLC 여러 대를 그대로 두고 모을 때', '제어반을 새로 만들거나 바꾸고, 서버로 바로 보낼 때')],
        on_h='공장 내부 서버만 쓴다면<br><span class="b">OPC UA로 충분할까요</span>',
        on_p='최신 PLC라면 OPC UA로 사내 서버에 직접 연결할 수 있습니다. 받을 시스템이 한두 개라면 그 방법이 간단합니다. 시스템이 늘어날 공장이라면, 외부 인터넷이 없는 폐쇄망(온프레미스)에서도 다음 네 가지 차이가 있습니다.',
        on=[('PLC는 한 번만 보냅니다', 'PLC가 사내 서버의 MQTT 브로커에 데이터를 보내면, 웹 화면·데이터베이스·MES가 브로커에서 받아 갑니다. 시스템이 늘어도 PLC 접속은 늘지 않습니다.'),
            ('웹과 분석 시스템이 바로 씁니다', 'JSON은 웹·데이터베이스·AI 개발자가 늘 쓰는 형식입니다. 받는 쪽에서 따로 변환하는 일을 줄입니다.'),
            ('밖으로 넓혀도 PLC는 그대로입니다', '나중에 본사 관제나 클라우드로 넓힐 때는 사내 브로커에서 이어 줍니다. PLC가 안에서 밖으로 보내므로, 외부에서 들어오는 방화벽도 보통 열지 않습니다.'),
            ('멈출 수 있는 장비가 줄어듭니다', '열과 먼지, 정전이 있는 현장에 중계용 PC를 두지 않습니다. 운영체제 업데이트와 저장장치 교체처럼 따로 챙길 일도 줄어듭니다.')],
        way_h='MQTT와 HTTPS,<br><span class="b">받는 쪽에 맞춥니다</span>',
        ways=[('MQTT', '계속 보내는 데이터에', '여러 설비의 값을 짧은 주기로 계속 보낼 때 알맞습니다. 한 번 보낸 값을 모니터링·MES·분석 시스템이 함께 받을 수 있습니다.'),
              ('HTTPS', '이미 있는 웹 서버·API에', '고객사 웹 서버나 API로 보낼 때 알맞습니다. 웹에서 널리 쓰는 방식이라 기존 IT 시스템에 연결하기 쉽습니다.')],
        prep_h='적용 전에<br><span class="b">네 가지를 확인합니다</span>',
        prep=[('PLC', '기종과 펌웨어, MQTT·HTTPS 지원 여부'), ('보낼 데이터', '전류·온도·진동·운전 상태 등 항목과 주기'), ('받을 곳', '사내 서버·클라우드·MES와 연동 규격'), ('네트워크·보안', '공장망 구성, 인증 방식, 보안 정책')],
        faq_h='클라우드링크<br><span class="b">자주 묻는 질문</span>',
        links=[('equipment-data-collection.html', '설비 데이터 수집 →'), ('web-scada.html', '웹 SCADA · 웹 HMI →'), ('partner.html', 'MES·AI 기업 협업 →'), ('plc-programming.html', 'PLC 프로그램 개발 →'), ('control-panel-manufacturing.html', '제어반 제작 →')],
    ),
    'en': dict(
        h1='Straight from PLC to server:<br><span class="rl">DONG-IN ENSIS CloudLink</span>',
        key=('Operating data as JSON or XML, sent over MQTT or HTTPS.', 'Deployed at a customer site for remote data collection.'),
        cta='Ask about CloudLink →', tel='<a href="tel:+82518623668" class="btn btn-ghost">Call +82-51-862-3668</a>',
        what_h='What is<br><span class="b">CloudLink?</span>',
        what_p='DONG-IN ENSIS CloudLink is a communication program that runs inside the PLC controlling the equipment. It puts the operating data held by the PLC into an agreed format and sends it directly to your own server or the cloud. You do not need a separate collection gateway or industrial PC to reach the server.',
        feat=[('Where it runs', 'Inside the PLC that controls the equipment'), ('Data format', 'JSON or XML'), ('Transport', 'MQTT or HTTPS, encrypted with TLS'), ('Destination', 'Your own server, the cloud or an MES')],
        ex_t='Example of the data sent', ex_c='Shown to illustrate the structure. Field names and units are matched to the receiving system.',
        path_h='No device in between:<br><span class="b">the PLC sends directly</span>',
        path_p='To send data to an external server, a collection PC or gateway is usually placed between the PLC and the server. CloudLink does that job inside the PLC, leaving fewer devices to install and manage.',
        case_h='CloudLink in the field:<br><span class="b">remote data collection</span>',
        case_tag='In the field', case_t='One PLC, no collection device,<br>straight to the remote server',
        case_p='The PLC collected machine operating data, and CloudLink sent it over HTTPS and MQTT straight to a remote diagnostics and service server.',
        case=[('1', 'Controller', 'Schneider M262'), ('0', 'Extra collection devices', 'No gateway or industrial PC'), ('5', 'Equipment-side methods', 'Modbus · EtherNet/IP · EtherCAT · hard-wired · Socket')],
        cmp_h='How it differs from<br><span class="b">OPC UA and gateways</span>',
        cmp_p='Each method has its place. Choose by your site setup and where the data needs to go.',
        cols=['', 'Collecting over OPC UA', 'Gateway or edge PC', 'CloudLink'],
        rows=[('Data flow', 'A collection program connects and reads', 'The gateway reads and forwards', 'The PLC sends directly'),
              ('Device in between', 'Often a collection PC when sending to an external server', 'Gateway or industrial PC', 'None'),
              ('When systems are added', 'Each system connects to the PLC', 'The gateway passes data on', 'The PLC sends once and a broker passes it on (MQTT)'),
              ('Data format', 'OPC UA specification', 'Varies by product', 'JSON or XML'),
              ('Best for', 'In-house SCADA reading many devices in one standard', 'Collecting from several existing PLCs left as they are', 'New or replacement panels sending straight to a server')],
        on_h='In-house server only:<br><span class="b">is OPC UA enough?</span>',
        on_p='A modern PLC can connect straight to your in-house server over OPC UA, and with one or two receiving systems that is the simpler way. If more systems will need the data, there are four differences, even on a closed on-premises network with no internet.',
        on=[('The PLC sends only once', 'The PLC sends data to an MQTT broker on your server, and web screens, the database and the MES receive it from the broker. Adding systems does not add PLC connections.'),
            ('Web and analytics systems use it as is', 'JSON is the everyday format for web, database and AI developers, so there is less conversion work on the receiving side.'),
            ('The PLC stays the same when you expand', 'To reach headquarters or the cloud later, the in-house broker links onward. The PLC sends from inside to outside, so incoming firewall ports usually stay closed.'),
            ('Fewer devices that can stop', 'There is no relay PC in a place with heat, dust and power cuts, and no separate operating system updates or storage replacements to look after.')],
        way_h='MQTT or HTTPS:<br><span class="b">matched to the receiver</span>',
        ways=[('MQTT', 'For continuous data', 'Suits values from many machines sent continuously at short intervals. Monitoring, MES and analytics systems can all receive the same message.'),
              ('HTTPS', 'For an existing web server or API', 'Suits sending to your own web server or API. It is widely used on the web, so it is easy to connect to existing IT systems.')],
        prep_h='Four things<br><span class="b">we check first</span>',
        prep=[('PLC', 'Model, firmware and MQTT or HTTPS support'), ('Data to send', 'Items such as current, temperature, vibration and run status, and intervals'), ('Destination', 'Your server, cloud or MES and its interface specification'), ('Network and security', 'Plant network layout, authentication and security policy')],
        faq_h='CloudLink<br><span class="b">FAQ</span>',
        links=[('equipment-data-collection.html', 'Equipment data collection →'), ('web-scada.html', 'Web SCADA · Web HMI →'), ('partner.html', 'For MES and AI partners →'), ('plc-programming.html', 'PLC programming →'), ('control-panel-manufacturing.html', 'Control panel manufacturing →')],
    ),
}

CSS = (DC_CSS.replace('</style>', '')
       .replace('#dcflow', '#clflow')
       + '.cl-ex{min-width:0;background:#fff;border:1px solid var(--line);border-radius:10px;padding:20px 22px}'
         '.cl-ex h3{margin:0 0 12px;font-size:17px;color:var(--ink)}.cl-ex b{display:inline-block;margin:0 0 6px;font-size:13px;color:#1857A5;background:var(--blue-l);border-radius:6px;padding:4px 9px}'
         '.cl-ex pre{margin:0 0 16px;padding:14px 16px;overflow-x:auto;background:#F5F7FA;border:1px solid var(--line);border-radius:8px;font:13px/1.65 ui-monospace,Menlo,Consolas,monospace;color:#0A2A55}'
         '.cl-ex p{margin:0;font-size:13px;line-height:1.6;color:var(--sub)}'
         '@media (max-width:900px){#clfan .sf-pc{display:none}#clfan .sf-m{display:block}}#clfan{margin-top:24px}.cl-on h3{font-size:19px;line-height:1.4}.cl-two.cl-on p{margin-top:10px}'
         '.cl-two{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:32px}.cl-two article{background:#fff;border:1px solid var(--line);border-radius:10px;padding:26px 28px}'
         '.cl-two h3{margin:0;font-size:24px;color:#1857A5}.cl-two b{display:block;margin:4px 0 10px;font-size:17px;color:var(--ink)}.cl-two p{margin:0;font-size:15.5px;line-height:1.7;color:var(--sub)}'
         '.feat .ic svg{width:22px;height:22px}.cl-two .cic{width:42px;height:42px;border-radius:10px;margin-bottom:14px}.cl-two .cic svg{width:22px;height:22px}'
         '@media (max-width:640px){.cl-two{grid-template-columns:1fr}.cl-two article{padding:20px}.cl-ex{padding:16px}.cl-ex pre{font-size:12px;padding:12px}}'
         '</style>')


def cmp_html(X, label):
    c, rows = X['cols'], X['rows']
    out = (f'<div class="dc-cmp rv" role="region" aria-label="{label}" tabindex="0"><table><thead><tr>' + ''.join(f'<th>{x}</th>' for x in c) + '</tr></thead><tbody>'
           + ''.join(f'<tr><th>{h}</th><td>{a}</td><td>{b}</td><td class="me">{m}</td></tr>' for h, a, b, m in rows) + '</tbody></table></div>')
    out += '\n    <ul class="dc-cmp-m rv">' + ''.join(
        f'<li{" class=" + chr(34) + "me" + chr(34) if k == 3 else ""}><b>{c[k]}</b>' + ''.join(f'<span>{r[0]}: {r[k]}</span>' for r in rows) + '</li>' for k in (1, 2, 3)) + '</ul>'
    return out


# 글 카드 아이콘(2026.12.25): better-icons의 lucide 선 아이콘(24칸) — 도식 kit.ICON과 같은 모양·굵기라 섞어 써도 맞는다.
LUCIDE = {
    'braces': '<path d="M8 3H7a2 2 0 0 0-2 2v5a2 2 0 0 1-2 2a2 2 0 0 1 2 2v5c0 1.1.9 2 2 2h1m8 0h1a2 2 0 0 0 2-2v-5c0-1.1.9-2 2-2a2 2 0 0 1-2-2V5a2 2 0 0 0-2-2h-1"/>',
    'send': '<path d="M10.03 15.76a3 3 0 0 0-1.8-1.8l-5.71-2.08a1 1 0 0 1 .1-1.8l17-7a1 1 0 0 1 1.3 1.3l-7 17a1 1 0 0 1-1.86-.04zM20.7 3.3L9.34 14.66"/>',
    'server': '<rect width="20" height="8" x="2" y="2" rx="2"/><rect width="20" height="8" x="2" y="14" rx="2"/><path d="M6 6h.01M6 18h.01"/>',
    'share': '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.59 13.51l6.83 3.98m-.01-10.98l-6.82 3.98"/>',
    'chartline': '<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="m19 9l-5 5l-4-4l-3 3"/>',
    'globe': '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20a14.5 14.5 0 0 0 0-20M2 12h20"/>',
    'shieldok': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12l2 2l4-4"/>',
    'tower': '<path d="M4.9 16.1C1 12.2 1 5.8 4.9 1.9m2.9 2.8a6.14 6.14 0 0 0-.8 7.5"/><circle cx="12" cy="9" r="2"/><path d="M16.2 4.8c2 2 2.26 5.11.8 7.47M19.1 1.9a9.96 9.96 0 0 1 0 14.1m-9.6 2h5M8 22l4-11l4 11"/>',
    'lock': '<rect width="18" height="11" x="3" y="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
}
FEAT_IC = ['panel', 'braces', 'send', 'server']          # 실행 위치 · 데이터 형식 · 전송 방식 · 받는 곳
ON_IC = ['share', 'chartline', 'globe', 'shieldok']      # 한 번만 보냄 · 바로 씀 · 밖으로 넓힘 · 장비 줄어듦
WAY_IC = ['tower', 'lock']                               # MQTT · HTTPS


def svg_ic(k, sw='1.8'):
    from kit import ICON
    inner = LUCIDE.get(k) or ICON[k]
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>'


def body(lang, faq_html, icons):
    X = TX[lang]
    feat = ''.join(f'<li><span class="ic">{svg_ic(FEAT_IC[i])}</span><div><b>{h}</b><span>{t}</span></div></li>' for i, (h, t) in enumerate(X['feat']))
    ways = ''.join(f'<article><div class="cic" aria-hidden="true">{svg_ic(WAY_IC[i])}</div><h3>{a}</h3><b>{b}</b><p>{c}</p></article>' for i, (a, b, c) in enumerate(X['ways']))
    prep = ''.join(f'<div class="proc-item"><div class="cic" aria-hidden="true">{icons[i]}</div><h4>{h}</h4><p>{t}</p></div>' for i, (h, t) in enumerate(X['prep']))
    links = ''.join(f'<a href="{u}" class="btn btn-line">{t}</a>' for u, t in X['links'])
    label = 'OPC UA·게이트웨이·클라우드링크 비교' if lang == 'ko' else 'Comparison of OPC UA, gateway and CloudLink'

    def sec(cls, kicker, h, inner, lead=''):
        lead = f'\n      <p class="lead">{lead}</p>' if lead else ''
        return (f'<section class="{cls}">\n  <div class="wrap">\n    <div class="rv">\n      <div class="kicker">{kicker}</div>\n      <h2 class="h2">{h}</h2>{lead}\n    </div>\n'
                f'    {inner}\n  </div>\n</section>\n\n')
    return (f'''<section class="sub-hero">
  <div class="wrap">
    <div class="kicker">CloudLink</div>
    <h1>{X['h1']}</h1>
    <p class="hero-key"><span>{X['key'][0]}</span> <span>{X['key'][1]}</span></p>
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:34px">
      <a href="#inquiry" class="btn btn-white">{X['cta']}</a>
      {X['tel']}
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap prod-grid">
    <div class="rv">
      <div class="kicker">What</div>
      <h2 class="h2">{X['what_h']}</h2>
      <p class="lead">{X['what_p']}</p>
      <ul class="feat">{feat}</ul>
    </div>
    <div class="cl-ex rv"><h3>{X['ex_t']}</h3><b>JSON</b><pre tabindex="0">{html.escape(JSON_EX, quote=False)}</pre><b>XML</b><pre tabindex="0">{html.escape(XML_EX, quote=False)}</pre><p>{X['ex_c']}</p></div>
  </div>
</section>

''' + sec('sec prob', 'How', X['path_h'], figure(lang), X['path_p'])
        + sec('sec arch', 'Reference', X['case_h'], f'<div class="proof rv"><div class="proof-l"><span class="tag">{X["case_tag"]}</span><b>{X["case_t"]}</b><p>{X["case_p"]}</p></div>'
              '<ul class="proof-r">' + ''.join(f'<li><b>{n}</b><span>{h}</span><em>{t}</em></li>' for n, h, t in X['case']) + '</ul></div>')
        + sec('sec', 'Comparison', X['cmp_h'], cmp_html(X, label), X['cmp_p'])
        + sec('sec prob', 'On-premises', X['on_h'], figure_fan(lang) + '\n    <div class="cl-two cl-on rv">' + ''.join(f'<article><div class="cic" aria-hidden="true">{svg_ic(ON_IC[i])}</div><h3>{h}</h3><p>{t}</p></article>' for i, (h, t) in enumerate(X['on'])) + '</div>', X['on_p'])
        + sec('sec', 'Transport', X['way_h'], f'<div class="cl-two rv">{ways}</div>')
        + sec('sec proc', 'Check', X['prep_h'], f'<div class="proc-grid rv" style="grid-template-columns:repeat(auto-fit,minmax(200px,1fr))">{prep}</div>')
        + sec('sec', 'FAQ', X['faq_h'], f'<div class="faq rv">{faq_html}</div>\n    <div class="dc-links rv">{links}</div>'))


def prep_icons():
    """확인할 네 가지 아이콘: 도식 도구(kit.ICON)의 선 아이콘을 절차 칸에 맞춰 쓴다"""
    from kit import ICON
    return [f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICON[k]}</svg>'
            for k in ('panel', 'dash', 'cloud', 'shield')]


if __name__ == '__main__':
    for L, faq in ((KO, FAQ_KO), (EN, FAQ_EN)):
        _, top, faq_html, bottom = shell(L, faq, page=PAGE, css=CSS, og='img/news/news-plc-data-collection_og.jpg?v=20270102b')
        page = top + body(L['lang'], faq_html, prep_icons()).rstrip() + '\n' + bottom
        # 문의 양식 관심 분야 맨 앞에 클라우드링크 항목(공통 양식은 smart-factory.html에서 가져오므로 여기서만 더함)
        opt = ('클라우드링크 (MQTT·HTTPS 서버 연동)' if L['lang'] == 'ko' else 'CloudLink (MQTT / HTTPS to server)')
        first = re.search(r'<label><input type="checkbox" name="interest"', page)
        assert first, '관심 분야 선택지를 찾지 못함'
        page = page[:first.start()] + f'<label><input type="checkbox" name="interest" value="{opt}" checked> {opt}</label>' + page[first.start():]
        open(f'{ROOT}/{L["out"]}', 'w', encoding='utf-8').write(page)
        print('->', L['out'], len(page))
    subprocess.run([sys.executable, f'{ROOT}/_src/seo/head_extras.py'], check=True)
    subprocess.run([sys.executable, f'{ROOT}/_src/diagrams/explain_figs.py'], check=True)   # 이해 돕는 그림 칸 다시 넣기(위 비교표·비교 도식도 여기서 그림 카드로 바뀐다 — 글은 explain_figs.py의 SWAPS에서 고친다)
