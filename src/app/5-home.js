/* ===== البداية: اللغة، ثم تشغيل الكيبورد ===== */
const YES={ar:'تأكيد',en:'Confirm',tr:'Onayla',ckb:'دڵنیابوونەوە',fa:'تأیید',fr:'Confirmer',de:'Bestätigen',es:'Confirmar',ru:'Подтвердить',id:'Konfirmasi'},PICK={ar:'اختر لغة التطبيق',en:'Choose the app language',tr:'Uygulama dilini seç',ckb:'زمانی ئەپەکە هەڵبژێرە',fa:'زبان برنامه را انتخاب کن',fr:'Choisis la langue de l’appli',de:'Wähle die App-Sprache',es:'Elige el idioma de la app',ru:'Выбери язык приложения',id:'Pilih bahasa aplikasi'};
/* شبكة اللغات مع زر تأكيد. ما يتغير شي لين تكبسه */
function langPick(v,done){let c=v;const t=h('h1',{dir:UIS[c][1]},PICK[c]),b=btn(YES[c],()=>done(c),'','done'),g=h('div.lgs');
  for(const k in UIS)g.append(h('button',{'data-l':k,dir:UIS[k][1],lang:k,cls:k===c?'on':'',onclick:e=>{c=k;[...g.children].forEach(x=>x.classList.toggle('on',x.dataset.l===k));t.textContent=PICK[k];t.dir=UIS[k][1];b.lastChild.textContent=YES[k]}},h('i',{ar:'ع',ckb:'ک',fa:'ف',ru:'Я'}[k]||k.toUpperCase()),UIS[k][0]));
  return {t,g,b}}
/* نصوص الجافا القليلة تنحفظ مترجمة مع اللغة */
const JTX=()=>JSON.stringify({wait:T('لحظة، الكيبورد يفتح'),tap:T('اضغط هنا لتشغيل الكيبورد'),old:T('جوالك يحتاج تحديث Android System WebView حتى يشتغل الكيبورد. اضغط هنا للتحديث'),news:T('إعلان من خيال'),upTap:T('اضغط هنا وحدّث'),upReady:T('النسخة الجديدة جاهزة'),upDone:T('تحدّث SwiftType إلى'),upNews:T('اضغط وشوف وش الجديد'),follow:T('صار عندك متابع جديد'),update:T('نزلت نسخة جديدة'),report:T('بلاغ جديد بالشات'),rating:T('تقييم جديد للتطبيق'),chNews:T('الإعلانات والتحديثات'),chSocial:T('المتابعين والتقييمات'),newmsg:T('رسالة جديدة من مستخدم'),reply:T('رد عليك خيال'),replies:T('الردود'),});
function setLang(v){const first=S.get('ui',null)===null;S.set('ui',v);
  if(first&&v!=='ar'&&S.get('langs',null)===null&&L[v]){S.put('langs',v==='en'?['en']:[v,'en']);S.set('lastLang',v);S.set('ar',v==='ckb'||v==='fa'?'1':'0')}
  if(v===UI){App.lang(v,JTX());return false}location.reload();return true}
function full(){const w=h('div.w'),f=h('div.full',w);document.body.append(f);FULL={f,w,close(){f.remove();FULL=null}};return FULL}
function begin(step){
  if(step===1){const F=full(),p=langPick(UI,v=>{S.set('ob','2');if(!setLang(v)){F.close();begin(2)}});F.w.append(h('img.logo',{src:'icon.png',alt:'SwiftType'}),p.t,h('div',{style:'height:18px'}),p.g,h('div.ft',p.b));return}
  if(step===2){if(App.state()>1){S.set('ob','3');return begin(3)}
    const F=full(),box=h('div.steps');const draw=()=>{const s=App.state();if(s>1){WAKE.splice(WAKE.indexOf(draw),1);S.set('ob','3');F.close();toast(T('شغّال! صرت جاهز تكتب'));return begin(3)}clear(box).append(...steps(s))};
    F.w.append(h('img.logo',{src:'icon.png',alt:''}),h('h1',T('خطوتين ويشتغل')),h('p.lead',T('جوالك بيطلع لك تنبيه إن الكيبورد يقدر يشوف اللي تكتبه. هذا يطلع مع أي كيبورد، واللي تكتبه يبقى بجوالك.')),box,h('div.ft',h('button.lk.q',{style:'margin:0 auto',onclick:()=>{WAKE.splice(WAKE.indexOf(draw),1);S.set('ob','3');F.close();begin(3)}},T('بعدين'))));WAKE.push(draw);draw();return}
  if(step===3){S.set('ob','x');S.set('seenV',VER);go('home');if(LIVE&&!ME&&S.get('skip','')!=='1')open_('auth',{first:1})}}
