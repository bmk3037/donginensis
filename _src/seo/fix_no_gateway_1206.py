"""'Gateway를 거쳐' 표현 정리 — 2026.12.06 대표: "우리는 게이트웨이가 필요 없다",
"기존 설비는 Master PLC로 받아서 한 번에 올린다". 기존 설비도 지능형 제어반의 Master PLC가 받아 MQTT·HTTPS로 DataHub에 바로 올림.
쓰는 법: python _src/seo/fix_no_gateway_1206.py   (페이지·생성 스크립트 문구 교체, 이미 바뀐 곳은 건너뜀)
스마트공장 페이지 그림·문구는 fix_sf_datapath.py.
"""
R = {
 'partner.html': [('미쓰비시·LS·지멘스 등 이미 설치된 타사 PLC는 데이터를 읽기만 하며, Modbus TCP 또는 제조사 전용 프로토콜(게이트웨이)로 현장에 맞는 방식을 정합니다.',
                   '미쓰비시·LS·지멘스 등 이미 설치된 타사 PLC는 지능형 제어반의 Master PLC가 Modbus TCP 등으로 데이터를 읽기만 해서 한 번에 올립니다.')],
 'en/partner.html': [("we only read data, choosing Modbus TCP or the vendor's own protocol through a gateway.",
                      "the Intelligent Control Panel's Master PLC only reads their data (e.g., over Modbus TCP) and uploads it in one stream.")],
 'news-smart-factory-supplier.html': [('신규 설비는 PLC에서 바로 데이터를 보내고, 기존 설비는 Gateway를 거쳐 같은 데이터 인프라에 연결합니다.',
                                       '신규 설비는 PLC에서 바로 데이터를 보내고, 기존 설비는 지능형 제어반의 Master PLC가 데이터를 받아 같은 데이터 인프라로 한 번에 올립니다.')],
 'en/news-smart-factory-supplier.html': [('New equipment sends data straight from the PLC; existing equipment connects to the same data infrastructure through a gateway.',
                                          "New equipment sends data straight from the PLC; for existing equipment, the Intelligent Control Panel's Master PLC takes in the data and uploads it to the same data infrastructure in one stream.")],
 'news-iso-integrated-management.html': [('신규 설비는 PLC에서 바로, 기존 설비는 게이트웨이를 거쳐 같은 데이터 구조로 연결한다.',
                                          '신규 설비는 PLC에서 바로, 기존 설비는 지능형 제어반의 Master PLC가 받아 같은 데이터 구조로 한 번에 올린다.')],
 'en/news-iso-integrated-management.html': [('it connects new equipment directly from the PLC and existing equipment through a gateway, into the same data structure.',
                                             "it connects new equipment directly from the PLC, while the Intelligent Control Panel's Master PLC takes in data from existing equipment, all in the same data structure.")],
 '_src/seo/build_smart_factory_page.py': [
  ('신규 설비는 PLC에서 바로, 기존 설비는 Gateway를 거쳐 연결합니다.', '신규 설비는 지능형 제어반의 PLC에서 바로, 기존 설비는 지능형 제어반의 Master PLC가 데이터를 받아 한 번에 올립니다. 별도 게이트웨이 · 산업용 PC는 필요 없습니다.'),
  ('지능형 제어반 제작 또는 Gateway 연결', '지능형 제어반(Master PLC) 제작 · 기존 설비 연결'),
  ('제어반 교체나 Gateway 연결로 데이터를 모읍니다.', 'Master PLC 연결이나 제어반 교체로 데이터를 모읍니다.'),
  ('기존 설비는 Gateway를 거치거나 제어반을 지능형 제어반으로 교체해 같은 데이터 인프라에 연결합니다.', '기존 설비는 지능형 제어반의 Master PLC가 기존 PLC · 인버터 · 센서 데이터를 받아 한 번에 올립니다. 노후 제어반은 지능형 제어반으로 교체할 수도 있고, 별도 게이트웨이는 필요 없습니다.'),
  ('New equipment sends data straight from the PLC; existing equipment connects through a gateway.', 'New equipment sends data straight from the Intelligent Control Panel PLC; for existing equipment, the panel Master PLC takes in the data and uploads it in one stream, with no separate gateway or industrial PC.'),
  ('Intelligent Control Panel build or gateway connection', 'Intelligent Control Panel (Master PLC) build and link to existing equipment'),
  ('by replacing the panel or adding a gateway, without changing the equipment.', 'through a Master PLC link or a panel swap, without changing the equipment.'),
  ('existing equipment connects to the same data infrastructure through a gateway or by replacing the panel with an Intelligent Control Panel.', 'for existing equipment, the Intelligent Control Panel Master PLC takes in the existing PLC, drive and sensor data and uploads it in one stream. Old panels can also be replaced, and no separate gateway is needed.')],
 '_src/seo/why_diagrams.py': [
  ("box='제어반 교체 또는 Gateway'", "box='Master PLC 연결 또는 제어반 교체'"), ("box='Panel swap or gateway'", "box='Master PLC link or panel swap'"),
  ("""f'<rect x="64" y="14" width="168" height="36" rx="6" fill="{NAVY}"/>' + T(148, 37, L['box'], 11.5, 700, '#fff')""",
   """f'<rect x="52" y="14" width="192" height="36" rx="6" fill="{NAVY}"/>' + T(148, 37, L['box'], 11, 700, '#fff')""")],
}
for path, pairs in R.items():
    t = open(path, encoding='utf-8').read(); ch = 0
    for a, b in pairs:
        n = t.count(a)
        if n: t = t.replace(a, b); ch += n
        elif b not in t: print('못 찾음', path, a[:40])
    open(path, 'w', encoding='utf-8').write(t); print(path, ch)
