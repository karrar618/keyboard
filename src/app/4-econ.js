/* ===== النقاط والمهام والمتجر ===== */
/* النقاط تشتغل حتى بدون حساب، ولما تدخل بحسابك تنحفظ معه وترجع لك بأي جوال */
const ITEMS=[['neon','f',100,'نيون'],['ice','f',200,'جليد'],['sakura','f',300,'ساكورا'],['flame','f',450,'لهب'],['royal','f',700,'ملكي'],['shadow','f',1000,'أجنحة الظل'],['galaxy','f',1500,'مجرة'],
['n_rose','n',150,'وردي'],['n_ice','n',250,'ثلجي'],['n_gold','n',400,'ذهبي'],['n_rgb','n',800,'RGB متحرك'],
['c_night','c',0,'ليل'],['c_dawn','c',0,'شروق'],['c_sea','c',120,'بحر'],['c_grid','c',200,'نيون سيتي'],['c_space','c',300,'فضاء'],['c_gold','c',500,'ذهب'],
['b_gold','b',1500,'ذهبية'],['b_ocean','b',2000,'محيط'],['b_fire','b',2500,'نارية'],['b_galaxy','b',3500,'مجرة'],['b_royal','b',5000,'ملكية']].map(([id,k,p,n])=>({id,k,p,n,v:k==='f'?id:id.slice(2)}));
const item=id=>ITEMS.find(x=>x.id===id);
const stat=()=>S.json('stats',{})||{},wordsAll=()=>stat().t||0,wordsDay=(k=dayKey())=>(stat().d||{})[k]||0;
const cnt=()=>{const c=S.json('cnt',{})||{};return c.k===dayKey()?c:{...c,k:dayKey(),m:0,s:0}},bump=(k,all)=>{weekBase();const c=cnt();c[k]=(c[k]||0)+1;c[all]=(c[all]||0)+1;S.put('cnt',c)};
/* [الرمز، النقاط، العنوان، الشرح، أنجزها؟، وين يروح، التقدم] */
const TASKS=[
['on',30,'شغّل الكيبورد','فعّله واختره من إعدادات الجوال',()=>App.state()>1,()=>go('home')],
['acc',30,'سوّ حسابك','بضغطة عبر Google أو بحساب سريع',()=>!!(ME&&ME.u),()=>open_('auth')],
['mail',40,'أكّد إيميلك','افتح الرابط اللي يوصلك',()=>!!ME&&!!ME.ok,()=>open_(ME?'verify':'auth')],
['pic',20,'حط صورة لحسابك','',()=>!!(ME&&ME.a),()=>open_(ME?'edit':'auth')],
['bio',10,'اكتب نبذة عنك','سطر يشوفه الناس في صفحتك',()=>!!(ME&&ME.b),()=>open_(ME?'edit':'auth')],
['theme',10,'غيّر شكل الكيبورد','اختر سمة أو صورة أو إضاءة',()=>S.get('theme',null)!==null||!!S.get('fx','')||S.get('bgimg',null)!==null,()=>go('look')],
['phr',10,'أضف عبارة جاهزة','جملة تكتبها دايم وتبيها بضغطة',()=>S.get('phr',null)!==null,()=>open_('phr')],
['spd',20,'سوّ اختبار السرعة','ثلاثين ثانية بس',()=>(cnt().st||0)>0,()=>open_('speed')],
['wpm',50,'وصّل 30 كلمة بالدقيقة','في اختبار السرعة',()=>(S.json('spd',{}).best||0)>=30,()=>open_('speed'),()=>[S.json('spd',{}).best||0,30]],
['msg',20,'أول رسالة بالشات العام','سلّم على الناس',()=>(cnt().mt||0)>0,()=>go('social')],
['w1',60,'اكتب 500 كلمة','بالكيبورد في أي مكان',()=>wordsAll()>=500,null,()=>[wordsAll(),500]],
['w2',150,'اكتب 2,000 كلمة','بالكيبورد في أي مكان',()=>wordsAll()>=2000,null,()=>[wordsAll(),2000]],
['w3',600,'اكتب 10,000 كلمة','بالكيبورد في أي مكان',()=>wordsAll()>=10000,null,()=>[wordsAll(),10000]],
['share',20,'أرسل التطبيق لصديق','',()=>S.on('shared','0'),()=>{shareApp()}]
].map(([id,p,t,s,done,go_,prog])=>({id,p,t,s,done,go:go_,prog}));
const DAILY=[
['d1',10,'حضور اليوم','',()=>true],
['d2',25,'اكتب 100 كلمة','بالكيبورد في أي مكان',()=>wordsDay()>=100,null,()=>[wordsDay(),100]],
['d3',15,'اختبار سرعة واحد','',()=>(cnt().s||0)>0,()=>open_('speed')],
['d4',10,'تكلم بالشات العام','',()=>(cnt().m||0)>0,()=>go('social')]
].map(([id,p,t,s,done,go_,prog])=>({id,p,t,s,done,go:go_,prog,day:1}));
/* أسبوعية: تتجدد كل سبت */
const weekStart=()=>{const d=new Date();d.setHours(12,0,0,0);d.setDate(d.getDate()-(d.getDay()+1)%7);return d},weekKey=()=>dayKey(weekStart());
const weekDays=()=>{const s=weekStart(),o=[];for(let i=0;i<7;i++){const d=new Date(s);d.setDate(s.getDate()+i);o.push(dayKey(d))}return o};
/* العدادات الكلية أول الأسبوع، حتى نحسب شنو صار فيه بس */
const weekBase=()=>{let b=S.json('wbase',null);if(!b||b.k!==weekKey()){const c=cnt();b={k:weekKey(),mt:c.mt||0,st:c.st||0};S.put('wbase',b)}return b};
const weekN=k=>Math.max(0,(cnt()[k]||0)-weekBase()[k]),weekWords=()=>weekDays().reduce((a,k)=>a+wordsDay(k),0),weekLogins=()=>{const w=wk();return (w.days||[]).length};
const WEEKLY=[
['k1',150,'اكتب 2,000 كلمة هالأسبوع','بالكيبورد في أي مكان',()=>weekWords()>=2000,null,()=>[weekWords(),2000]],
['k2',80,'5 اختبارات سرعة','',()=>weekN('st')>=5,()=>open_('speed'),()=>[weekN('st'),5]],
['k3',80,'20 رسالة بالشات العام','بدون تكرار وإزعاج',()=>weekN('mt')>=20,()=>go('social'),()=>[weekN('mt'),20]],
['k4',200,'احضر 5 أيام هالأسبوع','استلم حضور اليوم',()=>weekLogins()>=5,null,()=>[weekLogins(),5]]
].map(([id,p,t,s,done,go_,prog])=>({id,p,t,s,done,go:go_,prog,week:1}));
/* حضور اليوم يتضاعف كل يوم ورا الثاني: 10، 20، 40، 80، ثم 160. لو فاتك يوم يرجع 10 */
const loginPts=n=>10*2**Math.min(Math.max(n,1)-1,4);
const shareApp=()=>{S.set('shared','1');App.share(T('كيبورد عربي يصلّح الكتابة داخل الألعاب، وفيه سمات وإضاءة وشات عام:')+'\n'+MAKER.site)};

