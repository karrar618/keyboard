/* ===== الأدوات: أزرار الشريط العلوي، يرتبها المستخدم بالسحب ===== */
const TOOLS={
  tr:{i:'tr',n:'ترجمة',can:()=>cfg.trOn&&!priv&&!raw,run:()=>trOpen()},
  shot:{i:'pictr',n:'ترجمة صورة',can:()=>cfg.trOn&&!priv,run:()=>open_('pic')},
  mic:{i:'mic',n:'المايك',can:()=>cfg.micOn&&!priv,run:()=>micOpen()},
  clip:{i:'clip',n:'الحافظة',run:()=>open_('clip')},
  phr:{i:'phr',n:'عبارات جاهزة',run:()=>open_('phr')},
  emoji:{i:'emoji',n:'الإيموجي',run:()=>open_('emoji')},
  set:{i:'tune',n:'إعدادات سريعة',run:()=>open_('set')},
  theme:{i:'theme',n:'لون الكيبورد',run:()=>open_('theme')},
  hand:{i:'hand',n:'يد واحدة',on:()=>Math.max(sz().l,sz().r)>=14,run:()=>{if(panel)open_('');oneHand()}},
  deco:{i:'wand',n:'زخرفة',run:()=>{emoTab='deco';open_('emoji')}},
  inc:{i:'mask',n:'وضع التخفي',on:()=>cfg.inc,run:()=>setInc(!cfg.inc)},
  pick:{i:'kbd',n:'تغيير الكيبورد',run:()=>Android.picker()},
  app:{i:'gear',n:'فتح التطبيق',run:()=>Android.openApp('')}};
const BARDEF=['tr','shot','mic','clip','emoji','set'],BARMAX=6;
const usable=id=>!TOOLS[id].can||TOOLS[id].can(),lit=id=>TOOLS[id].on&&TOOLS[id].on()?' on':'';
function toolsLayout(){
  const t=S.json('tools',null)||{},ok=x=>Array.isArray(x)?[...new Set(x)].filter(id=>own(TOOLS,id)):null;
  const mine=ok(t.b),rest=ok(t.m)||[];
  /* اللي مرتّب شريطه من قبل: زر ترجمة الصورة الجديد يطلع له بالشريط جنب الترجمة، مو مخبّى تحت */
  if(mine&&!mine.includes('shot')&&!rest.includes('shot')){const i=mine.indexOf('tr');mine.splice(i<0?mine.length:i+1,0,'shot');
    /* الشريط مليان: تنزل العبارات (مثل الترتيب الجديد)، وما نلمس الإعدادات */
    while(mine.length>BARMAX){let k=mine.indexOf('phr');if(k<0)for(k=mine.length-1;k>0&&['set','tr','shot'].includes(mine[k]);k--);mine.splice(k,1)}}
  const b=(mine||BARDEF).slice(0,BARMAX),m=rest.filter(x=>!b.includes(x));
  for(const x in TOOLS)if(!b.includes(x)&&!m.includes(x))m.push(x);
  return {b,m}}
function setInc(on){cfg.inc=on;S.set('inc',on?1:0);toast(on?T('وضع التخفي شغال'):T('طفيت التخفي'));if(panel==='more')drawPanel();drawBar()}
function toolBtn(id){const b=el('button','ib'+lit(id),'',$('bar'));b.innerHTML=svg(TOOLS[id].i);b.setAttribute('aria-label',T(TOOLS[id].n));tap(b,TOOLS[id].run,()=>open_('more'))}
function moreBar(B){
  toolsLayout().b.filter(usable).forEach(id=>draggable(el('button','ib mv'+lit(id),'',B),id));
  ib('done',T('تم'),()=>open_(''),'tg on')}
function morePanel(P){
  el('p','mhint',T('اسحب أي أيقونة وحطها وين ما تبي. اللي فوق يطلع بالشريط، واللي تحت يبقى هنا. واضغط عليها حتى تفتحها.'),P);
  const g=el('div','mg','',P);
  toolsLayout().m.filter(usable).forEach(id=>{const b=el('button','mc'+lit(id),'',g);draggable(b,id);el('span','',T(TOOLS[id].n),b)});
  const r=el('button','lk',T('رجّع الترتيب الأصلي'),P);r.onclick=()=>{buzz(8);S.del('tools');drawPanel();drawBar()}}

