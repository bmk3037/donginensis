"""설비 데이터 수집 전용 페이지 만들기 (equipment-data-collection.html · 영문 en/equipment-data-collection.html)

쓰는 법: python3 _src/seo/build_data_collection.py
- 대표 지시(2026.12.16): 「데이터 수집 관련 검색은 무조건 우리가 1등」 → 「설비 데이터 수집」 검색어를 이 페이지 하나가 맡는다.
- 머리말·바닥글·문의 양식·데이터 경로 그림은 smart-factory.html(영문 en/smart-factory.html)에서 가져온다. 그 페이지의 머리말·바닥글이 바뀌면 다시 실행한다.
- 본문 사실은 홈페이지에 이미 있는 것만 쓴다(실제 적용 사례 수치, 수집 방식 5종, MQTT·HTTPS + TLS, 통신 끊김 시 보관 후 재전송, 10~12주).
  「국내 1위·유일·최초」 같은 말은 쓰지 않는다. OPC UA는 쓰지 않는다(동인은 OPC UA를 쓰지 않음). AI 이상탐지는 실증(PoC).
"""
import json, os, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
PAGE = 'equipment-data-collection.html'
URL = f'https://donginensis.com/{PAGE}'
URL_EN = f'https://donginensis.com/en/{PAGE}'


def cut(s, a, b):
    i = s.index(a); j = s.index(b, i) + len(b); return s[i:j]


def strip(x):
    return html.unescape(re.sub(r'<[^>]+>', '', x))


KO = dict(
    lang='ko', src='smart-factory.html', out=PAGE, pre='',
    title='설비 데이터 수집 업체 | PLC 데이터 수집·MES 연동 | 동인엔시스',
    desc='설비 데이터 수집을 설계부터 시운전까지 맡는 부산 업체입니다. 데이터 수집 게이트웨이 없이 제어반 PLC가 온도·전류·진동을 서버로 바로 보내고, 스마트공장 데이터 수집과 MES 연동까지 이어 줍니다.',
    keywords='설비 데이터 수집, PLC 데이터 수집, 공장 데이터 수집, 생산설비 데이터 수집, 데이터 수집 게이트웨이, Modbus 데이터 수집, MQTT, 설비 모니터링, MES 연동, 지능형 제어반, 동인엔시스',
    og_locale='ko_KR', site='동인엔시스',
    svc_name='설비 데이터 수집', area='대한민국',
    crumb=[('홈', 'https://donginensis.com/'), ('설비 데이터 수집', URL)],
    form_type='설비 데이터 수집', form_title='설비 데이터 수집<br><span class="b">문의</span>',
    form_lead='연결할 설비와 지금 쓰는 PLC·인버터, 데이터를 보낼 곳(서버·MES)을 알려 주세요. 수집할 항목과 방법을 정리해 드립니다.',
)
EN = dict(
    lang='en', src='en/smart-factory.html', out=f'en/{PAGE}', pre='../',
    title='Equipment Data Collection from PLCs | DONG-IN ENSIS',
    desc='Equipment data collection without a separate gateway: PLC data collection of motor temperature, current, vibration and status, sent to your server or MES.',
    keywords='equipment data collection, PLC data collection, factory data collection, data collection gateway, Modbus, MQTT, equipment monitoring, MES integration, DONG-IN ENSIS',
    og_locale='en_US', site='DONG-IN ENSIS',
    svc_name='Equipment data collection', area='South Korea',
    crumb=[('Home', 'https://donginensis.com/en/'), ('Equipment data collection', URL_EN)],
    form_type='Equipment data collection', form_title='Equipment data collection<br><span class="b">inquiry</span>',
    form_lead='Tell us which machines to connect, the PLCs and drives you use now, and where the data should go (server or MES). We will outline what to collect and how.',
)

