/* ===== المجتمع ===== */
const vf=()=>{const t=document.createElement('template');t.innerHTML='<svg class="vf" viewBox="0 0 24 24" aria-hidden="true"><path fill="#3da9ff" d="M12 1.500l2.700 2.100 3.400-.3 1.200 3.200 3 1.700-.7 3.300.7 3.400-3 1.700-1.200 3.200-3.400-.3L12 21.500l-2.700-2-3.400.3-1.200-3.200-3-1.700.7-3.400-.7-3.300 3-1.700 1.200-3.200 3.400.3z"/><path d="m7.800 11.700 2.900 2.900 5.500-5.700" fill="none" stroke="#fff" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"/></svg>'.replace(/(\.\d)00/g,'$1');return t.content.firstChild};
const crown=()=>{const s=ic('crown','crw');s.style.cssText='width:15px;height:15px';return s};
const isDev=u=>!!u&&u===OWN;
/* الاسم مع لونه وعلاماته */
const who=(p,u)=>isBot(u)?[h('span.nc-ai',{dir:'auto'},botName()),aiBadge()]:[h('span',{cls:isDev(u)?'nc-dev':nameCls(p),dir:'auto'},isDev(u)?MN[0]:p&&(p.n||p.u)||T('مستخدم')),isDev(u)?crown():p&&p.k?vf():null];
const face=(p,u,s,o)=>isBot(u)?botAv(s):avatar(isDev(u)?'owner':p,s,o);
/* الخطوة الناقصة قبل ما يدخل المجتمع. ترجع null لو كلشي جاهز */
function gate(m,again){const box=(i,t,s,...b)=>{clear(m).append(m.classList.contains('chat')?h('header.tb',{style:'border:0'},h('button.kc',{'aria-label':T('رجوع'),onclick:()=>goBack()},ic('back','fl'))):null,h('div.empty',{style:'padding-top:12vh'},ki(i,'r'),h('b',t),h('span',s),h('div',{style:'width:100%;max-width:330px;margin-top:12px'},...b)))};
  if(!LIVE)return box('nowifi',T('المجتمع مو مربوط بهذي النسخة'),T('حمّل النسخة الرسمية من الموقع'),btn(T('افتح الموقع'),()=>App.open(MAKER.site)));
  if(!ME)return box('people',T('ادخل وسولف مع الناس'),T('حساب واحد يكفي للشات العام والمتصدرين ومراسلة المطوّر.'),btn(T('دخول أو حساب جديد'),()=>open_('auth')));
  if(!ME.u)return box('user',T('باقي اسمك'),T('اختر الاسم اللي يشوفه الناس'),btn(T('اختر اسمك'),()=>open_('name')));
  if(RV===0)return box('clock',T('الشات العام يفتح قريب'),T('باقي خطوة على المطوّر حتى يشتغل عند الكل.'),h('button.lk.q',{onclick:rulesSheet},T('أنا المطوّر')));
  return true}
const RULES='/*RULES*/';
function rulesSheet(upd){sheet(h('h2',upd===1?T('حدّث قواعد Firebase'):T('افتح المجتمع للناس')),h('p.lead',upd===1?T('فيه ميزات جديدة تحتاج القواعد الجديدة. نفس الخطوات القديمة:'):T('خطوة وحدة تسويها مرة وحدة بس.')),h('div.how',h('div',h('span',T('اضغط «نسخ القواعد»'))),h('div',h('span',T('اضغط «افتح Firebase» وادخل بحسابك'))),h('div',h('span',T('امسح كل اللي مكتوب بالصفحة، والصق، ثم اضغط Publish')))),btn(T('نسخ القواعد'),()=>copy(RULES,T('انتسخت القواعد')),'','copy'),btn(T('افتح Firebase'),()=>App.open('https://console.firebase.google.com/project/swifttype-bd50e/database/swifttype-bd50e-default-rtdb/rules'),'s','share'),h('button.lk',{onclick:async()=>{RV=null;shut();S.del('qsent');try{await probe();await sync()}catch(e){oops(e)}const e=now();if(e.show)e.show();toast(upd===1?(RQ===1&&RM!==0||RM===1?T('تم، القواعد الجديدة شغالة'):T('لسه القواعد القديمة. تأكد إنك ضغطت Publish')):RV?T('اشتغل! المجتمع مفتوح'):T('لسه القواعد القديمة. تأكد إنك ضغطت Publish'));if(RV&&!isOwner())ownerSheet()}},T('خلصت، افحصها')))}
/* بعد ما ينفتح المجتمع: لو خيال داخل بحساب غير حساب المالك، ينقل التاج له من نفس المكان */
function ownerSheet(){sheet(h('h2',T('تخلي هذا الحساب هو المالك؟')),h('p.lead',T('المالك الحين حساب ثاني. لو تبي التاج والرد على الناس يكونون بهذا الحساب:')),h('div.how',[T('اضغط «نسخ معرّفي»'),T('اضغط «افتح Firebase»، وبعدها اضغط على الكلام اللي جنب owner'),T('امسحه والصق معرّفك، ثم اضغط Enter')].map(x=>h('div',h('span',x)))),btn(T('نسخ معرّفي'),()=>copy(ME.uid,T('انتسخ معرّفك')),'','copy'),btn(T('افتح Firebase'),()=>App.open('https://console.firebase.google.com/project/swifttype-bd50e/database/swifttype-bd50e-default-rtdb/data/~2Fowner'),'s','share'),h('div.two.mid',h('button.lk',{onclick:async()=>{RV=null;try{await probe()}catch(e){return oops(e)}if(!isOwner())return toast(T('لسه المالك حساب ثاني. تأكد إنك لصقت المعرّف وضغطت Enter'),4500);shut();toast(T('صرت المالك!'));if(ME.pub)A.join().catch(()=>{});const e=now();if(e.show)e.show()}},T('خلصت، افحصها')),h('button.lk.q',{onclick:shut},T('لا، خله مثل ما هو'))))}

/* ===== الحضور ===== */
let OFF=0,seenT=0;const srv=()=>Date.now()+OFF;
async function hello(){if(!ME||!ME.u||!RV||Date.now()-seenT<9e4)return;seenT=Date.now();try{const t=await db('PUT','/o/'+ME.uid,NOWTS);if(typeof t==='number')OFF=t-Date.now()}catch(e){}}
const online=async()=>{const o=await db('GET','/o',undefined,'&orderBy=%22%24value%22&startAt='+(srv()-3*6e4));return Object.keys(o||{}).length};

/* ===== عدّ المستخدمين =====
   كل جوال ينعدّ مرة بهوية مجهولة (بدون اسم ولا أي معلومة)، ويجدد «موجود» وهو فاتح التطبيق. الكيبورد نفسه ما يتصل. */
let DVT=null,beatT=0;
async function dvTok(){const v=S.json('dv',null);
  if(DVT&&v&&v.uid===DVT.uid&&DVT.e>Date.now())return DVT;
  if(v&&v.r)try{const r=await http('POST',STK,{grant_type:'refresh_token',refresh_token:v.r});return DVT={uid:v.uid,t:r.id_token,e:Date.now()+50*6e4}}catch(e){if(!/TOKEN_EXPIRED|USER_NOT_FOUND|INVALID_REFRESH_TOKEN|USER_DISABLED/.test(e.code||''))throw e}
  const r=await auth('signUp',{returnSecureToken:true});S.put('dv',{uid:r.localId,r:r.refreshToken});return DVT={uid:r.localId,t:r.idToken,e:Date.now()+50*6e4}}
async function beat(){
  if(!LIVE||document.hidden||Date.now()-beatT<55e3)return;beatT=Date.now();
  if(S.on('live'))await hello();else if((S.json('dv',null)||{}).made)return; /* طافيها: انعدّ مرة وخلاص */
  if(Date.now()-+S.get('dvOff',0)<6*36e5)return;
  try{const k=await dvTok(),u=DBU+'/d/'+k.uid+'.json?auth='+encodeURIComponent(k.t)+DBQ,b={s:NOWTS,v:VER},made=(S.json('dv',null)||{}).made;
    const add=()=>http('PUT',u,{...b,c:NOWTS}),upd=()=>http('PATCH',u,b);
    try{await(made?upd():add())}catch(e){if(!denied(e))throw e;await(made?add():upd())}
    if(!made)S.put('dv',{...S.json('dv',{}),made:1})
  }catch(e){if(/ADMIN_ONLY|OPERATION_NOT_ALLOWED/.test(e.code||''))S.set('dvOff',Date.now())}}

/* للمالك بس: كم مستخدم، ومين متصل */
const DLS='https://api.github.com/repos/karrar618/keyboard/releases?per_page=100';
async function crowd(){await beat(); /* حتى ينعدّ جوال المالك نفسه بالأرقام */
  const d0=new Date();d0.setHours(0,0,0,0);const day=d0.getTime()+OFF,near=srv()-3*6e4,from=x=>Math.round(x);
  const [all,rec,o,acc,dl]=await Promise.all([db('GET','/d',undefined,'&shallow=true'),db('GET','/d',undefined,'&orderBy=%22s%22&startAt='+from(Math.min(day,near))),
    db('GET','/o',undefined,'&orderBy=%22%24value%22&startAt='+from(near)),db('GET','/p',undefined,'&shallow=true'),
    http('GET',DLS).then(l=>l.reduce((a,r)=>a+(r.assets||[]).reduce((b,x)=>b+(/\.apk$/.test(x.name)?x.download_count:0),0),0)).catch(()=>null)]);
  const R=Object.values(rec||{}),ids=Object.keys(o||{}),on=Math.max(ids.length,R.filter(x=>x.s>=near).length),
    D={total:Math.max(Object.keys(all||{}).length,on),today:Math.max(R.filter(x=>x.s>=day).length,on),online:on,guests:on-ids.length,ids,accounts:Object.keys(acc||{}).filter(u=>!isBot(u)).length,dl};
  S.put('crowdN',{t:D.total,o:D.online});return D}
