"""스마트공장 페이지 '설비에서 MES까지, 데이터가 가는 길' 그림 — 게이트웨이 없는 구조로 (2026.12.06 대표: "우리는 게이트웨이가 필요 없다").
신규·신규 설비 → 지능형 제어반 PLC, 기존 설비 → 지능형 제어반 Master PLC가 받아 한 번에(대표 12.06) → MQTT·HTTPS → DataHub(표준화·저장) → 대시보드·알람 / MES·ERP.
쓰는 법: python _src/seo/fix_sf_datapath.py   (smart-factory.html, en/smart-factory.html 그림·문구 교체)
"""
import re

B = '#1857A5'
T = {'ko': dict(ot='현장 설비 연동(OT) 구간', new='신규 설비', new_s='모터·펌프·팬·압축기', old='기존 설비', old_s='PLC·VFD·EOCR·센서', old_sm='VFD·EOCR·센서',
                icp='지능형 제어반', icp_s='Master PLC · 제어 + 데이터 수집', tag='게이트웨이 · 산업용 PC 없이', link='MQTT · HTTPS', link_s='TLS 암호화',
                hub_s='표준화 · 저장', hub_s2='클라우드 또는 온프레미스',
                aria='신규 설비와 기존 설비 데이터를 지능형 제어반의 Master PLC가 받아 한 번에, 게이트웨이나 산업용 PC 없이 MQTT·HTTPS로 DataHub(클라우드 또는 온프레미스)에 보내 표준화·저장하고, 웹·모바일 대시보드·알람과 API로 MES·ERP에 보냄'),
     'en': dict(ot='Equipment integration (OT)', new='New machines', new_s='Motors · pumps · fans', old='Existing machines', old_s='PLC · VFD · EOCR · sensors', old_sm='VFD · EOCR · sensors',
                icp='Intelligent Control Panel', icp_s='Master PLC · control + data', tag='No gateway · no industrial PC', link='MQTT · HTTPS', link_s='TLS encrypted',
                hub_s='Standardize · store', hub_s2='Cloud or on-premise',
                aria='The Intelligent Control Panel Master PLC takes data from new and existing machines and sends it in one stream over MQTT or HTTPS without a gateway or industrial PC to DataHub (cloud or on-premise), where it is standardized and stored and sent to dashboards, alarms and MES/ERP via API')}


def arrow_r(x, y): return f'<path d="M{x-6} {y-6}l8 6-8 6" fill="none" stroke="{B}" stroke-width="2" stroke-linejoin="round"/>'
def arrow_d(x, y): return f'<path d="M{x-6} {y-6}l6 8 6-8" fill="none" stroke="{B}" stroke-width="2" stroke-linejoin="round"/>'
def flow(d): return f'<path d="{d}" fill="none" stroke="{B}" stroke-width="2" class="pt-flow"/>'
def box(x, y, w, h, a, b, fs=16, sfs=12.5, fill='#fff', stroke='#C9D3E0', c1='#0A2A55', c2='#5A6577', rx=10):
    cx = x + w / 2; cy = y + h / 2
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="1.3"' if stroke else '') + '/>'
            f'<text x="{cx}" y="{cy - 3}" font-size="{fs}" font-weight="800" fill="{c1}" text-anchor="middle">{a}</text>'
            f'<text x="{cx}" y="{cy + 15.5}" font-size="{sfs}" font-weight="600" fill="{c2}" text-anchor="middle">{b}</text>')