FAQ_KO = [
    ('설비 데이터 수집이란 무엇인가요?', '설비 데이터 수집은 모터·펌프·송풍기 같은 설비가 돌아가는 동안 나오는 온도·전류·진동·운전 상태 같은 값을 정해진 주기로, 또는 상태가 바뀔 때마다 자동으로 기록해 서버로 보내는 일입니다. 동인엔시스는 설비를 제어하는 PLC가 이 일을 함께 맡게 합니다. 사람이 점검표에 손으로 적던 값을 24시간 빠짐없이 남기고, 기준을 벗어나면 바로 알 수 있게 됩니다.'),
    ('설비 데이터를 수집하는 방법에는 무엇이 있나요?', '크게 세 가지입니다. ① 설비에 센서를 따로 붙이는 방법은 몇 대만 빨리 시험할 때 맞습니다. ② 게이트웨이나 수집 PC가 PLC 값을 읽어 가는 방법은 기존 제어반을 그대로 둘 때 맞습니다. ③ MQTT 같은 통신을 지원하는 제어반의 PLC가 서버로 직접 보내는 방법은 제어반을 새로 만들거나 바꿀 때 맞습니다. 동인엔시스는 주로 세 번째 방법으로 구축합니다. <a href="plc-mqtt.html">PLC 데이터를 MQTT로 보내는 방법 →</a>'),
    ('설비 데이터 수집 업체를 고를 때 무엇을 확인해야 하나요?', '네 가지를 확인하면 됩니다. ① 지금 쓰는 PLC·인버터에서 값을 읽을 수 있는지 ② 기존 운전 로직을 건드리지 않는지 ③ 통신이 끊긴 동안의 기록이 남는지 ④ 제어반 제작과 현장 설치, 시운전까지 한 곳에서 맡는지입니다. 동인엔시스는 제어반을 직접 설계·제작하는 회사라 현장 분석부터 시운전까지 한 번에 맡습니다.'),
    ('부산·경남이 아닌 공장도 데이터 수집을 맡길 수 있나요?', '네, 협의할 수 있습니다. 부산 본사와 양산·기장 공장을 기반으로 부산·경남(김해·양산·창원 등) 현장을 맡고, 다른 지역 공장도 현장 조건을 확인한 뒤 협의합니다.'),
    ('일반 센서만 붙여서 데이터를 모으면 되지 않나요?', '설비 몇 대를 빨리 시험해 볼 때는 센서만 붙이는 방법도 좋습니다. 다만 센서는 값만 알 뿐 설비에 어떤 지령이 내려졌는지는 모릅니다. 진동이 올라도 부하가 바뀐 것인지 이상인지 구분하기 어렵습니다. 지능형 제어반은 설비를 제어하는 PLC가 지령·상태·알람과 측정값을 같은 시각에 함께 기록해, 값이 왜 그렇게 나왔는지까지 알 수 있습니다.'),
    ('Edge 게이트웨이를 쓰는 것과 무엇이 다른가요?', 'Edge 게이트웨이는 제어반 밖에 장비를 하나 더 두고 PLC·인버터의 값을 읽어 서버로 넘깁니다. 지능형 제어반은 제어와 데이터를 한 번에 다룹니다. 설비를 제어하는 PLC가 직접 서버로 데이터를 보내므로 게이트웨이의 설치·장애·보안 업데이트를 따로 관리할 필요가 없고, 제어 지령과 결과가 함께 남습니다.'),
    ('동인엔시스 클라우드링크란 무엇인가요?', '설비를 제어하는 PLC 안에서 돌아가는 동인엔시스의 통신 프로그램입니다. 운전 데이터를 JSON·XML로 정리해 MQTT·HTTPS로 사내 서버나 클라우드에 바로 보냅니다. 통신 구간은 TLS로 암호화하고, 별도 수집 게이트웨이나 산업용 PC가 필요 없습니다. <a href="cloudlink.html">클라우드링크 자세히 보기 →</a>'),
    ('어떤 데이터를 모을 수 있나요?', '모터 권선온도(U·V·W), 베어링 온도, 회전속도, 전압·전류·전력량, 진동, 대기 온습도, 운전·정지 같은 상태신호를 24시간 기록합니다. PLC·인버터(VFD)·EOCR·센서·계측기에서 읽을 수 있는 값이면 대부분 모을 수 있고, 측정값이 없는 항목은 센서 추가가 필요한지 현장에서 검토합니다.'),
    ('별도 수집 게이트웨이나 산업용 PC가 꼭 필요한가요?', '아닙니다. 지능형 제어반은 설비를 제어하는 PLC가 데이터 수집과 전송까지 함께 맡아, 게이트웨이나 산업용 PC 없이 서버로 바로 보냅니다. 관리할 장비가 늘지 않고 배선과 고장 지점도 줄어듭니다.'),
    ('기존 PLC 프로그램을 바꾸지 않고 데이터를 모을 수 있나요?', '네. 기존 PLC의 운전 로직은 그대로 두고, 프로그램 백업과 주소 분석을 거쳐 통신으로 읽기 전용 데이터를 꺼냅니다(지멘스 S7-300 등). 통신 포트가 없는 기종은 통신 어댑터를 더하고, 기존 PLC에 없는 데이터는 신규 수집용 PLC가 설비 신호를 직접 받아 채웁니다.'),
    ('오래된 설비도 데이터를 수집할 수 있나요?', '네. 기존 PLC·인버터의 통신 방식과 읽을 수 있는 신호를 먼저 확인합니다. 통신이 되는 설비는 지능형 제어반의 Master PLC가 받아 한 번에 올리고, 통신이 없는 설비는 하드와이어 신호나 센서 추가로 수집합니다.'),
    ('어떤 통신 방식을 지원하나요?', '현장 설비와는 Modbus(TCP/RTU)·EtherNet/IP·EtherCAT·하드와이어·Socket 방식으로 데이터를 받습니다(실제 적용 사례 기준 5종). 서버로는 MQTT·HTTPS로 보내며 통신 구간은 TLS로 암호화합니다.'),
    ('통신이 끊기면 데이터가 사라지나요?', '아닙니다. 통신이 끊겨도 설비 제어는 현장 PLC가 계속하고, 끊긴 동안의 측정값은 제어반에 보관했다가 연결이 복구되면 자동으로 다시 보냅니다.'),
    ('수집한 데이터를 MES·ERP로 보낼 수 있나요?', '네. 모은 데이터를 표준 구조로 정리해 DataHub(클라우드 또는 고객사 서버)에 저장하고, API(REST·WebSocket)로 MES·ERP·AI 분석·디지털트윈에 보냅니다. MES·AI 기업과 함께할 때는 현장 설비 연동(OT) 구간을 맡습니다.'),
    ('외부 클라우드를 쓸 수 없는 공장도 되나요?', '네. 온프레미스형으로 고객사 서버나 사내망에 설치해 외부 인터넷 없이 운영할 수 있습니다. 클라우드형도 LTE로 사내망과 분리해 연결할 수 있습니다. <a href="cloudlink.html">내부 서버만 쓸 때 OPC UA와 비교 →</a>'),
    ('구축 기간은 얼마나 걸리나요?', '지능형 제어반 표준 일정으로 현장 분석 1주, 제어반 제작 5주, 서버 구성 2주, 시운전·안정화 2~4주로 10~12주입니다. 설비 1~2대로 먼저 시작해 같은 구조로 늘려 갈 수 있습니다. 현장 조건에 따라 달라질 수 있습니다.'),
]
FAQ_EN = [
    ('What is equipment data collection?', 'Equipment data collection means automatically recording values such as temperature, current, vibration and run status while motors, pumps and blowers operate, at set intervals or whenever a state changes, and sending them to a server. At DONG-IN ENSIS, the PLC that controls the equipment does this as well. Values once written by hand on check sheets are kept 24 hours a day, and you know at once when a reading goes out of range.'),
    ('What methods are there for collecting equipment data?', 'There are three main ways. ① Adding separate sensors suits a quick trial on a few machines. ② Having a gateway or collection PC read PLC values suits cases where the existing panel stays as it is. ③ Having a PLC that supports protocols such as MQTT send data straight to the server suits new or replacement panels. DONG-IN ENSIS mainly builds the third. <a href="plc-mqtt.html">How to send PLC data over MQTT →</a>'),
    ('What should we check when choosing an equipment data collection company?', 'Check four things: (1) whether values can be read from the PLCs and drives you already use, (2) whether the existing control logic stays untouched, (3) whether records survive a communication outage, and (4) whether one company handles panel building, installation and commissioning. DONG-IN ENSIS designs and builds control panels itself, so it covers everything from site survey to commissioning.'),
    ('Do you work with factories outside Busan and Gyeongnam?', 'Yes, by arrangement. We work from our Busan head office and our Yangsan and Gijang factories, mainly in Busan and Gyeongnam. For other regions we check the site conditions first and then agree on the scope.'),
    ('Can we just attach sensors to collect data?', 'Add-on sensors are a good way to try a few machines quickly. But a sensor only knows its value, not what the equipment was commanded to do, so it is hard to tell a load change from a fault when vibration rises. In the Intelligent Control Panel, the PLC that controls the equipment records commands, status, alarms and readings at the same moment, so you can see why a value came out the way it did.'),
    ('How is this different from using an edge gateway?', 'An edge gateway adds a separate device outside the panel that reads values from PLCs and drives and passes them to the server. The Intelligent Control Panel handles control and data in one: the controlling PLC sends data straight to the server, so there is no gateway to install, troubleshoot or patch, and commands and results are kept together.'),
    ('What is DONG-IN ENSIS CloudLink?', 'It is our communication program that runs inside the PLC controlling the equipment. It formats operating data as JSON or XML and sends it straight to your own server or the cloud over MQTT or HTTPS. The link is encrypted with TLS, and no separate collection gateway or industrial PC is needed. <a href="cloudlink.html">More about CloudLink →</a>'),
    ('What data can be collected?', 'Motor winding temperature (U, V, W), bearing temperature, speed, voltage, current and energy, vibration, ambient temperature and humidity, and run/stop status are recorded 24 hours a day. Most values readable from PLCs, drives (VFDs), motor protection relays, sensors and meters can be collected; where a measurement is missing, we check on site whether a sensor needs to be added.'),
    ('Do we need a separate data collection gateway or industrial PC?', 'No. In the Intelligent Control Panel the PLC that controls the equipment also collects and transmits the data, sending it straight to the server without a gateway or industrial PC. There are no extra devices to manage, and fewer wiring and failure points.'),
    ('Can data be collected without changing the existing PLC program?', 'Yes. The existing PLC logic stays as it is. After backing up the program and analyzing the addresses, we extract read-only data over communication (Siemens S7-300 and others). Models without a communication port get an added adapter, and data the existing PLC does not have is filled in by a new data-collection PLC that takes equipment signals directly.'),
    ('Can we collect data from older equipment?', 'Yes. We first check the protocols and readable signals of the existing PLCs and drives. Equipment that can communicate is read by the panel’s master PLC and sent in one stream; equipment without communication is collected through hard-wired signals or added sensors.'),
    ('Which protocols are supported?', 'On the equipment side we read data over Modbus (TCP/RTU), EtherNet/IP, EtherCAT, hard-wired signals and Socket (five methods in our field deployment). To the server we send over MQTT and HTTPS, with TLS encryption on the link.'),
    ('Is data lost if the connection drops?', 'No. The site PLC keeps controlling the equipment, and readings taken while offline are stored in the panel and resent automatically when the connection returns.'),
    ('Can collected data go to our MES or ERP?', 'Yes. Collected data is organized into a standard structure and stored in the DataHub (cloud or your own server), then delivered through an API (REST and WebSocket) to MES, ERP, AI analytics and digital twins. When working with MES and AI companies, we handle the field (OT) side.'),
    ('What if our plant cannot use an external cloud?', 'The on-premises option installs on your own server or internal network and runs without an internet connection. The cloud option can also connect over LTE, separate from your plant network. <a href="cloudlink.html">OPC UA compared for in-house servers →</a>'),
    ('How long does it take?', 'In our standard Intelligent Control Panel schedule: site review 1 week, panel building 5 weeks, server setup 2 weeks, commissioning and stabilization 2–4 weeks, for 10–12 weeks in total. You can start with one or two machines and expand on the same structure. Timing depends on site conditions.'),
]