const PN={}; /* أسماء اللي ما عندهم صفحة عامة: المالك يقرأها من حسابهم */
PAGE.crowd={sub:1,t:'المستخدمين',r(m){const box=h('div');m.append(box);let iv=0,run=0;
  const P=u=>PRF[u]||PN[u]||(u===ME.uid?mine():{}),sq=(n,t)=>h('div',h('b',num(n)),T(t));
  const anon=()=>h('div.card',{style:'padding:14px;margin-bottom:10px'},h('b',T('حتى ينعدّ الزوار: شغّل «الدخول المجهول»')),h('div.how',[T('اضغط «افتح Firebase» وادخل بحسابك'),T('اضغط Add new provider ثم Anonymous'),T('فعّل Enable واضغط Save')].map(x=>h('div',h('span',x)))),
    btn(T('افتح Firebase'),()=>App.open('https://console.firebase.google.com/project/swifttype-bd50e/authentication/providers'),'s','share'),h('button.lk',{onclick:()=>{S.del('dvOff');beatT=0;beat().then(load)}},T('خلصت، افحصها')));
  const draw=D=>{const y=h('div.list'),names=()=>clear(y).append(...D.ids.map(u=>h('button.lb',{onclick:()=>open_('user',u)},face(P(u),u,42),h('span.tx',{style:'display:flex;align-items:center;gap:4px'},...who(P(u),u)))));
    clear(box).append(...[S.get('dvOff',null)?anon():null,h('div.sts',sq(D.online,'متصلين هسة'),sq(D.today,'دخلوا اليوم'),sq(D.total,'كل المستخدمين')),
      h('h2',T('المتصلين هسة')),D.ids.length?y:null,D.guests?h('p.note',T('زوار بدون حساب: {n}',{n:num(D.guests)})):null,D.online?null:h('p.note',T('ما فيه أحد متصل هسة')),
      h('h2',T('أرقام ثانية')),list(row({i:'user',t:T('الحسابات المسجلة'),s:T('اضغط تشوفهم كلهم'),v:String(num(D.accounts)),go:()=>open_('accounts')}),D.dl===null?null:row({i:'load',t:T('مرات تحميل التطبيق'),s:T('من صفحة التحميل، وتشمل التحديثات'),v:String(num(D.dl))})),
      h('p.note',T('«كل المستخدمين» تنحسب من اللي حدّثوا لنسخة 3.1 وفتحوا التطبيق. «متصل» يعني فاتح التطبيق بآخر 3 دقايق.'))].filter(Boolean));
    names();D.ids.forEach(u=>{if(!PRF[u]&&!PN[u])profile(u).then(p=>p||db('GET','/p/'+u).then(x=>{if(x)PN[u]=x})).then(()=>{if(y.isConnected)names()}).catch(()=>{})})};
  const load=async()=>{const my=++run;try{const D=await crowd();if(my===run)draw(D)}catch(e){if(my!==run)return;
    if(denied(e))return clear(box).append(empty('shield',T('قواعد Firebase تحتاج تحديث'),T('اضغط هنا، دقيقة وحدة'),btn(T('حدّث القواعد'),()=>rulesSheet(1))));
    clear(box).append(empty('nowifi',why(e),'',btn(T('جرّب مرة ثانية'),load,'s')))}};
  const stop=()=>{clearInterval(iv);run++},start=()=>{clearInterval(iv);box.firstChild||box.append(h('div.sk',{style:'height:80px'}),h('div.sk',{style:'height:180px;margin-top:10px'}));load();iv=setInterval(()=>{if(!document.hidden)load()},30e3)};
  return {show:start,hide:stop,sleep:stop,wake:start,kill:stop}}};

PAGE.social={r(m){const box=h('div');m.append(h('div.hd',h('h1',T('المجتمع')),cap('people',52)),box);let g=null,on=0,un=0,rp=0;const last=h('div.ls'),onl=h('span.onl',{hidden:true});
  const lines=v=>{const mu=S.json('mute',{})||{},l=Object.values(v||{}).filter(x=>x&&x.t&&!own(mu,x.u)).sort((a,b)=>a.t-b.t).slice(-3);clear(last);if(!l.length)last.append(h('small.dim',T('ما فيه رسائل للحين. كن أول واحد يسلّم!')));l.forEach(x=>{const p=PRF[x.u]||{n:x.n};last.append(h('div.ln',face(p,x.u,28),h('span',h('b',{cls:isDev(x.u)?'red':''},h('bdi',isDev(x.u)?MN[0]:x.n),':'),h('bdi',readLook(x.x)?T('شارك سمة كيبورد'):x.x))))})};
  const draw=()=>{clear(box);const ok=LIVE&&ME&&ME.u&&RV;
    const pub=h('div.pub',h('div',{style:'display:flex;align-items:center;gap:12px'},h('h2',{style:'flex:1'},T('الشات العام')),onl),h('small',{style:'color:#d9c3cc'},T('كل الناس بمكان واحد. اضغط على أي شخص وتشوف صفحته.')),ok?last:null,h('div',{style:ok?null:'height:14px'}),btn(T('ادخل الشات'),()=>open_('chat'),'','people'));
    const dev=h('div.dev',{style:'margin-top:12px;display:block'},h('button',{style:'display:flex;align-items:center;gap:28px;text-align:start;width:100%;padding:8px 8px 16px',onclick:()=>open_('maker')},avatar('owner',66,{still:false}),h('span.tx',h('b',MN[0]),h('small',T('مؤسس SwiftType. عندك مشكلة أو فكرة؟ يقرأ ويرد عليك.'))),ic('go','fl')),h('div.two',btn(isOwner()?T('رسائل الناس'):T('راسله'),()=>open_(isOwner()?'inbox':'talk'),'s','talk'),btn(T('بطاقته'),()=>open_('maker'),'s','crown')));
    if(un)dev.querySelector('.two .btn').append(h('b.dot',{style:'position:static;margin-inline-start:2px'},un===true?'1':un));
    box.append(pub,dev,h('div',{style:'height:12px'}),list(row({i:'cup',c:'g',t:T('المتصدرين'),s:T('أسرع الناس كتابة'),go:()=>open_('top')}),isOwner()&&RV?[row({i:'people',c:'g',t:T('المستخدمين'),s:T('كم واحد، ومين متصل هسة'),go:()=>open_('crowd')}),row({i:'flag',t:T('البلاغات'),s:T('رسائل بلّغ عنها الناس'),v:rp?String(rp):'',go:()=>open_('reports')}),row({i:'tune',t:T('إدارة الشات'),s:T('قفل، تثبيت، محظورين'),go:()=>open_('modset')})]:null,row({i:'shield',t:T('قواعد الشات'),s:T('عشان يبقى مكان حلو للكل'),go:chatRules})))};
  const begin_=async()=>{draw();if(!LIVE||!ME||!ME.u)return;try{await probe()}catch(e){return}if(now()!==me_)return;draw();if(!RV)return;hello();if(!g)g=live('/g','&orderBy=%22t%22&limitToLast=4',v=>lines(v),()=>{});online().then(n=>{on=n;onl.hidden=n<2;onl.textContent=T('{n} موجودين',{n})}).catch(()=>{});
    unread().then(n=>{dotOn('social',n);if(n!==un){un=n;draw();lines(g&&g.st.v)}}).catch(()=>{});if(isOwner())db('GET','/r',undefined,'&shallow=true').then(r=>{const n=Object.keys(r||{}).length;if(n!==rp){rp=n;draw();lines(g&&g.st.v)}}).catch(()=>{})};
  let me_=null;const stop=()=>{if(g){g.stop();g=null}};return {show(){me_=now();begin_()},hide:stop,sleep:stop,wake(){begin_()}}}};
const chatRules=()=>sheet(h('h2',T('قواعد الشات')),h('div.how',[T('احترم الكل، وبدون سب أو كلام يجرح.'),T('لا تعطي أحد رقمك أو عنوانك أو كلمة سرك، حتى لو قال إنه المطوّر.'),T('لا ترسل روابط غش أو صور مو لائقة. التكرار والإزعاج يوقّف حسابك.'),T('أدمن الشات يسكّت السب والتكرار 10 دقايق تلقائياً.'),T('شفت شي غلط؟ اضغط مطوّل على الرسالة واختر «بلاغ».')].map(t=>h('div',h('span',t)))),btn(T('تمام'),()=>shut(),'s'));