const steps=s=>[h('button.step',{cls:s>0?'ok':'',onclick:()=>App.enable()},h('i',s>0?{html:svg('done')}:{},s>0?null:'1'),tx(T('فعّل الكيبورد'),s>0?T('تم'):T('اضغط هنا وشغّل SwiftType من القائمة'))),
  h('button.step',{cls:s>1?'ok':s<1?'lock':'',onclick:()=>s<1?App.enable():App.pick()},h('i','2'),tx(T('اختر SwiftType'),T('اضغط هنا وعلّم عليه')))];

/* ===== الرئيسية ===== */
const week=()=>[6,5,4,3,2,1,0].map(n=>{const d=new Date();d.setDate(d.getDate()-n);return {n:wordsDay(dayKey(d)),d}});
const pill=()=>h('button.pts',{'aria-label':T('نقاطي'),onclick:()=>open_('tasks')},coin(),num(coins()));
const TIPS=['اضغط مطوّل على أي حرف وتطلع لك أشكاله وأرقامه الصغيرة','اضغط مطوّل على المسافة وحرّك إصبعك، والمؤشر يمشي معك','اكتب 25×4= بأي مكان ويطلع لك الجواب فوق الأزرار','اسحب على زر المسافة يمين أو يسار وتتبدل اللغة','اضغط مطوّل على أي اقتراح وينساه الكيبورد','مسحت شي بالغلط؟ يطلع لك زر «تراجع» فوق الأزرار','اضغط مطوّل على أي إيموجي عليه علامة وتطلع ألوانه وأشكاله','اكتب اسمك وافتح الإيموجي ثم «زخرفة» ويصير بأشكال كثيرة'];
function taskRow(x,after){const g=got(x),ok=!g&&x.done(),pr=x.prog&&!g?x.prog():null,b=h(x.go&&!g&&!ok?'button.row':'div.row',{onclick:x.go&&!g&&!ok?x.go:null});
  const t=tx(T(x.t),x.s&&!g?T(x.s):null);if(pr&&pr[0]<pr[1])t.append(h('div.bar.g',{style:'margin-top:7px;max-width:220px'},h('i',{style:`width:${Math.min(100,pr[0]/pr[1]*100)}%`})),h('small',num(Math.min(pr[0],pr[1]))+' / '+num(pr[1])));
  b.append(ki(g?'done':x.id==='d1'?'star':x.day?'bolt':'tasks',g?'m':ok?'g':''),t);
  if(ok)b.append(btn(T('استلم'),e=>{const n=claim(x);if(!n)return after();const r=e.currentTarget.getBoundingClientRect();rain(r.left+r.width/2,r.top);toast('+'+n+' '+T('نقطة'));after()},'sm gd'));else b.append(h('span.pr',{style:g?'opacity:.45':null},'+'+x.p,coin()));return b}
