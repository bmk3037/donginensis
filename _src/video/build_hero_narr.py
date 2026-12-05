"""메인 첫 화면 국문 나레이션 (video/hero_narr_kr.mp3) 만들기 — 문장별 타입캐스트 녹음 3개를 영상 장면 시각에 놓는다.

쓰는 법:  python3 _src/video/build_hero_narr.py <n01.wav> <n02.wav> <n03.wav>

대본 (2026.12.05, 타입캐스트 '필재' tc_68257f68bc6e3c161ab5078d, 1.1배) — 첫 화면 문구 "설비를 제어하고, 데이터를 연결하다."를 풀어 말한다:
  0.8초  지능형 제어반이 설비를 제어합니다.                          → HMI '운전' 누름 · 펌프
  6.6초  온도와 전류, 진동 데이터를 모아, 별도 장비 없이 바로 보냅니다.  → 모터 센서 · 제어반 안 PLC·LAN
  12.9초 공장에서 선박까지, 동인엔시스가 한 화면으로 연결합니다.        → 선박 기관실 · 사무실 모니터

- 녹음 파일마다 앞 무음을 재서 말이 PLACE 시각에 시작되게 놓는다.
- 녹음 만들기: python -I ~/.claude/skills/engineering-shorts/scripts/typecast_tts.py make 문장.txt 출력.wav <voice> 1.1 (TC_KEEP_SILENCE=1)
- 원본 음성 파일은 저장소에 올리지 않는다. 필요한 것: ffmpeg.
"""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'video', 'hero_narr_kr.mp3')
PLACE = [0.8, 6.6, 12.9]


def onset(path):
    r = subprocess.run(['ffmpeg', '-i', path, '-af', 'silencedetect=noise=-40dB:d=0.05', '-f', 'null', '-'], capture_output=True, text=True, encoding='utf-8', errors='replace').stderr
    m = re.search(r'silence_start: 0(?:\.0+)?\s.*?silence_end: ([\d.]+)', r, re.S)
    return float(m.group(1)) if m else 0.0


def main():
    srcs = sys.argv[1:4]
    assert len(srcs) == 3, '녹음 파일 3개가 필요합니다'
    fc, labels, args = [], [], []
    for i, (s, t) in enumerate(zip(srcs, PLACE)):
        args += ['-i', s]
        delay = max(0, round((t - onset(s)) * 1000))
        fc.append(f'[{i}:a]aresample=44100,adelay={delay}:all=1[a{i}]')
        labels.append(f'[a{i}]')
    fc.append(''.join(labels) + f'amix=inputs=3:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=44100[o]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', ';'.join(fc), '-map', '[o]',
                    '-ac', '1', '-c:a', 'libmp3lame', '-b:a', '96k', OUT], check=True)
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', OUT], capture_output=True, text=True)
    print(OUT, r.stdout.strip(), '초', os.path.getsize(OUT), 'bytes')


if __name__ == '__main__':
    main()