BODY_KO = '''<section class="sub-hero">
  <div class="wrap">
    <div class="kicker">Equipment Data Collection</div>
    <h1>설비 데이터 수집,<br><span class="rl">제어반 PLC에서 바로</span> 시작합니다.</h1>
    <p class="hero-key"><span>게이트웨이 없이 MQTT·HTTPS로 서버에 바로 보냅니다.</span> <span>모은 데이터는 MES 연동까지 이어집니다.</span></p>
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:34px">
      <a href="#inquiry" class="btn btn-white">설비 데이터 수집 문의 →</a>
      <a href="tel:0518623668" class="btn btn-ghost">전화 상담 051-862-3668</a>
    </div>
  </div>
</section>

<section class="sec prob">
  <div class="wrap">
    <div class="rv">
      <div class="kicker">Check</div>
      <h2 class="h2">이런 공장이라면<br><span class="b">설비 데이터 수집</span>부터 시작하십시오</h2>
    </div>
    %%PAIN%%
  </div>
</section>

<section class="sec">
  <div class="wrap prod-grid">
    <div class="rv">
      <div class="kicker">What</div>
      <h2 class="h2">설비 데이터 수집이란<br><span class="b">무엇을 모으는 일인가요</span></h2>
      <p class="lead"><b>설비 데이터 수집은 설비가 돌아가는 동안 나오는 온도·전류·진동·운전 상태 같은 값을 자동으로 기록해 서버로 보내는 일입니다.</b> 동인엔시스는 설비를 제어하는 PLC가 이 일을 함께 맡게 합니다. 점검표에 손으로 적던 값이 24시간 빠짐없이 남고, 기준을 벗어나면 바로 알림을 받습니다. 스마트공장 데이터 수집은 스마트팩토리 구축의 첫 단계로, 원격 모니터링·설비 가동률 계산·예지보전의 바탕이 됩니다.</p>
      <ul class="feat">
        <li><span class="ic">01</span><div><b>온도</b><span>모터 권선온도(U·V·W), 베어링 온도, 대기 온습도</span></div></li>
        <li><span class="ic">02</span><div><b>전기</b><span>전압·전류·전력량 — 인버터(VFD)·EOCR·계측기에서 읽습니다</span></div></li>
        <li><span class="ic">03</span><div><b>회전 · 진동</b><span>회전속도, 진동</span></div></li>
        <li><span class="ic">04</span><div><b>운전 상태</b><span>운전·정지·고장 같은 상태신호와 알람 이력 — 이 기록으로 설비 가동률을 계산할 수 있습니다</span></div></li>
      </ul>
    </div>
    <figure class="prod-img rv">
      <img src="img/apps/mfg-vibration.jpg?v=20261231u" width="%%W1%%" height="%%H1%%" alt="설비 데이터 수집 – 펌프 옆에서 태블릿으로 운전 데이터를 확인하는 작업자와 지능형 제어반" loading="lazy" style="height:auto">
      <figcaption>펌프 운전 데이터를 현장에서 바로 확인합니다(이해를 돕기 위한 연출 이미지)</figcaption>
    </figure>
  </div>
</section>

<section class="sec prob">
  <div class="wrap">
    <div class="rv">
      <div class="kicker">Comparison</div>
      <h2 class="h2">센서·Edge 게이트웨이와<br><span class="b">무엇이 다른가요</span></h2>
      <p class="lead">공장에서 설비 데이터를 수집하는 방법은 설비에 일반 센서를 붙이는 방법, 데이터 수집 게이트웨이(Edge·산업용 PC)를 두는 방법, 제어반 PLC에서 바로 보내는 PLC 데이터 수집 방법 세 가지입니다. 동인엔시스는 제어와 데이터를 한 번에 다루는 세 번째 방법으로 수집 장비를 늘리지 않고, MES 연동까지 이어 줍니다.</p>
    </div>
    %%CMP%%
  </div>
</section>

<section class="sec">
%%FIG%%
</section>

<section class="sec">
  <div class="wrap">
    <div class="rv">
      <div class="kicker">Why DONG-IN ENSIS</div>
      <h2 class="h2">제어반 회사가 하는<br><span class="b">설비 데이터 수집</span></h2>
    </div>
    <div class="why-grid rv" style="grid-template-columns:repeat(3,1fr)"><div class="why-num"><b>5</b><span>수집 방식 · 실제 적용 사례</span></div><div class="why-num"><b>0</b><span>추가 수집 장비 · 게이트웨이·PC 없이</span></div><div class="why-num"><b>10~12</b><span>표준 구축 기간(주) · 현장 조건에 따라 다름</span></div></div>
    %%CARDS%%
  </div>
</section>

<section class="sec arch">
  <div class="wrap">
    <div class="rv">
      <div class="kicker">Reference</div>
      <h2 class="h2">수집장비 없이 PLC 하나로<br><span class="b">원격 데이터 수집</span></h2>
    </div>
    <div class="proof rv">
      <div class="proof-l"><span class="tag">실제 적용 사례</span><b>원격 데이터 수집,<br>PLC에서 클라우드까지 직접 연결</b><p>수집장비 없이 PLC 하나로 기계 운전 데이터를 모아, 동인엔시스 클라우드링크로 원격 진단·서비스 서버에 바로 보냈습니다(HTTPS·MQTT).</p></div>
      <ul class="proof-r">
        <li><b>5<small>종</small></b><span>수집 방식</span><em>Modbus · EtherNet/IP · EtherCAT · 하드와이어 · Socket</em></li>
        <li><b>1<small>대</small></b><span>제어기</span><em>Schneider M262</em></li>
        <li><b>2<small>종</small></b><span>자체 개발</span><em>PLC용 HTTPS·JSON 라이브러리 · 패킷 분석 프로그램</em></li>
      </ul>
    </div>
  </div>
</section>

<section class="sec proc">
  <div class="wrap">
    <div class="rv">
      <div class="kicker">Process</div>
      <h2 class="h2">설비 데이터 수집<br><span class="b">도입 절차</span></h2>
    </div>
    %%PROC%%
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="rv">
      <div class="kicker">FAQ</div>
      <h2 class="h2">설비 데이터 수집<br><span class="b">자주 묻는 질문</span></h2>
    </div>
    <div class="faq rv">%%FAQ%%</div>
    <div class="dc-links rv"><a href="cloudlink.html" class="btn btn-line">클라우드링크 →</a><a href="manufacturing.html" class="btn btn-line">제조기업 설비 모니터링 →</a><a href="smart-factory.html" class="btn btn-line">스마트공장 구축 →</a><a href="partner.html" class="btn btn-line">MES·AI 기업 협업 →</a><a href="ai-predictive-maintenance.html" class="btn btn-line">AI 예지보전 →</a><a href="digital-twin.html" class="btn btn-line">디지털트윈 시연 →</a><a href="web-scada.html" class="btn btn-line">웹 SCADA · 웹 HMI →</a></div>
  </div>
</section>
'''

