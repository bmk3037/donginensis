"""「스마트공장 구축」 페이지(국문 smart-factory.html · 영문 en/smart-factory.html) 생성.

틀(머리·메뉴·꼬리말·문의 폼)은 PLC 프로그램 개발 페이지 생성기(build_plc_page.py)를 그대로 쓰고, 내용만 여기서 정한다.
문구를 고칠 때는 이 파일을 고치고 다시 실행한다: python3 _src/seo/build_smart_factory_page.py
사실 확인된 내용만 쓴다: 공급기업 등록·솔루션 구성·패키지·지원 통신은 보도자료(news-smart-factory-supplier.html),
구축 절차·기간·보안·클라우드/온프레미스는 제조기업 도입 페이지(manufacturing.html), MES·AI 기업 협업은 IT기업 협업 페이지(partner.html)에서 가져온다.
AI 이상감지는 실증(PoC) 중으로만 쓴다. 고객사·도입 실적·효과 수치는 쓰지 않는다. 사진은 연출 이미지이므로 캡션에 그렇게 적는다.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_plc_page import build  # noqa: E402

NAME = 'smart-factory.html'
IMGS = {'main': ('img/guide/plan-talk.jpg', 1600, 900), 'side': ('img/news/scene-edge-controller.jpg?v=20270102r', 1670, 941),
        'wide': ('img/ai/virtual-robot.jpg', 1600, 900)}  # 영문은 virtual-robot-en.jpg
OG = 'https://donginensis.com/img/news/news-smart-factory-supplier_og.jpg'

KO = dict(
    lang='ko', src='manufacturing.html', out=NAME, name=NAME, form_lang='KO', root='', imgs=IMGS, og=OG, form_type='스마트공장 구축',
    title='부산 스마트공장 구축 · 설비 데이터·MES 연동 | (주)동인엔시스',
    desc='스마트공장 구축을 제어반 회사가 직접 합니다. 스마트팩토리의 출발점인 PLC·인버터·센서 설비 데이터 수집부터 설비 모니터링, MES·ERP 연동까지. 부산의 스마트공장 공급기업 (주)동인엔시스.',
    keywords='스마트공장 구축, 스마트팩토리, 부산 스마트공장, 스마트팩토리 부산, 스마트공장 공급기업, 스마트공장 지원사업, 설비 데이터 수집, MES 연동, 설비 모니터링, 동인엔시스',
    kicker='Smart Factory',
    h1='스마트공장 구축,<br><span class="rl">설비 데이터</span>부터 시작합니다.',
    lead='(주)동인엔시스는 제어반과 PLC를 직접 설계·제작해 온 부산의 스마트공장 공급기업입니다. 현장 설비의 PLC·인버터·센서에서 운전 데이터를 모아 표준화하고, 설비 모니터링과 MES·ERP 연동까지 이어지는 스마트팩토리를 구축합니다.',
    cta=('스마트공장 구축 문의 →', 'tel:0518623668', '전화 상담 051-862-3668'),
    check_k='Check', check_h='이런 공장이라면<br><span class="b">상담해 보십시오</span>',
    checks=['스마트공장을 도입하고 싶은데 어디서부터 시작할지 모르겠다', '설비 가동 상태를 사람이 돌아다니며 확인하고 수기로 기록한다',
            'MES를 들였지만 설비 데이터가 자동으로 들어오지 않는다', '기존 설비가 오래돼 데이터를 뽑을 수 있을지 모르겠다',
            '스마트공장 지원사업 신청을 검토하고 있다', '모터·펌프 고장을 미리 알아차리고 싶다'],
    scope_k='Scope', scope_h='스마트공장 구축<br><span class="b">작업 범위</span>',
    img_alt='스마트공장 구축 – 가공 공장 제어반 앞에서 태블릿으로 설비 데이터를 설명하는 엔지니어',
    img_cap='스마트공장 구축 상담 – 현장 설비와 데이터 수집 포인트를 함께 확인합니다(이해를 돕기 위한 연출 이미지)',
    rack_alt='제어반 내부 – 인버터와 산업용 통신 장비를 연결해 설비 데이터를 모으는 구성',
    rack_cap='제어반 안에서 인버터·통신 장비로 설비 데이터를 모읍니다(이해를 돕기 위한 연출 이미지)',
    comm_alt='설비 모니터링 화면 – 모터 권선온도·베어링 온도·회전속도·전류를 보여 주는 지능형 제어반 디지털트윈 시연',
    comm_cap='설비 모니터링 화면 예시 – TestBench #1 디지털트윈 시연(시연용 모의 데이터)',
    scope=[('01', '설비 데이터 수집', 'PLC·인버터(VFD)·EOCR·센서·계측기의 운전 데이터를 Modbus TCP/RTU·MQTT로 모읍니다. 신규 설비는 지능형 제어반의 PLC에서 바로, 기존 설비는 지능형 제어반의 Master PLC가 데이터를 받아 한 번에 올립니다. 별도 게이트웨이 · 산업용 PC는 필요 없습니다.'),
           ('02', '데이터 표준화 · 저장', '모은 데이터를 정제·표준화해 클라우드나 고객사 서버(온프레미스)의 DataHub에 저장합니다.'),
           ('03', '설비 모니터링 · 알람', '웹·모바일 대시보드에서 설비 상태와 이력을 보고, 기준값을 벗어나면 알람으로 알려 드립니다.'),
           ('04', 'MES · ERP 연동', '표준화한 설비 데이터를 API로 MES·ERP·분석 시스템에 보냅니다. MES·AI 기업과 함께할 때는 현장 설비 연동(OT) 구간을 맡습니다.')],
    brand_k='Packages', brand_h='단계별<br><span class="b">구축 패키지</span>',
    brands=['Basic · 스마트공장 첫 도입', 'Standard · 데이터 표준화 · MES/ERP 연계', 'AI Advanced · AI 이상감지 · 디지털트윈 연계'],
    brand_note='Basic은 스마트공장을 처음 도입하는 기업, Standard는 데이터 표준화·DataHub·API·MES/ERP 연계가 필요한 기업, AI Advanced는 제조 AI를 활용하려는 기업을 위한 구성입니다. AI 이상감지는 현재 실증(PoC) 단계입니다.',
    proc_k='Process', proc_h='구축 절차',
    proc=[('STEP 1', '현장 분석', '대상 설비, 기존 제어반·PLC, 수집 포인트와 통신 환경 확인'),
          ('STEP 2', '구성안 · 견적', '패키지와 구축 방식(클라우드·온프레미스) 제안, 지원사업 활용 검토'),
          ('STEP 3', '제어반 · 연결 구축', '지능형 제어반(Master PLC) 제작 · 기존 설비 연결, PLC 프로그램, 공장검사'),
          ('STEP 4', '서버 · 대시보드', '암호화 연결, DataHub 저장, 대시보드·알람 설정, MES 연동'),
          ('STEP 5', '시운전 · 사후관리', '현장 시운전, 알람 기준 설정, 운영 교육, 유지관리')],
    why_k='Why DONG-IN ENSIS', why_h='제어반 회사가 하는<br><span class="b">스마트공장</span>',
    why=[('3', '단계별 구축 패키지'), ('2', '구축 방식 · 클라우드형 · 온프레미스형'), ('10~12', '표준 구축 기간(주) · 현장 조건에 따라 다름')],
    why_txt=[('제어와 데이터를 한 회사가', 'PLC·인버터·제어반을 직접 설계·제작해 온 회사가 데이터 수집까지 맡아, 설비 쪽 연결 문제를 현장에서 바로 해결합니다.'),
             ('기존 설비도 그대로', '설비를 바꾸지 않고 Master PLC 연결이나 제어반 교체로 데이터를 모읍니다. 설비 1~2대로 먼저 시작해 넓혀 갈 수 있습니다.'),
             ('제어 권한은 현장에', '인터록과 최종 제어는 현장 PLC가 갖고, 서버는 설비를 직접 제어하지 않습니다. 현장과 서버 사이는 TLS로 암호화합니다.')],
    links=[('제조기업 도입 안내 →', 'manufacturing.html'), ('IT기업 협업(MES·AI 연동) →', 'partner.html'), ('제어반 제작 →', 'control-panel-manufacturing.html'),
           ('디지털트윈 시연 →', 'digital-twin.html'), ('스마트공장 공급기업 등록 소식 →', 'news-smart-factory-supplier.html')],
    faq_k='FAQ', faq_h='자주 묻는 질문',
    faq=[('스마트공장 구축은 무엇부터 시작하나요?', '설비 데이터 수집부터 시작하는 것을 권합니다. 현장 분석에서 대상 설비와 수집 포인트를 정하고, 설비 1~2대로 먼저 데이터와 알람을 확인한 뒤 같은 구조로 넓혀 갑니다.'),
         ('오래된 설비도 스마트공장에 연결할 수 있나요?', '네. 신규 설비는 PLC에서 바로 데이터를 보내고, 기존 설비는 지능형 제어반의 Master PLC가 기존 PLC · 인버터 · 센서 데이터를 받아 한 번에 올립니다. 노후 제어반은 지능형 제어반으로 교체할 수도 있고, 별도 게이트웨이는 필요 없습니다. 방식은 현장 분석에서 제안합니다.'),
         ('MES와 연동할 수 있나요?', '네. 표준화한 설비 데이터를 API로 MES·ERP·분석 시스템에 제공합니다. 이미 쓰는 MES가 있으면 그 시스템에 맞춰 연동 방식을 협의합니다.'),
         ('스마트공장 지원사업을 활용할 수 있나요?', '동인엔시스는 스마트공장 공급기업으로 등록되어 있습니다. 2027년 공고 기준으로 공정자동화 구축 지원사업은 2027년 1월 21일 17시까지 신청을 받습니다. 정부일반형·제조AI특화 스마트공장은 이번 접수가 2027년 1월 6일 17시에 끝나, 다음 모집을 함께 준비합니다. 공정자동화 구축은 스마트공장 구축 사업과 함께 신청할 수 있습니다. 어떤 사업이 맞는지 상담 때 함께 검토하고 사업 계획에 맞춘 구성안과 신청에 필요한 기술 자료 준비를 지원합니다. 지원 비율·한도와 일정은 사업별 공고 기준을 따릅니다.'),
         ('외부 클라우드를 쓸 수 없는 공장도 되나요?', '네. 온프레미스형으로 DataHub와 대시보드를 고객사 서버나 사내망에 설치해 외부 인터넷 연결 없이 운영할 수 있습니다. 두 방식 모두 같은 데이터 구조와 API로 제공됩니다.'),
         ('구축 기간은 얼마나 걸리나요?', '지능형 제어반 표준 일정 기준으로 현장 분석 1주, 제어반 제작 5주, 서버 구성 2주, 시운전·안정화 2~4주로 10~12주가 걸립니다. 현장 조건에 따라 달라질 수 있습니다.'),
         ('AI 예지보전도 함께 할 수 있나요?', '기준값 알람은 도입 직후부터 쓸 수 있습니다. 정상 운전 데이터를 학습하는 AI 이상탐지는 현재 실증(PoC) 단계이며, AI 분석 기업과 협업해 적용할 수도 있습니다.'),
         ('부산 밖의 공장도 구축할 수 있나요?', '부산 본사와 양산·기장 공장을 기반으로 하며, 다른 지역 공장도 현장 조건을 확인한 뒤 협의합니다.')],
    iq_k='Inquiry', iq_h='스마트공장 구축<br><span class="b">문의</span>',
    iq_lead='공장과 설비 정보를 남겨 주시면 담당 엔지니어가 검토 후 연락드립니다. 지원사업 활용 계획이 있으면 함께 알려 주십시오.',
    iq_side=[('회신', '영업일 기준 1~2일 이내 연락드립니다.'), ('검토 내용', '구축 범위, 권장 패키지, 예상 일정'), ('전화 상담', '<a href="tel:0518623668">051-862-3668</a>')],
    f=dict(company='회사명', name='담당자명', position='부서 / 직책', phone='연락처', email='이메일', region='공장 소재지 (시·도)', region_ph='예: 부산 강서구',
           ctl='대상 설비 · 현재 관리 방식', ctl_ph='예: CNC 10대, 컴프레서 2대 · 수기 기록', work='관심 분야 (복수 선택)',
           works=['설비 데이터 수집', '설비 모니터링 · 알람', 'MES · ERP 연동', '노후 제어반 교체', '스마트공장 지원사업 활용', '견적 요청'],
           msg='문의 내용', msg_ph='공장 규모, 대상 설비, 쓰고 있는 시스템(MES 등), 희망 일정 등을 자유롭게 적어 주십시오.', submit='문의하기',
           ok='<b>문의가 접수되었습니다.</b>검토 후 영업일 기준 1~2일 이내에 연락드리겠습니다.'),
)

EN = dict(
    lang='en', src='en/manufacturing.html', out='en/' + NAME, name=NAME, form_lang='EN', root='../', imgs=IMGS, og=OG, form_type='스마트공장 구축',
    title='Smart Factory in Busan, Korea · Equipment Data to MES | DONG-IN ENSIS',
    desc='Smart factory projects by a control panel maker in Busan, Korea: equipment data collection from PLCs, drives and sensors, monitoring, and MES/ERP integration.',
    keywords='smart factory, smart factory Korea, smart factory Busan, equipment data collection, MES integration, equipment monitoring, OT data, DONG-IN ENSIS',
    kicker='Smart Factory',
    h1='Smart factories<br><span class="rl">start with equipment data.</span>',
    lead='DONG-IN ENSIS is a registered smart factory supplier in Busan, Korea that designs and builds its own control panels and PLC programs. We collect and standardize operating data from PLCs, drives and sensors on site, and build smart factories that carry it through to equipment monitoring and MES/ERP integration.',
    cta=('Ask about smart factory projects →', 'tel:+82518623668', 'Call +82-51-862-3668'),
    check_k='Check', check_h='Talk to us<br><span class="b">if your plant</span>',
    checks=['wants a smart factory but does not know where to start', 'checks equipment status on foot and records it by hand',
            'has an MES, but equipment data does not flow into it automatically', 'has older equipment and is unsure whether data can be taken from it',
            'is considering a government smart factory support program', 'wants to catch motor and pump failures early'],
    scope_k='Scope', scope_h='Smart factory<br><span class="b">scope of work</span>',
    img_alt='Smart factory project – an engineer in front of a control panel in a machining plant explaining equipment data on a tablet',
    img_cap='Smart factory consultation – reviewing equipment and data collection points together on site (illustrative image)',
    rack_alt='Inside a control panel – a drive and an industrial network device connected to collect equipment data',
    rack_cap='Collecting equipment data inside the panel with drives and network devices (illustrative image)',
    comm_alt='Equipment monitoring screen – Intelligent Control Panel digital twin demo showing winding temperature, bearing temperature, speed and current',
    comm_cap='Example monitoring screen – TestBench #1 digital twin demo (simulated data)',
    scope=[('01', 'Equipment data collection', 'Operating data from PLCs, drives (VFDs), EOCRs, sensors and meters via Modbus TCP/RTU and MQTT. New equipment sends data straight from the Intelligent Control Panel PLC; for existing equipment, the panel Master PLC takes in the data and uploads it in one stream, with no separate gateway or industrial PC.'),
           ('02', 'Standardization & storage', 'The collected data is cleaned, standardized and stored in the DataHub in the cloud or on your own server (on-premises).'),
           ('03', 'Monitoring & alarms', 'Web and mobile dashboards show equipment status and history, with alarms when values leave the set limits.'),
           ('04', 'MES & ERP integration', 'Standardized equipment data is delivered to MES, ERP and analytics systems by API. When working with MES and AI companies, we take on the on-site equipment (OT) side.')],
    brand_k='Packages', brand_h='Step-by-step<br><span class="b">packages</span>',
    brands=['Basic · first smart factory', 'Standard · data standardization · MES/ERP link', 'AI Advanced · AI anomaly detection · digital twin'],
    brand_note='Basic is for companies starting a smart factory, Standard for those needing data standardization, DataHub, API and MES/ERP links, and AI Advanced for those using manufacturing AI. AI anomaly detection is currently in pilot (PoC).',
    proc_k='Process', proc_h='How we build',
    proc=[('STEP 1', 'Site review', 'Target equipment, existing panels and PLCs, data points and network conditions'),
          ('STEP 2', 'Proposal & quote', 'Package and deployment (cloud or on-premises), review of support programs'),
          ('STEP 3', 'Panels & connection', 'Intelligent Control Panel (Master PLC) build and link to existing equipment, PLC program, factory test'),
          ('STEP 4', 'Server & dashboard', 'Encrypted link, DataHub storage, dashboards and alarms, MES integration'),
          ('STEP 5', 'Commissioning & support', 'Site commissioning, alarm limits, operator training, maintenance')],
    why_k='Why DONG-IN ENSIS', why_h='Smart factories<br><span class="b">from a panel maker</span>',
    why=[('3', 'Step-by-step packages'), ('2', 'Deployment · cloud · on-premises'), ('10–12', 'Standard schedule (weeks) · varies by site')],
    why_txt=[('Control and data from one company', 'The company that designs and builds the PLCs, drives and panels also handles data collection, so equipment-side connection issues are solved on site.'),
             ('Keep your existing equipment', 'Data is collected through a Master PLC link or a panel swap, without changing the equipment. Start with one or two machines and expand.'),
             ('Control stays on site', 'Interlocks and final control stay with the site PLC; the server never controls equipment directly. The link between site and server is TLS-encrypted.')],
    links=[('Intelligent Control Panel for manufacturers →', 'manufacturing.html'), ('OT partnership for IT companies →', 'partner.html'), ('Control panel manufacturing →', 'control-panel-manufacturing.html'),
           ('Digital twin demo →', 'digital-twin.html'), ('Smart factory supplier registration →', 'news-smart-factory-supplier.html')],
    faq_k='FAQ', faq_h='Frequently asked questions',
    faq=[('Where does a smart factory project start?', 'We recommend starting with equipment data collection. The site review sets the target equipment and data points; you check the data and alarms on one or two machines first, then expand with the same structure.'),
         ('Can older equipment be connected?', 'Yes. New equipment sends data straight from the PLC, and for existing equipment, the Intelligent Control Panel Master PLC takes in the existing PLC, drive and sensor data and uploads it in one stream. Old panels can also be replaced, and no separate gateway is needed. We propose the method after the site review.'),
         ('Can you integrate with our MES?', 'Yes. Standardized equipment data is provided to MES, ERP and analytics systems by API. If you already run an MES, we agree the integration method to fit that system.'),
         ('Can we use government smart factory support programs?', 'DONG-IN ENSIS is a registered smart factory supplier in Korea. We review the programs available to you during consultation and help prepare a matching proposal and the technical documents needed to apply. Support rates, limits and schedules follow each program notice.'),
         ('What if our plant cannot use an external cloud?', 'The on-premises option installs the DataHub and dashboards on your own server or internal network and runs without an internet connection. Both options use the same data structure and API.'),
         ('How long does it take?', 'In our standard Intelligent Control Panel schedule: site review 1 week, panel building 5 weeks, server setup 2 weeks, commissioning and stabilization 2–4 weeks, 10–12 weeks in total. It can vary with site conditions.'),
         ('Can AI predictive maintenance be included?', 'Limit-based alarms work from day one. AI anomaly detection that learns from normal operating data is in pilot (PoC), and it can also be applied together with AI analytics companies.'),
         ('Do you work outside Busan?', 'We are based at our Busan head office and Yangsan and Gijang plants, and discuss projects in other regions after checking site conditions.')],
    iq_k='Inquiry', iq_h='Ask about<br><span class="b">smart factory projects</span>',
    iq_lead='Tell us about your plant and equipment, and an engineer will review it and get back to you. Please mention any support program you plan to use.',
    iq_side=[('Reply', 'Within 1–2 business days.'), ('We review', 'Scope, recommended package, expected schedule'), ('Phone', '<a href="tel:+82518623668">+82-51-862-3668</a>')],
    f=dict(company='Company', name='Name', position='Department / Position', phone='Phone', email='E-mail', region='Plant location', region_ph='e.g. Busan, Korea',
           ctl='Equipment · current monitoring', ctl_ph='e.g. 10 CNC machines, 2 compressors · manual logs', work='Interests (select all that apply)',
           works=['Equipment data collection', 'Monitoring & alarms', 'MES / ERP integration', 'Aging panel replacement', 'Support programs', 'Quotation'],
           msg='Message', msg_ph='Plant size, target equipment, systems in use (MES etc.), preferred schedule, etc.', submit='Send inquiry',
           ok='<b>Thank you. We have received your inquiry.</b>We will contact you within 1–2 business days.'),
)

# 2027 스마트공장 지원사업 안내 (국문만) — 출처: 중소벤처기업부 공고 제2026-637호
# 「2027년 스마트공장 구축지원사업 모집공고」(2026.11.23, 접수 12.7~1.6 17시, 한 사업만 신청),
# 자동화공정 구축은 공고 제2026-663호 「제조기반기업 공정자동화 구축 지원사업」(2026.12.11, 접수 12.11~1.21 17시, 스마트공장 구축 사업과 동시 신청 가능). 비율·한도·기간은 공고의 '최대' 값이다.
# 공고 일정이 지나면 SUP27 칸을 빼거나 다음 해 공고로 바꾼다.
SUP27 = [
    ('정부일반형 스마트공장', '정부 50~70% · 최대 2억 원 · 최대 9개월',
     '스마트공장 솔루션과, 솔루션과 연동되는 자동화 장비·제어기·센서 구축을 지원합니다.', '신청 2026.12.7 ~ 2027.1.6 17시'),
    ('제조AI특화 스마트공장', '정부 50~70% · 최대 2억 원 · 최대 9개월',
     '데이터 수집 체계가 아직 없으면 「데이터 수집·검증」 유형(최대 0.5억 원 · 6개월)을 먼저 지원받고 AI 공장 구축으로 이어 갑니다.', '신청 2026.12.7 ~ 2027.1.6 17시'),
    ('자동화공정 구축', '정부 50% · 최대 9,500만 원 · 최대 8개월',
     '생산설비 디지털화와 제조데이터 확보를 위한 신규 자동화 설비 구축, 기존 설비 고도화를 지원합니다.', '신청 2026.12.11 ~ 2027.1.21 17시'),
]
CSS27 = ('<style>.sup27-badge{display:inline-block;margin-bottom:18px;padding:7px 14px;border-radius:30px;background:rgba(232,62,48,.92);color:#fff;font-size:14px;font-weight:700;text-decoration:none}'
         '.sup27-badge:hover{background:#E83E30}.sup27 .proc-item .w{font-size:13.5px}.sup27 .sup27-n{color:var(--blue);font-weight:700;margin-bottom:8px}</style>')
BADGE = '<a href="#support-2027" class="sup27-badge">2027 스마트공장 지원사업 · 12.7~1.6 신청 →</a>'


def sup27_section():
    cards = ''.join(f'<div class="proc-item"><div class="w">{d}</div><h4>{t}</h4><p class="sup27-n">{n}</p><p>{x}</p></div>' for t, n, x, d in SUP27)
    return f'''
<section class="sec sup27" id="support-2027">
  <div class="wrap">
    <div class="rv">
      <div class="kicker">2027 Support Program</div>
      <h2 class="h2">2027 스마트공장 지원사업,<br><span class="b">12월 7일부터 1월 6일까지 신청</span></h2>
    </div>
    <div class="proc-grid rv" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))">{cards}</div>
    <p class="fine2" style="margin-top:14px">※ 지원 비율·한도·기간은 최대 기준입니다. 과제 수, 일정, 신청 자격 등 세부 내용은 사업별 공고(스마트공장 사업관리시스템 smart-factory.kr)를 따릅니다. 신청은 도입하는 제조기업이 하며, 공급기업은 구성안과 기술 자료를 지원합니다.</p>
    <div class="hero-cta" style="display:flex;gap:12px;flex-wrap:wrap;margin-top:24px"><a href="#inquiry" class="btn btn-blue">지원사업 활용 상담 →</a><a href="tel:0518623668" class="btn btn-line">전화 상담 051-862-3668</a></div>
  </div>
</section>
'''


def add_2027(path):
    h = open(path, encoding='utf-8').read()
    h = h.replace('</head>', CSS27 + '\n</head>', 1)
    h = h.replace('    <div class="kicker">Smart Factory</div>\n', '    ' + BADGE + '\n    <div class="kicker">Smart Factory</div>\n', 1)
    h = h.replace('\n<section class="sec prob">', sup27_section() + '\n<section class="sec prob">', 1)
    assert h.count('id="support-2027"') == 1 and 'sup27-badge{' in h, 'insert failed'
    open(path, 'w', encoding='utf-8', newline='\n').write(h)
    print('-> 2027 지원사업 칸 추가', path)


if __name__ == '__main__':
    build(KO)
    build(EN)
    add_2027(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), NAME))