/* ===== فقاعات الرسائل: مشتركة بين الشات العام والخاص ===== */
const LINK=/https?:|www\.|\b[\w-]+\.(com|net|org|me|gg|io|tr|sa|iq|xyz|link|app|co)\b/i;
function bubble(x){const l=readLook(x);if(!l)return null;return h('div.lkc',h('small',T('شكل كيبورد')),miniKb(l.theme),btn(T('جرّبها'),e=>{e.stopPropagation();tryLook(l)},'sm w'))}
/* ضغط مطوّل، ضغطتين، سحب للرد */
function touchy(e,o){let t=0,x=0,y=0,last=0,mv=0,on=false;e.style.touchAction='pan-y';
  e.addEventListener('pointerdown',v=>{x=v.clientX;y=v.clientY;mv=0;on=true;e.classList.add('hold');t=setTimeout(()=>{if(!on)return;on=false;e.classList.remove('hold');if(navigator.vibrate)navigator.vibrate(18);o.hold()},380)});
  const off=()=>{clearTimeout(t);on=false;e.classList.remove('hold');if(mv){e.style.transition='transform .15s';e.style.transform='';setTimeout(()=>e.style.transition='',160)}};
  e.addEventListener('pointermove',v=>{if(!on&&!mv)return;const dx=v.clientX-x,dy=v.clientY-y;if(Math.hypot(dx,dy)>9){clearTimeout(t);e.classList.remove('hold')}if(o.reply&&Math.abs(dx)>14&&Math.abs(dx)>Math.abs(dy)*1.6){mv=dx;e.style.transform=`translateX(${clamp(dx*.6,-58,58)}px)`}});
  e.addEventListener('pointerup',()=>{const was=on,d=mv;off();if(Math.abs(d)>62){mv=0;if(o.reply)o.reply();return}mv=0;if(!was)return;const n=Date.now();if(n-last<330){last=0;if(o.two)o.two()}else last=n});
  e.addEventListener('pointercancel',()=>{off();mv=0});e.addEventListener('contextmenu',v=>v.preventDefault())}
function composer(o){let sentAt=0; /* زر المايك ياخذ مكان الإرسال، فنفس اللمسة ما تحسب عليه */
  const a=h('textarea',{rows:1,placeholder:o.ph||T('اكتب رسالة'),'aria-label':T('رسالتك'),maxlength:o.max||500,dir:'auto'}),s=h('button.kc.snd',{'aria-label':T('إرسال'),html:svg('fly')}),rep=h('div.rep',{hidden:true}),mc=o.mic?h('button.kc.recb',{'aria-label':T('رسالة صوتية'),html:svg('mic'),onclick:()=>{if(Date.now()-sentAt>800)o.mic(w)}}):null,w=h('div.cmp',rep,h('div.bx',o.attach?h('button.kc.att',{'aria-label':o.attachLabel||T('أرفق صورة'),html:svg(o.attachIcon||'img'),onclick:()=>o.attach(w)}):null,a,mc,s));let to=null;
  const size=()=>{a.style.height='auto';a.style.height=Math.min(124,a.scrollHeight)+'px';const on=!!(a.value.trim()||o.blank&&o.blank());s.classList.toggle('on',on);if(mc){mc.hidden=on;s.hidden=!on}};a.oninput=size;if(mc)s.hidden=true;
  const setTo=r=>{to=r;clear(rep);rep.hidden=!r;if(r)rep.append(h('div',h('b.red',r.n),h('span',{dir:'auto'},r.x)),h('button.act',{'aria-label':T('إلغاء'),html:svg('x'),onclick:()=>setTo(null)}));if(r)a.focus()};
  s.onpointerdown=e=>e.preventDefault();quick(s,async()=>{const x=a.value.trim()||o.blank&&o.blank();if(!x)return a.focus();const r=to;sentAt=Date.now();snd('send');a.value='';size();setTo(null);try{await o.send(x,r)}catch(e){if(!a.value){a.value=x;size()}if(r)setTo(r);oops(e)}});
  w.put=t=>{a.value=t;size()};w.size=size;w.take=()=>{const r=to;setTo(null);return r};w.reply=setTo;w.a=a;return w}
const near=e=>e.scrollHeight-e.scrollTop-e.clientHeight<110;