const ECO0=()=>({t:{},o:{},p:0,d:'',g:{},s:0,sd:''});
let ECO={...ECO0(),...(S.json('eco',null)||{})};
const ecoHook=[];
const earned=e=>TASKS.reduce((a,x)=>a+(e.t[x.id]?x.p:0),0)+(e.p||0),spent=e=>ITEMS.reduce((a,x)=>a+(e.o[x.id]?x.p:0),0),coins=()=>earned(ECO)-spent(ECO);
const has=id=>{const i=item(id);return !!i&&(i.p===0||!!ECO.o[id])};
const today=()=>{const k=dayKey();if(ECO.d!==k){ECO.d=k;ECO.g={}}return ECO.g};
const wk=()=>{if(!ECO.w||ECO.w.k!==weekKey())ECO.w={k:weekKey(),g:{},days:[]};return ECO.w};
const got=x=>x.week?!!wk().g[x.id]:x.day?!!today()[x.id]:!!ECO.t[x.id];
const ready=()=>[...DAILY,...WEEKLY,...TASKS].filter(x=>!got(x)&&x.done());
let ecoT=0;
function ecoSave(){S.put('eco',ECO);ecoHook.forEach(f=>f());clearTimeout(ecoT);ecoT=setTimeout(()=>ecoPush().catch(()=>{}),1200)}
function streak(){const y=new Date();y.setDate(y.getDate()-1);const live_=ECO.sd===dayKey()||ECO.sd===dayKey(y);return live_?ECO.s:0}
function claim(x){const n=claim_(x);if(n)snd('coin');return n}
function claim_(x){if(got(x)||!x.done())return 0;let n=x.p;
  if(x.week){wk().g[x.id]=1;ECO.p+=n;ecoSave();return n}
  if(x.day){today()[x.id]=1;if(x.id==='d1'){const s=streak();ECO.s=s+1;ECO.sd=dayKey();n=loginPts(ECO.s);const w=wk();if(!w.days.includes(dayKey()))w.days.push(dayKey())}ECO.p+=n}else ECO.t[x.id]=1;
  ecoSave();return n}
