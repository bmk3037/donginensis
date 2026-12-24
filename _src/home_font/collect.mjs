// 메인 페이지(국문·영문)가 굵기별로 쓰는 글자를 모은다. 쓰는 법: 사이트를 로컬로 띄우고  node collect.mjs http://127.0.0.1:포트/ chars.json
import {spawn} from 'node:child_process'; import {writeFileSync,mkdtempSync} from 'node:fs'; import {tmpdir} from 'node:os';
const [base,out]=process.argv.slice(2),port=9741,sl=t=>new Promise(r=>setTimeout(r,t));
const ch=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',['--headless=new','--remote-debugging-port='+port,'--user-data-dir='+mkdtempSync(tmpdir()+'/cf-'),'--no-first-run','--mute-audio','about:blank'],{stdio:'ignore'});
for(let i=0;i<40;i++){try{await fetch(`http://127.0.0.1:${port}/json/version`);break}catch{await sl(250)}}
const all={};
const JS=`(()=>{const m={};const add=(e,t,p)=>{const c=getComputedStyle(e,p);if(!/pretendard/i.test(c.fontFamily))return;const w=c.fontWeight;m[w]=(m[w]||'')+t};
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);while(w.nextNode()){const e=w.currentNode.parentElement;if(e&&!/^(SCRIPT|STYLE|NOSCRIPT)$/.test(e.tagName))add(e,w.currentNode.data)}
document.querySelectorAll('body *').forEach(e=>{for(const p of ['::before','::after']){const c=getComputedStyle(e,p).content;if(c&&c[0]=='"')add(e,c.slice(1,-1),p)}if(e.placeholder)add(e,e.placeholder);if(e.dataset)for(const k in e.dataset)if(/on|off|label/i.test(k))add(e,e.dataset[k])});
for(const k in m)m[k]=[...new Set(m[k])].join('');return m})()`;
for(const [p,w] of [['',1440],['',390],['en/',1440],['en/',390]]){
  const t=await(await fetch(`http://127.0.0.1:${port}/json/new?about:blank`,{method:'PUT'})).json(),ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);
  let id=0;const q={};ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id)q[m.id]?.(m.result)};const s=(m,a={})=>new Promise(r=>{q[++id]=r;ws.send(JSON.stringify({id,method:m,params:a}))});
  await s('Emulation.setDeviceMetricsOverride',{width:w,height:900,deviceScaleFactor:1,mobile:w<500});await s('Page.navigate',{url:base+p});await sl(3000);
  const r=(await s('Runtime.evaluate',{expression:JS,returnByValue:true})).result.value;for(const k in r)all[k]=[...new Set((all[k]||'')+r[k])].sort().join('');ws.close()}
writeFileSync(out,JSON.stringify(all,null,1));for(const k in all)console.log(k,[...all[k]].length);ch.kill();process.exit()
