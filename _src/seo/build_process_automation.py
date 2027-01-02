"""공정자동화 구축 지원사업 페이지 만들기 (process-automation.html · 영문 en/process-automation.html)

쓰는 법: python3 _src/seo/build_process_automation.py
- 대표 요청(2026.12.30): 공정자동화 구축 마케팅에 집중, 표 대신 사진·그림으로 직관적으로.
- 근거: 중소벤처기업부 공고 제2026-677호(2026.12.14 수정 공고). 금액·날짜·조건은 이 공고에 있는 것만 쓴다.
  「제어반 교체 지원」이라고 쓰지 않는다(단순 범용·기성·양산 장비의 구입·교체는 지원 제외). 선정을 장담하지 않는다.
- 마감(2027.1.21 17시)이 지나면 신청 안내 문구는 화면에서 저절로 「마감」으로 바뀐다(.pa-open/.pa-shut). 다음 공고가 나오면 여기 숫자를 고친다.
- 그림 칸·카드·절차·사진 모양은 site_parts.py(지금 페이지들과 같은 부품)를 쓴다. 연출 사진은 홈페이지 사진 통일 기준(2026.12.31)으로 그렸다.
- 머리말·메뉴·문의 양식·바닥글은 build_data_collection.py의 shell()이 만든다. 메뉴에는 넣지 않고 스마트공장 페이지에서 연결한다.
"""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'diagrams'))
from build_data_collection import shell, ROOT
import json
import site_parts as sp
IC = json.load(open(os.path.join(HERE, 'answer_icons.json'), encoding='utf-8'))

PAGE = 'process-automation.html'
URL = f'https://donginensis.com/{PAGE}'
URL_EN = f'https://donginensis.com/en/{PAGE}'

KO = dict(
    lang='ko', src='smart-factory.html', out=PAGE,
    title='2027 공정자동화 구축 지원사업 | 기존 설비 고도화 | 동인엔시스',
    desc='2027년 공정자동화 구축 지원사업은 총사업비의 50% 이내, 최대 9,500만 원을 지원합니다. 동인엔시스는 기존 설비 고도화에 필요한 제어반·PLC·센서와 데이터 수집을 맡습니다.',
    keywords='공정자동화, 공정자동화 구축 지원사업, 자동화공정 구축, 기존 설비 고도화, 생산설비 자동화, 자동화 지원사업, 제조데이터 수집, PLC 제어반, 부산, 동인엔시스',
    og_locale='ko_KR', site='동인엔시스', svc_name='공정자동화 · 기존 설비 고도화', area='대한민국',
    crumb=[('홈', 'https://donginensis.com/'), ('공정자동화 구축 지원사업', URL)],
    form_type='공정자동화 지원사업', form_title='공정자동화<br><span class="b">상담</span>',
    form_lead='바꾸고 싶은 설비와 지금 불편한 점을 알려 주세요. 지원사업에 맞는지, 무엇을 준비할지 함께 확인합니다.',
)
EN = dict(
    lang='en', src='en/smart-factory.html', out=f'en/{PAGE}',
    title='Process Automation & Equipment Upgrade Support 2027 | DONG-IN ENSIS',
    desc="Korea's 2027 process automation program covers up to 50% of project cost (max KRW 95 million). We handle the panel, PLC, sensors and data for equipment upgrades.",
    keywords='process automation, equipment upgrade, Korea manufacturing support program, control panel, PLC, sensors, production data, Busan, DONG-IN ENSIS',
    og_locale='en_US', site='DONG-IN ENSIS', svc_name='Process automation and equipment upgrade', area='South Korea',
    crumb=[('Home', 'https://donginensis.com/en/'), ('Process automation support program', URL_EN)],
    form_type='Process automation program', form_title='Process automation<br><span class="b">inquiry</span>',
    form_lead='Tell us which equipment you want to change and what is inconvenient today. We will check whether it suits the program and what to prepare.',
)