function buy(id){const i=item(id);if(!i||has(id)||coins()<i.p)return false;ECO.o[id]=1;ecoSave();snd('buy');return true}
/* المزامنة مع الحساب */
const dayN=()=>Math.floor(Date.now()/864e5);
async function ecoPush(){if(!ME||!RV||ECO.u!==ME.uid)return;const j=ECO.j||dayN(),e={t:{},o:{},p:Math.min(ECO.p,1000+500*(dayN()-j+1)),j};for(const k in ECO.t)if(ECO.t[k])e.t[k]=true;for(const k in ECO.o)if(ECO.o[k]&&item(k)&&item(k).p)e.o[k]=true;
  const s=JSON.stringify([e.t,e.o,e.p]);if(s===ECO.x)return;if(!Object.keys(e.t).length&&!e.p)return;await db('PUT','/e/'+ME.uid,e);ECO.x=s;ECO.j=j;S.put('eco',ECO)}
async function ecoSync(){const r=await db('GET','/e/'+ME.uid)||{},a=ECO,e={...ECO0(),...a,t:{...a.t},o:{},j:r.j,u:ME.uid,x:''};
  for(const k in r.t||{})e.t[k]=1;for(const k in r.o||{})e.o[k]=1;e.p=Math.max(a.p||0,r.p||0);
  for(const k in a.o)if(a.o[k]&&!e.o[k]){e.o[k]=1;if(earned(e)<spent(e))delete e.o[k]}
  ECO=e;S.put('eco',ECO);ecoHook.forEach(f=>f());await ecoPush()}
function ecoOut(){ECO=ECO0();S.put('eco',ECO);ecoHook.forEach(f=>f())}

/* شكلي: من الحساب، أو محفوظ بالجوال لو ما عندي حساب */
const mine=()=>{const g=S.json('guest',{})||{};return ME?{...ME,k:!!ME.ok||isOwner(),f:isOwner()?'owner':ME.f}:{n:'',u:'',a:'',...g}};
const bubCls=p=>p&&p.bb&&/^(gold|ocean|fire|galaxy|royal)$/.test(p.bb)?'bub-'+p.bb:'';
const nameCls=p=>p&&p.nc&&/^(rose|ice|gold|rgb)$/.test(p.nc)?'nc-'+p.nc:'';
async function wear(k,v){const o={[{f:'f',n:'nc',c:'c',b:'bb'}[k]]:v};if(!ME){S.put('guest',{...S.json('guest',{}),...o});ecoHook.forEach(f=>f());return}
  keep({...ME,...o});if(ME.pub&&RV){try{ECO.x='';await ecoPush();await db('PATCH','/u/'+ME.uid,{...o,v:NOWTS})}catch(e){console.warn('wear',e.code,e.st)}}}