BODY_EN = '''<section class="sub-hero">
  <div class="wrap">
    <div class="kicker">Equipment Data Collection</div>
    <h1>Equipment data collection,<br><span class="rl">straight from the panel PLC.</span></h1>
    <p class="hero-key"><span>Sent straight to your server over MQTT or HTTPS, no gateway.</span> <span>The data then goes on to your MES.</span></p>
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:34px">
      <a href="#inquiry" class="btn btn-white">Ask about data collection →</a>
      <a href="tel:+82518623668" class="btn btn-ghost">Call +82-51-862-3668</a>
    </div>
  </div>
</section>

<section class="sec prob">
  <div class="wrap">
    <div class="rv">
      <div class="kicker">Check</div>
      <h2 class="h2">If this sounds like your plant,<br><span class="b">start with equipment data</span></h2>
    </div>
    %%PAIN%%
  </div>
</section>

<section class="sec">
  <div class="wrap prod-grid">
    <div class="rv">
      <div class="kicker">What</div>
      <h2 class="h2">What equipment data<br><span class="b">collection gathers</span></h2>
      <p class="lead"><b>Equipment data collection means automatically recording values such as temperature, current, vibration and run status from running machines and sending them to a server.</b> At DONG-IN ENSIS, the PLC that controls the equipment does this as well. Readings once written by hand are kept 24 hours a day, and you are alerted as soon as one goes out of range. It is the first step of smart factory data collection and the basis for remote monitoring, equipment uptime tracking and predictive maintenance.</p>
      <ul class="feat">
        <li><span class="ic">01</span><div><b>Temperature</b><span>Motor winding (U, V, W), bearing, ambient temperature and humidity</span></div></li>
        <li><span class="ic">02</span><div><b>Electrical</b><span>Voltage, current and energy, read from drives (VFDs), motor protection relays and meters</span></div></li>
        <li><span class="ic">03</span><div><b>Speed and vibration</b><span>Rotational speed and vibration</span></div></li>
        <li><span class="ic">04</span><div><b>Run status</b><span>Run, stop and fault signals with alarm history, which can be used to calculate equipment uptime</span></div></li>
      </ul>
    </div>
    <figure class="prod-img rv">
      <img src="../img/apps/mfg-vibration.jpg?v=20261231u" width="%%W1%%" height="%%H1%%" alt="Equipment data collection: a worker checking pump operating data on a tablet next to an Intelligent Control Panel" loading="lazy" style="height:auto">
      <figcaption>Checking pump operating data on site (staged image for illustration)</figcaption>
    </figure>
  </div>
</section>

<section class="sec prob">
  <div class="wrap">
    <div class="rv">
      <div class="kicker">Comparison</div>
      <h2 class="h2">How it differs from<br><span class="b">sensors and edge gateways</span></h2>
      <p class="lead">There are three main ways to collect equipment data in a plant: attach add-on sensors, add a data collection gateway (edge or industrial PC), or use PLC data collection that sends straight from the control panel. We use the third, handling control and data in one, so no collection devices are added.</p>
    </div>
    %%CMP%%
  </div>
</section>

<section class="sec">
%%FIG%%
</section>

<section class="sec">
  <div class="wrap">
    <div class="rv">
      <div class="kicker">Why DONG-IN ENSIS</div>
      <h2 class="h2">Equipment data collection<br><span class="b">by a control panel maker</span></h2>
    </div>
    <div class="why-grid rv" style="grid-template-columns:repeat(3,1fr)"><div class="why-num"><b>5</b><span>Collection methods · field case</span></div><div class="why-num"><b>0</b><span>Extra devices · no gateway or PC</span></div><div class="why-num"><b>10–12</b><span>Standard schedule (weeks) · depends on site conditions</span></div></div>
    %%CARDS%%
  </div>
</section>

<section class="sec arch">
  <div class="wrap">
    <div class="rv">
      <div class="kicker">Reference</div>
      <h2 class="h2">Remote data collection<br><span class="b">with one PLC, no gateway</span></h2>
    </div>
    <div class="proof rv">
      <div class="proof-l"><span class="tag">In the field</span><b>Remote data collection,<br>straight from PLC to cloud</b><p>In a customer project, one PLC collected machine operating data without a separate collection device and DONG-IN ENSIS CloudLink sent it over HTTPS and MQTT to a remote diagnostics and service server.</p></div>
      <ul class="proof-r">
        <li><b>5</b><span>Collection methods</span><em>Modbus · EtherNet/IP · EtherCAT · hard-wired · Socket</em></li>
        <li><b>1</b><span>Controller</span><em>Schneider M262</em></li>
        <li><b>2</b><span>In-house tools</span><em>HTTPS/JSON library for PLCs · packet analysis program</em></li>
      </ul>
    </div>
  </div>
</section>

<section class="sec proc">
  <div class="wrap">
    <div class="rv">
      <div class="kicker">Process</div>
      <h2 class="h2">Getting started<br><span class="b">step by step</span></h2>
    </div>
    %%PROC%%
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="rv">
      <div class="kicker">FAQ</div>
      <h2 class="h2">Equipment data collection<br><span class="b">FAQ</span></h2>
    </div>
    <div class="faq rv">%%FAQ%%</div>
    <div class="dc-links rv"><a href="cloudlink.html" class="btn btn-line">CloudLink →</a><a href="manufacturing.html" class="btn btn-line">Equipment monitoring →</a><a href="smart-factory.html" class="btn btn-line">Smart factory →</a><a href="partner.html" class="btn btn-line">For MES and AI partners →</a><a href="ai-predictive-maintenance.html" class="btn btn-line">AI predictive maintenance →</a><a href="digital-twin.html" class="btn btn-line">Digital twin demo →</a><a href="web-scada.html" class="btn btn-line">Web SCADA · Web HMI →</a></div>
  </div>
</section>
'''