let drag=null;
function draggable(b,id){
  b.dataset.id=id;b.innerHTML=svg(TOOLS[id].i);b.setAttribute('aria-label',T(TOOLS[id].n));
  b.onpointerdown=e=>{if(drag)return;e.preventDefault();buzz(8);drag={id,el:b,p:e.pointerId,x:e.clientX,y:e.clientY,on:false,to:null};try{b.setPointerCapture(e.pointerId)}catch(x){}};
  b.onpointermove=e=>{const d=drag;if(!d||d.el!==b||d.p!==e.pointerId)return;
    if(!d.on){if(Math.hypot(e.clientX-d.x,e.clientY-d.y)<10)return;
      d.on=true;buzz(20);b.classList.add('src');d.gh=el('div','ghost','',$('kb'));d.gh.innerHTML=svg(TOOLS[id].i);d.mk=el('i','dm','',$('kb'))}
    const k=$('kb').getBoundingClientRect(),y=e.clientY-k.top;
    d.gh.style.left=clamp(e.clientX-k.left-26,0,k.width-52)+'px';d.gh.style.top=(y<64?y+20:y-64)+'px';
    aim(d,e.clientX,e.clientY)};
  b.onpointerup=e=>{const d=drag;if(!d||d.el!==b||d.p!==e.pointerId)return;endDrag();
    if(d.on){if(d.to){toolMove(d.id,d.to);buzz(20)}drawBar();if(panel==='more')drawPanel()}
    else{const r=b.getBoundingClientRect();if(e.clientX>=r.left-8&&e.clientX<=r.right+8&&e.clientY>=r.top-12&&e.clientY<=r.bottom+12)TOOLS[id].run()}};
  b.onpointercancel=()=>{if(drag&&drag.el===b){endDrag();drawBar()}};
  b.onclick=e=>{if(e.detail===0)TOOLS[id].run()};b.oncontextmenu=e=>e.preventDefault()}
function endDrag(){const d=drag;drag=null;if(!d)return;d.el.classList.remove('src');if(d.gh)d.gh.remove();if(d.mk)d.mk.remove();for(const x of document.querySelectorAll('.swp'))x.classList.remove('swp')}
/* وين راح يوقع؟ فوق (الشريط) أو تحت (اللوحة)، وقبل أي زر */
function aim(d,x,y){
  const z=y<$('bar').getBoundingClientRect().bottom+16?'b':'m',box=z==='b'?$('bar'):$('panel').querySelector('.mg'),rtl=z==='m'&&UIS[UI][1]==='rtl';
  for(const c of document.querySelectorAll('.swp'))c.classList.remove('swp');
  d.mk.hidden=true;d.to=null;if(!box)return;
  const cells=[...box.querySelectorAll('[data-id]')].filter(c=>c!==d.el),cx=c=>{const r=c.getBoundingClientRect();return r.left+r.width/2};
  if(z==='b'&&!d.el.closest('#bar')&&cells.length>=BARMAX){ /* الشريط مليان: يتبادل مع الزر اللي فوقه */
    const c=cells.reduce((a,c)=>Math.abs(cx(c)-x)<Math.abs(cx(a)-x)?c:a);c.classList.add('swp');d.to={z,swap:c.dataset.id};return}
  let i=0;for(const c of cells){const r=c.getBoundingClientRect(),past=rtl?x<cx(c):x>cx(c);if(z==='b'?past:y>r.bottom||y>=r.top&&past)i++}
  d.to={z,before:cells[i]?cells[i].dataset.id:null};
  const ref=cells[i]||cells[cells.length-1];if(!ref)return;
  const r=ref.getBoundingClientRect(),k=$('kb').getBoundingClientRect();
  d.mk.hidden=false;d.mk.style.left=((!cells[i])!==rtl?r.right+1:r.left-4)-k.left+'px';d.mk.style.top=r.top-k.top+6+'px';d.mk.style.height=Math.max(20,r.height-12)+'px'}
