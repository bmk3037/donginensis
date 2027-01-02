/* 「전화 주세요」 칸 보내기. 접수 주소(FORM_ENDPOINT)와 문구는 js/site.js 것을 쓴다. */
(function(){
  var f=document.querySelector('form.cb'); if(!f) return;
  var en=(document.documentElement.lang||'').indexOf('en')===0, openedAt=Date.now(), q=new URLSearchParams(location.search);
  var box=f.parentNode, ok=box.querySelector('.cb-msg.ok'), btn=f.querySelector('button'), label=btn.textContent;
  var phone=f.querySelector('[name=phone]');
  phone.addEventListener('input',function(){ phone.setCustomValidity(''); });
  function err(html){
    var m=f.querySelector('.cb-msg.err'); if(!m){ m=document.createElement('p'); m.className='cb-msg err'; m.setAttribute('role','alert'); f.appendChild(m); }
    m.innerHTML=html;
  }
  f.addEventListener('submit',function(ev){
    ev.preventDefault();
    if(f.querySelector('[name=website]').value) return; // 스팸 차단(자동 입력 봇)
    var digits=phone.value.replace(/\D/g,'');
    phone.setCustomValidity(phone.value&&(digits.length<8||digits.length>15)?(en?'Please check the phone number.':'전화번호를 다시 확인해 주세요.'):'');
    if(!f.checkValidity()){ f.reportValidity(); return; }
    var last=0; try{ last=+localStorage.getItem('iqLastSent')||0; }catch(e){}
    if(Date.now()-last<60000){ err(en?'We have just received a request from you. To send another, please try again in a minute.':'방금 남기신 문의가 있습니다. 다시 남기시려면 1분 뒤에 눌러 주세요.'); return; }
    btn.disabled=true; btn.textContent=TXT.sending;
    // 접수 쪽(apps-script/inquiry.gs)은 회사명·이름이 비었거나 3초 안에 온 것을 스팸으로 버린다 → 이름 칸을 채우고, 너무 빠르면 3초를 채워 보낸다
    setTimeout(send,Math.max(0,3200-(Date.now()-openedAt)));
  });
  function send(){
    var d=new URLSearchParams(), type=f.dataset.type;
    d.append('form_type',type); d.append('lang',en?'EN':'KO');
    d.append('company','전화 요청'); d.append('name','(통화 때 확인)');
    d.append('phone',phone.value.trim()); d.append('message',f.querySelector('[name=message]').value.trim());
    ['utm_source','utm_medium','utm_campaign'].forEach(function(k){ if(q.get(k)) d.append(k,q.get(k)); });
    d.append('referrer',document.referrer||''); d.append('page',location.pathname);
    d.append('submitted_at',new Date().toISOString()); d.append('elapsed_ms',String(Date.now()-openedAt));
    fetch(FORM_ENDPOINT,{method:'POST',mode:'no-cors',body:d}).then(function(){
      try{ localStorage.setItem('iqLastSent',String(Date.now())); }catch(e){}
      try{ if(window.gtag) gtag('event','generate_lead',{form_type:type,page_path:location.pathname}); }catch(e){}
      f.hidden=true; ok.hidden=false; ok.focus();
    }).catch(function(){ btn.disabled=false; btn.textContent=label; err(TXT.fail); });
  }
})();
