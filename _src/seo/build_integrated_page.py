"""「통합제어시스템」 페이지(국문 integrated-control-system.html · 영문 en/integrated-control-system.html) 생성 — 2026.12.06.

동인엔시스의 강점인 통합제어(선박 하이브리드 추진 통합제어·감시, LNG FGSS, 수소추진선박 시스템 통합, 플랜트 통합 제어시스템)를
검색에 잡히게 모은 페이지. 틀은 build_plc_page.py의 build()를 그대로 쓴다.
문구를 고칠 때는 이 파일을 고치고 다시 실행한다: python3 _src/seo/build_integrated_page.py

사실 확인된 내용만 쓴다(새 주장 없음).
- 충남병원선·경남청정호·여수 항만청소선·MASTC·현대차 Metaplant·동화기업·KOS: 적용 분야(applications.html) 「주요 납품 실적」 표, 회사소개서 12~17쪽
- 하이브리드 시범 어선: 보도자료 news-hybrid-fishing-vessel(에너지경제신문 2026.04.08)
- 충남병원선 표창: 보도자료 news-chungnam-hospital-ship(국제뉴스 2023.08.30)
- 국가 R&D 2건: applications.html ※ 국가 R&D 줄
- 그림은 연출 이미지이므로 캡션에 적는다.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_plc_page import build  # noqa: E402

NAME = 'integrated-control-system.html'
OG = 'https://donginensis.com/img/apps/og_integrated.jpg'
IMGS = {'main': ('img/news/scene-hybrid-vessel-room.jpg', 1670, 941), 'side': ('img/apps/marine-lng-panel.jpg', 1200, 900),
        'wide': ('img/news/scene-hybrid-fishing-room.jpg', 1670, 942)}

KO = dict(
    lang='ko', src='manufacturing.html', out=NAME, name=NAME, form_lang='KO', root='', imgs=IMGS, og=OG, form_type='통합제어시스템',
    title='통합제어시스템 · 선박 하이브리드 추진 통합제어·감시 | (주)동인엔시스',
    desc='충남병원선·경남청정호 하이브리드 추진 통합제어·감시시스템 공급, 수소추진선박 시스템 통합, 현대차 Metaplant 통합 제어시스템. 엔진·모터·배터리·연료 설비를 하나의 제어로 묶는 통합제어시스템을 설계·제작합니다.',
    keywords='통합제어시스템, 통합제어, 통합감시시스템, 통합제어감시시스템, 선박 통합제어, 하이브리드 추진 제어, 전기추진 선박 제어, 하이브리드 선박, 플랜트 제어시스템, FGSS 제어, 동인엔시스',
    kicker='Integrated Control Systems',
    h1='엔진·모터·배터리를 하나로,<br><span class="rl">통합제어시스템</span>을 만듭니다.',
    lead='(주)동인엔시스는 친환경 하이브리드 추진 선박에 추진시스템과 통합제어·감시시스템을 공급해 왔습니다. 여러 동력원과 설비를 하나의 제어 로직과 감시 화면으로 묶고, 설계·제어반 제작·PLC 프로그램·시운전까지 한 회사가 맡습니다. 선박에서 쌓은 통합제어 경험을 수소 설비와 산업 플랜트로 넓히고 있습니다.',
    cta=('통합제어시스템 문의 →', 'tel:0518623668', '전화 상담 051-862-3668'),
    check_k='Check', check_h='이런 시스템을<br><span class="b">준비하신다면</span>',
    checks=['디젤엔진·전기모터·배터리 등 여러 동력원을 하나의 제어로 묶어야 한다', '운항·운전 상황에 따라 동력원을 안정적으로 전환해야 한다',
            '설비마다 업체가 달라 제어·감시 화면이 흩어져 있다', 'LNG·수소 연료 설비의 인터록·알람을 함께 관리해야 한다',
            '플랜트 전체 제어시스템을 설계부터 시운전까지 한 곳에 맡기고 싶다', '운전 데이터를 모아 감시하고 원격으로 확인하고 싶다'],
    scope_k='Scope', scope_h='통합제어시스템<br><span class="b">공급 범위</span>',
    img_alt='하이브리드 추진 선박 통합제어시스템 – 선박 장비실의 추진 모터·배터리와 제어반', img_cap='하이브리드 선박 장비실의 추진 모터·배터리와 제어반(이해를 돕기 위한 연출 이미지)',
    rack_alt='선박 기관실 통합제어 – LNG선 기관실 지능형 제어반', rack_cap='선박 기관실의 지능형 제어반(이해를 돕기 위한 연출 이미지)',
    comm_alt='하이브리드 어선 통합제어시스템 – 어선 기관실의 디젤 엔진·배터리와 제어반', comm_cap='하이브리드 어선 기관실의 디젤 엔진·배터리와 제어반(이해를 돕기 위한 연출 이미지)',
    scope=[('01', '하이브리드 추진 선박 통합제어·감시', '디젤엔진과 전기모터, 배터리를 하나의 제어로 묶어 운항 상황에 따라 동력원을 전환하고, 추진·전력 상태를 한 화면에서 감시합니다.'),
           ('02', 'LNG 연료가스(FGSS) 제어', 'LNG 연료 선박의 연료가스공급시스템(FGSS)·BOG 압축기·글리콜 펌프 제어로 가스 설비를 안전하게 운전합니다.'),
           ('03', '수소추진선박 시스템 통합', '연료전지·추진모터·수소탱크를 통합 제어·감시합니다. 해양수산부 수소추진선박 실증 과제에서 시스템 통합을 맡고 있습니다.'),
           ('04', '산업 플랜트 통합 제어시스템', '생산라인과 플랜트 전체의 제어시스템을 설계·제작합니다. 미국 전기차 생산라인, 화학 플랜트, 7개국 생산라인에 공급했습니다.')],
    brand_k='Credentials', brand_h='통합제어<br><span class="b">실적과 기술</span>',
    brands=['친환경 하이브리드 선박 2척 취항 (2023)', '국가 R&D 2건 · 통합자동제어 · 시스템 통합', '6개 선급 선박 공급 (ABS · NK · KR · DNV · LR · BV)', 'ISO 9001 · 14001 · 45001', 'Schneider Electric 공식 SI 파트너'],
    brand_note='충남병원선 취항식(2023.8)에서 친환경 선박 건조 공로로 표창을 받았습니다.',
    proc_k='Process', proc_h='진행 절차',
    proc=[('STEP 1', '시스템 구성 검토', '동력원·설비 목록, 운전 모드, 통신 구성, 선급·고객 사양 확인'), ('STEP 2', '통합 제어 설계', '모드 전환 로직·인터록·알람, 입출력(I/O) 목록, 감시 화면 구성'),
          ('STEP 3', '제작 · 프로그램', '제어반·콘솔 제작, PLC·HMI·감시 프로그램'), ('STEP 4', '공장검사', '출하 전 동작·전환·인터록·알람 시험'),
          ('STEP 5', '설치 · 시운전', '현장 설치, 시운전, 운영 지원')],
    why_k='Why DONG-IN ENSIS', why_h='통합제어,<br><span class="b">취항한 선박으로 증명</span>',
    why=[('750<sup>+</sup>', '제어시스템 프로젝트'), ('6', '선급 선박 공급'), ('35<sup>+</sup>', '업력(년) · 1991년 설립')],
    why_txt=[('취항한 하이브리드 선박', '충남병원선(G/T 330톤급)·경남청정호(G/T 120톤급)에 추진시스템과 통합제어·감시시스템을 공급했고, 두 선박 모두 2023년 취항했습니다.'),
             ('국가 과제로 검증', '전기복합 추진어선 핵심 기자재 과제(2021.4~2025.12)에서 추진모터 드라이브·통합자동제어를, 소형 수소추진선박 과제(2022.4~2026.12)에서 통합제어·감시·시스템 통합을 맡았습니다.'),
             ('바다에서 공장까지', '현대자동차그룹 Metaplant America 전기차 생산라인 통합 제어시스템, 동화기업 플랜트 전체 제어시스템을 설계·제작했습니다.')],
    refs_h='통합제어 주요 실적', refs_cols=('분야', '발주처 · 현장', '공급 범위'),
    refs=[('친환경 선박', '충청남도 충남병원선 · G/T 330톤급 (2023.8 취항)', '디젤엔진 + 전기모터 하이브리드 추진 · 추진시스템 · 통합제어·감시시스템'),
          ('친환경 선박', '경상남도 경남청정호 환경정화선 · G/T 120톤급 (2023.4 취항)', '디젤엔진 + 전기모터 하이브리드 추진 · 추진시스템 · 통합제어·감시시스템'),
          ('친환경 선박', '해양수산부 하이브리드 시범 어선 (2026)', '디젤엔진 · 전기모터 통합제어시스템'),
          ('LNG 하이브리드', '여수지방해양수산청 항만청소선 · G/T 280톤급', '디젤 · LNG 엔진 하이브리드 추진, 연료가스공급(FGSS) 제어시스템'),
          ('시험설비', '해양실증기술센터(MASTC) 친환경 선박 추진시스템 시험설비', '400kW급 추진모터 드라이브 · 주배전반 · 전력관리(PMS) · 로드뱅크 · 배터리 충방전 · HiL'),
          ('국가 R&D', '해양수산부 안전기반 소형 수소추진선박 기술개발 및 실증 (2022.4~2026.12)', '통합제어 · 감시 · 시스템 통합'),
          ('산업 플랜트', '현대자동차그룹 Metaplant America (미국) 전기차 생산라인', '통합 제어시스템'),
          ('산업 플랜트', '동화기업 포르말린 수지 플랜트', '플랜트 전체 제어시스템 설계 · 제작')],
    refs_note='전체 실적은 적용 분야 페이지의 주요 납품 실적 표에서 볼 수 있습니다.',
    links=[('조선·해양 적용 사례 →', 'applications.html#marine'), ('하이브리드 어선 통합제어 보도 →', 'news-hybrid-fishing-vessel.html'),
           ('충남병원선 하이브리드 시스템 보도 →', 'news-chungnam-hospital-ship.html'), ('수소 제어시스템 →', 'hydrogen-control-system.html')],
    faq_k='FAQ', faq_h='자주 묻는 질문',
    faq=[('통합제어시스템이란 무엇인가요?', '엔진·모터·배터리·연료 설비처럼 따로 움직이는 여러 설비를 하나의 제어 로직과 감시 화면으로 묶어, 운전 모드 전환·인터록·알람을 한곳에서 관리하는 시스템입니다. 동인엔시스는 설계, 제어반 제작, PLC 프로그램, 시운전까지 맡습니다.'),
         ('선박 통합제어 실적이 있나요?', '네. 충남병원선(G/T 330톤급)과 경남청정호(G/T 120톤급)에 하이브리드 추진시스템과 통합제어·감시시스템을 공급했고, 두 선박은 2023년 취항했습니다. 해양수산부 하이브리드 시범 어선에도 디젤엔진·전기모터 통합제어시스템을 적용했습니다.'),
         ('하이브리드 추진은 어떻게 제어하나요?', '하이브리드 시범 어선은 항구를 오갈 때는 디젤엔진, 조업할 때는 전기모터를 쓰도록 설계됐고, 운항 상황에 따라 두 동력원을 전환하는 제어 시스템을 구축했습니다. 두 동력원이 함께 쓰이는 구간에서도 안정적으로 제어하도록 설계합니다.'),
         ('육상 플랜트도 통합 제어할 수 있나요?', '네. 현대자동차그룹 Metaplant America 전기차 생산라인 통합 제어시스템, 동화기업 포르말린 수지 플랜트 전체 제어시스템을 설계·제작했고, KOS·고려제강 생산라인 제어시스템을 7개국에 공급했습니다.'),
         ('운전 데이터 수집이나 원격 감시도 되나요?', '네. 지능형 제어반의 PLC가 설비를 제어하면서 운전 데이터를 수집하고, MQTT·HTTPS로 클라우드나 고객사 서버에 보내 웹·모바일에서 확인할 수 있습니다.'),
         ('기간과 비용은 어느 정도인가요?', '설비 구성, 동력원 수, 선급·고객 사양, 감시 범위에 따라 달라집니다. 사양서나 설비 목록을 주시면 검토 후 구성안과 함께 견적을 드립니다.')],
    iq_k='Inquiry', iq_h='통합제어시스템<br><span class="b">문의</span>',
    iq_lead='대상 선박·설비와 묶고 싶은 범위를 남겨 주시면 담당 엔지니어가 검토 후 연락드립니다. 사양서가 있으면 함께 알려 주십시오.',
    iq_side=[('회신', '영업일 기준 1~2일 이내 연락드립니다.'), ('검토 내용', '대응 가능 여부, 권장 구성, 예상 일정'), ('전화 상담', '<a href="tel:0518623668">051-862-3668</a>')],
    f=dict(company='회사명', name='담당자명', position='부서 / 직책', phone='연락처', email='이메일', region='설비 소재지 (시·도)', region_ph='예: 부산',
           ctl='대상 선박 · 설비', ctl_ph='예: 하이브리드 추진 선박, 생산라인', work='문의 분야 (복수 선택)',
           works=['선박 하이브리드 추진 통합제어', '선박 통합감시시스템', 'LNG FGSS 제어', '수소추진선박 제어', '플랜트 통합 제어시스템', '견적 요청'],
           msg='문의 내용', msg_ph='설비 구성, 사양서 유무, 희망 일정 등을 자유롭게 적어 주십시오.', submit='문의하기',
           ok='<b>문의가 접수되었습니다.</b>검토 후 영업일 기준 1~2일 이내에 연락드리겠습니다.'),
)

EN = dict(
    lang='en', src='en/manufacturing.html', out='en/' + NAME, name=NAME, form_lang='EN', root='../', imgs=IMGS, og=OG, form_type='통합제어시스템',
    title='Integrated Control Systems for Hybrid Ships and Plants | DONG-IN ENSIS',
    desc='Integrated control and monitoring systems for hybrid propulsion ships, LNG FGSS, hydrogen-powered vessels and industrial plants, from design and panel building to PLC programs and commissioning.',
    keywords='integrated control system, integrated control and monitoring system, ship integrated control, hybrid propulsion control, electric propulsion ship, plant control system, FGSS control, Korea, DONG-IN ENSIS',
    kicker='Integrated Control Systems',
    h1='Engines, motors and batteries as one:<br><span class="rl">integrated control systems.</span>',
    lead='DONG-IN ENSIS has supplied propulsion systems and integrated control and monitoring systems for eco-friendly hybrid propulsion ships. We bring several power sources and pieces of equipment under one control logic and one monitoring screen, and one company handles design, panel building, PLC programs and commissioning. We are extending this experience from ships to hydrogen equipment and industrial plants.',
    cta=('Ask about integrated control →', 'tel:+82518623668', 'Call +82-51-862-3668'),
    check_k='Check', check_h='If you are planning<br><span class="b">a system like this</span>',
    checks=['Diesel engines, electric motors and batteries must be controlled as one system', 'Power sources must switch smoothly with operating conditions',
            'Control and monitoring screens are scattered because each unit comes from a different vendor', 'Interlocks and alarms for LNG or hydrogen fuel equipment must be managed together',
            'You want one company to handle the whole plant control system from design to commissioning', 'You want to collect operating data, monitor it and check it remotely'],
    scope_k='Scope', scope_h='What our integrated<br><span class="b">control covers</span>',
    img_alt='Hybrid propulsion ship integrated control system – propulsion motor, batteries and control panels in a ship equipment room', img_cap='Propulsion motor, batteries and control panels in a hybrid ship equipment room (illustrative image)',
    rack_alt='Ship engine room integrated control – intelligent control panel in an LNG carrier engine room', rack_cap='Intelligent control panel in a ship engine room (illustrative image)',
    comm_alt='Hybrid fishing vessel integrated control system – diesel engine, batteries and control panel in the engine room', comm_cap='Diesel engine, batteries and control panel in a hybrid fishing vessel engine room (illustrative image)',
    scope=[('01', 'Hybrid ship integrated control and monitoring', 'Diesel engines, electric motors and batteries under one control: switching power sources with operating conditions and monitoring propulsion and power on one screen.'),
           ('02', 'LNG fuel gas (FGSS) control', 'Control of fuel gas supply systems (FGSS), BOG compressors and glycol pumps for LNG-fuelled ships, so gas equipment runs safely.'),
           ('03', 'Hydrogen vessel system integration', 'Integrated control and monitoring of fuel cells, propulsion motors and hydrogen tanks. We handle system integration in the Ministry of Oceans and Fisheries hydrogen vessel project.'),
           ('04', 'Industrial plant integrated control', 'Control systems for entire production lines and plants: an EV production line in the USA, a chemical plant and production lines in seven countries.')],
    brand_k='Credentials', brand_h='Integrated control<br><span class="b">references and technology</span>',
    brands=['Two eco-friendly hybrid ships in service (2023)', 'Two national R&D projects · integrated automatic control · system integration', 'Ships for six classification societies (ABS · NK · KR · DNV · LR · BV)', 'ISO 9001 · 14001 · 45001', 'Schneider Electric official SI partner'],
    brand_note='At the commissioning ceremony of the Chungnam hospital ship (Aug 2023), we received a commendation for building eco-friendly ships.',
    proc_k='Process', proc_h='How we work',
    proc=[('STEP 1', 'System review', 'Power sources and equipment, operating modes, communications, class and customer specifications'), ('STEP 2', 'Integrated control design', 'Mode switching logic, interlocks, alarms, I/O list and monitoring screens'),
          ('STEP 3', 'Build & program', 'Panels and consoles, PLC, HMI and monitoring programs'), ('STEP 4', 'Factory test', 'Operation, switching, interlock and alarm tests before shipment'),
          ('STEP 5', 'Install & commission', 'Installation, commissioning and operation support')],
    why_k='Why DONG-IN ENSIS', why_h='Integrated control,<br><span class="b">proven by ships in service</span>',
    why=[('750<sup>+</sup>', 'Control system projects'), ('6', 'Classification societies served'), ('35<sup>+</sup>', 'Years · since 1991')],
    why_txt=[('Hybrid ships in service', 'We supplied propulsion systems and integrated control and monitoring systems for the Chungnam hospital ship (G/T 330 t) and the Gyeongnam cleanup ship (G/T 120 t), both in service since 2023.'),
             ('Proven in national R&D', 'Propulsion motor drives and integrated automatic control for an electric hybrid fishing vessel project (2021.4–2025.12), and integrated control, monitoring and system integration for a small hydrogen vessel project (2022.4–2026.12).'),
             ('From sea to factory', 'We designed and built the integrated control system for the Hyundai Motor Group Metaplant America EV production line and the entire control system of the Dongwha formalin resin plant.')],
    refs_h='Integrated control references', refs_cols=('Field', 'Customer · site', 'Scope of supply'),
    refs=[('Eco-friendly ship', 'Chungcheongnam-do – Chungnam hospital ship · G/T 330 t (in service Aug 2023)', 'Diesel + electric motor hybrid propulsion · propulsion system · integrated control and monitoring'),
          ('Eco-friendly ship', 'Gyeongsangnam-do – environmental cleanup ship · G/T 120 t (in service Apr 2023)', 'Diesel + electric motor hybrid propulsion · propulsion system · integrated control and monitoring'),
          ('Eco-friendly ship', 'Ministry of Oceans and Fisheries hybrid pilot fishing vessel (2026)', 'Diesel engine and electric motor integrated control system'),
          ('LNG hybrid', 'Ministry of Oceans and Fisheries, Yeosu – harbor cleaning ship · G/T 280 t', 'Diesel and LNG engine hybrid propulsion; fuel gas supply (FGSS) control'),
          ('Test facility', 'Marine Application Support & Test Center (MASTC) – eco-friendly ship propulsion test facility', '400 kW propulsion motor drive · main switchboard · PMS · load bank · battery charge/discharge · HiL'),
          ('National R&D', 'Ministry of Oceans and Fisheries – safe small hydrogen-powered vessel R&D and demonstration (2022.4–2026.12)', 'Integrated control · monitoring · system integration'),
          ('Industrial plant', 'Hyundai Motor Group – Metaplant America (USA) EV production line', 'Integrated control system'),
          ('Industrial plant', 'Dongwha – formalin resin plant', 'Design and build of the entire control system')],
    refs_note='The full reference list is on the Applications page.',
    links=[('Marine applications →', 'applications.html#marine'), ('Hybrid fishing vessel integrated control →', 'news-hybrid-fishing-vessel.html'),
           ('Chungnam hospital ship hybrid system →', 'news-chungnam-hospital-ship.html'), ('Hydrogen control systems →', 'hydrogen-control-system.html')],
    faq_k='FAQ', faq_h='Frequently asked questions',
    faq=[('What is an integrated control system?', 'It brings separate equipment such as engines, motors, batteries and fuel systems under one control logic and one monitoring screen, so operating mode switching, interlocks and alarms are managed in one place. We handle design, panel building, PLC programs and commissioning.'),
         ('Do you have ship integrated control references?', 'Yes. We supplied hybrid propulsion systems and integrated control and monitoring systems for the Chungnam hospital ship (G/T 330 t) and the Gyeongnam cleanup ship (G/T 120 t), both in service since 2023, and applied a diesel and electric motor integrated control system to a Ministry of Oceans and Fisheries hybrid pilot fishing vessel.'),
         ('How do you control hybrid propulsion?', 'The hybrid pilot fishing vessel uses its diesel engine in and out of port and its electric motor while fishing, and our control system switches between the two with operating conditions. It is designed to stay stable where both power sources run together.'),
         ('Can you integrate control for onshore plants?', 'Yes. We designed and built the integrated control system for the Hyundai Motor Group Metaplant America EV production line and the entire control system of the Dongwha formalin resin plant, and supplied KOS and Kiswire production line control systems in seven countries.'),
         ('Can you collect operating data and monitor remotely?', 'Yes. The PLC in the Intelligent Control Panel collects operating data while it controls the equipment and sends it over MQTT or HTTPS to the cloud or your server, where you can check it on the web or mobile.'),
         ('How long does it take and what does it cost?', 'It depends on the equipment, the number of power sources, class and customer specifications, and the monitoring scope. Send us your specification or equipment list and we will quote with a proposed configuration.')],
    iq_k='Inquiry', iq_h='Ask about<br><span class="b">integrated control</span>',
    iq_lead='Tell us about your ship or equipment and what you want to bring together, and an engineer will review it and get back to you. Please mention if you have a specification.',
    iq_side=[('Reply', 'Within 1–2 business days.'), ('We review', 'Feasibility, recommended setup, expected schedule'), ('Phone', '<a href="tel:+82518623668">+82-51-862-3668</a>')],
    f=dict(company='Company', name='Name', position='Department / Position', phone='Phone', email='E-mail', region='Site location', region_ph='e.g. Busan, Korea',
           ctl='Ship · equipment', ctl_ph='e.g. hybrid propulsion ship, production line', work='Area (select all that apply)',
           works=['Hybrid ship integrated control', 'Ship monitoring system', 'LNG FGSS control', 'Hydrogen vessel control', 'Plant integrated control', 'Quotation'],
           msg='Message', msg_ph='Equipment, specification, preferred schedule, etc.', submit='Send inquiry',
           ok='<b>Thank you. We have received your inquiry.</b>We will contact you within 1–2 business days.'),
)


# 다른 상세페이지와 같은 모양으로: 체크 목록 → 그림 아이콘 카드, 왜 동인엔시스 → 그림 카드, 진행 절차 → 선 아이콘
PROC_IC = ['<circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/>', '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h7M9 16h5"/>',
           '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/>',
           '<path d="M9 3h6v3H9z"/><path d="M7 4.5H5V21h14V4.5h-2"/><path d="M9 14l2 2 4-4"/>', '<circle cx="12" cy="12" r="9"/><path d="M10 8.5v7l6-3.5z"/>']


def post(L):
    import re, more_diagrams as M, why_diagrams as WD
    site = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
    f = os.path.join(site, L['out']); t = open(f, encoding='utf-8', newline='').read()
    page = NAME[:-5]
    m = re.search(r'<div class="check-grid rv">.*?</div>\s*</div>', t, re.S)
    t = t[:m.start()] + M.pain_grid(page, re.findall(r'<div class="check-item">(.*?)</div>', m.group(0))) + t[m.end():]
    m = WD.BLOCK.search(t) or WD.AIW.search(t)
    texts = [(re.sub(r'<br\s*/?>', ' ', h).strip(), p.strip()) for h, p in (WD.CARD.findall(m.group(0)) or WD.CARD2.findall(m.group(0)))]
    t = t[:m.start()] + WD.cards(page, L['lang'], texts) + t[m.end():]
    n = iter(PROC_IC)
    t = re.sub(r'(<div class="proc-grid rv"[^>]*>)', r'\1<!--ic:proc-grid:0-->', t, 1)
    t = re.sub(r'<div class="proc-item"><div class="w">', lambda _: f'<div class="proc-item"><div class="cic" aria-hidden="true"><svg viewBox="0 0 24 24">{next(n)}</svg></div><div class="w">', t)
    open(f, 'w', encoding='utf-8', newline='').write(t); print('그림·아이콘', f)


if __name__ == '__main__':
    for L in (KO, EN):
        build(L)
        post(L)