function toolMove(id,to){
  const t=toolsLayout(),from=t.b.includes(id)?'b':'m',at=t[from].indexOf(id);
  if(to.swap){t.b[t.b.indexOf(to.swap)]=id;t.m.splice(at,1,to.swap)}
  else{t[from].splice(at,1);const l=t[to.z],i=to.before?l.indexOf(to.before):-1;l.splice(i<0?l.length:i,0,id);
    /* الزر الطافي من الإعدادات ما يحجز مكان */
    while(t.b.length>BARMAX){let j=t.b.findIndex(x=>x!==id&&!usable(x));if(j<0){j=t.b.length-1;if(t.b[j]===id)j--}t.m.unshift(t.b.splice(j,1)[0])}}
  S.put('tools',t)}

/* ===== طلبات لأندرويد: الجواب يرجع برقم الطلب ===== */
let jobN=0;const jobs=new Map();
function job(send,done){const id=++jobN;jobs.set(id,done);send(id)}
function onJob(id,a,b){const f=jobs.get(id);if(f){jobs.delete(id);f(a,b)}}
const parse_=(s,d)=>{try{const v=JSON.parse(s);return Array.isArray(v)?v:d}catch(e){return d}};

/* ===== الترجمة =====
   تكتب (أو تتكلم) بالمربع، والترجمة تنكتب بخانة التطبيق مباشرة. كلها داخل الجوال. */
const GM='powered by Google Translate';
const trH=()=>isLand()?54:78;
const myLang=()=>{const m=S.get('trMine','');return TL[m]?m:TL[UI]?UI:'ar'};
const needMsg=need=>T('تحتاج تنزّل {l} (حوالي 30 ميجا، مرة وحدة)',{l:need.map(trName).join(' + ')});
function trFetch(need,done){let left=need.length,bad=false;need.forEach(l=>job(id=>Android.trGet(id,l),(a,e)=>{if(e)bad=true;if(!--left)done(!bad)}))}
let tm=null,tmKeep=null,trT=0;
function trOpen(o={}){
  if(tm||priv||raw||PV||!cfg.trOn)return;
  if(find)closeFind();if(panel)open_('');
  const lay=TL[lastLetters]?lastLetters:'',f=S.get('trFrom',''),t=S.get('trTo','');
  const from=o.from||lay||(TL[f]?f:'ar'),to=o.to&&o.to!==from?o.to:[t,f].find(x=>TL[x]&&x!==from)||(from==='en'?'ar':'en');
  let text='';
  /* باللعبة السطر كله لسه ما انرسل: ندخله بالمربع حتى ينترجم */
  if(buf){if(cfg.fix){text=buf;Android.compose('')}else{Android.finish();ctx=(ctx+buf).slice(-2000)}buf=''}
  stale=0;autoSp=false;undo=null;bar='auto';
  tm={from,to,text,out:'',src:'',shown:'',stale:0,send:false,need:null,busy:false,err:''};
  S.set('trFrom',from);S.set('trTo',to);
  trLayout();layout();drawTr();drawBar();later();if(text)trSoon(0)}
/* الترجمة تقلب لوحة الحروف مؤقتاً للغة اللي تكتب منها، ولما تتسكر نرجّع لوحتك */
function trLayout(){const m=tm,f=m.from;if((f==='ar'||L[f])&&f!==lastLetters&&order().includes(f)){m.back=m.back||lastLetters;go(f,1)}}
function trClose(){const m=tm;if(!m)return;if(mc&&mc.tr)micStop();tm=null;clearTimeout(trT);
  if(m.shown){Android.finish();if(!cfg.fix)ctx=(ctx+m.shown).slice(-2000)}
  else if(m.text){buf=m.text;show()} /* ما انترجم: اللي كتبه ما يضيع */
  Android.trEnd();drawTr();layout();later();
  if(m.back&&m.back!==lastLetters&&order().includes(m.back))go(m.back)}
function drawTr(){
  const B=$('trb'),m=tm;B.hidden=!m||!!panel;B.textContent='';if(!m||panel)return;
  const live=mc&&mc.on&&mc.tr,a=el('div','src','',B);a.dir='auto';
  if(m.text){el('span','',m.text,a);el('u','','',a)}else{el('u','','',a);el('span','ph',live?T('أسمعك... تكلم'):T('اكتب هنا وتنترجم'),a)}
  a.scrollTop=a.scrollHeight;
  const o=el('div','out','',B),say=(t,cls)=>el('span',cls,t,o),bad=mc&&mc.tr&&!mc.on&&MICERR[mc.state];
  o.dir=UIS[UI][1];
  if(m.need){say(m.err==='dl'?T('ما قدر ينزّلها. تأكد من النت'):needMsg(m.need),'note');tap(el('button','dl',T(m.err==='dl'?'جرّب مرة ثانية':'نزّلها'),o),trDownload)}
  else if(m.busy)say(T('ينزّل اللغة... خلّ النت شغال'),'note');
  else if(bad){say(T(bad),'note err');if(mc.state==='noperm')tap(el('button','dl',T('اسمح'),o),micAllow)}
  else if(m.err)say(T('ما قدر يترجم'),'note err');
  else{say(m.out,'pv').dir='auto';el('i','gm',GM,o)}}
