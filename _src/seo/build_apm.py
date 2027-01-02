# 인버터 쪽(국문·영문)에 대용량 모듈형 인버터 APM 칸을 넣는다. 다시 돌려도 한 번만 들어간다.
# 숫자 출처: 슈나이더 일렉트릭 산업 자동화 제품 가이드 74~75쪽(제동 유닛 없는 표준 구성), 380~480 V 6대는 ATV6A0M10Q4 데이터시트와 APM EU 적합성 선언(2023-10)
import json, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_panel_sim import head, foot
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
V = '20270102d'
# 모듈 수, 380~480 V, 500~690 V, 제어반 너비(mm)
N = [(1, '110~160', '75~200', '400'), (2, '200~315', '160~400', '600'), (3, '355~500', '355~630', '800'),
     (4, '560~630', '560~800', '1,200'), (5, '710~800', '710~1,000', '1,400'), (6, '1,000', '800~1,200', '1,600')]
CSS = ('.apm-f{margin:44px 0 0;background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden}'
       '.apm-f>p{margin:0;padding:20px 26px;font-size:20px;font-weight:800;line-height:1.4;letter-spacing:-.02em;color:#0A2A55}'
       '.apm-g{--w:25px;--h:186px;list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(6,1fr);background:linear-gradient(#EEF2F7 calc(var(--h) + 50px),#fff 0)}'
       '.apm-g li{min-width:0;padding:30px 6px 22px;text-align:center}'
       '.apm-m{display:block;height:var(--h);width:calc(var(--w)*var(--n));margin:0 auto 20px;background:url(IMG) 0 0/var(--w) var(--h) repeat-x}'
       '.apm-g b{display:block;padding-top:16px;font-size:20px;font-weight:800;line-height:1.3;color:#1857A5}'
       '.apm-g dl{margin:0}.apm-g dt{margin:10px 0 0;font-size:13px;line-height:1.4;color:var(--sub)}'
       '.apm-g dd{margin:1px 0 0;font-size:16px;font-weight:700;line-height:1.4;color:var(--ink);white-space:nowrap}'
       '.apm-f>p.apm-n{padding:12px 26px 14px;border-top:1px solid var(--line);font-size:13px;font-weight:400;letter-spacing:0;line-height:1.6;color:var(--sub)}'
       '.apm-c{display:flex;align-items:center;gap:20px;margin-top:32px;padding:24px 30px;background:#1857A5;border-radius:10px;color:#fff}'
       '.apm-c svg{flex:0 0 52px;width:52px;height:52px}.apm-c b{display:block;font-size:24px;font-weight:800;line-height:1.35;letter-spacing:-.02em}.apm-c span{display:block;margin-top:4px;font-size:16.5px;line-height:1.6;color:#E4EEFB}'
       '.apm-w{margin:56px 0 0}.apm-w h3{margin:0;font-size:28px;font-weight:800;line-height:1.4;letter-spacing:-.03em;color:#0A2A55}.apm-w>p{margin:10px 0 0;font-size:17px;line-height:1.7;color:var(--sub);max-width:760px}'
       '.apm-w ul{list-style:none;margin:26px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.apm-w li{background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden}'
       '.apm-w figure{position:relative;margin:0;background:#E9F0F9}.apm-w img{display:block;width:100%;height:auto}.apm-w i{position:absolute;transform:translate(-50%,-50%);padding:3px 10px;background:#fff;border-radius:6px;font-style:normal;font-size:14px;font-weight:700;line-height:1.4;color:#1857A5;white-space:nowrap}'
       '.apm-w b{display:block;padding:20px 22px 0;font-size:19px;font-weight:800;line-height:1.4;letter-spacing:-.02em;color:var(--ink)}.apm-w span{display:block;padding:7px 22px 24px;font-size:16px;line-height:1.65;color:var(--sub)}'
       '.apm-s{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px 28px;margin-top:28px}'
       '.apm-s p{margin:0;font-size:17px;font-weight:600;line-height:1.65;color:var(--ink);max-width:760px}'
       '@media (max-width:900px){.apm-w{margin-top:40px}.apm-w h3{font-size:23px}.apm-w>p{font-size:16px}.apm-w ul{grid-template-columns:1fr;gap:16px;margin-top:20px}.apm-w i{font-size:13px}.apm-w b{padding:16px 18px 0;font-size:18px}.apm-w span{padding:6px 18px 20px;font-size:15.5px}.apm-c{align-items:flex-start;gap:14px;margin-top:24px;padding:20px 18px}.apm-c svg{flex-basis:38px;width:38px;height:38px}.apm-c b{font-size:19px}.apm-c span{font-size:15px}'
       '.apm-f>p{padding:16px 16px 14px;font-size:18px}.apm-g{--w:16px;--h:119px;grid-template-columns:repeat(3,1fr);background:none;padding:0 6px}'
       '.apm-g li{padding:20px 2px 18px}.apm-g li:nth-child(n+4){border-top:1px solid var(--line)}.apm-m{margin-bottom:10px}.apm-g b{padding-top:0;font-size:18px}.apm-g dd{font-size:14.5px}.apm-g dt{font-size:12.5px}.apm-f>p.apm-n{padding:12px 16px 14px;font-size:13px}}')