/* نقاط تطير لفوق لما تستلم */
function rain(x,y){if(calm)return;for(let i=0;i<9;i++){const c=coin();c.style.cssText=`position:fixed;left:${x-9}px;top:${y}px;font-size:${14+Math.random()*8}px;z-index:50;pointer-events:none`;document.body.append(c);c.animate([{transform:'none',opacity:1},{transform:`translate(${(Math.random()-.5)*190}px,${-90-Math.random()*150}px) rotate(${Math.random()*400}deg)`,opacity:1,offset:.6},{transform:`translate(${(Math.random()-.5)*210}px,${40+Math.random()*80}px)`,opacity:0}],{duration:900+Math.random()*350,easing:'cubic-bezier(.2,.8,.4,1)'}).onfinish=()=>c.remove()}}
/* آخر سبع أيام أعمدة، واليوم بالأخير */
const weekBars=()=>{const w=week(),m=Math.max(20,...w.map(x=>x.n));return h('div.ws',w.map((x,i)=>h('div',{cls:(x.n?'l':'')+(i===6?' t':'')},h('i',{style:`height:${Math.max(8,Math.round(x.n/m*56))}px`}),when(x.d,{weekday:'narrow'}))))};
const TILES=[['talk','الشات العام','سولف مع الناس','#1b2a52',()=>open_('chat')],['theme','شكل الكيبورد','ألوان وصورتك','#4a1a36',()=>go('look')],['bag','المتجر','إطارات وفقاعات','#4a3310',()=>open_('shop')],['bolt','اختبار السرعة','كم كلمة بالدقيقة؟','#0f3d2f',()=>open_('speed')],['wand','زخرفة الأسماء','أشكال لاسمك باللعبة','#32215e',()=>open_('decor')],['heart','ادعم خيال','شارك التطبيق وقيّمه','#4a1420',()=>supportSheet()]];
/* مهام اليوم بسطر: زر واحد يستلم كل الجاهز */
function dailyCard(after){const rd=DAILY.filter(x=>!got(x)&&x.done()),dn=DAILY.filter(x=>got(x)||x.done()).length,sum=rd.reduce((a,x)=>a+(x.id==='d1'?loginPts(streak()+1):x.p),0);
  return h('div.day1',h('button',{onclick:()=>open_('tasks')},h('b',T('مهام اليوم')),h('small',T('خلصت {n} من {m}',{n:dn,m:DAILY.length}))),rd.length?h('button.btn.sm.gd',{onclick:e=>{const r=e.currentTarget.getBoundingClientRect(),n=rd.reduce((a,x)=>a+claim(x),0);if(n){rain(r.left+r.width/2,r.top);toast('+'+n+' '+T('نقطة'))}after()}},T('استلم'),coin(),num(sum)):h('button.btn.sm.s',{onclick:()=>open_('tasks')},T('كل المهام')))}
PAGE.home={r(m){const top=h('div.brand',h('img',{src:'icon.png',alt:''}),h('div.tx',h('h1','Swift',h('span','Type')),h('button.by',{onclick:()=>open_('maker')},T('من صنع')+' ',h('b.red',MN[0]))),h('button.find',{'aria-label':T('دور على أي ميزة'),onclick:()=>open_('search')},ic('search'))),slot=h('div'),body=h('div'),tr=h('div.try'),tail=h('div');m.append(top,slot,body,tr,tail);
  const tryIt=h('textarea.in',{rows:2,placeholder:T('اكتب هنا وشوف كيف يطلع'),'aria-label':T('جرّب الكتابة'),dir:'auto',hidden:true}),sp=h('button.spb',{onclick:()=>{sp.hidden=true;tryIt.hidden=false;tryIt.focus()}},h('span',T('جرّب الكتابة')));tr.append(sp,tryIt);tryIt.onblur=()=>{if(!tryIt.value)setTimeout(()=>{if(document.activeElement!==tryIt&&!tryIt.value){tryIt.hidden=true;sp.hidden=false}},150)};
  let tip_=Math.floor(Math.random()*TIPS.length);
  const draw=()=>{const s=App.state(),w=wordsDay();
    const old=top.querySelector('.pts');if(old)old.remove();top.append(pill());
    clear(slot);if(s<2)slot.append(h('div.steps',...steps(s)));slot.append(...notices(draw));
    clear(body).append(h('button.eq',{onclick:()=>open_('stats'),'aria-label':T('إحصائياتي')},h('div.n',h('b',{style:'--n:'+Math.floor(Math.min(innerWidth,600)*.5/Math.max(3,num(w).length))+'px'},num(w)),h('span',T('كلمة كتبتها اليوم'))),weekBars()),
      h('div.tiles',TILES.map(([i,t,x,c,f])=>h('button.tile',{onclick:f,style:'background:'+c},h('b',T(t)),h('small',T(x)),cap(i,84)))));
    clear(tail).append(h('div',{style:'margin-bottom:12px'},list(askRow())),dailyCard(draw),isOwner()&&LIVE?crowdCard():'',list(row({i:'kbd',t:T('غيّر الكيبورد'),s:T('ارجع لكيبوردك القديم'),go:()=>App.pick()})),
      h('button.ban',{style:'margin:12px 0 0;background:var(--plate);box-shadow:none',onclick:e=>{tip_=(tip_+1)%TIPS.length;e.currentTarget.querySelector('small').textContent=T(TIPS[tip_])}},ki('bulb'),tx(T('تعرف؟'),T(TIPS[tip_]))))};
  return {show:draw,wake:draw}}};