function trChanged(){const m=tm;if(!m)return;m.send=false;if(m.err!=='dl')m.err='';
  if(!m.text){m.out=m.src='';clearTimeout(trT);trWrite('')}else if(!m.need&&!m.busy)trSoon(230);
  drawTr();later()}
function trSoon(ms){clearTimeout(trT);trT=setTimeout(trAsk,ms)}
function trAsk(){const m=tm;if(!m||!m.text||m.busy)return;const text=m.text,from=m.from,to=m.to;
  job(id=>Android.translate(id,from,to,text),(out,err)=>{
    if(tm!==m||m.text!==text||m.from!==from||m.to!==to)return;
    if(err){m.send=false;if(err.startsWith('need:'))m.need=err.slice(5).split(',');else m.err='x';drawTr();return}
    m.need=null;m.err='';m.out=out;m.src=text;trWrite(out);drawTr();
    if(m.send)trDoSend()})}
function trWrite(out){const m=tm,s=convert(out);
  if(m.stale){Android.recompose(m.stale,s);m.stale=0}else if(s!==m.shown)Android.compose(s);
  m.shown=s}
function trSend(){const m=tm;if(mc&&mc.tr&&mc.on)micStop();
  if(!m.text){if(m.shown)Android.finish();Android.send();return trClear()}
  if(m.src===m.text)return trDoSend();
  if(m.need||m.busy){toast(T('نزّل اللغة أول'));return}
  m.send=true;trSoon(0)}
function trDoSend(){const m=tm;m.send=false;Android.finish();askAfter(m.out);Android.send();trClear()}
function trClear(){const m=tm;if(!m)return;m.text=m.out=m.src=m.shown='';m.stale=0;m.send=false;clearTimeout(trT);ctx='';buf='';drawTr();later()}
function trDownload(){const m=tm;if(!m||!m.need||m.busy)return;const need=m.need;m.need=null;m.err='';m.busy=true;drawTr();
  trFetch(need,ok=>{if(tm!==m)return;m.busy=false;if(ok){if(m.text)trSoon(0)}else{m.need=need;m.err='dl'}drawTr()})}
function trLangs(){const m=tm;m.out=m.src='';m.need=null;m.err='';m.busy=false;S.set('trFrom',m.from);S.set('trTo',m.to);
  trLayout();
  drawTr();drawBar();if(m.text)trSoon(0);else trWrite('')}
function trSwap(){const m=tm;[m.from,m.to]=[m.to,m.from];trLangs()}
/* غيّر لغة الكتابة والمربع فاضي: تصير هي لغة المصدر */
function trFollow(){const m=tm,p=lastLetters;if(!m||m.text||!TL[p]||p===m.from)return;if(m.to===p)m.to=m.from;m.from=p;trLangs()}
function trBar(B){
  const w=el('div','trh','',B);w.dir=UIS[UI][1];
  const btn=(cls,label,fn)=>{const b=el('button',cls,'',w);b.setAttribute('aria-label',label);return tap(b,fn)};
  btn('ib tg',T('إغلاق الترجمة'),trClose).innerHTML=svg('x');
  el('span','',trName(tm.from),btn('lg',T('من'),()=>trPick('from')));
  btn('ib tg',T('بدّل اللغتين'),trSwap).innerHTML=svg('swap');
  el('span','',trName(tm.to),btn('lg',T('إلى'),()=>trPick('to')));
  btn('ib tg',T('ترجمة صورة'),()=>{trClose();open_('pic')}).innerHTML=svg('pictr');
  if(cfg.micOn)btn('ib tg'+(mc&&mc.on&&mc.tr?' on':''),T('المايك'),micToggle).innerHTML=svg('mic')}
