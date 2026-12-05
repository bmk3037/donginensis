"""메인 첫 화면 국문 나레이션 (video/hero_narr_kr.mp3) 만들기 — 문장별 타입캐스트 녹음을 쉼 없이 이어 영상 장면 시각에 놓는다.

쓰는 법:  python3 _src/video/build_hero_narr.py <n01.wav> <n02.wav> <n03.wav> <n04.wav>

대본 (2026.12.05 v3, 타입캐스트 '필재' tc_68257f68bc6e3c161ab5078d, 1.1배) — 말이 0.8초부터 16.7초까지 이어지고 문장 사이 쉼은 0.55초:
  0.80초  지능형 제어반이 현장의 설비를 제어합니다.                       → HMI '운전' 누름
  3.75초  펌프와 모터를 돌리면서, 운전 데이터를 함께 모읍니다.             → 펌프·모터
  7.18초  온도와 전류, 진동을 24시간 기록하고,                            → 모터 센서
          별도 수집장비 없이 제어반에서 바로 보냅니다. (9.83초~)           → 제어반 안 PLC·LAN
  12.98초 공장에서 바다 위 선박까지,                                      → 선박 기관실
          동인엔시스가 한 화면으로 연결합니다. (14.75초~)                  → 사무실 모니터
  영상(build_hero_slogan.py) 장면 시각을 이 시각에 맞춘다: 0 / 3.7 / 7.1 / 9.75 / 12.9 / 14.65

- 녹음 파일마다 앞 무음을 재서 말이 PLACE 시각에 시작되게 놓는다.
- 녹음 만들기: python -I ~/.claude/skills/engineering-shorts/scripts/typecast_tts.py make 문장.txt 출력.wav <voice> 1.1 (TC_KEEP_SILENCE=1)
- 원본 음성 파일은 저장소에 올리지 않는다. 필요한 것: ffmpeg.
"""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'video', 'hero_narr_kr.mp3')
PLACE = [0.80, 3.75, 7.18, 12.98]


def onset(path):
    r = subprocess.run(['ffmpeg', '-i', path, '-af', 'silencedetect=noise=-40dB:d=0.05', '-f', 'null', '-'], capture_output=True, text=True, encoding='utf-8', errors='replace').stderr
    m = re.search(r'silence_start: 0(?:\.0+)?\s.*?silence_end: ([\d.]+)', r, re.S)
    return float(m.group(1)) if m else 0.0


def main():
    srcs = sys.argv[1:]
    assert len(srcs) == len(PLACE), f'녹음 파일 {len(PLACE)}개가 필요합니다'
    fc, labels, args = [], [], []
    for i, (s, t) in enumerate(zip(srcs, PLACE)):
        args += ['-i', s]
        delay = max(0, round((t - onset(s)) * 1000))
        fc.append(f'[{i}:a]aresample=44100,adelay={delay}:all=1[a{i}]')
        labels.append(f'[a{i}]')
    fc.append(''.join(labels) + f'amix=inputs={len(labels)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=44100[o]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', ';'.join(fc), '-map', '[o]',
                    '-ac', '1', '-c:a', 'libmp3lame', '-b:a', '96k', OUT], check=True)
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', OUT], capture_output=True, text=True)
    print(OUT, r.stdout.strip(), '초', os.path.getsize(OUT), 'bytes')


if __name__ == '__main__':
    main()