T = {
 'ko': dict(f='inverter.html', up='', kick='Altivar Process Modular', h='대용량 인버터 APM<br><span class="b">모듈을 이어 용량을 키웁니다</span>',
  lead='슈나이더 알티바 프로세스 모듈러(Altivar Process Modular, APM)는 파워모듈을 나란히 이어 원하는 용량을 맞추는 모듈형 인버터입니다. 큰 완제품 인버터를 따로 세우는 대신 제어반 안에 조립해 넣습니다.',
  li=[('모듈 수로 용량을 맞춥니다', '파워모듈 1~6대를 이어 3상 380~690 V, 75~1,200 kW 모터까지 씁니다.'),
      ('일반 제어반에 조립합니다', '높이 2 m(받침 제외), 깊이 600 mm 제어반에 파워모듈과 컨트롤 유닛, 퓨즈, 공기 덕트를 넣어 배선합니다.'),
      ('설비에 맞는 계열을 고릅니다', '펌프·팬·압축기에는 ATV600 계열, 호이스트·믹서처럼 힘이 크게 걸리는 설비에는 ATV900 계열을 씁니다.'),
      ('고조파와 회생까지 살핍니다', '전원 고조파를 줄여야 하면 저고조파형을, 제동 에너지를 전원으로 돌려보내야 하면 회생형을 고릅니다.')],
  alt='제어반 안에 세로로 긴 APM 파워모듈 세 대가 나란히 서 있고, 기술자가 네 번째 모듈을 수레로 옮기는 모습', cap='제어반 안에 APM 파워모듈을 넣는 모습 (이해를 돕기 위한 연출 이미지)',
  wh='큰 용량에 APM을 쓰는 이유', wl='파워모듈을 국내에서 제어반에 조립해 넣으므로 들여오기와 고치기가 쉽고 납기도 줄일 수 있습니다.',
  w=[('좁은 전기실에 놓기 좋습니다', '500 kW 구성이 너비 800 mm, 깊이 600 mm 제어반 한 면에 들어갑니다.', '제어반 사이에 너비 800 mm APM 제어반이 들어가 있는 모습', [(43.7, 9.5, '800 mm')]),
     ('나눠서 옮깁니다', '파워모듈 한 대는 약 155 kg입니다. 수레에 실어 좁은 문으로도 들여올 수 있습니다.', '파워모듈 한 대를 수레에 실어 문으로 옮기는 모습', [(75, 46, '약 155 kg')]),
     ('앞에서 모듈만 바꿉니다', '이상이 생긴 모듈만 앞으로 꺼내 바꿉니다. 제어반 전체를 들어낼 일이 줄어듭니다.', '제어반에서 파워모듈 한 대를 앞으로 꺼낸 모습', []),
     ('예비 모듈을 함께 씁니다', '380~480 V 표준형은 110 kW부터 1,000 kW까지 같은 파워모듈을 씁니다. 용량이 다른 설비도 예비품 하나로 대비합니다.', '용량이 다른 APM 제어반 세 면과 예비 파워모듈 한 대', [(18.5, 88, '160 kW'), (38.5, 88, '315 kW'), (58.5, 88, '500 kW'), (81.5, 9, '예비 모듈')]),
     ('뜨거운 바람을 따로 빼냅니다', '파워모듈의 열은 전용 공기 길을 따라 제어반 위로 빠져나갑니다. 먼지가 많은 곳에는 IP54 구성으로 만듭니다.', '아래로 들어온 찬 공기가 파워모듈을 지나 위로 빠져나가는 모습', []),
     ('설비 데이터로 이어집니다', '이더넷과 웹서버가 들어 있어 전류, 전력, 전력량을 모아 한 화면에서 봅니다.', 'APM 제어반의 운전 값이 모니터 화면에 나오는 모습', [])],
  gt='모듈이 늘면 용량이 커집니다', unit='대', a='380~480 V', b='500~690 V', c='제어반 너비', note='제동 유닛이 없는 공랭식 표준 구성, 일반 부하 기준입니다. 무거운 기동은 한 단계 낮은 모터 용량에 쓰며, 380~480&nbsp;V에서는 90&nbsp;kW부터입니다. 용량은 부하와 과부하 조건에 따라 달라지므로 기종 선정 때 함께 확인합니다. (슈나이더 일렉트릭 제품 자료)',
  cb='슈나이더 일렉트릭 <i style="font-style:normal;white-space:nowrap">APM 공식 인증업체</i>', cs='슈나이더의 공식 인증을 받은 동인엔시스가 기종 선정부터 APM 인버터 제어반 설계·제작, 현장 시운전까지 직접 맡습니다.',
  sk='APM Simulator', sh='APM 몇 대가 필요할까요?<br><span class="b">사양을 넣으면 바로 나옵니다</span>', sl='전원 전압과 모터 용량, 돌리는 설비를 고르면 파워모듈 수와 제어반 너비, 들어가는 부품을 계산해 3D와 도면으로 보여 드립니다. 완성한 구성은 그대로 견적 문의에 담겨 전송됩니다.', sn='이 기능은 자바스크립트를 켜면 쓸 수 있습니다. 전압과 모터 용량, 돌리는 설비를 문의로 알려 주시면 모듈 수와 제어반 크기를 확인해 드립니다.', go='몇 대가 필요한지 3D로 보기',
  svc='모터 용량과 전압, 쓰는 설비를 알려 주시면 알맞은 모듈 구성부터 확인해 드립니다.', cta='APM 제어반 문의 →', more='대용량 모듈형 APM 보기 →',
  q='APM(알티바 프로세스 모듈러) 인버터란 무엇인가요?', ans='슈나이더 일렉트릭의 모듈형 대용량 인버터입니다. 파워모듈을 1~6대까지 나란히 이어 용량을 맞추며, 3상 380~690 V, 75~1,200 kW 모터에 씁니다. 제어반 안에 조립해 넣는 방식이며, 동인엔시스는 슈나이더 일렉트릭의 APM 공식 인증을 받아 기종 선정부터 제어반 설계·제작, 시운전까지 직접 맡습니다.'),
 'en': dict(f='en/inverter.html', up='../', kick='Altivar Process Modular', h='High-power APM drives<br><span class="b">Add modules, add power</span>',
  lead='Schneider Electric Altivar Process Modular (APM) is a modular drive that reaches the required rating by placing power modules side by side. Instead of a separate floor-standing drive, the modules are built into the control panel.',
  li=[('Rating set by the number of modules', 'One to six power modules cover three-phase 380-690 V motors from 75 to 1,200 kW.'),
      ('Built into a standard panel', 'Power modules, control unit, fuses and air ducts are fitted and wired in a panel 2 m high (without plinth) and 600 mm deep.'),
      ('The right range for the load', 'ATV600 range for pumps, fans and compressors; ATV900 range for hoists, mixers and other heavy loads.'),
      ('Harmonics and regeneration', 'Low-harmonic and regenerative versions are available when harmonics must be reduced or braking energy fed back to the supply.')],
  alt='Three tall APM power modules side by side in an open control panel while a technician moves a fourth module on a trolley', cap='Fitting APM power modules into a control panel (illustrative image)',
  wh='Why APM for high-power motors', wl='The modules are built into the panel in Korea, which makes delivery to the electrical room and repair easier and can shorten lead time.',
  w=[('Fits a small electrical room', 'A 500 kW arrangement goes into one panel bay 800 mm wide and 600 mm deep.', 'An APM panel 800 mm wide standing between other panels', [(43.7, 9.5, '800 mm')]),
     ('Moved in parts', 'One power module weighs about 155 kg, so it can be wheeled in through a narrow door.', 'One power module on a trolley passing through a door', [(75, 46, 'approx. 155 kg')]),
     ('Only the module is replaced', 'A faulty module is pulled out to the front and replaced. There is less need to remove the whole panel.', 'One power module pulled out of the panel to the front', []),
     ('One spare for several drives', 'Standard 380-480 V drives use the same power module from 110 to 1,000 kW, so drives of different ratings can share a spare.', 'Three APM panels of different ratings and one spare power module', [(18.5, 88, '160 kW'), (38.5, 88, '315 kW'), (58.5, 88, '500 kW'), (81.5, 9, 'Spare module')]),
     ('Hot air leaves separately', 'Heat from the power modules goes up through its own air path and out of the panel. IP54 versions are available for dusty areas.', 'Cool air entering at the bottom, passing the power modules and leaving at the top', []),
     ('Connected to your data', 'With Ethernet and a web server built in, current, power and energy can be collected and viewed on one screen.', 'Operating values of an APM panel shown on a monitor', [])],
  gt='More modules, more power', unit='', a='380-480 V', b='500-690 V', c='Panel width', note='Standard air-cooled architecture without braking unit, normal duty. For heavy duty the motor rating is one step lower, starting at 90&nbsp;kW for 380-480&nbsp;V. The usable rating depends on the load and overload conditions and is confirmed during model selection. (Schneider Electric product data)',
  cb='Officially certified by Schneider Electric for APM', cs='As a certified company, DONG-IN ENSIS handles model selection, APM drive panel design and manufacturing, and on-site commissioning itself.',
  sk='APM Simulator', sh='How many APM modules?<br><span class="b">Enter your data and see</span>', sl='Choose the supply voltage, motor rating and machine. The module count, panel width and parts are worked out and shown in 3D and as a drawing. Your configuration can be sent with the quotation request.', sn='This tool needs JavaScript. Send us the voltage, motor rating and machine, and we will check the module count and panel size.', go='See it in 3D',
  svc='Tell us the motor rating, supply voltage and machine, and we will start with the right module configuration.', cta='Ask about APM panels →', more='High-power modular APM →',
  q='What is an APM (Altivar Process Modular) drive?', ans='It is a modular high-power drive from Schneider Electric. One to six power modules are placed side by side to reach the required rating, for three-phase 380-690 V motors from 75 to 1,200 kW. The modules are built into the control panel. DONG-IN ENSIS is officially certified by Schneider Electric for APM and handles model selection, panel design and manufacturing, and commissioning itself.')}


