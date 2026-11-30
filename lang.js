const b=document.getElementById('lang'),r=document.documentElement;
function set(l){document.body.classList.toggle('en-mode',l==='en');r.lang=l==='en'?'en':'zh-Hant';b.textContent=l==='en'?'中文':'EN';try{localStorage.lang=l}catch(e){}}
let saved;try{saved=localStorage.lang}catch(e){}
set(new URLSearchParams(location.search).get('lang')||saved||'zh');
b.onclick=()=>set(document.body.classList.contains('en-mode')?'zh':'en');
