# 회사소개서 PDF 원본 (소스)

홈페이지 `files/` 폴더의 PDF를 만드는 원본입니다. 내용을 고치려면 이 폴더의 파이썬 파일에서 문구를 바꾸고 다시 생성하면 됩니다.

| 결과물 | 원본 | 생성 명령 |
|---|---|---|
| `files/DONG-IN-ENSIS_Hydrogen-Profile_KR.pdf` (수소전문기업 사업분야, 21장) | `build_hydrogen.py` | `python3 build_hydrogen.py` → `out/h2_profile.pdf`. 배포본은 글자를 직접 고친 부분이 있어 2026.10 디지털트윈 쪽(12쪽)은 `patch_hydrogen_twin.py`로 끼워 넣음(뒤쪽 번호만 고침). 그림 `twin_lh2.jpg` = 홈페이지 디지털트윈 시연 화면을 액화수소충전소 3D 배경으로 찍은 것 |
| (예전) 회사소개서 Major Reference 3장 (국문·영문) | `build_reference.py` | `python3 build_reference.py` → `out/ref_KR.pdf`, `out/ref_EN.pdf`. 지금 통합본에는 쓰지 않음(국문·영문 모두 실적 7장으로 교체) |
| `files/DONG-IN-ENSIS_Company-Profile-2026_KR.pdf` (**통합 회사소개서 국문, 25장** · 홈페이지 회사소개서, 2026.12.13~) | `build_profile_merged.py` | `python3 build_profile_merged.py` → 아래 회사소개서(23장)·영업용(18장)에서 쪽을 골라 묶고 쪽 번호를 다시 매김. 두 원본을 고치면 다시 만들고 모션판(`_src/video/build_company_profile.py`)도 다시 만든다 |
| `files/DONG-IN-ENSIS_Company-Profile_KR.pdf` (예전 회사소개서 국문, 23장 · 비공개, 통합본 원본) | `build_profile_refs.py` | `python3 build_profile_refs.py` → `base/profile_base_KR.pdf`(원본 없는 16장) 사이에 실적 7장을 끼워 `files/`에 저장 |
| `files/DONG-IN-ENSIS_Company-Profile_EN.pdf` (회사소개서 영문, 23장 · 국문과 같은 구성) | `build_profile_refs_en.py` | `python3 build_profile_refs_en.py` → `base/profile_base_EN.pdf` 사이에 영문 실적 7장을 끼워 `files/`에 저장(무손실 압축 저장) |
| `files/DONG-IN-ENSIS_Profile-2026_KR.pdf` (영업용 회사소개서 · 전기제어시스템 설계·제작, 18장) | `build_sales.py` | `python3 build_sales.py [base\|marine\|plant\|machine] [--to "OOO 귀중"] [--contact "담당자 줄"]` → `out/sales_<변형>.pdf`. 자료실에는 `base`를 복사해 올림. 제출처별 변형(marine · plant · machine)은 홈페이지에 올리지 않고 직접 보냄 |
| `files/DONG-IN-ENSIS_IT-Partner-Proposal_KR.pdf` (IT 파트너 제안서 · MES·AI·디지털트윈 솔루션 기업용, 8장) | `build_partner.py` | `python3 build_partner.py` → `out/partner_KR.pdf`. 디자인은 `build_sales.py`의 CSS·헬퍼를 그대로 씀 |
| 영업용 레퍼런스 사례집 (1사례 1쪽 · 익명판 2쪽+양식 1쪽 / 실명판 2쪽) | `build_cases.py` | `python3 build_cases.py` → `out/cases_KR_anon.pdf`, `python3 build_cases.py --named` → `out/cases_KR_named.pdf`. 홈페이지에 올리지 않고 영업 담당자가 직접 보냄. 실명판은 고객 동의 후 사용. `□` 표시 숫자는 확인 후 `CASES`에 기입 |
| `files/partner/DONG-IN-ENSIS_Data-Integration-Overview_KR.pdf` (데이터 연동 개요, A4 2쪽) | `build_overview.py` | `python3 build_overview.py` → `out/overview_KR.pdf` |
| 영업용 브리핑 대본 (6쪽, 파트너 자료실 `members.html` 잠금 자료) | 저장소 밖 (내부 영업 자료 — 원본 `briefing_script.md`와 생성 스크립트는 비공개 원본 폴더에 보관) | `_src/private/README.md` 절차로 암호화해 `files/private/`에 올림 |