def cell(t, n, a, b, w):
    r = lambda s: s.replace('~', '-') if t['up'] else s
    lab = (f'{n} module' + ('s' if n > 1 else '')) if t['up'] else f'{n}{t["unit"]}'
    first = f'{r(a)} kW' if a else '–'
    return (f'<li><span class="apm-m" style="--n:{n}" aria-hidden="true"></span><b>{lab}</b><dl><dt>{t["a"]}</dt><dd>{first}</dd>'
            f'<dt>{t["b"]}</dt><dd>{r(b)} kW</dd><dt>{t["c"]}</dt><dd>{w} mm</dd></dl></li>')


def why(t):
    f = lambda i: f"{t['up']}img/panel/apm-why-{i}{'-en' if i == 6 and t['up'] else ''}.webp?v={V}"
    li = ''.join(f'<li><figure><img src="{f(i)}" width="960" height="576" alt="{c}" loading="lazy">' + ''.join(f'<i style="left:{x}%;top:{y}%" aria-hidden="true">{s}</i>' for x, y, s in d) + f'</figure><b>{a}</b><span>{b}</span></li>' for i, (a, b, c, d) in enumerate(t['w'], 1))
    return f'<div class="apm-w rv"><h3>{t["wh"]}</h3><p>{t["wl"]}</p><ul>{li}</ul></div>'


