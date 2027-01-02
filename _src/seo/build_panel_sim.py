# 제어반 제작 쪽(국문·영문)에 3D 시뮬레이션 칸을 넣는다. 다시 돌려도 한 번만 들어간다.
# 화면·계산·3D 는 js/panel-ui.js, panel-core.js, panel-3d.js, panel-draw.js / 모양은 css/panel-sim.css
import os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
V = '20270102q'
MAP = '<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.169.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.169.0/examples/jsm/"}}</script>'
T = {
 'ko': dict(f='control-panel-manufacturing.html', up='', kick='3D Panel Simulator', h='사양을 고르면<br><span class="b">제어반이 3D로 조립됩니다</span>',
  lead='모터 용량과 연결할 신호를 고르면 동인엔시스 CAD 도면의 배치 기준으로 외함 크기와 내부 부품을 계산해 3D와 도면으로 보여 드립니다. 완성한 구성은 그대로 견적 문의에 담겨 전송됩니다.', no='이 기능은 자바스크립트를 켜면 쓸 수 있습니다. 모터 용량과 대수, 신호 수를 문의로 알려 주시면 구성과 외함 크기를 확인해 드립니다.', hero='3D로 미리 구성하기'),
 'en': dict(f='en/control-panel-manufacturing.html', up='../', kick='3D Panel Simulator', h='Choose the specification,<br><span class="b">see the panel built in 3D</span>',
  lead='Select motor ratings and signals. The enclosure size and internal parts are worked out with the layout rules of our own CAD drawings and shown in 3D and as a drawing. Your configuration can be sent with the quotation request.', no='This tool needs JavaScript. Send us the motor ratings, quantities and signal counts, and we will check the configuration and enclosure size.', hero='Configure in 3D'),
}


def head(s, up):
    s = re.sub(r'<link rel="stylesheet" href="[^"]*css/panel-sim\.css[^>]*>', '', s); return s.replace('</head>', f'<link rel="stylesheet" href="{up}css/panel-sim.css?v={V}"></head>', 1)


def foot(s, up):
    s = re.sub(r'(<script type="importmap">.*?</script>\n)?<script type="module" src="[^"]*js/panel-ui\.js[^>]*></script>\n', '', s, flags=re.S)
    return s.replace('</body>', f'{MAP}\n<script type="module" src="{up}js/panel-ui.js?v={V}"></script>\n</body>', 1)


def build(t):
    p = os.path.join(ROOT, t['f']); s = open(p, encoding='utf-8', newline='').read(); crlf = '\r\n' in s; s = s.replace('\r\n', '\n')
    s = re.sub(r'<!--SIM-->.*?<!--/SIM-->\n\n', '', s, flags=re.S)
    sec = f'''<!--SIM--><section class="sec" id="sim" style="border-top:1px solid var(--line)">
  <div class="wrap">
    <div class="rv">
      <div class="kicker">{t['kick']}</div>
      <h2 class="h2">{t['h']}</h2>
      <p class="lead" style="margin-top:14px;max-width:760px">{t['lead']}</p>
    </div>
    <div id="ps" data-kind="panel"><noscript><p>{t['no']}</p></noscript></div>
  </div>
</section><!--/SIM-->

'''
    i = s.index('<div class="kicker">Panel Types</div>'); j = s.index('</section>', i) + len('</section>\n\n'); s = s[:j] + sec + s[j:]
    s = re.sub(r'\s*<a href="#sim" class="btn btn-ghost">.*?</a>', '', s); k = s.index('<a href="tel:', s.index('class="hero-cta"')); s = s[:k] + f'<a href="#sim" class="btn btn-ghost">{t["hero"]}</a>\n      ' + s[k:]
    s = foot(head(s, t['up']), t['up'])
    open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s); print(t['f'], '넣음')


if __name__ == '__main__':
    for t in T.values(): build(t)