/* ===== الشات العام ===== */
const HR=['❤️','😂','🔥','👍','😮','😢'];
PAGE.chat={sub:1,bare:1,r(m,arg){let botB;
  const C=h('div.chat'),sub=h('small.dim',T('كل الناس بمكان واحد')),tb=h('header.tb',h('button.kc',{'aria-label':T('رجوع'),onclick:()=>goBack()},ic('back','fl')),h('span.tx',h('b',T('الشات العام')),sub),botB=h('button.botb',{hidden:true,'aria-label':T('سويفت'),onclick:()=>open_('bot')}),h('button.kc',{'aria-label':T('خيارات'),html:svg('more'),onclick:()=>opts()})),pin=h('div'),ms=h('div.msgs'),nw=h('button.ch.on.newm',{hidden:true,onclick:()=>{ms.scrollTop=1e8;nw.hidden=true}},ic('dn'),T('رسائل جديدة')),foot=h('div');
  C.append(tb,pin,ms,nw,foot);m.append(C);document.body.classList.add('lift');
  const M=new Map();let g=null,iv=0,oldest=false,loading=false,first=true,rq=0,want=null,PIN=null,typing=0;
  /* نادى سويفت؟ نخبر الخادم، ولين يوصل رده تطلع علامة «يكتب» */
  const toBot=async k=>{const u=BOT&&BOT.on&&aiUrl();if(!u||!forBot(M.get(k),Object.fromEntries(M),BOT.u,botName()))return;const my=typing=Date.now();draw(true);const end=()=>{if(typing===my){typing=0;draw()}};setTimeout(end,45000);
    try{const r=await aiCall('/chat',{k});if(r&&(r.no==='day'||r.no==='user'))toast(r.no==='day'?T('{n} تعب اليوم، يرجع بكرة',{n:botName()}):T('سولفت معه كثير اليوم، كمّلوا بكرة'),3600)}catch(e){}end()};
  const post=async(x,r,ex,data)=>{if(mutedLeft()){foot_();throw err('MUTED')}try{await guard(ex&&ex.k&&ex.k!=='i'?ex.k:x,!ex||ex.k==='i',data&&data.slice(-80))}catch(e){foot_();throw e}if(!ME.pub)await A.join();const k=mid(),b={u:ME.uid,n:isOwner()?MAKER.n:ME.n||ME.u,x,v:ME.pubv||0,t:NOWTS,...(r?{r:r.k,rn:cut(r.n,24),rx:cut(r.x,80)}:{}),...ex},up={['g/'+k]:b,['gl/'+ME.uid]:NOWTS,['gk/'+ME.uid]:k};
    if(data){const c=await db('GET','/gc/'+ME.uid).catch(e=>{throw denied(e)?err('OLDRULES'):e})||{},day=Math.max(Math.floor(srvNow()/864e5),c.d||0),n=c.d===day?c.n+1:1;if(n>30)throw err('GMAX');up['gm/'+k]=data;up['gc/'+ME.uid]={d:day,n,t:NOWTS,id:k};MEDIA.set('g:'+k,Promise.resolve(data))}
    M.set(k,{...b,t:srv(),pend:1});draw(true);try{await db('PATCH','/',up,data?'&print=silent':'',data?90000:0)}catch(e){HIST.pop();M.delete(k);draw();if(denied(e)){CFG=await db('GET','/cfg').catch(()=>CFG)||{};const bn=await db('GET','/b/'+ME.uid).catch(()=>null);await loadMuted();foot_();throw err(bn?'BANNED':mutedLeft()?'MUTED':CFG.lock&&!isOwner()?'LOCKED':CFG.strict&&!trusted()?'STRICT':data&&!mediaAllowed()?'MEDIAVER':ex?'NOSEND':'SLOW')}throw e}
    const p=M.get(k);if(p&&p.pend){delete p.pend;draw()}if(data)idbPut(k,data);toBot(k);setTimeout(welcome,1700);bump('m','mt');ecoHook.forEach(f=>f())};
  const attach=w=>attachSheet((id,t)=>post(t,w.take(),{k:'s:'+id}).catch(oops),()=>{if(!mediaAllowed())return mediaGate();pickPhoto(md=>mediaSheet(md,cap=>post(cap||'📷',w.take(),{k:'i',d:+md.r.toFixed(3)},md.d)),{side:900,max:220000})});
  const cmp=composer({send:(x,r)=>post(x,r),attach,attachIcon:'plus',attachLabel:T('ملصقات وصور'),mic:w=>voiceRec(w,(d,sec)=>post('🎤',w.take(),{k:'a',d:sec},d))});
  const foot_=()=>{clear(foot);if(mutedLeft())return foot.append(mutedBar(foot_));if(CFG.lock&&!isOwner())return foot.append(h('p.lead.c',{style:'padding:14px'},T('المطوّر قفل الكلام شوي، تقدر تقرأ بس.')));if(CFG.strict&&!trusted())return foot.append(h('div',{style:'padding:12px 16px calc(var(--sab) + 14px)'},btn(T('أكّد إيميلك حتى تتكلم'),()=>open_('verify'),'s','mail')));foot.append(cmp)};
  const draw=(end)=>{if(end)want=true;if(!rq)rq=requestAnimationFrame(()=>{rq=0;paint()})};
  const paint=()=>{const mu=S.json('mute',{})||{},L_=[...M].filter(([,x])=>x&&x.t&&x.x!==undefined&&!own(mu,x.u)).sort((a,b)=>a[1].t-b[1].t),bot=want||first||near(ms),h0=ms.scrollHeight-ms.scrollTop;if(SEE)ms.querySelectorAll('.mdb').forEach(e=>SEE.unobserve(e));clear(ms);
    if(!L_.length&&!first)ms.append(h('div.empty',{style:'margin:auto'},ki('people','r'),h('b',T('الشات فاضي')),h('span',T('كن أول واحد يسلّم على الناس'))));
    let day='',prev=null;L_.forEach(([k,x],i)=>{const d=dstr(x.t);if(d!==day){ms.append(h('div.day',dayName(x.t)));day=d;prev=null}const nx=L_[i+1]&&L_[i+1][1],a=!prev||prev.u!==x.u||x.t-prev.t>3e5||!!x.r,e=!nx||nx.u!==x.u||nx.t-x.t>3e5||!!nx.r||dstr(nx.t)!==d;ms.append(one(k,x,a,e));prev=x});
    if(typing&&![...M.values()].some(x=>isBot(x.u)&&x.t>typing-3000+OFF))ms.append(h('div.m.a.e.bot',h('span.fc_',botAv(36)),h('div.cl',dots3())));
    if(bot){ms.scrollTop=1e8;nw.hidden=true}else ms.scrollTop=ms.scrollHeight-h0;want=null};
  const prof=x=>{const p=PRF[x.u];if((!p||(p.v||0)<(x.v||0))&&!isDev(x.u)&&!x._a){x._a=1;profile(x.u,x.v).then(r=>{if(r)draw()}).catch(()=>{})}return p||{n:x.n}};
  const one=(k,x,a,e)=>{if(x.k==='hi'){const s=h('div.m.sys',{'data-k':k},sysMsg(x));if(!x.pend&&isOwner())touchy(s,{hold:()=>menu(k,x),two:()=>{},reply:()=>{}});return s}const mine_=x.u===ME.uid,p=mine_?mine():prof(x),r=h('div.m',{'data-k':k,cls:(mine_?'me ':'')+(isDev(x.u)?'ow ':'')+(isBot(x.u)?'bot ':'')+(a?'a ':'')+(e?'e ':'')+(x.pend?'pend':'')}),cl=h('div.cl'),kind=x.k||'',stk=kind.startsWith('s:')?stkSvg(kind.slice(2)):'',lk=!kind&&bubble(x.x),q=x.r?h('span.q',{dir:'auto',onclick:()=>jump(x.r)},h('b',x.rn||''),h('bdi.qx',x.rx||'')):null,b=stk?h('div.bb.stk',q,h('span',{html:stk,role:'img','aria-label':T('ملصق: {x}',{x:x.x})})):kind==='i'?h('div.bb.md',q,photoBubble(k,x)):kind==='a'?h('div.bb.au',q,voiceBubble(k,x)):h('div.bb',{dir:'auto'},q,lk||linkify(String(x.x)));
    if(isBot(x.u))b.classList.add('bub','bub-ai');else if(!stk&&bubCls(p))b.classList.add('bub',bubCls(p));if(!mine_)r.append(e?h('button',{'aria-label':x.n,onclick:()=>open_('user',x.u)},face(p,x.u,36)):h('span.sp'));
    if(a&&(!mine_||isDev(x.u)))cl.append(h('button.nm',{onclick:()=>open_('user',x.u)},...(isDev(x.u)?[h('span.nc-dev',{dir:'auto'},MN[0]),h('i.ownr',ic('crown'),T('المالك'))]:who({...p,n:p.n||x.n},x.u)),h('small.dim',{dir:UIS[UI][1],style:'font-weight:400;margin-left:4px'},hm(x.t))));
    cl.append(b);if(x.h){const c={};for(const u in x.h)c[x.h[u]]=(c[x.h[u]]||0)+1;const m_=x.h[ME.uid];cl.append(h('div.rx',Object.keys(c).filter(q=>HR.includes(q)).map(q=>h('button',{cls:q===m_?'on':'',onclick:()=>react(k,x,q)},q,c[q]>1?h('span',c[q]):null))))}
    if(!x.pend)touchy(b,{hold:()=>menu(k,x),two:()=>react(k,x,'❤️',true),reply:()=>cmp.reply({k,n:x.n,x:msgLabel(x)})});r.append(cl);return r};
  const jump=k=>{const e=ms.querySelector(`[data-k="${CSS.escape(k)}"]`);if(!e)return toast(T('الرسالة قديمة'));e.scrollIntoView({block:'center',behavior:calm?'auto':'smooth'});e.classList.add('flash');setTimeout(()=>e.classList.remove('flash'),1300)};
  const react=(k,x,q,only)=>{const was=x.h&&x.h[ME.uid];if(only&&was===q)return;const v=was===q?null:q;x.h={...x.h};if(v)x.h[ME.uid]=v;else delete x.h[ME.uid];draw();(async()=>{if(!ME.pub)await A.join();await db(v?'PUT':'DELETE','/g/'+k+'/h/'+ME.uid,v||undefined)})().catch(e=>{if(was)x.h[ME.uid]=was;else delete x.h[ME.uid];draw();oops(e)})};
  const menu=(k,x)=>{const mine_=x.u===ME.uid,A_=(i,t,f,red)=>row({i,c:red?'r':'',t,arrow:false,go:()=>{shut();f()}});sheet(h('div.emr',HR.map(q=>h('button',{cls:x.h&&x.h[ME.uid]===q?'on':'',onclick:()=>{shut();react(k,x,q)}},q))),
    list(A_('reply',T('رد'),()=>cmp.reply({k,n:x.n,x:msgLabel(x)})),x.k?null:A_('copy',T('نسخ النص'),()=>copy(x.x)),mine_?null:A_('user',T('صفحته'),()=>open_('user',x.u)),mine_||isDev(x.u)||isBot(x.u)&&isOwner()?null:A_('mute',T('كتم هذا الشخص'),()=>mute(x.u,x.n)),isOwner()&&!mine_&&!isBot(x.u)?A_('lock',T('أسكته عن الكلام'),()=>silence(x.u,x.n),1):null,mine_||isOwner()||isDev(x.u)?null:A_('flag',T('بلاغ'),()=>report(k,x),1),
      isOwner()?A_('pin',T('ثبّتها فوق'),()=>db('PUT','/gp',{x:cut(x.x,200),n:x.n,t:NOWTS}).then(loadPin).catch(oops)):null,isOwner()||mine_?A_('trash',T('حذف الرسالة'),()=>{M.delete(k);draw();delMsg(k,x).catch(e=>{M.set(k,x);draw();oops(e)})},1):null,isOwner()&&!mine_&&!isBot(x.u)?A_('ban',T('حظر من المجتمع'),()=>ban(x.u,x.n),1):null))};
  const loadPin=async()=>{PIN=await db('GET','/gp').catch(()=>null);clear(pin);if(PIN&&PIN.x&&S.get('pinx','')!==String(PIN.t))pin.append(h('div.pinb',ic('pin'),h('span',{dir:'auto'},PIN.x),h('button',{'aria-label':isOwner()?T('إلغاء التثبيت'):T('إخفاء'),html:svg('x'),onclick:()=>{if(isOwner())db('DELETE','/gp').then(loadPin).catch(oops);else{S.set('pinx',PIN.t);clear(pin)}}})))};
  const opts=()=>{const mu=S.json('mute',{})||{};sheet(list(row({i:'shield',t:T('قواعد الشات'),go:()=>chatRules()}),row({i:'theme',t:T('شارك شكل كيبوردك'),go:()=>{shut();cmp.put(lookCode());cmp.a.focus()}}),row({i:'mute',t:T('المكتومين'),v:String(Object.keys(mu).length),go:()=>{shut();open_('muted')}}),isOwner()?row({i:'lock',t:T('الممنوعين من الكلام'),go:()=>{shut();open_('silenced')}}):null,isOwner()?row({i:'tune',t:T('إدارة الشات'),go:()=>{shut();open_('modset')}}):null))};
  /* رسائل أقدم لما تسحب لفوق */
  const more=async()=>{if(loading||oldest||first||!M.size)return;loading=true;const t=Math.min(...[...M.values()].map(x=>x.t||1e15));try{const o=await db('GET','/g',undefined,'&orderBy=%22t%22&endAt='+(t-1)+'&limitToLast=40')||{};const n=Object.keys(o).length;if(n<40)oldest=true;for(const k in o)if(!M.has(k))M.set(k,o[k]);if(n){const y=ms.scrollHeight-ms.scrollTop;paint();ms.scrollTop=ms.scrollHeight-y}}catch(e){}loading=false};
  ms.addEventListener('scroll',()=>{if(ms.scrollTop<160)more();if(near(ms))nw.hidden=true},{passive:true});
  const on=(v,k,x)=>{if(!k){const keep_=[...M].filter(([,q])=>q.pend);const lo=Math.min(...Object.values(v||{}).map(q=>q&&q.t||1e15));for(const [q,y] of [...M])if(y.t>=lo&&!(v||{})[q]&&!y.pend)M.delete(q);for(const q in v||{})M.set(q,v[q]);keep_.forEach(([q,y])=>{if(!M.has(q))M.set(q,y)})}
    else if(x===undefined||x===null){const t=[...M.values()].map(q=>q.t||0),y=M.get(k);if(y&&(M.size<60||y.t>Math.min(...t)))M.delete(k)}else{const nu=!M.has(k);M.set(k,{...x});if(nu&&x.u!==ME.uid&&!first){snd('recv');if(!near(ms))nw.hidden=false}}
    draw();first=false};
  const start=async()=>{if(!gate(C,start)){return}if(!C.contains(ms)){clear(C).append(tb,pin,ms,nw,foot)}
    if(RV===null){clear(ms).append(...[1,2,3,4,5].map(i=>h('div.sk',{style:`height:${38+i%3*18}px;width:${46+i*7}%;margin:6px 0 6px ${i%2*44}px;flex:none`})));try{await probe();CFG=CFG||{}}catch(e){clear(ms).append(h('div.empty',{style:'margin:auto'},ki('nowifi'),h('b',why(e)),btn(T('جرّب مرة ثانية'),()=>start(),'s')));return}if(!RV)return gate(C,start)}
    const hb=()=>{const on=!!(BOT&&BOT.on);botB.hidden=!on;if(on)clear(botB).append(botAv(38));cmp.a.placeholder=on?T('اكتب، أو ناد @{n}',{n:botName()}):T('اكتب رسالة')};hb();botSync().then(()=>{hb();draw()}).catch(()=>{});
    foot_();loadMuted().then(()=>{foot_();welcome()});if(arg&&arg.text){cmp.put(arg.text);if(arg.text.startsWith('@'))setTimeout(()=>{cmp.a.focus();cmp.a.setSelectionRange(1e4,1e4)},300);arg=null}loadPin();hello();if(!g)g=live('/g','&orderBy=%22t%22&limitToLast='+(lite()?30:60),on,(e,soft)=>{if(!soft||first){clear(ms).append(h('div.empty',{style:'margin:auto'},ki('nowifi'),h('b',why(e)),btn(T('جرّب مرة ثانية'),()=>{stop();start()},'s')))}});
    const c=()=>{hello();online().then(n=>sub.textContent=n>1?T('{n} موجودين الحين',{n}):T('كل الناس بمكان واحد')).catch(()=>{})};c();clearInterval(iv);iv=setInterval(c,6e4)};
  const stop=()=>{if(g){g.stop();g=null}clearInterval(iv);cancelRec();stopVoice()};
  return {show(){document.body.classList.add('lift');start()},hide(){stop();document.body.classList.remove('lift')},sleep:stop,wake(){if(!SH)start()}}}};