CMP_KO = """<p class="dc-key rv"><b>가장 큰 차이</b>지능형 제어반은 설비를 <em>제어하는 PLC가 데이터까지 직접 서버로 보냅니다.</em> 설비에 내린 지령과 그 결과(측정값·상태·알람)가 같은 시각에 함께 기록되어, 값이 왜 그렇게 나왔는지까지 알 수 있습니다.</p>
    %%VDIFF%%
    %%DCFLOW%%
    <div class="dc-cmp rv" role="region" aria-label="설비 데이터 수집 방법 비교" tabindex="0"><table>
      <thead><tr><th>구분</th><th>① 센서를 따로 붙여 수집</th><th>② Edge 게이트웨이</th><th>③ 지능형 제어반</th></tr></thead>
      <tbody>
        <tr><th>아는 것</th><td>센서 값만</td><td>읽어 온 값만</td><td class="me">값 + 지령·상태·알람</td></tr>
        <tr><th>추가 장비</th><td>센서·수신기</td><td>게이트웨이 PC</td><td class="me">없음</td></tr>
        <tr><th>이럴 때 맞음</th><td>몇 대만 빨리 시험할 때</td><td>기존 제어반을 그대로 둘 때</td><td class="me">제어반 신설·교체, AI까지 쓸 때</td></tr>
      </tbody>
    </table></div>
    <ul class="dc-cmp-m rv">
      <li><b>① 센서를 따로 붙여 수집</b><span>아는 것: 센서 값만</span><span>추가 장비: 센서·수신기</span><span>이럴 때: 몇 대만 빨리 시험할 때</span></li>
      <li><b>② Edge 게이트웨이</b><span>아는 것: 읽어 온 값만</span><span>추가 장비: 게이트웨이 PC</span><span>이럴 때: 기존 제어반을 그대로 둘 때</span></li>
      <li class="me"><b>③ 지능형 제어반</b><span>아는 것: 값 + 지령·상태·알람</span><span>추가 장비: 없음</span><span>이럴 때: 제어반 신설·교체, AI까지 쓸 때</span></li>
    </ul>"""