let pickFor='from';
function trPick(w){pickFor=w;open_('trl')}
function trSet(x){const m=tm||rx;if(!m)return;const other=pickFor==='from'?'to':'from';
  if(m[other]===x)m[other]=m[pickFor];m[pickFor]=x;
  S.put('trRec',[x,...(S.json('trRec',[])||[]).filter(y=>y!==x&&TL[y])].slice(0,4));
  if(m===tm){open_('');trLangs()}else{if(pickFor==='to')S.set('trMine',x);open_('rx');rxRun()}}
function trlPanel(P){
  const m=tm||rx;if(!m)return;
  const cur=m[pickFor],rec=(S.json('trRec',[])||[]).filter(x=>TL[x]);
  const all=Object.keys(TL).sort((a,b)=>trName(a).localeCompare(trName(b),UI));
  const list=(title,ids)=>{el('h3','',title,P);const c=el('div','card','',P);ids.forEach(x=>{const b=el('button','li'+(x===cur?' sel':''),'',c),n=el('b','',trName(x),b);if(TL[x]!==trName(x))el('small','',TL[x],n);
    el('span','have','',b).dataset.l=x;b.onclick=()=>{buzz(8);trSet(x)}})};
  if(rec.length)list(T('اللي تستخدمها'),rec);
  list(T('كل اللغات'),all);
  job(id=>Android.trModels(id),s=>{const have=parse_(s,[]).concat('en');for(const d of P.querySelectorAll('.have'))d.innerHTML=have.includes(d.dataset.l)?'':svg('load')})}

/* ===== ترجمة رسالة الشخص (من المنسوخ أو من السكرين) ===== */
let rx=null;
const rxNew=(text,shot)=>({text,shot,lines:shot?[]:null,from:'',to:'',out:[],need:null,busy:false,err:'',wait:true,latn:false,run:0});
function rxOpen(text){rx=rxNew(text.slice(0,3000));open_('rx');rxDetect()}
function rxShot(shot){const m=rx=rxNew('',shot);open_('rx');rxRead(m,0)}
/* أداة القراءة تنزل أول مرة من خدمات Google Play: نعيد المحاولة لحالنا لين توصل */
function rxRead(m,n){job(id=>Android.ocr(id,m.shot),(s,e)=>{if(rx!==m)return;
    if(e==='wait'&&n<24){m.err='ocrwait';drawRx();setTimeout(()=>{if(rx===m)rxRead(m,n+1)},5000);return}
    if(e){m.wait=false;m.err=e==='wait'?'ocrfail':'ocr';return drawRx()}
    m.err='';m.lines=parse_(s,[]).filter(x=>/\p{L}{2}/u.test(x)).slice(0,30);
    if(!m.lines.length){m.wait=false;m.err='none';return drawRx()}
    m.text=m.lines.join('\n');rxDetect()})}
function rxDetect(){const m=rx;job(id=>Android.identify(id,m.text.slice(0,500)),tag=>{if(rx!==m)return;
  const c=String(tag).split('-')[0],code={iw:'he',fil:'tl',nb:'no'}[c]||c;
  m.latn=/-Latn$/.test(tag);m.from=!m.latn&&TL[code]?code:'';
  if(!m.from&&m.shot){m.from='en';m.latn=false} /* كتابة الألعاب غالباً إنجليزي */
  const mine=myLang();m.to=m.from===mine?[S.get('trTo',''),'en','ar'].find(x=>TL[x]&&x!==mine):mine;
  rxRun()})}
function rxRun(){const m=rx;if(!m)return;if(!m.from||!m.to){m.wait=false;return drawRx()}
  const lines=m.lines||[m.text],from=m.from,to=m.to,run=++m.run;
  m.need=null;m.err='';m.out=[];m.wait=true;drawRx();
  const after=i=>{if(i+1<lines.length){if(i%4===3)drawRx();next(i+1)}else{m.wait=false;drawRx()}};
  const next=i=>{if(from===to){m.out[i]=lines[i];return after(i)}
    job(id=>Android.translate(id,from,to,lines[i]),(out,err)=>{if(rx!==m||m.run!==run)return;
      if(err){m.wait=false;if(err.startsWith('need:'))m.need=err.slice(5).split(',');else m.err='x';return drawRx()}
      m.out[i]=out;after(i)})};
  next(0)}