- 필요한 것: Python 3, Playwright(Chromium).
- 서체는 `fonts/`(Pretendard, OFL 라이선스)를 씁니다.
- 사진·로고는 `crops/`(기존 회사소개서에서 추출), 홈페이지 이미지는 `img/`를 씁니다. 영업용 소개서 사진·고객 로고는 `sales/`(원본 49쪽 회사소개서에서 추출)를 씁니다.
- 회사소개서 국문·영문 4쪽 회사 개요의 "인증·선정" 행은 2026.10에 `patch_overview_certs.py`로 세 줄(스마트공장 공급기업 · 혁신기업 국가대표 1000 · 부산 전략산업 선도기업 · 레전드 50+ · 서비스 강소기업 추가)로 바꿨습니다. base PDF에 원본이 없어 PyMuPDF로 글자를 지우고 Chromium이 그린 PDF를 그 행에 겹쳐 넣는 방식입니다(PyMuPDF insert_text는 Pretendard OTF의 괄호·+ 글리프가 깨짐).
- 영업용 회사소개서 16쪽 회사 개요: 슬로건 행, 연구소(엔에스타워) 사진(건물 전체 · WHAT WE DO 반투명 겹침), 인증·선정 행 확장(2026.10). 고객사 로고 SB선보는 공식 CI(`logos/sunbo.png`, sbsunbo.com CI 페이지)로 교체.
- 회사소개서 국문 5쪽 연혁의 "지능형 제어반 사업 본격화"는 2026.10에 PyMuPDF로 "지능형 제어반 출시 · 데이터 사업 진출"로 고쳤습니다(글자 치환 후 글꼴 서브셋). 홈페이지 연혁과 맞춥니다.
- 회사소개서 본문(1~11쪽, 19~23쪽)은 별도 원본 없이 `base/profile_base_KR.pdf`(국문) · `base/profile_base_EN.pdf`(영문)로만 관리합니다. 실적 7장(12~18쪽)은 `build_sales.py`의 실적 페이지를 재사용합니다. 본문 문구를 PDF에서 직접 고칠 때는 `files/` 배포본과 `base/` 원본을 **둘 다** 고칩니다(배포본만 고치면 다시 만들 때 사라짐).
- **영문은 항상 국문과 맞춥니다.** 영문 회사소개서(23장)는 국문과 같은 쪽 구성 · 같은 사진입니다. 실적 7장은 `build_profile_refs_en.py`(영문 글), 고객사 로고 15종은 `build_profile_refs.py`의 `CUSTOMER_LOGOS`를 국문·영문이 함께 씁니다. 국문 실적 쪽(`build_sales.py`의 ref_* · STATS6)을 고치면 영문 생성기도 같은 작업에서 고칩니다.
- 영문 본문 4·5·6쪽은 2026.10에 `patch_en_body.py`로 국문과 맞췄습니다(옛 이름 Dongin Gijeon 삭제, 2026 데이터 사업 진출, 양산 공장 2023 준공). 글자를 지우고 Chromium이 그린 글을 겹쳐 넣는 방식이며 `base/profile_base_EN.pdf`에 반영돼 있습니다.
- 이 폴더(`_src`)는 홈페이지에 공개되지 않습니다.