def pc(L, tail):
    t = T[L]
    s = [f'<svg class="sf-pc" viewBox="0 0 1000 316" role="img" aria-label="{t["aria"]}">',
         f'<rect x="8" y="8" width="462" height="300" rx="14" fill="#F5F7FA" stroke="{B}" stroke-dasharray="6 5"/>',
         f'<text x="26" y="34" font-size="13.5" font-weight="800" fill="{B}" text-anchor="start">{t["ot"]}</text>',
         box(26, 56, 170, 66, t['new'], t['new_s']), box(26, 186, 170, 66, t['old'], t['old_s']),
         flow('M196 89C226 89 222 128 246 128'), arrow_r(248, 128), flow('M196 219C226 219 222 180 246 180'), arrow_r(248, 180),
         box(252, 96, 200, 116, t['icp'], t['icp_s'], fs=18 if L == 'ko' else 15.5, sfs=12.5 if L == 'ko' else 11.5, fill=B, stroke=None, c1='#fff', c2='#DCE8F7', rx=12),
         f'<rect x="262" y="234" width="180" height="28" rx="14" fill="#E7F5EC"/>',
         f'<text x="352" y="252.5" font-size="12" font-weight="800" fill="#1E8A43" text-anchor="middle">✓ {t["tag"]}</text>',
         flow('M452 154H600'), arrow_r(602, 154),
         f'<text x="536" y="141" font-size="13.5" font-weight="800" fill="{B}" text-anchor="middle">{t["link"]}</text>',
         f'<text x="536" y="176" font-size="11.5" font-weight="600" fill="#5A6577" text-anchor="middle">{t["link_s"]}</text>',
         '<rect x="606" y="96" width="168" height="116" rx="14" fill="#0A2A55"/>',
         '<text x="690" y="140" font-size="21" font-weight="800" fill="#fff" text-anchor="middle">DataHub</text>',
         f'<text x="690" y="164" font-size="12.5" font-weight="700" fill="#fff" text-anchor="middle">{t["hub_s"]}</text>',
         f'<text x="690" y="184" font-size="11.5" font-weight="600" fill="#CFE0F5" text-anchor="middle">{t["hub_s2"]}</text>',
         tail]
    return ''.join(s)


def mob(L, tail):
    t = T[L]
    s = [f'<svg class="sf-m" viewBox="0 0 340 506" role="img" aria-label="{t["aria"]}">',
         f'<rect x="6" y="6" width="328" height="262" rx="14" fill="#F5F7FA" stroke="{B}" stroke-dasharray="6 5"/>',
         f'<text x="22" y="30" font-size="12.5" font-weight="800" fill="{B}" text-anchor="start">{t["ot"]}</text>',
         box(20, 44, 140, 64, t['new'], t['new_s'] if L == 'ko' else 'Motors · pumps', fs=14.5, sfs=11), box(180, 44, 140, 64, t['old'], t['old_sm'], fs=14.5 if L == 'ko' else 13.5, sfs=11),
         flow('M90 108V146'), arrow_d(90, 148), flow('M250 108V146'), arrow_d(250, 148),
         box(30, 152, 280, 66, t['icp'], t['icp_s'], fs=16, sfs=11.5, fill=B, stroke=None, c1='#fff', c2='#DCE8F7', rx=12),
         f'<rect x="60" y="230" width="220" height="26" rx="13" fill="#E7F5EC"/>',
         f'<text x="170" y="247.5" font-size="11.5" font-weight="800" fill="#1E8A43" text-anchor="middle">✓ {t["tag"]}</text>',
         flow('M170 268V330'), arrow_d(170, 332),
         f'<text x="182" y="296" font-size="12.5" font-weight="800" fill="{B}" text-anchor="start">{t["link"]}</text>',
         f'<text x="182" y="313" font-size="10.5" font-weight="600" fill="#5A6577" text-anchor="start">{t["link_s"]}</text>',
         '<rect x="60" y="336" width="220" height="72" rx="14" fill="#0A2A55"/>',
         '<text x="170" y="362" font-size="19" font-weight="800" fill="#fff" text-anchor="middle">DataHub</text>',
         f'<text x="170" y="382" font-size="11.5" font-weight="700" fill="#fff" text-anchor="middle">{t["hub_s"]}</text>',
         f'<text x="170" y="398" font-size="10.5" font-weight="600" fill="#CFE0F5" text-anchor="middle">{t["hub_s2"]}</text>',
         tail]
    return ''.join(s)