/* للمالك: العدد بنظرة، ويتحدث كل ما فتحت الصفحة */
let crowdT=0,crowdP=null;
function crowdCard(){const line=()=>{const n=S.json('crowdN',null);return n?T('{n} مستخدم، و{m} متصل هسة',{n:num(n.t),m:num(n.o)}):T('كم واحد، ومين متصل هسة')};
  const s=h('small',line()),c=h('button.ban',{cls:'m crowd',onclick:()=>open_('crowd')},ki('people','g'),h('span.tx',h('b',T('المستخدمين')),s),ic('go','fl'));
  if(Date.now()-crowdT>6e4){crowdT=Date.now();crowdP=new Promise(r=>setTimeout(r,800)).then(crowd).catch(()=>{crowdT=0})}
  if(crowdP)crowdP.then(()=>{s.textContent=line()}); /* الصفحة تنرسم أكثر من مرة، فكل بطاقة تحدّث نفسها */
  return c}
/* أشياء مهمة تطلع فوق: تحديث، مشكلة، خطوة ناقصة */
function notices(again){const o=[],u=S.json('upd',null),up=upState(),B=(c,i,ic_,t,s,f,x)=>h('button.ban',{cls:c,onclick:f},ki(i,ic_),tx(t,s),x||ic('go','fl'));
  if(u&&newer(u.v))o.push(B('m','load','m',T('نزلت نسخة {v}',{v:u.v}),u.n&&(u.n[UI]||u.n.ar)||T('اضغط هنا وحمّلها، وإعداداتك ما تضيع'),()=>open_('update')));
  else if(up.auto&&!up.can&&S.get('upHint','')!=='x')o.push(B('m','load','m',T('فعّل التحديث التلقائي'),T('اضغط مرة وحدة، وبعدها يتحدث لحاله'),()=>open_('update')));
  if(isOwner()&&(RQ===0||RM===0||RT===0))o.push(B('r','shield','r',T('قواعد Firebase تحتاج تحديث'),T('اضغط هنا، دقيقة وحدة'),()=>rulesSheet(1)));
  const c=App.crash();if(c)o.push(B('r','bug','r',T('التطبيق تعلّق أو طلع آخر مرة'),T('أرسل السبب للمطوّر حتى يصلحه'),()=>crashSheet(c,again)));
  if(ME&&!ME.u)o.push(B('','user','g',T('كمّل حسابك'),T('باقي تختار اسم المستخدم'),()=>open_('name')));
  else if(ME&&!ME.ok&&!isQuick()&&!isOwner())o.push(B('','mail','g',T('أكّد إيميلك'),T('افتح الرابط اللي أرسلناه لك وخذ 40 نقطة'),()=>open_('verify')));
  return o}
const newer=v=>{const a=String(v).split('.').map(Number),b=VER.split('.').map(Number);for(let i=0;i<3;i++){const d=(a[i]||0)-(b[i]||0);if(d)return d>0}return false};
function checkUpdate(force){const u=S.json('upd',null);if(!force&&u&&Date.now()-u.t<6*36e5)return Promise.resolve(u);
  return http('GET','https://github.com/karrar618/keyboard/releases/latest/download/version.json').then(j=>{const x={t:Date.now(),v:String(j&&j.v||''),n:j&&j.n};S.put('upd',x);const e=now();if(e&&e.name==='home')e.show();return x})}