FAQ_KO = [
    ('공정자동화 구축 지원사업이란 무엇인가요?', '중소 제조기업이 생산설비를 자동화하고 제조데이터를 모으도록 정부가 설비 구축비를 지원하는 사업입니다. 중소벤처기업부가 공고했고, 정식 이름은 「2027년 제조기반기업 공정자동화 구축 지원사업」입니다. 스마트공장 통합공고에서는 「자동화공정 구축」이라고 부릅니다.'),
    ('어떤 회사가 신청할 수 있나요?', '중소기업기본법에 따른 중소기업이면서 국내 제조기업이면 신청할 수 있습니다. 설비를 들이는 도입기업과 설비를 구축하는 공급기업이 컨소시엄을 꾸려 함께 신청합니다. 두 회사 모두 스마트공장 사업관리시스템(smart-factory.kr)에 가입해야 합니다. 세금 체납 같은 제외 조건은 공고문에서 확인하세요.'),
    ('기존 설비 고도화란 무엇인가요?', '지금 쓰는 생산설비의 제어·구동부 성능을 높이거나, 센서와 데이터 수집장치를 더해 설비를 디지털화하는 일입니다. 낡은 설비만 해당하는 것은 아닙니다. 잘 돌아가는 설비라도 데이터 수집 기능이 부족하거나 다른 설비와 연계하기 어려우면 포함된다고 공고에 적혀 있습니다.'),
    ('제어반만 새로 바꿔도 지원되나요?', '단순히 기성 장비를 사거나 교체하는 것은 지원 대상에서 빠집니다. 공정을 분석해 제어·구동부 성능을 개선하고, 제조데이터 수집까지 이어지는 계획이어야 합니다. 지원 여부는 심사에서 정해집니다.'),
    ('지원금은 얼마인가요?', '과제마다 총사업비의 50% 이내, 최대 9,500만 원입니다. 최대로 받으려면 총사업비가 1억 9,000만 원 이상이어야 합니다. 회사가 내는 돈이 정부지원금보다 적으면 신청할 수 없습니다. 최종 금액은 평가와 원가계산에서 조정될 수 있습니다.'),
    ('스마트공장 지원사업과 함께 신청할 수 있나요?', '네. 공고에 따르면 스마트공장 구축 사업, 제조로봇 사업과 동시에 신청하고 수행할 수 있습니다. 다만 이미 지원받은 내용과 비슷하거나 겹치면 제외됩니다. <a href="smart-factory.html#support-2027">2027 스마트공장 지원사업 보기 →</a>'),
    ('동인엔시스는 무엇을 맡나요?', '공정 분석, 제어반 설계·제작, PLC·인버터·서보 프로그램, 센서와 데이터 수집, 시운전과 교육, 유지보수를 맡습니다. 기계 장치를 새로 만들어야 하는 공정은 상담 때 범위를 함께 정합니다. <a href="control-panel-manufacturing.html">제어반 제작 보기 →</a>'),
]
FAQ_EN = [
    ('What is the process automation support program?', "It is a Korean government program that helps small and medium-sized manufacturers pay for automating production equipment and collecting manufacturing data. It was announced by Korea's Ministry of SMEs and Startups for 2027."),
    ('Which companies can apply?', 'Manufacturers in Korea that qualify as small or medium-sized enterprises under Korean law. The manufacturer and a supplier that builds the equipment apply together as a consortium. Both must be registered on the smart factory project system (smart-factory.kr). Check the official notice for exclusions such as unpaid taxes.'),
    ('What counts as an equipment upgrade?', 'Improving the control and drive parts of production equipment you already use, or adding sensors and data collection devices. It is not only for old machines. The notice also includes equipment that runs normally but lacks data collection or is hard to link with other machines.'),
    ('Is replacing only the control panel covered?', 'Simply buying or replacing off-the-shelf equipment is excluded. The plan needs to analyze the process, improve control and drive performance, and lead to collecting manufacturing data. Whether a project is supported is decided in the review.'),
    ('How much is the support?', 'Up to 50% of the total project cost, to a maximum of KRW 95 million per project. To receive the maximum, the total project cost must be at least KRW 190 million. You cannot apply if your own share is smaller than the government share. The final amount can change in the review and cost calculation.'),
    ('Can we apply together with the smart factory program?', 'Yes. The notice allows applying for and carrying out this program together with the smart factory and manufacturing robot programs. Work that overlaps with support you have already received is excluded. <a href="smart-factory.html">See smart factory →</a>'),
    ('What does DONG-IN ENSIS do?', 'We handle process analysis, control panel design and build, PLC, drive and servo programs, sensors and data collection, commissioning, training and maintenance. If a process needs new machinery, we agree on the scope with you during consultation. <a href="control-panel-manufacturing.html">See panel manufacturing →</a>'),
]

