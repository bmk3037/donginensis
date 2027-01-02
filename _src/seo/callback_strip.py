"""「전화 주세요」 칸을 첫 화면 바로 아래에 넣는다(국문·영문). 여러 번 돌려도 하나만 남는다.

사용: python3 _src/seo/callback_strip.py
- 아래 페이지를 생성기(build_panel_page·build_process_automation·build_answer_pages)로 다시 만들면 칸이 빠지므로 이 파일을 한 번 더 돌린다.
- 모양 css/callback.css, 보내기 js/callback.js. 둘을 고치면 V를 올린다.
"""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]
V = '20270102b'
PAGES = {  # 파일: (접수 구분, 국문 예시, 영문 예시)
    'control-panel-manufacturing.html': ('전화 요청 · 제어반 제작', '예: 펌프 제어반 3면 교체', 'e.g. replace 3 pump panels'),
    'process-automation.html': ('전화 요청 · 공정자동화', '예: 포장 공정 자동화', 'e.g. automate a packing line'),
    'ups-replacement.html': ('전화 요청 · UPS 교체', '예: 10kVA UPS 배터리 교체', 'e.g. 10 kVA UPS battery replacement'),
}
ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 '
        '1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1 11.4 11.4 0 0 0 .57 3.6 1 1 0 0 1-.25 1z"/></svg>')
KO = dict(h='전화번호만 남겨 주세요', p='엔지니어가 먼저 전화드립니다.', ph='전화번호', phx='010-0000-0000', m='필요하신 일', opt='(선택)', btn='전화 상담 신청',
          agree='<b>개인정보 수집·이용에 동의합니다. (필수)</b> 전화번호와 적어 주신 내용을 상담에만 쓰고, 문의 처리 완료 후 1년간 보관합니다. 동의하지 않으실 수 있으나 그 경우 접수되지 않습니다. <a href="privacy.html" target="_blank">자세히</a>',
          ok='<b>접수되었습니다.</b>영업일 기준 1~2일 이내에 전화드리겠습니다. 급하시면 <a href="tel:0518623668">051-862-3668</a>로 바로 전화 주세요.')
EN = dict(h='Leave your phone number', p='An engineer will call you back.', ph='Phone', phx='+82 10 0000 0000', m='What you need', opt='(optional)', btn='Request a call',
          agree='<b>I agree to the collection and use of my personal data. (required)</b> We use your number and message only to answer you, and keep them for one year after the inquiry is closed. You may decline, but we then cannot take the request. <a href="privacy.html" target="_blank">Details</a>',
          ok='<b>Request received.</b>We will call you within 1–2 business days. If it is urgent, call <a href="tel:+82518623668">+82-51-862-3668</a>.')

def strip(t, typ, ex):
    return f'''<!-- CALLBACK:START -->
<section class="cb-sec" aria-labelledby="cb-h">
  <div class="wrap cb-box">
    <div class="cb-head"><span class="cb-ic">{ICON}</span><div><h2 id="cb-h">{t['h']}</h2><p>{t['p']}</p></div></div>
    <div>
      <form class="cb" data-type="{typ}" novalidate>
        <div class="hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
        <div class="cb-row">
          <div><label class="t" for="cb-phone">{t['ph']}<i>*</i></label><input type="tel" id="cb-phone" name="phone" required maxlength="30" autocomplete="tel" placeholder="{t['phx']}"></div>
          <div><label class="t" for="cb-msg">{t['m']} <small>{t['opt']}</small></label><input type="text" id="cb-msg" name="message" maxlength="200" autocomplete="off" placeholder="{ex}"></div>
          <label class="cb-agree"><input type="checkbox" name="agree" required><span>{t['agree']}</span></label>
          <button type="submit" class="btn btn-blue">{t['btn']}</button>
        </div>
      </form>
      <p class="cb-msg ok" role="status" tabindex="-1" hidden>{t['ok']}</p>
    </div>
  </div>
</section>
<!-- CALLBACK:END -->
'''

def main():
    for name, (typ, ko, en) in PAGES.items():
        for path, t, ex, up in ((name, KO, ko, ''), ('en/' + name, EN, en, '../')):
            p = ROOT / path
            s = p.read_bytes().decode('utf-8')
            nl = '\r\n' if '\r\n' in s else '\n'
            s = s.replace('\r\n', '\n')
            s = re.sub(r'<!-- CALLBACK:START -->.*?<!-- CALLBACK:END -->\n', '', s, flags=re.S)
            s = re.sub(r'\n?<link rel="stylesheet" href="[./]*css/callback\.css[^>]*>', '', s)
            s = re.sub(r'\n?<script src="[./]*js/callback\.js[^>]*></script>', '', s)
            i = s.index('</section>\n', s.index('<section class="sub-hero')) + len('</section>\n')
            s = s[:i] + strip(t, typ, ex) + s[i:]
            s = s.replace('</head>', f'\n<link rel="stylesheet" href="{up}css/callback.css?v={V}"></head>', 1)
            s, n = re.subn(r'(<script src="[./]*js/site\.js[^>]*></script>)', lambda m: m[1] + f'\n<script src="{up}js/callback.js?v={V}"' + (' defer' if 'defer' in m[1] else '') + '></script>', s, count=1)
            assert n == 1, path
            p.write_bytes(s.replace('\n', nl).encode('utf-8'))
            print('넣음', path)

if __name__ == '__main__':
    main()