const mute=(u,n)=>{const m=S.json('mute',{})||{};m[u]=n||'';S.put('mute',m);toast(T('انكتم {n}، ما راح تشوف رسائله',{n:n||''}));const e=now();if(e.show)e.show()};
const report=(k,x)=>sure(T('تبلّغ عن هذي الرسالة؟'),T('المطوّر يشوفها ويقرر. الشخص ما يعرف إنك بلّغت.'),T('أرسل البلاغ'),async()=>{await db('PUT','/r/'+k+'/'+ME.uid,{u:x.u,n:x.n,x:cut(x.x,200),t:NOWTS});toast(T('وصل البلاغ، شكراً لك'))});
const ban=(u,n)=>sure(T('تحظر {n}؟',{n}),T('ما يقدر يكتب بالشات العام ولا يراسلك. تقدر تفكه بأي وقت.'),T('احظره'),async()=>{await db('PUT','/b/'+u,n||true);toast(T('انحظر'))});
Object.assign(MSG,{LOCKED:'المطوّر قفل الكلام شوي، جرّب بعدين',STRICT:'أكّد إيميلك أول حتى تتكلم هنا'});
PAGE.muted={sub:1,t:'المكتومين',r(m){const box=h('div');m.append(box);const draw=()=>{const u=S.json('mute',{})||{},l=Object.keys(u);clear(box).append(l.length?list(l.map(k=>row({i:'mute',t:u[k]||T('مستخدم'),x:btn(T('إلغاء الكتم'),()=>{delete u[k];S.put('mute',u);draw()},'sm s')}))):empty('mute',T('ما كتمت أحد'),T('اضغط مطوّل على رسالة أي شخص وتقدر تكتمه')))};draw()}};

/* ===== صفحة شخص ===== */
function profileHead(p,u,o={}){const own_=isDev(u),c=h('div.cov',{style:'background:'+coverOf(own_?'night':p.c)}),b=[];if(own_)b.push(h('span.bdg.o',ic('crown'),T('مؤسس SwiftType')));else if(p.k||p.ok)b.push(h('span.bdg.v',ic('shield'),T('حساب مؤكد')));if(p.j)b.push(h('span.bdg',ic('clock'),T('من {d}',{d:when(p.j,{month:'long',year:'numeric'})})));
  return h('div.pfh',c,own_?avatar('owner',108,{still:false}):avatar(p,108,{still:false}),h('h1',{cls:own_?'nc-dev':nameCls(p),dir:'auto'},own_?MN[0]:p.n||p.u||T('مستخدم')),p.u?h('div.un','@'+p.u):null,p.b?h('p.bio',{dir:'auto'},p.b):null,b.length?h('div.bdgs',b):null,o.x)}
PAGE.user={sub:1,t:'',r(m,u){if(isBot(u))return PAGE.bot.r(m);const box=h('div');m.append(box);let Q=null;const fol=folBar(u);const draw=(p,s)=>{const wpm=Math.max(s&&s.w||0,Q&&Q.w||0);clear(box).append(profileHead(p,u),fol,h('div.sts',h('div',h('b',Q?num(Q.n):'–'),T('كلمة كتبها')),h('div',h('b',wpm?num(wpm):'–'),T('كلمة بالدقيقة')),h('div',h('b',p.f&&!isDev(u)?T((item(p.f)||{}).n||'–'):isDev(u)?T('المؤسس'):'–'),T('الإطار'))));
    if(isOwner()&&u!==ME.uid)box.append(btn(T('أسكته عن الكلام'),()=>silence(u,(PRF[u]||{}).n),'s','lock'));if(ME&&u!==ME.uid)box.append(isDev(u)?btn(T('راسله'),()=>open_('talk'),'','talk'):list(own(S.json('mute',{})||{},u)!==undefined?row({i:'sound',t:T('إلغاء الكتم'),arrow:false,go:()=>{const q=S.json('mute',{});delete q[u];S.put('mute',q);draw(p,s)}}):row({i:'mute',t:T('كتم'),s:T('ما تشوف رسائله، وما يدري'),arrow:false,go:()=>{mute(u,p.n);draw(p,s)}}),isOwner()?row({i:'ban',c:'r',t:T('حظر من المجتمع'),arrow:false,go:()=>ban(u,p.n)}):null,isOwner()?row({i:'talk',t:T('افتح محادثته'),go:()=>open_('talk',u)}):null));
    if(isDev(u))box.append(btn(T('بطاقته'),()=>open_('maker'),'s','crown'))};
  const c=PRF[u];if(c||isDev(u))draw(c||{n:MN[0]},null);else box.append(h('div.sk',{style:'height:138px;border-radius:16px'}),h('div.sk',{style:'height:108px;width:108px;border-radius:50%;margin:-54px auto 20px;position:relative'}),h('div.sk',{style:'height:60px'}));
  const mineQ=ME&&u===ME.uid?pubStats().catch(()=>{}):Promise.resolve();
  Promise.all([profile(u,Date.now()-6e5).catch(()=>c||null),db('GET','/s/'+u).catch(()=>null),mineQ.then(()=>db('GET','/q/'+u)).catch(()=>null)]).then(([p,s,q_])=>{Q=q_&&typeof q_.n==='number'?q_:null;if(p||isDev(u))draw(p||{n:MN[0]},s);else clear(box).append(empty('user',T('ما لقيت هذا الحساب'),T('يمكن صاحبه حذفه')))})}};

/* للمالك بس: كل من سوّى حساب. من /p (اسم ويوزر وصورة) و /o (آخر ظهور). الإيميلات ما تنحفظ بقاعدة البيانات، تنشاف بـ Firebase بس */
PAGE.accounts={sub:1,t:'الحسابات المسجلة',r(m){if(!isOwner())return;const head=h('p.note'),list_=h('div.list'),more=h('button.lk',{hidden:true,onclick:()=>{n+=40;draw()}},T('عرض المزيد'));
  let all=[],n=40,q='';const got={};
  const find=h('input.in',{type:'search',placeholder:T('ابحث بالاسم أو اليوزر'),'aria-label':T('ابحث بالاسم أو اليوزر'),oninput:e=>{q=e.target.value.trim().toLowerCase().replace(/^@/,'');n=40;draw()}});
  m.append(find,head,list_,more,h('div',{style:'height:12px'}),btn(T('الإيميلات بـ Firebase'),()=>App.open('https://console.firebase.google.com/project/swifttype-bd50e/authentication/users'),'s','share'),
    h('p.note',T('اللي حمّل التطبيق وما سوّى حساب ما نعرف اسمه، ينعدّ بالأرقام بس.')));
  const line=a=>{const o=[];if(a.o)o.push(srv()-a.o<3*6e4?T('متصل هسة'):T('آخر ظهور: {t}',{t:ago(a.o-OFF)}));const j=(PRF[a.u]||{}).j;if(j)o.push(T('انضم {d}',{d:when(j,{day:'numeric',month:'long',year:'numeric'})}));return o.join(' · ')};
  const draw=()=>{const f=q?all.filter(a=>((a.n||'')+' '+(a.id||'')).toLowerCase().includes(q)):all,show=f.slice(0,n);
    head.textContent=T('العدد: {n}',{n:num(f.length)});more.hidden=f.length<=n;
    clear(list_).append(...show.map(a=>{const p={n:a.n,u:a.id,a:a.a,...(PRF[a.u]||{})};return h('button.lb.acc',{onclick:()=>PRF[a.u]?open_('user',a.u):toast(T('ما عنده صفحة عامة'))},face(p,a.u,42),
      h('span.tx',h('span',{style:'display:flex;align-items:center;gap:4px'},...who(p.n?p:{...p,n:a.id},a.u)),h('small',h('bdi',{dir:'ltr'},'@'+(a.id||''))),h('small',line(a))))}),f.length?'':h('p.note',T('ما لقيت أحد')));
    const need=show.filter(a=>!PRF[a.u]&&!got[a.u]);if(need.length){need.forEach(a=>got[a.u]=1);Promise.all(need.map(a=>profile(a.u).catch(()=>{}))).then(()=>{if(list_.isConnected)draw()})}};
  list_.append(h('div.sk',{style:'height:64px'}),h('div.sk',{style:'height:64px'}));
  Promise.all([db('GET','/p'),db('GET','/o').catch(()=>null)]).then(([p,o])=>{all=Object.entries(p||{}).filter(([u])=>!isBot(u)).map(([u,x])=>({u,id:x.u||'',n:x.n||'',a:x.a||'',o:+((o||{})[u])||0}))
      .sort((x,y)=>y.o-x.o||x.id.localeCompare(y.id));draw()}).catch(()=>clear(list_).append(h('p.note',T('ما قدرت أجيب القائمة، تأكد من النت وجرب مرة ثانية.'))))}};