function rxDownload(){const m=rx;if(!m||!m.need||m.busy)return;const need=m.need;m.need=null;m.err='';m.busy=true;drawRx();
  trFetch(need,ok=>{if(rx!==m)return;m.busy=false;if(ok)rxRun();else{m.need=need;m.err='dl';drawRx()}})}
function drawRx(){if(panel!=='rx')return;const P=$('panel'),y=P.scrollTop;drawPanel();P.scrollTop=y}
function rxReply(){const m=rx,mine=myLang();rx=null;open_('');if((mine==='ar'||L[mine])&&order().includes(mine))go(mine);trOpen({from:mine,to:m.from===mine?'':m.from})}
function rxCopy(s){Android.copy(s);toast(T('انتسخت'))}
function rxPanel(P){const m=rx;if(!m)return;
  const h=el('div','rxl','',P),pick=(k,t)=>{const b=el('button','lg',t,h);b.onclick=()=>{buzz(8);pickFor=k;open_('trl')}};
  pick('from',m.from?trName(m.from):T('أي لغة؟'));h.insertAdjacentHTML('beforeend',svg(UIS[UI][1]==='rtl'?'go':'back'));pick('to',trName(m.to||myLang()));
  if(m.shot&&!m.lines.length){el('div','empty',m.err==='ocrwait'?T('أداة قراءة الصور تنزل أول مرة. خلّ النت شغال وانتظر'):m.err==='ocrfail'?T('ما قدرت أنزّل أداة القراءة. تأكد من النت وجرّب مرة ثانية'):m.err==='none'?T('ما لقيت كتابة أقدر أقراها (يقرأ الحروف اللاتينية بس)'):m.err?T('ما قدر يقرأ السكرين'):T('يقرأ السكرين...'),P);
    if(m.err&&m.err!=='ocrwait'){const b=el('button','lk',T('جرّب مرة ثانية'),P);b.onclick=()=>{buzz(8);rxShot(m.shot)}}return}
  if(!m.shot)el('div','card rxo',m.text,P).dir='auto';
  const msg=m.need?(m.err==='dl'?T('ما قدر ينزّلها. تأكد من النت'):needMsg(m.need)):m.busy?T('ينزّل اللغة... خلّ النت شغال'):m.latn?T('هذا مكتوب فرانكو (عربي بحروف إنجليزية)، وما أقدر أترجمه'):!m.from&&!m.wait?T('ما عرفت لغته. اختارها من فوق'):m.err?T('ما قدر يترجم'):'';
  if(msg){const c=el('div','card rxm','',P);el('span','',msg,c);if(m.need){const b=el('button','dl',T(m.err==='dl'?'جرّب مرة ثانية':'نزّلها'),c);b.onclick=()=>{buzz(8);rxDownload()}}}
  if(m.shot)m.lines.forEach((x,i)=>{const r=el('button','pair','',P);el('small','',x,r).dir='auto';el('b','',m.out[i]||(m.wait?'…':''),r).dir='auto';r.onclick=()=>{if(m.out[i]){buzz(8);rxCopy(m.out[i])}}});
  else if(m.out[0])el('div','card rxt',m.out[0],P).dir='auto';else if(m.wait&&!msg)el('div','empty',T('يترجم...'),P);
  if(m.out.length&&!m.wait){const b=el('div','rxb','',P),c=el('button','',T('انسخ الترجمة'),b);c.onclick=()=>{buzz(8);rxCopy(m.out.filter(Boolean).join('\n'))};
    const r=el('button','hi',T('رد عليه'),b);r.onclick=()=>{buzz(8);rxReply()};
    const g=el('button','gmk',GM,P);g.onclick=()=>Android.gt()}}