/* ===== صفحة التحديثات ===== */
const upState=()=>{try{return JSON.parse(App.upState())||{}}catch(e){return {}}};
let upMsg=null;
PAGE.update={sub:1,t:'التحديثات',r(m){S.set('upHint','x');const box=h('div');m.append(box);let st='',pc=-1,tried=false;
  const ERR={net:'ما قدر يوصل للتحديث. تأكد من النت',space:'الذاكرة ممتلية. فضّي شوي وجرّب',bad:'الملف ما نزل صح. جرّب مرة ثانية',fail:'جوالك رفض التحديث. حمّله من الموقع',stop:'وقفت التحديث'};
  const start=()=>{if(!upState().can){tried=true;return App.upAllow()}st='load';pc=0;draw();App.upNow()};
  const draw=()=>{const s=upState(),u=S.json('upd',null),nw=u&&newer(u.v),busy_=st==='load'||st==='install';
    clear(box).append(
      h('div.card.c',{style:'padding:24px 16px'},h('img',{src:'icon.png',alt:'',style:'width:72px;height:72px;border-radius:20px;display:block;margin:0 auto 12px'}),
        h('b',{style:'display:block;font-size:20px'},st==='install'?T('يركّب النسخة الجديدة…'):nw?T('نزلت نسخة {v}',{v:u.v}):T('عندك آخر نسخة')),
        h('p.dim',{style:'margin:4px 0 0'},st==='install'?T('التطبيق يتسكر ثواني. افتحه من جديد'):T('نسختك {v}',{v:VER})),
        nw&&!busy_?h('p',{style:'margin:12px 0 0;line-height:1.7'},u.n&&(u.n[UI]||u.n.ar)||''):null,
        st==='load'?h('div',{style:'margin-top:16px'},h('div.bar',h('i',{style:'width:'+Math.max(3,pc)+'%'})),h('p.dim',{style:'margin:8px 0 0'},T('ينزل… {n}%',{n:Math.max(0,pc)}))):null,
        ERR[st]?h('p.red',{style:'margin:12px 0 0'},T(ERR[st])):null),
      h('div',{style:'height:12px'}),
      busy_?'':nw?btn(T('حدّث هسة'),start,'','load'):btn(T('شوف إذا فيه جديد'),(e,b)=>busy(b,async()=>{await checkUpdate(true);st='';draw();if(!newer(S.json('upd',{}).v))toast(T('عندك آخر نسخة'))}),'s','load'),
      st==='fail'?h('div',{style:'margin-top:12px'},btn(T('حمّله من الموقع'),()=>App.open(MAKER.site),'s','globe')):'',
      h('h2',T('التحديث التلقائي')),
      list(tog({i:'load',t:T('يتحدث لحاله'),s:!s.auto||!s.can?T('بدون ما تسوي شي، والشاشة مطفية'):s.quiet?T('شغال: يتحدث والشاشة مطفية'):T('شغال: ينزل لحاله، وجوالك يطلب ضغطة وحدة'),on:!!(s.auto&&s.can),set:v=>{App.upSet(v,s.wifi!==false);if(v&&!s.can){allow();return false}setTimeout(draw,60)}}),
        s.auto&&s.can?tog({i:'globe',t:T('بالواي فاي بس'),s:T('حتى ما يخلص باقتك'),on:s.wifi!==false,set:v=>App.upSet(true,v)}):null),
      h('p.note',T('إعداداتك وكلماتك وحسابك تبقى مثل ما هي بعد كل تحديث.')),
      list(row({i:'star',t:T('سجل التحديثات'),go:whatsNew})))};
  const allow=()=>sheet(h('h2',T('باقي خطوة وحدة')),h('div.how',h('div',h('span',T('اضغط «افتح الإعدادات»'))),h('div',h('span',T('شغّل «السماح من هذا المصدر»'))),h('div',h('span',T('ارجع هنا، وخلاص')))),h('p.note',{style:'margin:0 4px 14px'},T('أندرويد يطلبها مرة وحدة حتى يقدر SwiftType يحدّث نفسه.')),btn(T('افتح الإعدادات'),()=>{shut();tried=true;App.upAllow()},'','gear'));
  upMsg=(k,n)=>{if(k==='load'){if(n>=0)pc=n;st='load'}else st=k==='none'||k==='ask'?'':k;if(k==='none'){S.del('upd');toast(T('عندك آخر نسخة'))}if(k==='ask')allow();draw()};
  return {show(f){draw();if(f&&!DEMO)checkUpdate().then(draw).catch(()=>{})},kill(){upMsg=null},wake(){if(tried&&upState().can){tried=false;App.upSet(true,upState().wifi!==false);toast(T('تمام! التحديث التلقائي شغال'));if(!App.canNote()&&App.askNote)App.askNote()}if(st==='install')st='';draw()}}}};