/* ===== المتابعة =====
   fw/<أ>/<ب> يعني أ يتابع ب، و fr/<ب>/<أ> مرآتها. ينكتبون وينمسحون مع بعض، والقواعد ما تقبل واحد بدون الثاني */
const FOLC={};
async function folGet(u){const q=p=>db('GET',p,undefined,'&shallow=true').then(x=>Object.keys(x||{}));
  const [fr,fw]=await Promise.all([q('/fr/'+u),q('/fw/'+u)]);return FOLC[u]={fr,fw,t:Date.now()}}
async function folSet(u,on){if(!ME.pub)await A.join();const v=on?NOWTS:null;await db('PATCH','/',{['fw/'+ME.uid+'/'+u]:v,['fr/'+u+'/'+ME.uid]:v});
  const add=(l,x)=>on?[...new Set([...l,x])]:l.filter(y=>y!==x),a=FOLC[u],b=FOLC[ME.uid];if(a)a.fr=add(a.fr,ME.uid);if(b)b.fw=add(b.fw,u)}
/* حذف الحساب: ينشال من متابعات الكل */
async function folWipe(u){try{const {fr,fw}=await folGet(u),p={};for(const x of fw)p['fw/'+u+'/'+x]=p['fr/'+x+'/'+u]=null;for(const x of fr)p['fr/'+u+'/'+x]=p['fw/'+x+'/'+u]=null;
  if(Object.keys(p).length)await db('PATCH','/',p);delete FOLC[u]}catch(e){if(!denied(e))throw e}}
/* سطر «المتابعين / يتابع» وزر المتابعة تحت الاسم. ما يطلع شي لو القواعد قديمة */
function folBar(u){const box=h('div.fol');if(!LIVE)return box;
  if(!ME){box.append(btn(T('متابعة'),()=>open_('auth'),'sm','plus'));return box}if(!u)return box;
  const draw=c=>{const on=c.fr.includes(ME.uid),n=(k,t)=>h('button.n',{onclick:()=>open_('fol',{u,k})},h('b',num(c[k].length)),h('span',T(t)));
    clear(box).append(n('fr','المتابعين'),n('fw','يتابع'));
    if(u!==ME.uid)box.append(btn(T(on?'تتابعه':'متابعة'),(e,b)=>{if(!ME.u)return open_('name');busy(b,async()=>{await folSet(u,!on);draw(FOLC[u]||await folGet(u))})},on?'sm s':'sm',on?'done':'plus'))};
  const c=FOLC[u];if(c)draw(c);if(!c||Date.now()-c.t>3e4)probe().then(ok=>ok&&folGet(u).then(draw)).catch(()=>{});
  return box}
PAGE.fol={sub:1,t:'المتابعة',r(m,{u,k}){let t=k||'fr',wait_=0;const box=h('div',{style:'margin-top:14px'});m.append(seg([['fr',T('المتابعين')],['fw',T('يتابع')]],t,v=>{t=v;draw()}),box);
  const line=x=>{const p=isDev(x)?{}:x===ME.uid?mine():PRF[x]||{};return h('button.lb',{cls:x===ME.uid?'me':'',onclick:()=>open_('user',x)},face(p,x,42),h('span.tx',h('span',{style:'display:flex;align-items:center;gap:4px'},...who(p,x)),p.u&&!isDev(x)?h('small.dim',h('bdi',{dir:'ltr'},'@'+p.u)):null),ic('go','fl'))};
  const draw=()=>{const c=FOLC[u];clear(box);if(!c)return box.append(...[1,2,3,4].map(()=>h('div.sk',{style:'height:62px;margin-bottom:8px'})));
    if(!c[t].length)return box.append(empty('people',T('القائمة فاضية')));box.append(h('div.list',c[t].slice(0,100).map(line)))};
  const later=()=>{if(!wait_)wait_=setTimeout(()=>{wait_=0;draw()},60)};
  const load=()=>folGet(u).then(c=>{draw();[...new Set([...c.fr.slice(0,100),...c.fw.slice(0,100)])].forEach(x=>{if(!PRF[x]&&!isDev(x))profile(x).then(later).catch(()=>{})})}).catch(e=>{clear(box).append(empty('nowifi',why(e),'',btn(T('جرّب مرة ثانية'),load,'s')))});
  draw();return {show:load}}};

/* ===== المتصدرين ===== */
PAGE.top={sub:1,t:'المتصدرين',r(m){const box=h('div');m.append(h('p.lead',T('أسرع الناس كتابة بالدقيقة. سوّ اختبار السرعة وسجّل اسمك.')),box,h('div',{style:'height:14px'}),btn(T('اختبر سرعتك'),()=>open_('speed'),'','bolt'));
  const load=async()=>{if(!gate(box,load))return;clear(box).append(...[1,2,3,4,5].map(()=>h('div.sk',{style:'height:62px;margin-bottom:8px'})));try{await probe();if(!RV)return gate(box,load);const o=await db('GET','/s',undefined,'&orderBy=%22w%22&limitToLast=30')||{};const l=Object.entries(o).filter(x=>x[1]&&x[1].w).sort((a,b)=>b[1].w-a[1].w||a[1].t-b[1].t);
    const draw=()=>{clear(box);if(!l.length)return box.append(empty('cup',T('القائمة فاضية'),T('كن أول اسم فيها!')));box.append(h('div.list',l.map(([u,s],i)=>{const p=u===ME.uid?mine():PRF[u]||{};return h('button.lb',{cls:(i<3?'t'+(i+1):'')+(u===ME.uid?' me':''),onclick:()=>open_('user',u)},h('i',i+1),face(p,u,42),h('span.tx',{style:'display:flex;align-items:center;gap:4px'},...who(p,u)),h('span.sc',num(s.w)))})))};
    draw();l.forEach(([u])=>{if(!PRF[u]&&!isDev(u))profile(u).then(draw).catch(()=>{})})}catch(e){clear(box).append(empty('nowifi',why(e),'',btn(T('جرّب مرة ثانية'),load,'s')))}};return {show:load}}};

/* ===== مراسلة المطوّر ===== */
const TOPIC=[['عندي مشكلة','bug'],['عندي اقتراح','bulb'],['عندي سؤال','talk']];
async function sendOwner(x,to,role='u',md,q){const u=to||ME.uid,k=mid(),msg={f:role,x,t:NOWTS,...(q?{q:q.k,qf:q.f,qx:cut(q.x,80)}:{})},line=md&&md.k==='a'?'🎤 '+T('رسالة صوتية'):md&&caption({x})?(md.k==='v'?'🎬 ':'📷 ')+x:x,b={['i/'+u+'/l']:cut(line,80),['i/'+u+'/lf']:role,['i/'+u+'/t']:NOWTS,['i/'+u+'/s'+role]:NOWTS};if(role==='u'){b['i/'+u+'/v']=App.info().slice(0,60);b['i/'+u+'/s']=0}
  if(md){Object.assign(msg,md.k==='a'?{k:'a',d:md.sec}:{k:md.k,r:+md.r.toFixed(3),s:md.s});b['mm/'+u+'/'+k]=md.d;
    if(role==='u'){const c=await db('GET','/mc/'+u).catch(e=>{throw denied(e)?err('OLDMEDIA'):e})||{},day=Math.max(Math.floor(srvNow()/864e5),c.d||0),n=c.d===day?c.n+1:1;if(n>40)throw err('MEDIAMAX');b['mc/'+u]={d:day,n,t:NOWTS,id:k}}}
  b['m/'+u+'/'+k]=msg;
  try{await db('PATCH','/',b,md?'&print=silent':'',md?120000:0)}catch(e){if(denied(e)){if(role==='o'&&(q||md&&md.k==='a')){rulesSheet(1);throw err('OWNRULES')}
    /* قواعد قديمة: الرسالة أهم من الاقتباس */
    if(role==='u'&&q&&!md)return sendOwner(x,to,role,md);if(role==='u'){const bn=RV?await db('GET','/b/'+u).catch(()=>null):null;throw err(bn?'BANNED':md?'OLDMEDIA':!ME.ok?'STRICT':'')}if(md)throw err('OLDMEDIA')}throw e}
  return k}
/* المطوّر يمسح رسالة: تروح عند الاثنين، ومعها ملفها، وآخر سطر بالصندوق يرجع للي قبلها */
async function delDm(u,k,M){const L_=Object.entries(M||{}).filter(x=>x[1]&&x[1].t&&x[1].x).sort((a,b)=>a[1].t-b[1].t),i=L_.findIndex(x=>x[0]===k),x=i<0?null:L_[i][1],up={['m/'+u+'/'+k]:null};
  if(x&&x.k)up['mm/'+u+'/'+k]=null;
  if(i>=0&&i===L_.length-1){const p=i?L_[i-1][1]:null;up['i/'+u+'/l']=p?cut(msgLabel(p),80):'';if(p){up['i/'+u+'/lf']=p.f;up['i/'+u+'/t']=p.t}}
  await db('PATCH','/',up);MEDIA.delete(k)}