def section(t):
    li = ''.join(f'<li><span class="ic">0{i}</span><div><b>{a}</b><span>{b}</span></div></li>' for i, (a, b) in enumerate(t['li'], 1))
    return f'''<!--APM--><section class="sec prob" id="apm">
  <style>{CSS.replace('IMG', t['up'] + 'img/panel/apm-module.webp?v=' + V)}</style>
  <div class="wrap">
    <div class="rv">
      <div class="kicker">{t['kick']}</div>
      <h2 class="h2">{t['h']}</h2>
      <p class="lead" style="margin-top:14px">{t['lead']}</p>
    </div>
    <div class="apm-c rv"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76Z"/><path d="m9 12 2 2 4-4"/></svg><div><b>{t['cb']}</b><span>{t['cs']}</span></div></div>
    <div class="prod-grid" style="margin-top:28px">
      <figure class="prod-img rv">
        <img src="{t['up']}img/panel/apm-cabinet.jpg?v={V}" width="1600" height="900" style="height:auto" alt="{t['alt']}" loading="lazy">
        <figcaption>{t['cap']}</figcaption>
      </figure>
      <ul class="feat rv">{li}</ul>
    </div>
    {why(t)}
    <div class="apm-f rv"><p>{t['gt']}</p><ul class="apm-g">{''.join(cell(t, *n) for n in N)}</ul><p class="apm-n">{t['note']}</p></div>
    <div class="apm-s rv"><p>{t['svc']}</p><a href="#apm-sim" class="btn btn-blue">{t['go']}</a></div>
  </div>
</section>

<section class="sec" id="apm-sim">
  <div class="wrap">
    <div class="rv">
      <div class="kicker">{t['sk']}</div>
      <h2 class="h2">{t['sh']}</h2>
      <p class="lead" style="margin-top:14px;max-width:760px">{t['sl']}</p>
    </div>
    <div id="ps" data-kind="apm"><noscript><p>{t['sn']}</p></noscript></div>
  </div>
</section>

<!--/APM-->'''