CMP_EN = """<p class="dc-key rv"><b>The key difference</b>In the Intelligent Control Panel, <em>the PLC that controls the equipment sends the data straight to the server.</em> Commands given to the equipment and their results (readings, status, alarms) are recorded at the same moment, so you can see why a value came out the way it did.</p>
    %%VDIFF%%
    %%DCFLOW%%
    <div class="dc-cmp rv" role="region" aria-label="Comparison of equipment data collection methods" tabindex="0"><table>
      <thead><tr><th></th><th>① Add-on sensors</th><th>② Edge gateway</th><th>③ Intelligent Control Panel</th></tr></thead>
      <tbody>
        <tr><th>Knows</th><td>Sensor values only</td><td>Values it reads only</td><td class="me">Values + commands, status, alarms</td></tr>
        <tr><th>Extra devices</th><td>Sensors, receiver</td><td>Gateway PC</td><td class="me">None</td></tr>
        <tr><th>Best for</th><td>A quick trial on a few machines</td><td>Keeping the existing panel as is</td><td class="me">New or replacement panels, using data for AI</td></tr>
      </tbody>
    </table></div>
    <ul class="dc-cmp-m rv">
      <li><b>① Add-on sensors</b><span>Knows: sensor values only</span><span>Extra devices: sensors, receiver</span><span>Best for: a quick trial on a few machines</span></li>
      <li><b>② Edge gateway</b><span>Knows: values it reads only</span><span>Extra devices: gateway PC</span><span>Best for: keeping the existing panel as is</span></li>
      <li class="me"><b>③ Intelligent Control Panel</b><span>Knows: values + commands, status, alarms</span><span>Extra devices: none</span><span>Best for: new or replacement panels, using data for AI</span></li>
    </ul>"""

# 문제 카드: 아이콘은 다른 상세페이지의 같은 뜻 아이콘을 그대로 가져온다(아이콘 세트 통일)
PAIN_SRC = [('smart-factory.html', 1), ('manufacturing.html', 1), ('partner.html', 0), ('partner.html', 1), ('smart-factory.html', 2), ('smart-factory.html', 3)]
PAIN_KO = ['설비 가동 상태를 사람이 돌아다니며 확인하고 수기로 기록한다', '모터·펌프가 고장 나 멈춘 뒤에야 문제를 안다', '설비마다 PLC 기종과 통신 방식이 제각각이다',
           '데이터 수집용 게이트웨이 설치·유지가 부담된다', 'MES를 들였지만 설비 데이터가 자동으로 들어오지 않는다', '기존 설비가 오래돼 데이터를 뽑을 수 있을지 모르겠다']
PAIN_EN = ['Staff walk the floor to check machines and log readings by hand', 'We only find out after a motor or pump fails', 'Every machine has a different PLC model and protocol',
           'Installing and maintaining data collection gateways is a burden', 'We have an MES, but equipment data does not flow in automatically', 'Our equipment is old and we are not sure data can be extracted']

