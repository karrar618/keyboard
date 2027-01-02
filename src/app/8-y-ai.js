/* ===== سويفت: الذكاء الاصطناعي =====
   عقله بسيرفر صغير (مجلد ai). التطبيق يكلمه بس لما أحد يناديه بالشات أو يسأله عن ميزة. الكيبورد نفسه ما يتصل بشي */
const {HELP,rank,plain:plain_,named,forBot}=(()=>{/*HELPJS*/})();
const AI_URL='/*AIURL*/',BOTPIC='/*BOTPIC*/';
let BOT=S.json('bot',null); /* {u حسابه, url خادمه, on شغال؟} يكتبها المالك بس */
const aiUrl=()=>BOT&&BOT.url||(AI_URL.startsWith('https')?AI_URL:''),isBot=u=>!!u&&!!BOT&&BOT.u===u;
const botP=()=>BOT&&PRF[BOT.u]||{},botName=()=>botP().n||T('سويفت');
const aiBadge=()=>h('i.aib','AI');
const botAv=(s=48)=>{const a=avatar({n:'س',a:botP().a||BOTPIC,f:''},s);a.classList.add('aiv');return a};
Object.assign(MSG,{AIURL:'الرابط مو صحيح. لازم يبدأ بـ https ويخلص بـ workers.dev',AIOFF:'ما وصلنا لسيرفر الذكاء الاصطناعي، جرّب بعد شوي'});
async function botSync(){if(!LIVE||!ME)return;const b=await db('GET','/bot').catch(e=>{if(denied(e))return undefined;throw e});if(b===undefined)return;
  BOT=b&&b.u&&(EMU||/^https:\/\//.test(b.url||''))?{u:b.u,url:b.url,on:b.on!==false}:null;S.put('bot',BOT);if(BOT)await profile(BOT.u,Date.now()-36e5).catch(()=>{})}
/* كلام الخادم: يرجع {ok} أو {no: السبب} */
const aiCall=(p,b)=>{const u=aiUrl();return u?http('POST',u+p,b,55000):Promise.reject(err('AIOFF'))};
/* أوامر المالك للخادم، والخادم يتأكد بنفسه إنه المالك */
async function aiOwner(p,b){let r;try{r=await http('POST',(b.url||aiUrl())+p,{...b,url:undefined,t:await tok()},55000)}catch(e){throw e.st===403||e.st===401?err('',{st:403}):err('AIOFF')}if(!r||!r.ok)throw err('AIOFF');return r}
async function botStart(text){const url=String(text).trim().replace(/\/+$/,'');if(!/^https:\/\/[\w.-]+\.workers\.dev$/.test(url)&&!EMU)throw err('AIURL');
  const r=await aiOwner('/setup',{url,key:FB.key});
  try{await db('PUT','/bot',{u:r.uid,url,on:true,t:NOWTS})}catch(e){if(denied(e)){rulesSheet(1);throw err('OWNRULES')}throw e}
  delete PRF[r.uid];await botSync()}

/* ===== صفحة سويفت ===== */
const aiRules=()=>h('div.how',[T('اكتب @{n} بالشات، أو رد على أي رسالة له',{n:botName()}),T('يجاوب بلهجتك، وممكن يغلط أحياناً'),T('لا تكتب له رقمك أو كلمة سرك، الشات يشوفه الكل')].map(x=>h('div',h('span',x))));
PAGE.bot={sub:1,t:'',r(m){const box=h('div');m.append(box);let ST=null;
  const edit=(t,lead,o,save)=>{const f=field(o);sheet(h('h2',t),h('p.lead',lead),f,btn(T('حفظ'),(e,b)=>busy(b,async()=>{await save(f.i.value.trim());await refresh();shut();toast(T('انحفظ'))}),'','done'))};
  const set=o=>aiOwner('/set',o),refresh=async()=>{delete PRF[BOT.u];await profile(BOT.u).catch(()=>{});draw()};
  const owner=()=>{const p=botP();return [h('h2',T('تحكم المالك')),list(
      tog({i:'bolt',t:T('شغّال بالشات'),s:T('طفّه وما يرد على أحد'),on:BOT.on,set:v=>{busy(box,async()=>{await set({on:v});await db('PUT','/bot/on',v);BOT.on=v;S.put('bot',BOT)}).then(draw)}}),
      row({i:'cam',t:T('غيّر صورته'),s:T('أنت بس تقدر تغيّرها'),go:()=>pickImg(i=>open_('crop',{i,ok:a=>{toast(T('لحظة...'));set({a}).then(refresh).then(()=>toast(T('تغيّرت صورته'))).catch(oops)}}))}),
      p.a&&p.a!==BOTPIC?row({i:'reset',t:T('رجّع صورته الأصلية'),arrow:false,go:()=>set({a:''}).then(refresh).then(()=>toast(T('رجعت'))).catch(oops)}):null,
      row({i:'edit',t:T('اسمه'),v:p.n||'',go:()=>edit(T('اسمه'),T('الناس تناديه بهذا الاسم بالشات.'),{max:20,v:p.n||''},n=>{if(!n)throw err('NONAME');return set({n})})}),
      row({i:'text',t:T('نبذته'),go:()=>edit(T('نبذته'),T('سطر يطلع بصفحته.'),{max:120,rows:2,v:p.b||''},b=>set({b}))}),
      row({i:'talk',t:T('شخصيته'),s:T('كيف تبيه يتكلم'),go:()=>edit(T('شخصيته'),T('اكتب له كيف يتكلم، مثل: كلامك عراقي، وتحب ألعاب القتال، ومزحك خفيف.'),{max:300,rows:4,v:ST&&ST.persona||''},p=>set({p}).then(()=>{ST=null;return load()}))}),
      row({i:'globe',t:T('رابط السيرفر'),go:()=>edit(T('رابط السيرفر'),T('لو غيّرت السيرفر، الصق الرابط الجديد.'),{max:200,dir:'ltr',ltr:1,v:BOT.url},v=>botStart(v).then(()=>{ST=null;return load()}))})),
    ST?h('div.card',{style:'margin-top:12px'},h('b',T('اليوم')),h('p.dim',{style:'margin:4px 0 10px'},T('رد {n} بالشات، وجاوب {m} سؤال عن التطبيق',{n:num(ST.chat||0),m:num(ST.ask||0)})),h('div.bar',h('i',{style:'width:'+Math.min(100,(ST.used||0)/(ST.cap||1)*100)+'%'})),h('p.note',{style:'margin:8px 0 0'},T('هذا الحد المجاني لليوم. لو خلص يرتاح ويرجع بكرة لحاله.'))):null]};
  const off=()=>{const f=field({t:T('رابط السيرفر'),ph:'https://keyboard.xxxx.workers.dev',dir:'ltr',ltr:1,v:aiUrl(),max:200});
    return [h('h2',T('شغّل سويفت')),h('p.lead',T('الصق رابط السيرفر واضغط تشغيل. مرة وحدة بس.')),f,btn(T('تشغيل'),(e,b)=>busy(b,async()=>{await botStart(f.i.value);toast(T('اشتغل! ناده بالشات وجرّبه'),4000);draw();load()}),'','bolt')]};
  const draw=()=>{const p=botP();clear(box).append(h('div.pfh.aih',h('div.cov'),botAv(108),h('h1.nc-ai',{dir:'auto'},botName()),p.u?h('div.un','@'+p.u):null,h('p.bio',{dir:'auto'},p.b||T('ذكاء اصطناعي. نادني باسمي أو رد على رسالتي وأسولف معك')),h('div.bdgs',h('span.bdg.ai',ic('wand'),T('ذكاء اصطناعي')))),
      h('div.bts',BOT&&BOT.on?btn(T('سولف معه بالشات'),()=>swap('chat',{text:'@'+botName()+' '}),'','talk'):null,btn(T('اسأله عن التطبيق'),()=>open_('ask'),BOT&&BOT.on?'s':'','bulb')),BOT?aiRules():null,isOwner()?(BOT?owner():off()):!BOT?h('p.note.c',T('يبدأ يسولف بالشات العام قريباً')):null)};
  const load=async()=>{if(!isOwner()||!BOT)return;ST=await aiOwner('/stat',{}).catch(()=>null);if(box.isConnected)draw()};
  return {show(f){root.dataset.c='mint';draw();botSync().then(()=>{draw();if(f)return load()}).catch(()=>{})}}}};

/* ===== «اسأل»: يكتب وش يبي يسوي ويعلّمه من وين ===== */
/* سطر الميزة نفسها: لو هي مفتاح يشغّله من مكانه، ولو صفحة يفتحها */
function featRow(t){for(const [,l] of GROUPS())for(const x of l)if(x[1]===t)return setRow(x);for(const [i,n,,f] of FEATS())if(n===t)return row({i,t:T(t),go:f});return null}
/* جواب من الدليل اللي داخل التطبيق: يشتغل بدون نت وبدون الخادم */
function localHelp(q){if(/^\s*(السلام|سلام|هلا|مرحبا|هاي|hi|hello|hey|selam|merhaba|سڵاو|salut|hallo|hola|привет)[^؟?]{0,24}$/i.test(q))return {a:T('هلا والله! قل لي وش تبي تسوي بالتطبيق وأعلمك من وين.'),o:[]};
  const L_=rank(q,4);if(!L_.length||L_[0].s<1.5)return {a:T('ما عرفت قصدك بالضبط. اكتبها بكلمات ثانية، أو راسل خيال ويرد عليك.'),o:['مراسلة المطوّر']};
  return {a:UI==='ar'?L_[0].e.a:T('هذا أقرب شي للي تبيه:'),o:[...new Set([L_[0].e.t,...L_.slice(1).filter(x=>x.s>L_[0].s*.8).map(x=>x.e.t),...(L_[0].e.o||[])])].slice(0,3)}}
/* كل ميزة انذكرت بالجواب تطلع خانتها تحته، بالترتيب، حتى يعدلها من مكانه. الأسماء الأطول أول حتى «لغات الترجمة والمايك» ما تنحسب «المايك» */
const escRe=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
function mentioned(a){const all=[...new Set([...GROUPS().flatMap(([,l])=>l.map(x=>x[1])),...FEATS().map(x=>x[1])])].filter(t=>t&&t.length>3&&t!=='اسأل سويفت'&&t!=='المطوّر').sort((x,y)=>y.length-x.length),hit=[];let s=String(a);
  const take=(i,n,t)=>{hit.push([i,t]);s=s.slice(0,i)+' '.repeat(n)+s.slice(i+n)};
  for(const t of all){const w='[['+t+']]',i=s.indexOf(w);if(i>=0){take(i,w.length,t);continue}
    const m=new RegExp('(^|[\\s«"(:،.\\n-])((?:و|ب|ل)?'+escRe(T(t))+')(?=$|[\\s»"):،.؟!\\n-])').exec(s);if(m)take(m.index+m[1].length,m[2].length,t)}
  return hit.sort((x,y)=>x[0]-y[0]).map(x=>x[1])}
const withRows=(a,open)=>[...new Set([...mentioned(a),...open])].slice(0,10);
let aiRest=0; /* خلص حد اليوم: نجاوب من الدليل لين يرجع */
async function askAI(q,img,hist){
  /* سؤال قصير بعد صورة («بس هذول؟») نرسل معه نفس الصورة حتى يشوفها */
  const last=hist[hist.length-1],see=img||(last&&last.img&&q.length<40?last.img:null);
  if(aiUrl()&&Date.now()>aiRest&&navigator.onLine!==false)try{const r=await aiCall('/ask',{q,img:see||undefined,h:hist.slice(-3).map(x=>({q:x.q,a:x.a.replace(/\[\[|\]\]/g,'')})),ui:UI});
    if(r&&r.ok&&r.a)return {a:r.a,o:withRows(r.a,r.open||[]),ai:1};if(r&&(r.no==='day'||r.no==='user'))aiRest=Date.now()+36e5}catch(e){}
  const l=localHelp(q);if(img)l.a=T('ما قدرت أفتح الصورة الحين، فجاوبتك على كلامك بس.')+'\n'+l.a;return l}
const aiText=s=>{const e=h('span');String(s).split(/(\[\[[^\]]+\]\])/).forEach(x=>{const m=x.match(/^\[\[(.+)\]\]$/);e.append(m?h('b',T(m[1])):x)});return e};
const askSave=l=>S.put('askh',l.slice(-12).map(({q,a,o,ai,t})=>({q,a,o,ai,t})));
const ASKQ=['كيف أغيّر شكل الكيبورد؟','الكلام يطلع مقلوب باللعبة','كيف أترجم وأنا أكتب؟','وين ألقى اللي نسخته؟'];
/* لو طلع من الصفحة ورجع قبل ما يوصل الجواب، سؤاله باقي والجواب يبان أول ما يوصل */
const ASK={l:null,busy:false,draw:null};
PAGE.ask={sub:1,bare:1,r(m,arg){const L_=ASK.l||(ASK.l=(S.json('askh',[])||[]).filter(x=>x&&x.q&&x.a));let pic=null;
  const ms=h('div.msgs'),tray=h('div.atc',{hidden:true}),C=h('div.chat.askc',h('header.tb',h('button.kc',{'aria-label':T('رجوع'),onclick:()=>goBack()},ic('back','fl')),h('button',{style:'display:flex;align-items:center;gap:10px;flex:1;text-align:start;margin-inline-start:8px',onclick:()=>open_('bot')},botAv(42),h('span.tx',h('b.nc-ai',T('اسأل سويفت')),h('small.dim',T('دليلك بالتطبيق')))),h('button.kc',{'aria-label':T('مسح المحادثة'),html:svg('trash'),onclick:()=>{if(!L_.length)return;sure(T('تمسح المحادثة؟'),T('أسئلتك وأجوبتها تنمسح من جوالك.'),T('امسح'),()=>{if(ASK.busy)return oops(err('SLOW'));L_.length=0;askSave(L_);draw()})}})),ms);m.append(C);
  const setPic=d=>{pic=d;tray.hidden=!d;clear(tray);if(d)tray.append(h('img',{src:d,alt:T('صورة')}),h('span',T('الصورة تنرسل مع سؤالك')),h('button.act',{'aria-label':T('إزالة'),html:svg('x'),onclick:()=>setPic(null)}));cmp.size()};
  const send=async q=>{if(ASK.busy)throw err('SLOW');ASK.busy=true;const img=pic,x={q,a:'',img,t:Date.now()};setPic(null);L_.push(x);draw();
    const r=await askAI(q,img,L_.slice(0,-1).filter(y=>y.a)).finally(()=>{ASK.busy=false});Object.assign(x,r);askSave(L_);if(ASK.draw){snd('recv');ASK.draw()}};
  const cmp=composer({max:400,ph:T('اكتب وش تبي تسوي'),send,blank:()=>pic?T('شوف الصورة وساعدني'):'',attach:()=>pickPhoto(d=>{setPic(d.d);cmp.a.focus()},{side:1000,max:230000}),attachLabel:T('أرفق صورة')});C.append(tray,cmp);
  const draw=()=>{clear(ms);if(!L_.length)ms.append(h('div.empty',{style:'margin:auto'},h('div.botbig',botAv(120)),h('b',T('وش تبي تسوي؟')),h('span',T('اكتبها بكلامك العادي، ولو تبي أرفق صورة للشاشة. أعلمك من وين وأفتحه لك.')),h('div.chips',{style:'justify-content:center;margin-top:10px'},ASKQ.map(q=>h('button.ch',{onclick:()=>send(T(q)).catch(oops)},T(q))))));
    L_.forEach(x=>{ms.append(h('div.m.me.a.e',h('div.cl',h('div.bb',{dir:'auto'},x.img?h('img.askp',{src:x.img,alt:T('صورة')}):null,x.q))));
      const rows=x.a?(x.o||[]).map(featRow).filter(Boolean).slice(0,8):[];
      ms.append(h('div.m.a.e.bot',h('button',{'aria-label':botName(),onclick:()=>open_('bot')},botAv(36)),h('div.cl',x.a?h('div.bb.bub.bub-ai',{dir:'auto'},h('div.at',aiText(x.a))):dots3(),rows.length?h('div.list.askr',rows):null,x.a&&!x.ai&&aiUrl()?h('small.dim',T('جواب جاهز من دليل التطبيق')):null)))});
    if(L_.length)ms.append(h('p.note.c',{style:'margin:10px 16px 4px'},aiUrl()?T('سويفت ذكاء اصطناعي وممكن يغلط. سؤالك وصورتك يروحون للسيرفر حتى يجاوبك وما ينحفظون، فلا ترسل شي خاص.'):T('الأجوبة من دليل التطبيق اللي بجوالك.')));
    ms.scrollTop=1e8};
  return {show(f){document.body.classList.add('lift');ASK.draw=draw;draw();if(f&&arg&&arg.q){const q=arg.q;arg=null;send(q).catch(oops)}else if(f)botSync().catch(()=>{})},hide(){document.body.classList.remove('lift');ASK.draw=null},wake:draw}}};
const dots3=()=>h('div.bb.bub.bub-ai.typ',{role:'status','aria-label':T('يكتب...')},h('i'),h('i'),h('i'));
/* مدخل «اسأل» بأي صفحة */
const askRow=()=>row({i:botAv(46),t:T('اسأل سويفت'),s:T('ما تعرف كيف تسوي شي؟ اكتبه ويعلّمك'),go:()=>open_('ask')});
