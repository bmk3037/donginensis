"""2026.12.06 공급기업 서류(DI-SF-01·02) 게이트웨이 표현 정리.
대표: "우리는 게이트웨이가 필요 없다", "기존 설비는 Master PLC로 받아서 한 번에 올린다".
기존 설비도 지능형 제어반의 Master PLC가 받아 MQTT·HTTPS로 DataHub에 바로 올림.
(DI-SF-01 2쪽 '고객 문제' 칸의 "별도 Gateway가 필요하다"는 일반 구성의 불편을 말하는 문장이라 그대로 둠)
방식은 patch_1206_protocol.py와 같음(옛 글줄을 바탕색으로 지우고 Chrome 조각을 원래 기준선에 얹음).
원본 생성기 _src/supplier/DI-SF-01.js·DI-SF-02.js도 같은 문구로 고쳐 둠.
쓰는 법: python _src/profile/patch_1206_gateway.py SF01|SF02 <입력 pdf> <출력 pdf>
"""
import sys, os, pymupdf as fitz
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from patch_1206_protocol import put

N = '&nbsp;&nbsp;→&nbsp;&nbsp;'


def bul(page, start, new):
    """글머리 기호(•) 줄: 기호는 그대로 두고 그 뒤 글만 바꿈."""
    for b in page.get_text('rawdict')['blocks']:
        if b['type']: continue
        for l in b['lines']:
            ch = [c for s in l['spans'] for c in s['chars']]
            if ''.join(c['c'] for c in ch).replace(chr(160), ' ').strip().startswith(start):
                k = next(i for i, c in enumerate(ch) if c['c'] not in '• ' + chr(160))
                r = fitz.Rect(ch[k]['bbox']) | fitz.Rect(l['bbox'])
                r.x0 = ch[k]['bbox'][0]
                return put(page, [r], [new])
    raise SystemExit('못 찾음 ' + start)


def sf01(d):
    put(d[2], ['PLC / Legacy Equipment'], [f'PLC / Legacy Equipment{N}Master PLC{N}MQTT{N}DataHub'], weight=700)
    put(d[6], ['신규설비는 PLC', '데이터 인프라에'], ['신규설비는 PLC 에서 직접 데이터를 전송하고, 기존설비는 지능형 제어반의',
                                                  'Master PLC 가 받아 데이터 인프라로 한 번에 전송한다.'])


def sf02(d):
    put(d[2], ['기존 설비 Gateway 연동'], ['기존 설비 Master PLC 연동'], weight=700)
    put(d[2], ['Legacy 설비를 Gateway'], ['Legacy 설비를 Master PLC 로 수집'])
    bul(d[3], '• Multi-Vendor·Gateway', 'Multi-Vendor·기존 설비 다수 연동')
    put(d[3], ['PLC·VFD·EOCR 등 기존', '식'], ['PLC·VFD·EOCR 등 기존 제어기기 활용 · 필요 시 지능형 제어반(Master PLC) 1식'])
    bul(d[5], '• 기존 설비 Gateway 연동', '기존 설비 Master PLC 연동')
    put(d[5], ['신규 설비: PLC → MQTT'], ['신규 설비: PLC → MQTT 직접 · 기존 설비: Master PLC → MQTT · 통신 2 종 이상 혼용'])
    put(d[6], ['PLC·VFD·Sensor·Gateway', 'HTTPS 연계'], ['PLC·VFD·Sensor·Master PLC 연결, MQTT/Modbus/', 'HTTPS 연계'])
    put(d[11], ['표준화 Tag 수'], ['표준화 Tag 수, 연계 시스템 수 (MES·ERP 등), 연결 설비 수, DataHub 설치 형태'])


if __name__ == '__main__':
    job, src, dst = sys.argv[1:4]
    d = fitz.open(src)
    {'SF01': sf01, 'SF02': sf02}[job](d)
    d.save(dst, garbage=1, deflate=True); print('ok', job, dst)