def build(t):
    p = os.path.join(ROOT, t['f']); s = open(p, encoding='utf-8', newline='').read(); crlf = '\r\n' in s; s = s.replace('\r\n', '\n')
    s = re.sub(r'<!--APM-->.*?<!--/APM-->', '', s, flags=re.S)
    i = s.index('<div class="kicker">Service</div>'); a = s.rindex('<section', 0, i)
    s = s[:a] + section(t) + '<section class="sec prob">' + s[s.index('>', a) + 1:]     # 시뮬레이션(흰 바탕) 아래 Service 칸은 원래대로 옅은 바탕
    u = s.index('<div class="kicker">UPS</div>'); b = s.rindex('<section', 0, u); e = s.index('>', b); s = s[:b] + s[b:e].replace(' style="border-top:1px solid var(--line)"', '') + s[e:]
    s = re.sub(r'<a class="apm-l".*?</a>', '', s)
    brand = s.index('Altivar ', s.index('Main Brands')); e = s.index('</span></div></li>', brand)
    s = s[:e] + f'<a class="apm-l" href="#apm" style="display:block;margin-top:6px;font-weight:700;color:#1857A5">{t["more"]}</a>' + s[e:]
    d = f'<details><summary>{t["q"]}</summary><p>{t["ans"]}</p></details>'; s = re.sub(r'<details><summary>' + re.escape(t['q']) + r'</summary>.*?</details>', '', s, flags=re.S)
    k = s.index('<details><summary>UPS(' if not t['up'] else '<details><summary>What is a UPS'); s = s[:k] + d + s[k:]
    m = re.search(r'<script type="application/ld\+json">(\{[^<]*"FAQPage".*?)</script>', s, re.S); j = json.loads(m[1]); q = [x for x in j['mainEntity'] if x['name'] != t['q']]
    at = next(n for n, x in enumerate(q) if 'UPS' in x['name']); q.insert(at, {'@type': 'Question', 'name': t['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': t['ans']}}); j['mainEntity'] = q
    s = s[:m.start(1)] + json.dumps(j, ensure_ascii=False, separators=(',', ':')) + s[m.end(1):]
    s = foot(head(s, t['up']), t['up'])
    open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s); print(t['f'], '넣음')


if __name__ == '__main__':
    for t in T.values(): build(t)