- 2026.11.19 수소전문기업 PDF 10쪽: 고객사 로고 줄 바탕을 연회색(#F5F7FA)에서 흰색으로 바꿨다(로고 그림의 흰 바탕이 상자처럼 보여서). 배포본은 손으로 고친 부분이 있어 다시 만들지 않고 PDF 안의 바탕색만 바꿨고, `build_hydrogen.py`의 `.strip`도 흰색으로 맞췄다.
- 2026.11.19 회사소개서 국문·영문 1쪽(표지) 배경을 홈페이지 첫 화면과 같은 「펌프실 지능형 제어반」 사진으로 바꿨다(배포본과 `base/profile_base_*.pdf` 모두, 표지 배경 그림만 교체). 홈페이지 미리보기 `img/profile-kr-1.jpg`·`profile-en-1.jpg`도 새 표지로.
- 2026.12.05 회사소개서 국문·영문(배포본과 `base/` 모두) 사진 교체: 1쪽 표지, 2쪽, 3쪽, 7쪽(문 열림 규칙에 맞춘 지능형 제어반), 11쪽 가운데 전기복합 추진선박, 19쪽은 새로 만든 사진, 10쪽 4장은 홈페이지 분야 카드(`img/apps/cards/card-*.jpg`)와 같게. 5쪽 연혁 2026 셋째 줄을 "부산 전략산업 선도기업 선정"(2027~2029 인증, 융합부품소재)으로 바꿈. 모션판 `profile.html`의 해당 쪽 그림·사진과 `p05_a` 글자 묶음, 미리보기 `profile-kr/en-1·7.jpg`, `og_profile.jpg`도 같이 바꿈(버전 20261205).
- 2026.12.05 영업용 회사소개서: 14쪽 사진을 `sales/icp_panel.jpg`(문 닫힌 지능형 제어반)로, 17쪽 연혁 2026 특허 줄 → "부산시 전략산업 선도기업 선정 · 융합부품소재 분야", 인증 칸 → "전략산업 선도기업 · 부산광역시 · 융합부품소재 · 2027". 배포본은 PDF에서 직접 고쳤고 `build_sales.py`도 같게 맞춤.
- 2026.12.05 지능형 제어반 리플렛 1쪽 표지·2쪽 사진을 새로 만든 사진으로, 3쪽 분야 사진 4장은 홈페이지 분야 카드와 같게 바꿈(4쪽 실제 사진은 그대로).
- 2026.12.05 2차 수정: 회사소개서 3쪽·7쪽, 영업용 14쪽, 리플렛 1쪽 사진을 다시 만듦(문 경첩·손잡이 위치, 배관이 제어반에 닿지 않게, 케이블·트레이는 아예 안 보이게). 7쪽은 칸 비율(약 1.68:1)에 맞춘 와이드 사진이라 제어반이 위아래 잘리지 않음. 리플렛 표지는 사진 위쪽을 남색으로 녹여 글자 띠와 이어지게 함. 홈페이지 첫 화면 제목은 "설비를 제어하고, 데이터를 연결하다."로 줄임.
- 2026.12.05 대외 발송 검토 반영(영업용 · 회사소개서 국문·영문):
  - 특허: 실제는 등록 2건 · 출원 3건. 본문 6·10·11쪽 "특허 5건"을 `patch_patents.py`로 바로잡음(`base/`에 반영, insert_text 방식 — 괄호·+ 없는 글이라 깨지지 않음). 영업용 6쪽 · 소개서 14쪽 SK E&S 카드의 특허 줄, 수소전문기업 칸 설명의 특허 문구, 영업용 17쪽 "특허 등록 5건" 인증 칸(→ 산학협력 가족회사)은 `build_sales.py`/`build_profile_refs(_en).py`에서 뺌.
  - 고객 로고 벽 → 실적 쪽에 나오는 고객만 글자 칸(`CUSTOMERS`, `cust_tiles()`): 영업용 10쪽 12칸, 소개서 18쪽 15칸. `CUSTOMER_LOGOS`는 더 안 씀.
  - "해외 7개국" → "7개국"(한국 포함), 영업용 14쪽 "MES · AI 연동" → "MES · 상위 시스템 연동", 15쪽 각주의 AI 이상탐지·예지보전 계획 문장 삭제.
  - 사진: 밥스트 카드 `sales/ref_bobst_nologo.jpg`(BOBST 글자 지움), 경남청정호 `crops/p37_04_photo_clean.jpg`(방송 자막·로고 잘라냄). 연출 사진이 있는 실적 쪽에 "일부 사진은 이해를 돕기 위한 연출 이미지" 각주 추가.
  - SK E&S · 남부발전 카드의 로고 그림 대신 발주처 이름 글자.
- 2026.12.05 Atlas Copco 사진(✦ 남은 AI 사진·상표 박힌 사진) → 새로 만든 BOG 압축기+제어반 사진 `sales/ref_bog_a01.jpg`·`ref_bog_a01_c.jpg`(원본 회사소개서_새사진/A01). 영업용 3·7쪽, 회사소개서 15쪽, 리플렛 4쪽(xref 172 직접 교체).
- 2026.12.05 홈페이지 그림(`_src/seo/why_diagrams.py`)을 PDF에도 넣음:
  - 회사소개서 국문·영문 6쪽 「세 가지 기반」 카드 3장 위에 그림(`patch_p6_diagrams.py KR|EN <입력> <출력>`, `base/`와 배포본 모두).
  - 영업용 15쪽 숫자 칸 3개를 그림 카드(`figstat()`: record · alarm · onepanel)로 바꿈(`build_sales.py`).
- 2026.12.05 표준 구축 기간 9~15주 → **10~12주**(홈페이지와 같게):
  - 회사소개서 국문·영문 20쪽(`patch_leadtime.py KR|EN`), 영업용 15쪽(`build_sales.py`), IT 파트너 제안서 3쪽(`patch_leadtime.py PARTNER`, 배포본 직접 수정).
  - `build_partner.py`도 고쳤지만, 지금 생성기 결과는 배포본과 표지·2쪽 사진이 달라서 배포본을 다시 만들지 않음.
- **PDF를 PyMuPDF로 고쳐 저장할 때는 `garbage=1`까지만 씁니다.** `garbage=2` 이상은 그림 번호(xref)를 다시 매겨 `_src/video/build_motion.py`(모션판 `profile.html`)의 사진 번호가 어긋납니다. 번호가 바뀌었으면 쪽 위 사진 위치로 다시 맞춥니다.
- 글자를 PDF에 직접 써 넣으면(insert_text · TextWriter) 그 쪽의 같은 이름 서브셋 글꼴을 써서 "~" "–"가 깨집니다. Chromium으로 그린 조각 PDF를 바탕색 지우기 뒤에 `show_pdf_page`로 겹칩니다(두 패치 스크립트가 이 방식).
- 2026.12.05 홈페이지 검수 2차 표현에 맞춤(`patch_wording.py KR|EN|PARTNER`, 원래 글줄 기준선에 맞춰 Chromium 조각을 얹음):
  - 회사소개서 2쪽: 제목 "35년 제어 한길을 걸어온 회사가,"(영문 "After 35 years in industrial control, we are turning panels into data infrastructure."), 40+ "CE·UL 인증 프로젝트"(영문 "certified projects").
  - 영업용 2·13쪽 "CE·UL 인증 프로젝트"(`build_sales.py`). IT 파트너 제안서 7쪽 제목 · "생산라인 제어시스템 공급" · 수소전문기업 칸과 알약 "수소 인프라·선박 제어 특허 등록 2건 · 출원 3건"(배포본 직접, `build_partner.py` 제목도).
  - 홈페이지 `why_diagrams.py` 글자 최소 10.5 반영해 6쪽·영업용 15쪽 그림도 다시 그림.
- 2026.12.05 고객 로고 벽 복구: 대표 확인으로 `CUSTOMER_LOGOS` 15종 모두 실제 고객사(NIKKISO · KTE · wilo · ORIENTAL · 하이에어 · 현대중공업터보기계 포함). 영업용 10쪽 12종, 회사소개서 국문·영문 18쪽 15종을 다시 로고로(`build_sales.py`, `build_profile_refs(_en).py`). 회사소개서 배포본은 18쪽만 새로 그린 쪽으로 바꿔 끼움(다른 쪽 그림 번호 유지). `CUSTOMERS`·`cust_tiles()`(글자 칸)는 쓰지 않음.
- 2026.12.06 고객용 문서 최신화(`patch_1206_protocol.py 작업이름 <입력> <출력>`, 같은 조각 얹기 방식 — 크롬 조각 쪽 높이가 반올림되므로 조각의 실제 쪽 크기로 1:1로 얹음):
  - 전송 표기 'MQTT / TLS' → 'MQTT · HTTPS'(TLS는 암호화로 남김), OPC UA 표기 삭제(동인은 OPC UA를 쓰지 않음).
  - 특허: 대표 확인(2026.12.06) **전부 등록 5건** — 회사소개서 국문·영문 6·10·11쪽(`base/`와 배포본). 위 '등록 2 · 출원 3' 기록은 이 날짜로 바뀜.
  - 대상: 회사소개서 KR·EN, 영업용 14·15쪽, 공급기업 DI-SF-01·SF-02·DS-01·AV-01·AV-02, 혁신 DI-IN-01, 데이터 연동 개요(partner). 생성기(`build_sales.py`·`build_overview.py`·`_src/supplier/*.js` 등)도 같은 글로 고침.
  - 모션판 profile.html 6~11쪽, sales.html 14·15쪽은 그 쪽만 다시 뽑아 끼움(VER 20261206p).