window.onUp=(k,n)=>{if(upMsg)upMsg(k,n)};
function crashSheet(c,again){sheet(h('h2',T('وش صار؟')),h('p.lead',T('هذا التقرير فيه نوع جوالك وسبب المشكلة فقط، بدون أي شي كتبته.')),h('div.in.ltr',{style:'max-height:150px;overflow:auto;font-size:12px;white-space:pre-wrap;margin-bottom:14px'},App.device()+'\n'+c.slice(0,900)),
  btn(T('أرسله للمطوّر'),(e,b)=>busy(b,async()=>{if(!ME){shut();return open_('auth')}await sendOwner(T('تقرير مشكلة')+':\n'+App.device()+'\n'+c.slice(0,820));App.crashDone();shut();toast(T('وصل التقرير، شكراً لك'));again()}),'','send'),btn(T('تجاهل'),()=>{App.crashDone();shut();again()},'s'))}

/* ===== إحصائياتي ===== */
const topWords=()=>{const u=S.json('user',{})||{},a=[];for(const g in u)for(const w in u[g])a.push([w,u[g][w],g]);return a.sort((x,y)=>y[1]-x[1])};
PAGE.stats={sub:1,t:'إحصائياتي',r(m){const s=stat(),w=week(),d=s.d||{},best=Math.max(0,...Object.values(d)),box=(n,t)=>h('div',h('b',num(n)),t);
  m.append(h('div.sts',box(s.t||0,T('كل الكلمات')),box(w.reduce((a,x)=>a+x.n,0),T('هذا الأسبوع')),box(best,T('أكثر يوم'))),h('h2',T('آخر 7 أيام')),h('div.card',bigWeek(w)));
  const l=topWords().slice(0,10);m.append(h('h2',T('أكثر كلماتك')),l.length?list(l.map(([x,n])=>row({t:x,v:n+'×'}))):empty('stats',T('لسه بدري'),T('اكتب شوي بالكيبورد وتطلع كلماتك هنا')),h('p.note',T('هذي الأرقام بجوالك فقط. كلمات السر ما تنحسب.')))}};
function bigWeek(w){const m=Math.max(8,...w.map(x=>x.n)),R=7;return h('div.wk',w.map(x=>h('div',h('b',num(x.n)),Array.from({length:R},(_,i)=>h('i',{cls:x.n&&Math.ceil(x.n/m*R)>=R-i?'l':''})),when(x.d,{weekday:'short'}).replace(/^ال/,''))))}