PAGE.talk={sub:1,bare:1,r(m,to){const o=isOwner()&&!!to,me_=o?'o':'u',C=h('div.chat'),ms=h('div.msgs'),nm=h('b',o?'…':MN[0]),sb=h('small.dim',o?'':T('مؤسس SwiftType')),av=h('span',{style:'flex:none;margin:0 8px'},o?avatar({n:'؟'},42):avatar('owner',42,{f:''})),foot=h('div');let a=null,b=null,MM={},IF={},P={},first=true,asked=false;
  C.append(h('header.tb',h('button.kc',{'aria-label':T('رجوع'),onclick:()=>goBack()},ic('back','fl')),h('button',{style:'display:flex;align-items:center;gap:6px;flex:1;text-align:start',onclick:()=>o?RV&&open_('user',to):open_('maker')},av,h('span.tx',nm,sb)),o?h('button.kc',{'aria-label':T('خيارات'),html:svg('more'),onclick:()=>menu()}):null),ms,foot);m.append(C);
  const cmp=composer({max:1000,ph:o?T('اكتب ردك'):T('اكتب رسالتك للمطوّر'),send:async(x,rp)=>{const e=h('div.m.me.a.e.pend',{cls:o?'ow':''},h('div.cl',h('div.bb',{dir:'auto'},rp?h('span.q',{dir:'auto'},h('b',rp.n),rp.x):null,x)));const z=ms.querySelector('.empty');if(z)z.remove();ms.append(e);ms.scrollTop=1e8;try{await sendOwner(x,u(),me_,null,rp)}catch(q){e.remove();draw();throw q}if(!o&&!asked&&App.canNote&&!S.on('noteOn','0')&&S.get('noteNo','')!=='1'){asked=true;askNotes()}},attach:()=>attach(),mic:w=>{if(!ME)return;const q=w.take();voiceRec(w,async(d,sec)=>{const k=await sendOwner(o?'🎤 '+T('رسالة صوتية. حدّث التطبيق حتى تسمعها'):'🎤',u(),me_,{k:'a',d,sec},q);MEDIA.set(k,Promise.resolve(d));ms.scrollTop=1e8},true)}});
  /* الناس ترسل صور، والمطوّر يرد بصور أو فيديو */
  const attach=()=>{if(!ME)return;const go_=k=>(k==='v'?pickVideo:pickPhoto)(md=>mediaSheet(md,async cap=>{const key=await sendOwner(cap||(md.k==='v'?'🎬':'📷'),u(),me_,md,cmp.take());MEDIA.set(key,Promise.resolve(md.d));ms.scrollTop=1e8}));
    if(!o)return go_('i');sheet(h('h2',T('وش تبي ترسل؟')),list(row({i:'img',t:T('صورة'),arrow:false,go:()=>{shut();go_('i')}}),row({i:'play',t:T('فيديو قصير'),s:T('حد دقيقة، وينضغط لحاله لو كبير'),arrow:false,go:()=>{shut();go_('v')}})))};
  const u=()=>o?to:ME.uid,sub_=()=>clear(sb).append(h('span.ltr',(P.u?'@'+P.u:'')+(IF.v?' · '+IF.v:'')));
  const nameOf=f=>f===me_?T('أنت'):f==='o'?MN[0]:P.n||P.u||T('مستخدم');
  const jump=k=>{const e=ms.querySelector(`[data-k="${CSS.escape(k)}"]`);if(!e)return toast(T('الرسالة قديمة'));e.scrollIntoView({block:'center',behavior:calm?'auto':'smooth'});e.classList.add('flash');setTimeout(()=>e.classList.remove('flash'),1300)};
  const label=x=>x.k==='v'?'🎬 '+(caption(x)||T('فيديو')):msgLabel(x),reply=(k,x)=>cmp.reply({k,f:x.f,n:nameOf(x.f),x:label(x)});
  const del=k=>sure(T('تحذف الرسالة؟'),T('تنحذف عندك وعنده وما ترجع.'),T('احذفها'),async()=>{await delDm(to,k,MM);if(AUD&&AUD.k===k)stopVoice();if(MM&&MM[k]){delete MM[k];draw()}toast(T('انحذفت'))});
  const draw=()=>{const L_=Object.entries(MM||{}).filter(x=>x[1]&&x[1].t&&x[1].x).sort((x,y)=>x[1].t-y[1].t),bot=first||near(ms),h0=ms.scrollHeight-ms.scrollTop;clear(ms);
    if(!L_.length&&!first){ms.append(h('div.empty',{style:'margin:auto;direction:'+UIS[UI][1]},o?avatar(P,84):avatar('owner',84,{still:false}),h('b',{style:'margin-top:22px'},o?P.n||P.u||'':T('سولف مع خيال')),h('span',o?'':T('اكتب مشكلتك أو فكرتك، ورده يوصلك هنا')),o?null:h('div.chips',{style:'justify-content:center;margin-top:8px'},TOPIC.map(([t,i])=>h('button.ch',{onclick:()=>{cmp.put(T(t)+': ');cmp.a.focus()}},ic(i),T(t))))))}
    let day='';L_.forEach(([k,x],i)=>{const d=dstr(x.t),pv=L_[i-1]&&L_[i-1][1],nx=L_[i+1]&&L_[i+1][1],nd=d!==day;if(nd||pv&&x.t-pv.t>36e5){ms.append(h('div.day',(nd?dayName(x.t)+' ':'')+hm(x.t)));day=d}const my=x.f===me_,s=!pv||pv.f!==x.f||x.t-pv.t>3e5||nd,e=!nx||nx.f!==x.f||nx.t-x.t>3e5,md=isMedia(x),au=x.k==='a',bb=md?mediaBubble(u(),k,x):au?h('div.bb.au',voiceBubble(k,x,q=>loadMedia(u(),q))):h('div.bb',{dir:'auto'},linkify(String(x.x))),cl=h('div.cl',bb);if(x.q)bb.prepend(h('span.q',{dir:'auto',onclick:()=>jump(x.q)},h('b',nameOf(x.qf)),x.qx||''));if(x.h)cl.append(h('div.rx',h('button.on','❤️')));
      const txt=md?caption(x):au?'':String(x.x);touchy(bb,{reply:()=>reply(k,x),hold:()=>{sheet(list(row({i:'reply',t:T('رد'),arrow:false,go:()=>{shut();reply(k,x)}}),txt?row({i:'copy',t:T('نسخ النص'),arrow:false,go:()=>{shut();copy(txt)}}):null,my?null:row({i:'heart',t:x.h?T('شيل القلب'):T('قلب'),arrow:false,go:()=>{shut();heart(k,x)}}),o?row({i:'trash',c:'r',t:T('حذف الرسالة'),arrow:false,go:()=>{shut();del(k)}}):null))},two:md?null:()=>{if(!my)heart(k,x)}});ms.append(h('div.m',{'data-k':k,cls:(my?'me ':'')+(x.f==='o'?'ow ':'')+(s?'a ':'')+(e?'e':'')},my?null:e?face(o?P:null,o?to:OWN||'x',30,{f:''}):h('span.sp',{style:'width:30px'}),cl))});
    const la=L_.length&&L_[L_.length-1][1],ot=me_==='o'?IF.su:IF.so;if(la&&la.f===me_)ms.append(h('div.seen',ot>=la.t?T('شافها'):T('وصلت')));if(bot)ms.scrollTop=1e8;else ms.scrollTop=ms.scrollHeight-h0;
    if(IF&&IF.lf&&IF.lf!==me_&&IF.t>(IF['s'+me_]||0)&&!document.hidden){IF['s'+me_]=IF.t;db('PATCH','/i/'+u(),{['s'+me_]:NOWTS}).then(()=>badge(true)).catch(()=>{})}};
  const heart=(k,x)=>{const v=x.h?0:1;x.h=v;draw();db('PUT','/m/'+u()+'/'+k+'/h',v).catch(oops)};
  const menu=()=>{const done_=IF.s;sheet(list(row({i:'done',t:done_?T('رجّعها مفتوحة'):T('خلصت المشكلة'),arrow:false,go:()=>{shut();db('PATCH','/i/'+to,{s:done_?0:1}).then(()=>{toast(T('انحفظ'));IF.s=done_?0:1}).catch(oops)}}),row({i:'ban',c:'r',t:T('حظر أو فك الحظر'),arrow:false,go:async()=>{shut();try{const x=await db('GET','/b/'+to);if(x){await db('DELETE','/b/'+to);toast(T('انفك الحظر'))}else ban(to,P.n||P.u||'')}catch(e){oops(e)}}}),Object.values(MM||{}).some(x=>x&&x.k)?row({i:'img',c:'r',t:T('امسح الصور والفيديو والصوت'),arrow:false,go:()=>sure(T('تمسح الصور والفيديو والصوت؟'),T('تنمسح من هالمحادثة حتى توفر مساحة، وما ترجع.'),T('امسحها'),async()=>{const gone={};for(const [k,x] of Object.entries(MM||{}))if(x&&x.k)gone['m/'+to+'/'+k]=null;await db('DELETE','/mm/'+to);await db('PATCH','/',gone);toast(T('انمسحت'))})}):null,row({i:'trash',c:'r',t:T('حذف المحادثة'),arrow:false,go:()=>sure(T('تحذف المحادثة؟'),T('تنحذف عندك وعنده وما ترجع.'),T('احذفها'),async()=>{await db('DELETE','/mm/'+to).catch(e=>{if(!denied(e))throw e});await db('PATCH','/',{['m/'+to]:null,['i/'+to]:null});goBack()})}))) };
  const start=async()=>{if(!ME||!ME.u||!LIVE){if(!gate(C,start)){return}}if(!C.contains(ms))return swap('talk',to);
    if(!o&&isOwner()){swap('inbox');return}
    clear(foot);if(!o&&!RV&&RV!==null&&!ME.ok)foot.append(h('div',{style:'padding:12px 16px calc(var(--sab) + 14px)'},btn(T('أكّد إيميلك حتى تراسله'),()=>open_(isQuick()?'email':'verify'),'s','mail')));else foot.append(cmp);
    if(RV===null)probe().then(()=>{if(!RV&&!ME.ok)start()}).catch(()=>{});
    if(o)db('GET','/p/'+to).then(p=>{P=p||{};nm.textContent=P.n||P.u||T('مستخدم');sub_();clear(av).append(avatar(P,40));draw()}).catch(()=>{});
    if(!a)a=live('/m/'+u(),'&orderBy=%22%24key%22&limitToLast=150',v=>{MM=v||{};draw();if(first){first=false;draw()}},(e,soft)=>{if(first||!soft)clear(ms).append(h('div.empty',{style:'margin:auto'},ki('nowifi'),h('b',why(e)),btn(T('جرّب مرة ثانية'),()=>{stop();start()},'s')))});
    if(!b)b=live('/i/'+u(),'',v=>{IF=v||{};if(o)sub_();draw()},()=>{})};
  const stop=()=>{if(a)a.stop();if(b)b.stop();a=b=null;cancelRec();stopVoice()};
  return {show(){document.body.classList.add('lift');start()},hide(){stop();document.body.classList.remove('lift')},sleep:stop,wake(){if(!SH)start()}}}};