TXT = {'smart-factory.html': [
    ('신규 설비는 PLC에서 바로, 기존 설비는 Gateway를 거쳐 연결합니다.', '신규 설비는 지능형 제어반의 PLC에서 바로, 기존 설비는 지능형 제어반의 Master PLC가 데이터를 받아 한 번에 올립니다. 별도 게이트웨이 · 산업용 PC는 필요 없습니다.'),
    ('신규 설비는 PLC에서 바로 데이터를 보내고, 기존 설비는 Gateway를 거치거나 제어반을 지능형 제어반으로 교체해 같은 데이터 인프라에 연결합니다.',
     '신규 설비는 지능형 제어반의 PLC에서 바로 데이터를 보내고, 기존 설비는 지능형 제어반의 Master PLC가 기존 PLC · 인버터 · 센서 데이터를 받아 한 번에 올립니다. 노후 제어반은 지능형 제어반으로 교체할 수도 있고, 별도 게이트웨이는 필요 없습니다.'),
    ('제어반 교체나 Gateway로 시작해', 'Master PLC 연결이나 제어반 교체로 시작해'),
    ('제어반 교체 또는 Gateway', 'Master PLC 연결 또는 제어반 교체'),
    ('지능형 제어반 제작 또는 Gateway 연결', '지능형 제어반(Master PLC) 제작 · 기존 설비 연결')],
    'en/smart-factory.html': [
    ('New equipment sends data straight from the PLC; existing equipment connects through a gateway.',
     'New equipment sends data straight from the Intelligent Control Panel PLC; for existing equipment, the panel Master PLC takes in the data and uploads it in one stream, with no separate gateway or industrial PC.'),
    ('Intelligent Control Panel build or gateway connection', 'Intelligent Control Panel (Master PLC) build and link to existing equipment'),
    ('panel swap or gateway on one or two machines', 'Master PLC link or panel swap on one or two machines'),
    ('Panel swap or gateway', 'Master PLC link or panel swap'),
    ('existing equipment connects to the same data infrastructure through a gateway or by replacing the panel with an Intelligent Control Panel.',
     'for existing equipment, the Intelligent Control Panel Master PLC takes in the existing PLC, drive and sensor data and uploads it in one stream. Old panels can also be replaced, and no separate gateway is needed.')]}

for path, L in (('smart-factory.html', 'ko'), ('en/smart-factory.html', 'en')):
    t = open(path, encoding='utf-8').read()
    key = '데이터가 가는 길' if L == 'ko' else 'the data path'
    i = t.index(key); j = t.index('</div></div>', i)
    blk = t[i:j]
    mp = re.search(r'<svg class="sf-pc".*?</svg>', blk, re.S); mm = re.search(r'<svg class="sf-m".*?</svg>', blk, re.S)
    if 'Gateway' not in mp.group(0):
        print('이미 바뀜', path); continue
    tp = mp.group(0)[mp.group(0).index('<path d="M774 140'):]
    tm = mm.group(0)[mm.group(0).index('<path d="M120 408V428"'):]
    blk = blk.replace(mp.group(0), pc(L, tp)).replace(mm.group(0), mob(L, tm))
    t = t[:i] + blk + t[j:]
    for a, b in TXT[path]:
        n = t.count(a)
        if not n: print('못 찾음', path, a[:30])
        t = t.replace(a, b)
    open(path, 'w', encoding='utf-8').write(t); print('ok', path)

# 패키지 '설비는 그대로' 작은 그림: 바뀐 문구가 칸에 꽉 차서 칸을 넓힘(168→192)
for path, s in (('smart-factory.html', 'Master PLC 연결 또는 제어반 교체'), ('en/smart-factory.html', 'Master PLC link or panel swap')):
    t = open(path, encoding='utf-8').read()
    a = f'<rect x="64" y="14" width="168" height="36" rx="6" fill="#0A2A55"/><text x="148" y="37" font-size="11.5" font-weight="700" fill="#fff" text-anchor="middle">{s}</text>'
    t = t.replace(a, f'<rect x="52" y="14" width="192" height="36" rx="6" fill="#0A2A55"/><text x="148" y="37" font-size="11" font-weight="700" fill="#fff" text-anchor="middle">{s}</text>')
    open(path, 'w', encoding='utf-8').write(t)
