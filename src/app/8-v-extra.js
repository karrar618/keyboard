/* ===== الدعم والتقييم، والروابط والملصقات والصور والصوت بالشات ===== */
let RT=null; /* هل قواعد Firebase فيها التقييم ووسائط الشات؟ (للمالك) */

/* ===== ادعم خيال ===== */
const starRow=n=>h('span.stars.ro',[1,2,3,4,5].map(i=>ic('star',i<=n?'on':'')));
function rateSheet(){
  if(!ME){open_('auth');return toast(T('سوّ حسابك أول حتى يوصل تقييمك'))}
  let n=+S.get('rated',0)||0;
  const st=h('div.stars',[1,2,3,4,5].map(i=>h('button',{'aria-label':T('{n} نجوم',{n:i}),html:svg('star'),onclick:()=>{n=i;paint()}}))),paint=()=>[...st.children].forEach((b,i)=>b.classList.toggle('on',i<n)),f=field({t:T('رأيك (اختياري)'),rows:3,max:300});
  paint();
  sheet(h('h2',T('قيّم SwiftType')),h('p.lead',T('كم نجمة يستاهل؟ تقييمك يوصل لخيال.')),st,f,btn(T('أرسل التقييم'),(e,b)=>busy(b,async()=>{if(!n)return toast(T('اختر عدد النجوم'));
    await db('PUT','/rt/'+ME.uid,{s:n,x:f.i.value.trim(),n:cut(ME.n||ME.u||'',24),t:NOWTS}).catch(x=>{throw denied(x)?err('OLDRULES'):x});S.put('rated',n);shut();toast(T('شكراً يا بطل، وصل تقييمك'))}),'','send'))}
function supportSheet(){const n=+S.get('rated',0)||0;sheet(h('h2',T('ادعم خيال')),h('p.lead',T('أحلى دعم إنك تشارك التطبيق مع ربعك وتقيّمه.')),
  list(row({i:'share',c:'r',t:T('شارك التطبيق'),s:T('ترسل رابط التحميل لأصحابك'),go:()=>{shut();shareApp()}}),row({i:'star',c:'g',t:T('قيّم التطبيق'),s:n?T('تقييمك {n} من 5، تقدر تغيّره',{n}):T('من نجمة لخمس'),go:()=>{shut();rateSheet()}})))}
PAGE.ratings={sub:1,t:'تقييمات الناس',r(m){const box=h('div');m.append(box);const load=async()=>{try{const r=await db('GET','/rt')||{},l=Object.entries(r).filter(x=>x[1]&&x[1].s).sort((a,b)=>b[1].t-a[1].t);
  if(!l.length)return clear(box).append(empty('star',T('لسه ما فيه تقييمات')));const avg=l.reduce((a,x)=>a+x[1].s,0)/l.length;
  clear(box).append(h('div.card.c',h('h1',avg.toFixed(1)),starRow(Math.round(avg)),h('p.dim',T('{n} تقييم',{n:l.length}))),h('div',{style:'height:10px'}),...l.map(([u,x])=>h('button.card.w',{onclick:()=>open_('user',u)},h('b',x.n||T('مستخدم')),starRow(x.s),x.x?h('p',{dir:'auto'},x.x):null)))}catch(e){clear(box).append(empty('nowifi',why(e),'',btn(T('جرّب مرة ثانية'),load,'s')))}};return {show:load}}};