# 도입 절차: smart-factory.html 절차 아이콘(돋보기·렌치·서버·재생)을 그대로
PROC_ICON_IDX = [0, 2, 3, 4]
PROC_KO = [('현장 분석 · 1주', '설비 목록, 기존 PLC·인버터 기종과 통신 방식, 읽을 수 있는 신호 확인'), ('제어반 제작 · 5주', '설계·제작·PLC 프로그램, 출하 전 공장검사'),
           ('서버 구성 · 2주', 'DataHub(클라우드 또는 온프레미스)·대시보드·API'), ('시운전 · 안정화 · 2~4주', '현장 설치, 알람 기준 설정, 운영 교육')]
PROC_EN = [('Site review · 1 week', 'Machine list, existing PLC and drive models and protocols, readable signals'), ('Panel building · 5 weeks', 'Design, build and PLC programming, factory acceptance test'),
           ('Server setup · 2 weeks', 'DataHub (cloud or on-premises), dashboards and API'), ('Commissioning · 2–4 weeks', 'Installation, alarm limits and operator training')]

CSS = ('<style>.dc-cmp{margin-top:28px;overflow-x:auto;-webkit-overflow-scrolling:touch}'
       '.dc-cmp table{width:100%;min-width:640px;border-collapse:collapse;background:#fff;font-size:15px;line-height:1.55}'
       '.dc-cmp th,.dc-cmp td{border:1px solid var(--line);padding:12px 14px;text-align:left;vertical-align:top}'
       '.dc-cmp thead th{background:#1857A5;color:#fff;font-weight:700}.dc-cmp tbody th{color:#0A2A55;white-space:nowrap}'
       '.dc-cmp td.me{color:#1857A5;font-weight:700}'
       '.dc-cmp-m{display:none;list-style:none;margin:24px 0 0;padding:0}.dc-cmp-m li{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin-top:12px}'
       '.dc-cmp-m li.me{border:2px solid #1857A5}.dc-cmp-m b{display:block;color:#0A2A55;font-size:16px;margin-bottom:6px}.dc-cmp-m li.me b{color:#1857A5}'
       '.dc-cmp-m span{display:block;font-size:14.5px;line-height:1.65;color:var(--sub)}'
       '.dc-links{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}'
       '.dc-key{margin:22px 0 0;padding:18px 22px;border-left:4px solid #1857A5;background:#fff;border-radius:0 10px 10px 0;font-size:16px;line-height:1.7;color:var(--ink)}.dc-key b{display:block;color:#1857A5;font-size:15px;margin-bottom:4px}.dc-key em{font-style:normal;font-weight:700;color:#0A2A55}'
       '#dcflow{margin-top:24px}@media (max-width:900px){#dcflow .sf-pc{display:none}#dcflow .sf-m{display:block}}'
       '@media (max-width:640px){.dc-cmp{display:none}.dc-cmp-m{display:block}}'
       '</style>')   # 첫 화면 사진은 css/visual-03.css


def shell(L, faq, page=PAGE, css=None, og='img/news/scene-edge-controller.jpg?v=20270102n'):
    """본문만 빼고 나머지(머리말·메뉴·문의 양식·바닥글·구조화 데이터)를 만든다. 다른 전용 페이지(build_cloudlink.py)도 같이 쓴다."""
    css = CSS if css is None else css
    url_ko, url_en = f'https://donginensis.com/{page}', f'https://donginensis.com/en/{page}'
    src = open(f'{ROOT}/{L["src"]}', encoding='utf-8').read()
    head_top = src[:src.index('<title>')]
    gtag = cut(src, '<!-- Google tag (gtag.js) -->', "gtag('config', 'G-V7LTK4943Q');\n</script>")
    styles = [m for m in re.findall(r'<link rel="stylesheet"[^>]*>', src)]
    header = cut(src, '<header class="hd" id="hd">', '</header>')
    footer = src[src.index('<footer class="ft">'):]
    form = cut(src, '<section class="sec form-sec" id="inquiry">', '</section>')
    # 머리말: 언어 전환 링크, 현재 페이지 표시
    other = f'en/{page}' if L['lang'] == 'ko' else f'../{page}'
    header = header.replace('href="en/smart-factory.html"', f'href="{other}"').replace('href="../smart-factory.html"', f'href="{other}"')
    # 문의 양식
    form = re.sub(r'(<input type="hidden" name="form_type" value=")[^"]*(")', lambda m: m.group(1) + L['form_type'] + m.group(2), form)
    form = re.sub(r'(<div class="kicker">Inquiry</div>\s*<h2 class="h2">).*?(</h2>)', lambda m: m.group(1) + L['form_title'] + m.group(2), form, flags=re.S)
    form = re.sub(r'(</h2>\s*<p class="lead">).*?(</p>)', lambda m: m.group(1) + L['form_lead'] + m.group(2), form, count=1, flags=re.S)
    url = url_ko if L['lang'] == 'ko' else url_en
    t, d = html.escape(L['title'], quote=True), html.escape(L['desc'], quote=True)
    ld_faq = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip(re.sub(r'\s*<a [^>]*>[^<]*</a>', '', a))}} for q, a in faq]}
    ld_svc = {'@context': 'https://schema.org', '@type': 'Service', 'url': url, 'name': L['svc_name'], 'description': L['desc'],
              'serviceType': L['svc_name'], 'areaServed': L['area'],
              'provider': {'@type': 'Organization', 'name': L['site'], 'url': 'https://donginensis.com/'}}
    ld_bc = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(L['crumb'])]}
    head = (head_top +
            f'<title>{t}</title>\n<meta name="description" content="{d}">\n<meta name="keywords" content="{html.escape(L["keywords"], quote=True)}">\n'
            f'<link rel="canonical" href="{url}">\n<link rel="alternate" hreflang="ko" href="{url_ko}">\n<link rel="alternate" hreflang="en" href="{url_en}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{url_ko}">\n<meta property="og:type" content="website">\n<meta property="og:site_name" content="{L["site"]}">\n'
            f'<meta property="og:locale" content="{L["og_locale"]}">\n<meta property="og:title" content="{t}">\n<meta property="og:description" content="{d}">\n'
            f'<meta property="og:url" content="{url}">\n<meta property="og:image" content="https://donginensis.com/{og}">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="{t}">\n<meta name="twitter:description" content="{d}">\n'
            + '\n'.join(s for s in styles if 'pretendard' in s or 'style.css' in s) + '\n' + gtag + '\n'
            + ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False, separators=(",", ":"))}</script>\n' for x in (ld_faq, ld_svc, ld_bc))
            + f'<link rel="alternate" type="application/rss+xml" title="{L["site"]}" href="https://donginensis.com/rss.xml">\n'
            + css + '\n'
            + '\n'.join(s for s in styles if 'finish-1213' in s or 'visual-03' in s) + '</head>\n'
            f'<body data-scene="{page[:-5]}" data-di="page">\n')
    faq_html = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>\n      ' for q, a in faq).rstrip()
    return src, head + header + '\n\n', faq_html, '\n' + form + '\n\n' + footer