/* ===== للمطوّر: صندوق الرسائل والبلاغات وإدارة الشات ===== */
const newMsg=i=>i&&i.lf==='u'&&i.t>(i.so||0);
const allInbox=async()=>{if(RV===null)await probe();return await db('GET','/i',undefined,RV?'&orderBy=%22t%22&limitToLast=200':'')||{}};
PAGE.inbox={sub:1,t:'رسائل الناس',r(m){let f='all',X={};const P={},q=h('input.in',{type:'search',placeholder:T('ابحث بالاسم أو الكلام'),'aria-label':T('بحث')}),box=h('div',{style:'margin-top:12px'});m.append(h('div.srch',ic('search'),q),h('div',{style:'height:10px'}),seg([['all',T('الكل')],['new',T('ما انقرت')],['ok',T('خلصت')]],f,v=>{f=v;draw()}),box);
  const draw=()=>{const s=q.value.trim().toLowerCase(),l=Object.entries(X).filter(([u,i])=>i&&i.t&&(f==='all'||(f==='new'?newMsg(i):i.s))&&(((P[u]||{}).n||'')+' '+((P[u]||{}).u||'')+' '+(i.l||'')).toLowerCase().includes(s)).sort((a,b)=>b[1].t-a[1].t);
    clear(box).append(l.length?h('div.list',l.slice(0,80).map(([u,i])=>{const p=P[u];if(p===undefined){P[u]=null;db('GET','/p/'+u).then(r=>{P[u]=r||{};draw()}).catch(()=>{})}return h('button.cv',{cls:newMsg(i)?'un':'',onclick:()=>open_('talk',u)},avatar(p||{n:'؟'},48),h('span.tx',h('b',p&&(p.n||p.u)||'…'),h('small',{dir:'auto'},(i.lf==='o'?T('أنت')+': ':'')+(i.l||''))),h('span',{style:'display:grid;justify-items:end;gap:5px'},h('time',ago(i.t)),newMsg(i)?h('b.dot',{style:'position:static'}):i.s?h('small.mint',T('خلصت')):null))})):empty('talk',T('ما فيه رسائل هنا'),''))};
  q.oninput=draw;const load=()=>allInbox().then(x=>{X=x;draw()}).catch(e=>{clear(box).append(empty('nowifi',why(e),'',btn(T('جرّب مرة ثانية'),load,'s')))});return {show:load,wake:load}}};
PAGE.reports={sub:1,t:'البلاغات',r(m){const box=h('div');m.append(box);const load=async()=>{try{const r=await db('GET','/r')||{},l=Object.entries(r).map(([k,v])=>{const a=Object.values(v||{});return {k,n:a.length,x:a[0]||{}}}).sort((a,b)=>b.n-a.n||b.x.t-a.x.t);
  clear(box).append(...(l.length?l.map(z=>h('div.card',h('b',z.x.n||''),h('span.dim',{style:'font-size:13px;margin-inline-start:8px'},T('{n} بلاغ',{n:z.n})),h('p',{dir:'auto',style:'margin:8px 0 14px;overflow-wrap:anywhere'},z.x.x||''),h('div.two',btn(T('احذفها'),(e,b)=>busy(b,async()=>{const kd=await db('GET','/g/'+z.k+'/k').catch(()=>null);await db('PATCH','/',{...(kd==='i'||kd==='a'?{['gm/'+z.k]:null}:{}),['g/'+z.k]:null,['r/'+z.k]:null});load()}),'sm'),btn(T('احظره'),()=>ban(z.x.u,z.x.n),'sm s'),btn(T('تجاهل'),(e,b)=>busy(b,async()=>{await db('DELETE','/r/'+z.k);load()}),'sm s')))):[empty('shield',T('ما فيه بلاغات'),T('كلشي تمام'))]))}catch(e){oops(e)}};return {show:load}}};
PAGE.modset={sub:1,t:'إدارة الشات',r(m){const box=h('div');m.append(box);const set=k=>v=>{db('PUT','/cfg/'+k,v||null).then(()=>{CFG[k]=v}).catch(e=>{oops(e);load()})};const load=async()=>{try{CFG=await db('GET','/cfg')||{};const b=await db('GET','/b')||{},p=await db('GET','/gp'),f=field({t:T('رسالة مثبتة فوق الشات'),ph:T('مثل: أهلاً بالكل، نزلت نسخة جديدة'),max:200,v:p&&p.x||''}),l=Object.keys(b);
  clear(box).append(list(tog({i:'lock',t:T('قفل الشات'),s:T('محد يكتب غيرك'),on:!!CFG.lock,set:set('lock')}),tog({i:'shield',t:T('المؤكدين فقط'),s:T('لازم إيميل مؤكد حتى يتكلم أو يراسلك'),on:!!CFG.strict,set:set('strict')}),tog({i:'img',t:T('الصور والصوت للكل'),s:T('طافي: للحسابات المؤكدة بس'),on:!!CFG.mediaAll,set:set('mediaAll')})),h('div',{style:'height:18px'}),f,btn(T('ثبّتها'),(e,b)=>busy(b,async()=>{const x=f.i.value.trim();await db(x?'PUT':'DELETE','/gp',x?{x,n:MAKER.n,t:NOWTS}:undefined);toast(T('انحفظ'))}),'s','pin'),h('h2',T('المحظورين')),l.length?list(l.map(u=>row({i:'ban',t:typeof b[u]==='string'?b[u]:(PRF[u]||{}).n||u.slice(0,8),x:btn(T('فك الحظر'),(e,x)=>busy(x,async()=>{await db('DELETE','/b/'+u);load()}),'sm s')}))):h('p.lead',T('ما حظرت أحد')))}catch(e){oops(e)}};return {show:load}}};

/* ===== رد جديد؟ نقطة على زر المجتمع ===== */
async function unread(){if(!LIVE||!ME)return 0;if(isOwner())return Object.values(await allInbox()).filter(newMsg).length;const i=await db('GET','/i/'+ME.uid);return i&&i.lf==='o'&&i.t>(i.su||0)?true:0}
let bT=0;function badge(force){if(!LIVE||!ME)return dotOn('social',0);if(!force&&Date.now()-bT<6e4)return;bT=Date.now();unread().then(n=>dotOn('social',n)).catch(()=>{})}
/* الإشعارات */
let noteCb=null;window.onNotes=ok=>{if(noteCb){const f=noteCb;noteCb=null;f(ok)}};
const noteJson=()=>JSON.stringify({tok:STK,db:DBU,tail:DBQ,uid:ME.uid,r:ME.r,o:isOwner()?1:0,since:srv(),ver:VER,k:S.json('noteK',{})||{}});
const setNotes=v=>new Promise(ok=>{if(!v){App.note('');S.set('noteOn','0');return ok(false)}if(!ME)return ok(false);noteCb=g=>{if(g){App.note(noteJson());S.set('noteOn','1')}ok(g)};App.askNote()});
const askNotes=()=>setTimeout(()=>sheet(h('h2',T('ننبهك لما يرد؟')),h('p.lead',T('يطلع لك إشعار لما يرد عليك خيال أو يصير شي يخصك. تختار الأنواع من الإعدادات.')),btn(T('نبهني'),async()=>{shut();if(await setNotes(true))toast(T('تمام، ننبهك أول ما يرد'))},'','bell'),h('button.lk.q',{onclick:()=>{S.set('noteNo','1');shut()}},T('ما يحتاج'))),900);