# 사진 위 번호 자리(%): 가로, 세로 — 사진을 바꾸면 여기만 고친다
PINS = [(17, 76), (49.5, 50.5), (90, 37.5), (69.8, 56.5)]
P = 'img/automation/'
TX = {
    'ko': dict(
        kick='2027 공정자동화 구축 지원사업', h1='쓰던 설비를 자동화하고<br><span class="rl">데이터까지</span> 모읍니다.',
        key=('선정되면 총사업비의 50% 이내, 최대 9,500만 원까지 정부 지원을 받습니다.', '신청은 1월 21일(목) 17시까지이고, 지원 여부와 금액은 심사로 정해집니다.'), shut='2027년 신청은 마감되었습니다. 다음 공고를 준비하는 상담은 계속합니다.',
        cta='우리 설비 상담하기 →', tel='<a href="tel:0518623668" class="btn btn-ghost">전화 상담 051-862-3668</a>',
        note='이해를 돕기 위한 연출 이미지',
        up_k='Equipment Upgrade', up_h='쓰던 설비에<br><span class="b">필요한 기능을 더합니다</span>',
        up_t='기존 설비 고도화 — 이런 곳을 고칩니다', up_n='네 곳은 예입니다. 실제 범위는 현장을 보고 함께 정합니다.',
        up_alt='기존 컨베이어·프레스 라인에서 구동부, 센서, 제어반, 데이터 화면을 바꾼 모습',
        up=[('구동부', '모터 속도와 힘을 다시 맞춥니다'), ('센서', '부품 감지 같은 공정 신호를 모읍니다'), ('제어반', '설비를 제어하고 운전 데이터를 모읍니다'), ('화면', '설비 상태와 모은 데이터를 봅니다')],
        new_k='New Equipment', new_h='손으로 넣고 옮기던 일을<br><span class="b">설비가 맡습니다</span>', new_l='신규 설비 구축입니다. 제어반과 프로그램은 동인엔시스가 맡고, 기계 장치의 범위는 상담 때 함께 정합니다.',
        ba=[('manual', '지금', '손으로 넣고 옮깁니다', '작업자가 부품을 손으로 집어 기계에 넣는 모습'), ('auto', '자동화 후', '작업자는 운전 상태를 확인합니다', '자동 투입 장치가 부품을 넣고 작업자는 울타리 밖에서 지켜보는 모습')],
        no='<b>지원 제외:</b> 기성 장비를 단순히 사거나 바꾸는 일<br><b>수량 제한:</b> 같은 장비는 2대까지',
        num_k='Support Program', num_h='얼마나, 언제까지<br><span class="b">지원받을 수 있나요</span>',
        num=[('50<small>% 이내</small>', '총사업비 중 정부 지원'), ('9,500<small>만 원</small>', '과제당 최대 지원금'), ('1.21<small>(목) 17시</small>', '온라인 신청 마감')], num_shut=('마감', '2027년 신청'),
        num_f='127개 안팎을 선정하고, 사업은 2027년 11월까지입니다. 근거: 중소벤처기업부 공고 제2026-677호. 지원 여부와 금액은 심사로 정해집니다.',
        st_k='Process', st_h='처음부터 끝까지<br><span class="b">함께합니다</span>',
        st=[('search', 'STEP 1', '현장 확인', '대상 설비와 잴 값을 확인합니다'), ('tool', 'STEP 2', '설계·제작', '맞는 제어반을 만듭니다'), ('circle-play', 'STEP 3', '설치·시운전', '현장에서 제대로 도는지 확인합니다'), ('school', 'STEP 4', '교육·유지보수', '운전 교육과 협의한 범위의 유지보수')],
        st_p=[('img/guide/bench-crimp.jpg', 'STEP 2 제작 — 작업장에서 배선하고 시험합니다', '작업대에서 단자대와 PLC가 달린 판에 배선하는 기술자'), ('img/plc/conveyor-start.jpg', 'STEP 3 시운전 — 현장에서 돌려 보며 확인합니다', '컨베이어 옆에서 노트북을 펴고 감지기를 확인하는 엔지니어')],
        pr_k='Prepare', pr_h='사진 세 장이면<br><span class="b">상담을 시작합니다</span>',
        pr=[(P + 'line-overview.jpg?v=20270102s', '설비 전체', '멀리서 한 장', '컨베이어와 프레스 라인 전체 모습'), ('img/plc/panel-inside.jpg', '제어반 안쪽', '전기 담당자가 안전을 확인하고', '제어반 안의 PLC와 인버터'), (P + 'manual.jpg?v=20270102s', '지금 작업 모습', '사람이 하는 일이 보이게', '작업자가 손으로 부품을 옮기는 모습')],
        pr_f='제어반을 직접 열거나 만지지 마세요. 전기 담당자가 찍기 어려우면 이 사진 없이 상담하셔도 됩니다. 사진은 상담 뒤에 이메일 dongin@donginmne.com으로 보내 주시면 됩니다.',
        faq_h='공정자동화 지원사업<br><span class="b">자주 묻는 질문</span>',
        links=[('smart-factory.html', '스마트공장 구축 →'), ('control-panel-manufacturing.html', '제어반 제작 →'), ('equipment-data-collection.html', '설비 데이터 수집 →'), ('smart-factory-supplier.html', '스마트공장 공급기업이란? →')],
        opt='공정자동화 지원사업'),
    'en': dict(
        kick='2027 Process Automation Program', h1='Automate the equipment you have<br><span class="rl">and collect its data.</span>',
        key=('Selected projects may receive up to 50% of project cost, to a maximum of KRW 95 million.', 'Applications close Thursday, January 21, 2027, at 17:00 KST. Selection and amounts are decided in the review.'), shut='Applications for 2027 are closed. We can still help you prepare for the next round.',
        cta='Ask about your equipment →', tel='<a href="tel:+82518623668" class="btn btn-ghost">Call +82-51-862-3668</a>',
        note='Staged images for illustration',
        up_k='Equipment Upgrade', up_h='Add what your<br><span class="b">equipment needs</span>',
        up_t='Equipment upgrade: where we work', up_n='The four items are examples. We agree on the scope after a site check.',
        up_alt='An existing conveyor and press line with its drive, sensor, control panel and data screen upgraded',
        up=[('Drive', 'Motor speed and force are retuned'), ('Sensor', 'Collects process signals such as part detection'), ('Control panel', 'Controls the equipment and collects operating data'), ('Screen', 'Shows equipment status and collected data')],
        new_k='New Equipment', new_h='The machine loads<br><span class="b">and moves the parts</span>', new_l='New equipment: we handle the control panel and programs, and agree on the scope of the machinery with you during consultation.',
        ba=[('manual', 'Now', 'Parts are loaded by hand', 'Workers picking up parts by hand and loading a machine'), ('auto', 'Automated', 'The operator checks the operation', 'An automatic feeder loads parts while a worker watches from outside the fence')],
        no='<b>Not covered:</b> simply buying or replacing off-the-shelf equipment<br><b>Quantity limit:</b> up to two identical machines',
        num_k='Support Program', num_h='How much,<br><span class="b">and by when</span>',
        num=[('50<small>% max</small>', 'Government share of project cost'), ('95<small>M KRW</small>', 'Maximum per project'), ('Jan 21<small>17:00 KST</small>', 'Online application deadline')], num_shut=('Closed', '2027 applications'),
        num_f='About 127 projects will be selected, and projects run until November 2027. Source: Ministry of SMEs and Startups Notice No. 2026-677. Selection and amounts are decided in the review.',
        st_k='Process', st_h='With you<br><span class="b">from start to finish</span>',
        st=[('search', 'STEP 1', 'Site check', 'Assess the equipment and what to measure'), ('tool', 'STEP 2', 'Design and build', 'We build the panel to fit'), ('circle-play', 'STEP 3', 'Install and commission', 'Install it and verify that it works on site'), ('school', 'STEP 4', 'Training and maintenance', 'Operator training and agreed maintenance')],
        st_p=[('img/guide/bench-crimp.jpg', 'STEP 2 Build — wired and tested in our workshop', 'A technician wiring a mounting plate with terminals and a PLC at the bench'), ('img/plc/conveyor-start.jpg', 'STEP 3 Commissioning — checked while running on site', 'An engineer with a laptop checking a sensor beside a conveyor')],
        pr_k='Prepare', pr_h='Three photos<br><span class="b">are enough to start</span>',
        pr=[(P + 'line-overview.jpg?v=20270102s', 'The whole machine', 'One shot from a distance', 'A whole conveyor and press line'), ('img/plc/panel-inside.jpg', 'Inside the panel', 'Taken by a qualified electrician', 'PLC and drives inside a control panel'), (P + 'manual.jpg?v=20270102s', 'The work today', 'Show what people do by hand', 'Workers moving parts by hand')],
        pr_f='Do not open the panel or touch anything inside yourself. If a qualified electrician cannot take the photo safely, we can start without it. After we talk, email the photos to dongin@donginmne.com.',
        faq_h='Process automation<br><span class="b">FAQ</span>',
        links=[('smart-factory.html', 'Smart factory →'), ('control-panel-manufacturing.html', 'Control panel manufacturing →'), ('equipment-data-collection.html', 'Equipment data collection →'), ('smart-factory-supplier.html', 'What is a smart factory supplier? →')],
        opt='Process automation program'),
}