def build(L, body, faq):
    src, top, faq_html, bottom = shell(L, faq)
    fig = cut(src, '<div class="wrap"><div class="sfig rv"><p class="sfig-t">' + ('설비에서 MES까지' if L['lang'] == 'ko' else 'From machines to MES'), '</div>')
    # 그림 블록은 </svg></div> 로 끝남 — 위 cut 은 첫 </div> 까지라 svg 두 장이 다 들어오도록 다시 자름
    i = src.index(fig[:80]); j = src.index('</svg></div>', src.index('class="sf-m"', i)) + len('</svg></div>')
    fig = src[i:j] + '</div>'
    ko = L['lang'] == 'ko'
    pains = []
    for (pg, k), txt in zip(PAIN_SRC, PAIN_KO if ko else PAIN_EN):
        t = open(f'{ROOT}/{pg}', encoding='utf-8').read()
        svg = re.findall(r'<div class="pain">(<svg.*?</svg>)<p>', t, re.S)[k]
        pains.append(f'<div class="pain">{svg}<p>{txt}</p></div>')
    pain_html = '<div class="pain-grid rv">' + ''.join(pains) + '</div>'
    sf = open(f'{ROOT}/smart-factory.html', encoding='utf-8').read()
    seg = sf[sf.index('<section class="sec proc">'):]
    icons = re.findall(r'<div class="proc-item"><div class="cic" aria-hidden="true">(<svg.*?</svg>)</div>', seg, re.S)
    proc_html = ('<div class="proc-grid rv" style="grid-template-columns:repeat(auto-fit,minmax(200px,1fr))">' + ''.join(
        f'<div class="proc-item"><div class="cic" aria-hidden="true">{icons[ix]}</div><div class="w">STEP {n + 1}</div><h4>{h}</h4><p>{d}</p></div>'
        for n, (ix, (h, d)) in enumerate(zip(PROC_ICON_IDX, PROC_KO if ko else PROC_EN))) + '</div>'
        + ('<p class="fine rv" style="margin-top:14px">설비 1~2대로 먼저 시작해 같은 구조로 늘려 갈 수 있습니다. 표준 10~12주이며 현장 조건에 따라 달라질 수 있습니다.</p>' if ko else
           '<p class="fine rv" style="margin-top:14px">Start with one or two machines and expand on the same structure. Standard 10–12 weeks; timing depends on site conditions.</p>'))
    import sys
    sys.path.insert(0, f'{ROOT}/_src/diagrams')
    from fig_dc_cards import cards
    from fig_dc_compare import figure as dc_flow
    sys.path.insert(0, f'{ROOT}/_src/video')
    from diff_video import block as vdiff  # 「무엇이 다른가」 95초 영상 칸
    from PIL import Image
    w1, h1 = Image.open(f'{ROOT}/img/apps/mfg-vibration.jpg').size
    body = (body.replace('%%PAIN%%', pain_html).replace('%%CMP%%', CMP_KO if ko else CMP_EN).replace('%%PROC%%', proc_html)
            .replace('%%CARDS%%', cards('ko' if ko else 'en')).replace('%%DCFLOW%%', dc_flow('ko' if ko else 'en')).replace('%%VDIFF%%', vdiff('ko' if ko else 'en')).replace('%%W1%%', str(w1)).replace('%%H1%%', str(h1)))
    page = top + body.replace('%%FIG%%', '  ' + fig).replace('%%FAQ%%', faq_html) + bottom
    open(f'{ROOT}/{L["out"]}', 'w', encoding='utf-8').write(page)
    print('->', L['out'], len(page))


if __name__ == '__main__':
    build(KO, BODY_KO, FAQ_KO)
    build(EN, BODY_EN, FAQ_EN)
    import subprocess, sys
    subprocess.run([sys.executable, f'{ROOT}/_src/seo/head_extras.py'], check=True)   # 휴대폰용 사진·수정일
    subprocess.run([sys.executable, f'{ROOT}/_src/diagrams/explain_figs.py'], check=True)   # 이해 돕는 그림 칸 다시 넣기(위 비교표·비교 도식도 여기서 그림 카드로 바뀐다 — 글은 explain_figs.py의 SWAPS에서 고친다)