/* ===== ترجمة صورة: لوحة ثابتة من زرها بالشريط ===== */
function picPanel(P){
  const st=Android.shotsState();
  if(st==='on'){let sh=[];try{sh=JSON.parse(Android.shots(8,0)||'[]')}catch(e){}
    if(sh.length){el('h3','',T('اضغط على الصورة حتى تترجمها'),P);const r=el('div','sh big','',P);
      sh.forEach(s=>{const b=el('button','im','',el('div','','',r)),i=el('img','','',b);i.src=s.th;i.alt='';b.setAttribute('aria-label',T('ترجم'));b.onclick=()=>{buzz(8);S.set('shotSeen',s.id);if(fresh&&fresh.id===s.id)setFresh(null);rxShot(s.id)}})}
    else el('div','empty',T('خذ سكرين شوت للعبة وارجع هنا، يطلع لك على طول'),P)}
  else{const c=el('div','card rxm','',P);el('span','',T(st==='part'?'سمحت لصور محددة بس، فالسكرينات الجديدة ما توصلني. خلّها كل الصور':'حتى تطلع السكرينات هنا أول ما تاخذها، فعّلها مرة وحدة'),c);
    const b=el('button','dl',T('فعّل السكرينات'),c);b.onclick=()=>{buzz(8);Android.openApp('shots')}}
  const g=el('button','li pick','',el('div','card','',P));el('b','',T('اختار صورة من المعرض'),g);g.insertAdjacentHTML('beforeend',svg('img'));g.onclick=()=>{buzz(8);Android.pickImage()};
  el('p','mhint',T('يقرأ الإنكليزي والحروف اللاتينية من الصور، ما يقرأ العربي'),P)}

/* ===== المايك: الكلام يصير كتابة (بخدمة الجوال نفسه) ===== */
let mc=null,micPick=null,micAgain=null;
const STT={en:'en-US',tr:'tr-TR',fr:'fr-FR',de:'de-DE',es:'es-ES',ru:'ru-RU',fa:'fa-IR',ckb:'ckb-IQ',az:'az-AZ',it:'it-IT',pt:'pt-BR',id:'id-ID',nl:'nl-NL',sv:'sv-SE',pl:'pl-PL',uk:'uk-UA',ja:'ja-JP',zh:'zh-CN',ko:'ko-KR',hi:'hi-IN',ur:'ur-PK',he:'he-IL'};
const sttTag=l=>l==='ar'?arTag():STT[l]||l;
const MICERR={nothing:'ما سمعت شي. اضغط المايك وجرّب',noperm:'الكيبورد يحتاج إذن المايك',nosvc:'جوالك ما فيه خدمة تحويل الكلام. ثبّت تطبيق Google أو حدّثه',net:'المايك يحتاج نت',lang:'هذي اللغة مو متوفرة بالمايك على جوالك',err:'ما اشتغل المايك، جرّب مرة ثانية'};
const micLang=()=>tm?sttTag(tm.from):micPick&&micPick.k===lastLetters?micPick.tag:sttTag(lastLetters);
const joinSay=(a,b,sep)=>a?a+(/\s$/.test(a)?'':' ')+b:(sep||'')+b;
function micOpen(){if(priv||PV||!cfg.micOn)return;if(tm){if(panel)open_('');return micToggle()}
  if(find)closeFind();open_('mic');micStart()}
function micStart(){if(mc&&mc.on)micStop();
  mc={on:true,state:'wait',tr:!!tm,lang:micLang(),part:'',base:tm?tm.text:buf,sep:!tm&&!buf&&full()&&!/\s$/.test(full())?' ':''};
  Android.micStart(mc.lang);micDraw()}
function micToggle(){if(mc&&mc.on){Android.micDone();mc.state='think';micDraw()}else micStart()}
function micStop(){const m=mc;if(!m||!m.on)return;m.on=false;m.state='';Android.micStop();const p=m.part;m.part='';if(p)micPut(m,p,true);micDraw()}
function micPut(m,text,final){
  if(m.tr){if(tm){tm.text=joinSay(m.base,text);trChanged()}return}
  const s=joinSay(m.base,text,m.sep);
  if(final){buf=s;autoSp=false;undo=null;bar='auto';show()}else Android.compose(convert(s))}
function onMic(k,d){const m=mc;if(!m)return;
  if(k==='rms'){const b=document.querySelector('.micb');if(b)b.style.setProperty('--lv',clamp((+d+2)/10,0,1));return}
  if(!m.on)return;
  if(k==='noperm'){m.on=false;m.state='noperm'}
  else if(k==='ready')m.state='listen';
  else if(k==='think')m.state='think';
  else if(k==='partial'){if(!d)return;m.part=d;micPut(m,d,false)}
  else if(k==='final'){m.on=false;const t=d||m.part;m.part='';if(t){m.state='';micPut(m,t,true)}else m.state='nothing'}
  else{m.on=false;m.state=k==='none'?'nosvc':d==='9'?'noperm':d==='6'||d==='7'?'nothing':d==='1'||d==='2'?'net':d==='12'||d==='13'?'lang':'err';
    const p=m.part;m.part='';if(p){micPut(m,p,true);m.state=''}}
  micDraw()}