/* ===== الروابط: تنضغط، ونسألك قبل ما نفتح ===== */
const URLRE=/(?:https?:\/\/|www\.)[^\s<>"']+|(?<![@\w.-])(?:[a-z0-9-]+\.)+(?:com|net|org|me|gg|io|tr|sa|iq|xyz|link|app|co|ly|be|tv)\b(?:[\/?#][^\s<>"']*)?/gi;
function linkify(t){const out=[];let i=0;for(const m of t.matchAll(URLRE)){const u=m[0].replace(/[.,،؛!?؟:)\]}»]+$/,'');if(m.index<i||!u)continue;if(m.index>i)out.push(t.slice(i,m.index));out.push(linkEl(u));i=m.index+u.length}if(i<t.length)out.push(t.slice(i));return out}
function linkEl(u){let at=0;return h('span.lnk',{dir:'ltr',role:'link',onpointerdown:()=>{at=Date.now()},onclick:e=>{e.stopPropagation();if(Date.now()-at<340)openLink(u)}},u)}
function openLink(u){let x;try{x=new URL(/^https?:\/\//i.test(u)?u:'https://'+u);x.protocol='https:'}catch(e){return}
  sheet(h('h2',T('تفتح هذا الرابط؟')),h('div.card.c',h('b',{dir:'ltr'},x.hostname.replace(/^www\./,''))),h('p.note.ltr',{style:'overflow-wrap:anywhere'},x.href.slice(0,200)),h('p.lead',T('الرابط مو من التطبيق. لا تكتب فيه كلمة سرك ولا تدفع شي.')),btn(T('افتح'),()=>{shut();App.open(x.href)},'','globe'),btn(T('إلغاء'),()=>shut(),'s'))}

/* ===== الملصقات: رسم خاص بالتطبيق ===== */
const INK='#2b0f3a';
const ln=(d,w=7,c=INK)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const EYES='<circle cx="60" cy="56" r="8"/><circle cx="100" cy="56" r="8"/><circle cx="63" cy="53" r="2.8" fill="#fff"/><circle cx="103" cy="53" r="2.8" fill="#fff"/>';
const STICKERS=[
['hala','هلا والله','#ff6b8b',EYES+ln('M54 76q26 26 52 0')],
['salah','صلّوا على النبي','#12a37f','<path d="M88 26a44 44 0 1 0 24 76a36 36 0 1 1-24-76z" fill="#ffe066"/><path d="m106 48 5 11 12 1-9 8 3 12-11-6-11 6 3-12-9-8 12-1z" fill="#fff"/>'],
['haha','ههههه','#ffc226',ln('M48 58l12-9 12 9M88 58l12-9 12 9',6)+`<path d="M50 72h60q-4 34-30 34t-30-34z" fill="${INK}"/><ellipse cx="80" cy="97" rx="15" ry="7" fill="#ff6b8b"/><path d="M40 66q-12 16-2 21t8-18zM120 66q12 16 2 21t-8-18z" fill="#4dabf7"/>`],
['kfo','كفو','#3d9df3',`<path d="M38 50h38v10a17 15 0 0 1-36 0zM84 50h38l-2 10a17 15 0 0 1-36 0z" fill="${INK}"/>`+ln('M74 54h12',6)+ln('M60 88q24 14 46-6')],
['play','تعال نلعب','#7c5cf0',`<path d="M52 46h56c20 0 30 50 14 54-10 2-16-16-28-16H66c-12 0-18 18-28 16-16-4-6-54 14-54z" fill="#fff"/>`+ln('M58 58v18M49 67h18')+'<circle cx="98" cy="60" r="6" fill="#ff4d6d"/><circle cx="110" cy="72" r="6" fill="#12a37f"/>'],
['gg','GG','#f76707','<path d="M56 30h48v22c0 18-10 28-24 28S56 70 56 52zM74 80h12v14h-12zM60 94h40v10H60z" fill="#ffe066"/>'+ln('M56 40H42c0 16 8 22 16 22M104 40h14c0 16-8 22-16 22',6,'#ffe066')],
['shock','يا ساتر','#4c6ef5',`<circle cx="60" cy="56" r="14" fill="#fff"/><circle cx="100" cy="56" r="14" fill="#fff"/><circle cx="60" cy="58" r="5"/><circle cx="100" cy="58" r="5"/><ellipse cx="80" cy="90" rx="13" ry="17"/>`+ln('M46 36l20-6M114 36l-20-6',6)],
['sleep','نايم','#5c6bd6',ln('M48 58q12 10 24 0M88 58q12 10 24 0',6)+'<ellipse cx="80" cy="90" rx="9" ry="11"/><text x="114" y="40" font-size="22" fill="#fff">Z</text><text x="128" y="26" font-size="16" fill="#fff">z</text>'],
['love','تسلم','#f03e5e','<path d="M60 70C34 54 46 36 60 50c14-14 26 4 0 20zM100 70c-26-16-14-34 0-20 14-14 26 4 0 20z" fill="#fff"/>'+ln('M56 82q24 24 48 0')],
['sad','آسف','#8098f9',EYES+ln('M58 94q22-20 44 0')+ln('M46 42l18-7M114 42l-18-7',5)+'<path d="M112 66q-10 16 0 20t0-20z" fill="#fff"/>'],
['nope','لا والله','#868e96',ln('M48 56h24M88 56h24')+'<circle cx="64" cy="61" r="5"/><circle cx="104" cy="61" r="5"/>'+ln('M62 90h36')],
['mbrk','مبروك','#d6336c',EYES+ln('M56 78q24 24 48 0')+'<path d="M80 2 66 34h28z" fill="#ffe066"/><circle cx="34" cy="40" r="5" fill="#4dabf7"/><circle cx="128" cy="36" r="5" fill="#ffe066"/><circle cx="126" cy="96" r="4" fill="#fff"/><circle cx="32" cy="90" r="4" fill="#63e6be"/>']];
function stkSvg(id){const s=STICKERS.find(x=>x[0]===id);if(!s)return '';const [,t,c,art]=s;
  return `<svg viewBox="0 0 160 160" aria-hidden="true"><circle cx="80" cy="70" r="62" fill="${c}" stroke="#fff" stroke-width="7"/><g fill="${INK}">${art}</g><rect x="8" y="114" width="144" height="40" rx="20" fill="#fff" stroke="${c}" stroke-width="3"/><text x="80" y="142" text-anchor="middle" direction="rtl" font-size="${t.length>11?19:25}" fill="${INK}">${t}</text></svg>`}
function attachSheet(sticker,photo){sheet(h('h2',T('أرسل')),h('div.stks',STICKERS.map(([id,t])=>h('button',{'aria-label':T('ملصق: {x}',{x:t}),html:stkSvg(id),onclick:()=>{shut();sticker(id,t)}}))),h('div',{style:'height:12px'}),list(row({i:'img',c:'r',t:T('صورة'),s:T('من معرض جوالك'),arrow:false,go:()=>{shut();photo()}})))}
const msgLabel=x=>{const k=x.k||'';return k.startsWith('s:')?T('ملصق: {x}',{x:x.x}):k==='i'?'📷 '+(caption(x)||T('صورة')):k==='a'?'🎤 '+T('رسالة صوتية'):readLook(x.x)?T('شكل كيبورد'):x.x};
const delMsg=(k,x)=>x.k==='i'||x.k==='a'?db('PATCH','/',{['g/'+k]:null,['gm/'+k]:null}):db('DELETE','/g/'+k);

/* الصور والصوت للحسابات المؤكدة، إلا لو المالك فتحها للكل */
const mediaAllowed=()=>trusted()||!!CFG.mediaAll;
function mediaGate(){sheet(h('h2',T('الصور والصوت للحسابات المؤكدة')),h('p.lead',T('حتى يبقى الشات نظيف. أكّد إيميلك أو ادخل عبر Google.')),btn(T(isQuick()?'أضف إيميلك':'أكّد إيميلك'),()=>{shut();open_(isQuick()?'email':'verify')},'','mail'),btn(T('تمام'),()=>shut(),'s'))}

/* ما ننزّل الملف مرتين: نحفظه بالجوال */
const IDB=new Promise(ok=>{try{const r=indexedDB.open('st',1);r.onupgradeneeded=()=>r.result.createObjectStore('m');r.onsuccess=()=>ok(r.result);r.onerror=()=>ok(null)}catch(e){ok(null)}});
const idb=(mode,f)=>IDB.then(d=>d&&new Promise(ok=>{try{const q=f(d.transaction('m',mode).objectStore('m'));q.onsuccess=()=>ok(q.result);q.onerror=()=>ok(null)}catch(e){ok(null)}}));
async function idbPut(k,d){await idb('readwrite',s=>s.put(d,k));const keys=await idb('readonly',s=>s.getAllKeys());for(const x of (keys||[]).slice(0,-60))idb('readwrite',s=>s.delete(x))}
const gmOk=d=>typeof d==='string'&&/^data:(image\/jpeg|audio\/mp4);base64,/.test(d);
function pubMedia(k){let p=MEDIA.get('g:'+k);if(!p){p=idb('readonly',s=>s.get(k)).then(c=>gmOk(c)?c:db('GET','/gm/'+k,undefined,'',60000).then(d=>{if(!gmOk(d))throw err('NOMEDIA');idbPut(k,d);return d}));MEDIA.set('g:'+k,p);p.catch(()=>MEDIA.delete('g:'+k))}return p}
function photoBubble(k,x){const w=Math.round(Math.min(240,innerWidth*.6)),r=clamp(+x.d||1,.6,1.9),box=h('div.mdb',{style:`width:${w}px;height:${Math.round(w/r)}px`}),cap=caption(x);
  box.load=()=>{clear(box).append(h('i.wt'));box.onclick=null;pubMedia(k).then(d=>{clear(box).append(h('img',{src:d,alt:T('صورة')}));box.onclick=()=>{if(!SH)viewMedia('i',d)}},()=>{clear(box).append(h('small',T('ما تحمّلت. اضغط وجرّب')));box.onclick=()=>box.load()})};
  MEDIA.has('g:'+k)||!SEE?box.load():SEE.observe(box);
  return [box,cap?h('div.cap',{dir:'auto'},cap):null]}

/* ===== الرسائل الصوتية ===== */
const mmss=s=>Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0');
let AUD=null;const VSRC={}; /* من وين ينزل الصوت: الشات العام هو الأصل، والمراسلة لها مكانها */
function voiceBubble(k,x,src){if(src)VSRC[k]=src;const dur=Math.max(1,Math.round(+x.d||1)),b=h('button.vp',{'aria-label':T('تشغيل')}),el=h('div.vc',{'data-au':k,'data-d':dur},b,h('div.vm',h('i.vbar',h('i')),h('small',{dir:'ltr'})));
  b.onpointerdown=e=>e.stopPropagation();b.onclick=e=>{e.stopPropagation();playVoice(k)};vState(el);return el}
function vState(el){const k=el.dataset.au,dur=+el.dataset.d,on=AUD&&AUD.k===k,a=on&&AUD.a,play=a&&!a.paused;
  el.classList.toggle('busy',!!(on&&!a));el.querySelector('.vp').innerHTML=svg(play?'stop':'play');
  el.querySelector('.vbar i').style.width=(a?Math.min(100,a.currentTime/(isFinite(a.duration)&&a.duration||dur)*100):0)+'%';
  el.querySelector('small').textContent=mmss(play?a.currentTime:dur)}
const vPaint=()=>document.querySelectorAll('[data-au]').forEach(vState);
function stopVoice(){if(AUD&&AUD.a)AUD.a.pause();AUD=null;vPaint()}
async function playVoice(k){
  if(AUD&&AUD.k===k){if(AUD.a){AUD.a.paused?AUD.a.play():AUD.a.pause()}return}
  stopVoice();const me_=AUD={k};vPaint();
  try{const d=await (VSRC[k]||pubMedia)(k);if(AUD!==me_)return;const a=me_.a=new Audio(d);a.ontimeupdate=a.onplay=a.onpause=vPaint;a.onended=()=>{if(AUD===me_)AUD=null;vPaint()};await a.play();vPaint()}
  catch(e){if(AUD===me_)AUD=null;vPaint();oops(e)}}

let RECS=null;
function voiceRec(cmp,send,priv){if(!App.recStart||RECS)return;if(!priv&&!mediaAllowed())return mediaGate();stopVoice();RECS={cmp,send};App.recStart()}
window.onRec=(st,d,s)=>{const R=RECS;if(!R)return;
  if(st==='on'){R.st='on';R.t0=Date.now();return recBar(R)}
  if(st==='ok'){R.d=d;R.s=s;if(R.go){endRec();R.send(d,s).catch(oops)}else{R.st='ready';recBar(R)}return}
  endRec();
  if(st==='denied')toast(T('المايك يحتاج إذن. فعّله من إعدادات الجوال'));else if(st==='granted')toast(T('تمام، اضغط المايك مرة ثانية'));else if(st==='short')toast(T('التسجيل قصير، تكلم أكثر'));else if(st!=='cancel')toast(T('ما قدرت أسجّل، جرّب مرة ثانية'))};
function recBar(R){const c=R.cmp;clearInterval(R.iv);let rb=c.querySelector('.rb');if(!rb){rb=h('div.rb');c.querySelector('.bx').append(rb)}c.classList.add('rec');
  const ready=R.st==='ready',t=h('b',{dir:'ltr'},mmss(ready?R.s:(Date.now()-R.t0)/1000));
  clear(rb).append(h('button.kc.att',{'aria-label':T('إلغاء'),html:svg('trash'),onclick:()=>cancelRec()}),h('i.dot',{cls:ready?'off':''}),t,h('span.tx',ready?T('جاهزة، اضغط إرسال'):T('يسجّل…')),
    h('button.kc.snd.on',{'aria-label':T('إرسال'),html:svg('fly'),onclick:()=>{if(R.st==='ready'){endRec();R.send(R.d,R.s).catch(oops)}else{R.go=1;App.recStop(true)}}}));
  if(!ready)R.iv=setInterval(()=>{const s=(Date.now()-R.t0)/1000;t.textContent=mmss(s);if(s>=60){clearInterval(R.iv);App.recStop(true)}},250)}
function endRec(){const R=RECS;RECS=null;if(!R)return;clearInterval(R.iv);R.cmp.classList.remove('rec');const rb=R.cmp.querySelector('.rb');if(rb)rb.remove()}
function cancelRec(){if(!RECS)return;App.recStop(false);endRec()}
window.onAwayRec=cancelRec;