CSS = ('<style>' + sp.style() + '.pa-pin{position:absolute;transform:translate(-50%,-50%);width:44px;height:44px;border-radius:50%;background:#1857A5;color:#fff;border:3px solid #fff;font-size:20px;font-weight:800;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 10px rgba(10,42,85,.3)}.pa-shut,.pa-done .pa-open{display:none!important}.pa-done .pa-shut{display:block!important}@media (max-width:640px){.pa-pin{width:30px;height:30px;font-size:14px;border-width:2px}}'
       '</style>\n<script>if(Date.now()>Date.parse("2027-01-21T17:00:00+09:00"))document.documentElement.classList.add("pa-done")</script>')


def body(lang, faq_html):
    X = TX[lang]; up = '../' if lang == 'en' else ''; shot = f' ({sp.SHOT[lang]})'
    n = X['num']
    nums = ''.join(f'<div class="why-num"><b>{a}</b><span>{b}</span></div>' for a, b in n[:2]) + f'<div class="why-num"><b class="pa-open">{n[2][0]}</b><span class="pa-open">{n[2][1]}</span><b class="pa-shut">{X["num_shut"][0]}</b><span class="pa-shut">{X["num_shut"][1]}</span></div>'
    caps = [(f'{i + 1}. {b}', t) for i, (b, t) in enumerate(X['up'])]
    secs = [
        (X['up_k'], X['up_h'], X['up_n'], sp.exf(X['up_t'], P + 'line-overview.jpg?v=20270102s', X['up_alt'], caps, sp.SHOT[lang], up, PINS)),
        (X['new_k'], X['new_h'], X['new_l'], sp.photos([(f'{P}{s}.jpg', f'{b} — {t}{shot}', a) for s, b, t, a in X['ba']], up) + '\n    ' + sp.note(X['no'])),
        (X['num_k'], X['num_h'], '', f'<div class="why-grid rv" style="grid-template-columns:repeat(3,1fr)">{nums}</div>\n    ' + sp.note(X['num_f'])),
        (X['st_k'], X['st_h'], '', sp.proc(X['st'], IC) + '\n    ' + sp.photos([(s, c + shot, a) for s, c, a in X['st_p']], up)),
        (X['pr_k'], X['pr_h'], '', sp.ex3([(s, '', b, t, a) for s, b, t, a in X['pr']], sp.SHOT[lang], up) + '\n    ' + sp.note(X['pr_f'])),
    ]
    o = f'''<section class="sub-hero">
  <div class="wrap">
    <div class="kicker">{X['kick']}</div>
    <h1>{X['h1']}</h1>
    <p class="hero-key pa-open"><span>{X['key'][0]}</span> <span>{X['key'][1]}</span></p>
    <p class="hero-key pa-shut"><span>{X['shut']}</span></p>
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:34px">
      <a href="#inquiry" class="btn btn-white">{X['cta']}</a>
      {X['tel']}
    </div>
  </div>
</section>

'''
    for g, (k, h, lead, inner) in zip(sp.grays(len(secs)), secs): o += sp.sec(g, k, h, lead, inner)
    return o + sp.sec('', 'FAQ', X['faq_h'], '', f'<div class="faq rv">{faq_html}</div>\n    <div class="dc-links rv">' + ''.join(f'<a href="{u}" class="btn btn-line">{t}</a>' for u, t in X['links']) + '</div>')


if __name__ == '__main__':
    for L, faq in ((KO, FAQ_KO), (EN, FAQ_EN)):
        _, top, faq_html, bottom = shell(L, faq, page=PAGE, css=CSS, og=P + 'og.jpg?v=20270102s')
        page = top + body(L['lang'], faq_html).rstrip() + '\n' + bottom
        opt = TX[L['lang']]['opt']
        first = re.search(r'<label><input type="checkbox" name="interest"', page)
        assert first, '관심 분야 선택지를 찾지 못함'
        page = page[:first.start()] + f'<label><input type="checkbox" name="interest" value="{opt}" checked> {opt}</label>' + page[first.start():]
        open(f'{ROOT}/{L["out"]}', 'w', encoding='utf-8', newline='\n').write(page)
        print('->', L['out'], len(page))
    subprocess.run([sys.executable, f'{ROOT}/_src/seo/head_extras.py'], check=True)