function micDraw(){if(panel==='mic')drawPanel();else if(tm&&!panel){drawTr();drawBar()}}
function micAllow(){micAgain={pkg:app.pkg,t:Date.now()};Android.micAllow()}
function micPanel(P){P.style.paddingBottom='0';
  const m=mc||{on:false,state:'',lang:micLang(),part:''},w=el('div','micp','',P),c=el('div','micw','',w);
  const l=el('button','lg',sttName(m.lang),c);l.onclick=()=>{buzz(8);micStop();open_('micl')};
  const b=el('button','micb'+(m.on?' live':''),'',c);b.innerHTML=svg(m.on?'stop':'mic');b.setAttribute('aria-label',m.on?T('وقف'):T('تكلم'));b.onclick=()=>{buzz(10);micToggle()};
  const bad=MICERR[m.state];
  el('p','mst'+(bad?' err':''),bad?T(bad):!m.on?T('اضغط المايك وتكلم'):m.state==='listen'?T('أسمعك... تكلم'):T('لحظة...'),c);
  if(m.state==='noperm'){const a=el('button','dl',T('اسمح'),c);a.onclick=()=>{buzz(8);micAllow()}}else if(m.part)el('p','mpv',m.part,c).dir='auto';
  const r=el('div','micr','',w),key=(cls,name)=>{const k=el('button','key fn '+cls,'',r);k.setAttribute('aria-label',name);return k};
  const x=key('',T('حذف'));x.innerHTML=svg('del');let a,iv;const stop=()=>{clearTimeout(a);clearInterval(iv)};
  x.onpointerdown=e=>{e.preventDefault();stop();if(mc&&mc.on)return micStop();buzz(16);back();a=setTimeout(()=>{iv=setInterval(()=>{if(!x.isConnected)return stop();back()},70)},400)};
  x.onpointerup=x.onpointerleave=x.onpointercancel=stop;x.onclick=e=>{if(e.detail===0)back()};
  const s=key('sp',T('مسافة'));s.textContent=name();s.onclick=()=>{buzz(8);micStop();type(' ')};
  const g=key('send',T('إرسال'));g.innerHTML=svg(act);g.onclick=()=>{buzz(8);micStop();send()}}
function miclPanel(P){
  const cur=micLang(),list=(t,tags)=>{el('h3','',t,P);const c=el('div','card','',P);tags.forEach(tag=>{const b=el('button','li'+(tag===cur?' sel':''),'',c);el('b','',sttName(tag),b);
    b.onclick=()=>{buzz(8);micPick={k:lastLetters,tag};if(tag.startsWith('ar-'))S.set('sttAr',tag);open_('mic');micStart()}})};
  const other=[...new Set([...order(),'en','tr','fa','ur','hi','fr','de','es','ru'].filter(x=>x!=='ar').map(sttTag))];
  list(T('العربية'),ARS);list(T('لغات ثانية'),other)}

/* ===== لما ينفتح الكيبورد أو يتسكر ===== */
function toolsReset(again){endDrag();
  if(again){if(tm){tm.text=tm.out=tm.src=tm.shown='';tm.stale=0;tm.send=false;clearTimeout(trT)}return}
  if(mc){if(mc.on)Android.micStop();mc=null}
  if(tm){tm=null;clearTimeout(trT);Android.trEnd()}rx=null}
function toolsHide(){
  /* اللعبة تسكر الكيبورد بعد كل رسالة: نتذكر وضع الترجمة ونرجعه */
  if(tm)tmKeep={pkg:app.pkg,t:Date.now(),from:tm.from,to:tm.to};
  toolsReset(false);drawTr()}
function toolsBack(){drawTr();
  if(!tm&&!panel&&tmKeep&&tmKeep.pkg===app.pkg&&Date.now()-tmKeep.t<180000){const k=tmKeep;tmKeep=null;trOpen({from:k.from,to:k.to})}
  if(micAgain&&micAgain.pkg===app.pkg&&Date.now()-micAgain.t<60000){micAgain=null;if(!tm)micOpen()}}