/* ===== اختبار السرعة ===== */
const SPW={ar:'السلام كيف الحال اليوم لعبة جديدة صديق وقت بيت مدرسة سيارة كبير صغير جميل سريع قهوة شاي كتاب باب شمس قمر ليل نهار بحر جبل مدينة شارع مطر هاتف صورة كلمة رسالة فريق فوز لاعب ملك قلب يد عين طريق سفر عمل نوم أكل ماء خبز ضحك صوت لون أحمر أبيض أسود أخضر شكرا طيب ممكن بعد قبل عند مع كل شيء ناس عائلة أخ أخت أم أب',en:'the and you that was for are with his they this have from one had word but not what all were when your can said there use each which she how their will other about out many then them these some her would make like him into time has look two more write see number way could people my than first water been call who oil its now find long down day did get come made may part',tr:'bir bu ve ne ben sen biz için çok daha gibi var yok evet hayır güzel iyi kötü büyük küçük yeni eski oyun arkadaş okul ev araba su ekmek kahve çay gün gece sabah akşam güneş ay deniz yol şehir insan zaman hayat aşk kalp el göz renk kırmızı beyaz siyah yeşil hızlı yavaş kitap kapı masa telefon mesaj takım kral para iş uyku yemek müzik ses kelime sonra önce şimdi',ckb:'سڵاو باشە من تۆ ئەو ئێمە یاری هاوڕێ کات ماڵ قوتابخانە ئۆتۆمبێل گەورە بچووک جوان خێرا قاوە چا کتێب دەرگا خۆر مانگ شەو ڕۆژ دەریا چیا شار شەقام باران تەلەفۆن وێنە وشە نامە تیم دڵ دەست چاو ڕێگا کار خەو نان ئاو دەنگ ڕەنگ سوور سپی ڕەش سەوز سوپاس',fa:'سلام خوبی امروز بازی دوست وقت خانه مدرسه ماشین بزرگ کوچک زیبا سریع قهوه چای کتاب در خورشید ماه شب روز دریا کوه شهر خیابان باران تلفن عکس کلمه پیام تیم قلب دست چشم راه سفر کار خواب نان آب خنده صدا رنگ قرمز سفید سیاه سبز ممنون بعد قبل با همه چیز مردم خانواده برادر خواهر مادر پدر',fr:'le de un et il être avoir que pour dans ce son une sur avec ne se pas tout plus par grand en bien autre comme notre temps jour nuit maison école voiture petit beau vite café livre porte soleil lune mer ville rue pluie photo mot équipe roi cœur main route travail pain eau rire voix rouge blanc noir vert merci avant après ami jeu',de:'der die und in den von zu das mit sich auf für ist im dem nicht ein eine als auch es an werden aus er hat dass sie nach wird bei Tag Nacht Haus Schule Auto groß klein schön schnell Kaffee Buch Tür Sonne Mond Meer Stadt Regen Bild Wort Team König Herz Hand Weg Arbeit Brot Wasser lachen rot weiß schwarz grün danke Freund Spiel Zeit',es:'el la de que y a en un ser se no haber por con su para como estar tener le lo todo pero más hacer o poder decir este ir otro ese día noche casa escuela coche grande pequeño bonito rápido café libro puerta sol luna mar ciudad calle lluvia foto palabra equipo rey corazón mano camino trabajo pan agua risa rojo blanco negro verde gracias amigo juego',ru:'и в не на я быть он с что а по это она этот к но они мы весь который из у то за свой день ночь дом школа машина большой маленький красивый быстро кофе книга дверь солнце луна море город улица дождь фото слово команда король сердце рука дорога работа хлеб вода смех голос красный белый чёрный зелёный спасибо друг игра время',id:'yang dan di itu dengan untuk tidak ini dari dalam akan pada juga saya ke karena ada mereka lebih kata tahun orang hari malam rumah sekolah mobil besar kecil cantik cepat kopi buku pintu matahari bulan laut kota jalan hujan foto pesan tim raja hati tangan kerja roti air tawa suara merah putih hitam hijau terima kasih teman main waktu'};
const nrm=s=>s.replace(/[\u064b-\u0652ـ]/g,'').replace(/[أإآ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').toLowerCase();
const myLangs=()=>[...(S.on('ar')?['ar']:[]),...(S.json('langs',['tr','en'])||[]).filter(x=>L[x])];
PAGE.speed={sub:1,t:'اختبار السرعة',r(m){
  const ls=[...new Set([...myLangs(),UI,'ar','en'])].filter(x=>SPW[x]).slice(0,5);let g=ls.includes(S.get('lastLang','ar'))?S.get('lastLang','ar'):ls[0],W=[],left=30,iv=0,done=false;
  const tb=h('b','30'),br=h('i',{style:'width:100%'}),box=h('div'),sp=h('div.spd',box),inp=h('input.in',{placeholder:T('ابدأ اكتب هنا والوقت يبدأ لحاله'),'aria-label':T('اختبار السرعة'),autocomplete:'off',autocapitalize:'none',spellcheck:'false'});
  const fresh_=()=>{clearInterval(iv);iv=0;done=false;left=30;tb.textContent='30';br.style.width='100%';const a=SPW[g].split(' ');W=Array.from({length:90},()=>a[Math.random()*a.length|0]).filter((x,i,q)=>x!==q[i-1]);clear(box);box.style.transform='';box.dir=UIS[g]?UIS[g][1]:g==='ar'?'rtl':'ltr';inp.dir=box.dir;W.forEach(w=>box.append(h('span',w)));box.firstChild.classList.add('now');inp.value='';inp.disabled=false};
  const parts=()=>inp.value.replace(/^\s+/,'').split(/\s+/);
  const paint_=()=>{const p=parts(),n=p.length-1;[...box.children].forEach((s,i)=>{s.className=i<n?(nrm(p[i])===nrm(W[i])?'ok':'no'):i===n?'now':''});const c=box.children[Math.min(n,W.length-1)];if(c)box.style.transform=`translateY(${-Math.max(0,c.offsetTop-box.firstChild.offsetTop-44)}px)`};
  const end=()=>{clearInterval(iv);iv=0;done=true;const p=parts();let ok=0,ch=0,all=0;p.forEach((x,i)=>{if(!x||i>=W.length)return;const last=i===p.length-1,hit=nrm(x)===nrm(W[i]);if(last&&!hit)return;all++;if(hit){ok++;ch+=W[i].length+1}});inp.disabled=true;inp.blur();
    const wpm=Math.round(ch/5*2),acc=all?Math.round(ok/all*100):0,o=S.json('spd',{})||{},best=wpm>(o.best||0);S.put('spd',{best:Math.max(wpm,o.best||0),last:wpm,acc,g});bump('s','st');ecoHook.forEach(f=>f());
    const r=sheet(h('div.c',h('p.lead',{style:'margin:4px 0 0'},best&&o.best?T('رقم قياسي جديد!'):T('سرعتك')),h('div',{style:'font:400 82px/1.05 "ST Poster",sans-serif;color:var(--red2)'},num(wpm)),h('p.lead',T('كلمة بالدقيقة، والدقة {n}٪',{n:acc}))),
      btn(T('مرة ثانية'),()=>{shut();fresh_();inp.focus()},'','reset'),wpm>4&&LIVE?btn(T('سجّلني مع المتصدرين'),(e,b)=>busy(b,async()=>{if(!ME){shut();return open_('auth')}await postSpeed(S.json('spd',{}).best);shut();open_('top')}),'s','cup'):null);r.off=()=>{if(done)fresh_()}};
  inp.oninput=()=>{if(done)return;if(!iv&&inp.value.trim()){const t0=Date.now();iv=setInterval(()=>{left=30-(Date.now()-t0)/1000;if(left<=0){tb.textContent='0';br.style.width='0';return end()}tb.textContent=Math.ceil(left);br.style.width=left/30*100+'%'},100)}paint_()};
  const o=S.json('spd',{})||{};m.append(ls.length>1?seg(ls.map(x=>[x,x==='ar'?'العربية':L[x][0]]),g,v=>{g=v;fresh_()},'chips.sc'):null,h('div',{style:'height:14px'}),h('div.tmr',tb,h('div.bar',br)),sp,h('div',{style:'height:12px'}),inp,o.best?h('p.note.c',T('أفضل رقم لك: {n}',{n:o.best})):null,btn(T('المتصدرين'),()=>open_('top'),'s','cup'));
  m.lastChild.style.marginTop='18px';fresh_();return {hide(){clearInterval(iv);iv=0},show(f){if(!f)fresh_()}}}};
async function postSpeed(w){if(!await probe())throw err('OLDRULES');if(!ME.u){open_('name');throw err('CANCEL')}if(!ME.pub)await A.join();await db('PUT','/s/'+ME.uid,{w:Math.min(220,Math.round(w)),t:NOWTS})}
