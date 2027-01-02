/* ===== الحسابات وقاعدة البيانات ===== */
const FB={key:'',url:'',g:''}; /* تتعبّى وقت البناء من أسرار GitHub: FB_KEY و FB_URL و FB_GOOGLE */
const LIVE=!!FB.key,EMU=FB.emu,QD='swifttype-bd50e.firebaseapp.com';
const IDT=(EMU?`http://${EMU}:9099/`:'https://')+'identitytoolkit.googleapis.com/v1/accounts:',STK=(EMU?`http://${EMU}:9099/`:'https://')+'securetoken.googleapis.com/v1/token?key='+FB.key,DBU=EMU?`http://${EMU}:9000`:FB.url,DBQ=EMU?'&ns=swifttype-bd50e-default-rtdb':'';
const mid=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,7);
const err=(code,x)=>Object.assign(new Error(code),{code,...x});
const wait={};
window.onHttp=(id,st,b)=>{const w=wait[id];if(!w)return;delete wait[id];clearTimeout(w.t);let j=null;try{j=JSON.parse(b)}catch(e){}
  if(st>=200&&st<300)w.ok(j);else{const m=j&&j.error;w.no(err(String(m&&m.message||(typeof m==='string'?m:'')),{st,raw:st?'':String(b||'')}))}};
const http=(m,u,b,ms)=>new Promise((ok,no)=>{const id=mid();wait[id]={ok,no,t:setTimeout(()=>{if(wait[id]){delete wait[id];no(err('',{st:0,raw:'Timeout'}))}},ms||25000)};App.http(id,m,u,b===undefined?'':JSON.stringify(b))});
const denied=e=>(e.st===401||e.st===403)&&!/expired|revoked/i.test(e.code||'');

/* الأخطاء بكلام يفهمه أي حد، ومعها الرمز لو السبب غريب */
const MSG={NOGOOGLE:'ما فيه حساب Google بجوالك. أضفه من إعدادات الجوال ثم الحسابات',GOOGLE:'ما ضبط الدخول عبر Google. جرّب مرة ثانية أو سوّ حساب سريع',INVALID_IDP_RESPONSE:'ما ضبط الدخول عبر Google. جرّب مرة ثانية أو سوّ حساب سريع',FEDERATED_USER_ID_ALREADY_LINKED:'حساب Google هذا مربوط بحساب ثاني عندنا',
EMAIL_EXISTS:'هذا الإيميل عنده حساب. ادخل بدل ما تسجل',INVALID_EMAIL:'اكتب الإيميل كامل، مثل name@gmail.com',INVALID_NEW_EMAIL:'اكتب الإيميل كامل، مثل name@gmail.com',INVALID_LOGIN_CREDENTIALS:'الإيميل أو كلمة السر غلط',INVALID_PASSWORD:'الإيميل أو كلمة السر غلط',EMAIL_NOT_FOUND:'الإيميل أو كلمة السر غلط',MISSING_PASSWORD:'اكتب كلمة السر',
WEAK_PASSWORD:'كلمة السر لازم 6 أحرف أو أكثر',PASSWORD_DOES_NOT_MEET_REQUIREMENTS:'كلمة السر ضعيفة، خلها أطول وفيها أرقام',TOO_MANY_ATTEMPTS_TRY_LATER:'محاولات كثيرة. انتظر كم دقيقة وجرّب',CREDENTIAL_TOO_OLD_LOGIN_AGAIN:'للأمان: سجّل خروج وادخل من جديد، وبعدها كرر الخطوة',USER_DISABLED:'هذا الحساب موقوف',OPERATION_NOT_ALLOWED:'طريقة الدخول هذي طافية من المطوّر',QUOTA_EXCEEDED:'الخدمة عليها ضغط، جرّب بعد شوي',
MEDIAMAX:'وصلت حد الصور والصوت لليوم (40). جرّب بكرة',OWNRULES:'حدّث قواعد Firebase أول',OLDMEDIA:'الصور لسه ما تشتغل. لازم المطوّر يحدّث القواعد',GMAX:'وصلت حد الصور والصوت لليوم (30). جرّب بكرة',MEDIAVER:'الصور والصوت للحسابات المؤكدة',NOSEND:'ما انرسلت، جرّب بعد شوي',NOMEDIA:'ما لقينا الملف، يمكن انحذف',TAKEN:'اسم المستخدم مأخوذ، جرّب غيره',NAME:'اسم المستخدم من 3 إلى 20: حروف إنجليزية وأرقام و _ بدون مسافات',RESERVED:'هذا الاسم محجوز للمطوّر',NONAME:'اكتب اسمك',SESSION:'انتهت جلستك، ادخل من جديد',OLDRULES:'هذي الميزة تفتح قريب',BANNED:'المطوّر وقفك من الكلام هنا',SLOW:'شوي شوي، انتظر ثانيتين',LINK:'الروابط ممنوعة بالشات العام',OFF:'المجتمع مو مربوط بهذي النسخة',login:'ادخل لحسابك أول'};
function why(e){const c=String(e&&e.code||'').split(/[ :]/)[0];if(own(MSG,c))return T(MSG[c]);
  if(e&&e.st===0){const r=e.raw||'';if(navigator.onLine===false)return T('ما فيه نت. شغّل الواي فاي أو بيانات الجوال');if(/Timeout/i.test(r))return T('النت بطيء، جرّب مرة ثانية');if(/SSL|Cert/i.test(r))return T('وقت الجوال أو تاريخه غلط. اضبطه تلقائي من الإعدادات وجرّب');if(/UnknownHost|Connect|Route|Socket/i.test(r))return T('النت شغال بس ما وصل للخادم. بدّل بين الواي فاي والبيانات أو طفّ الـ VPN');return T('ما قدرت أتصل')+' ('+(r.split(':')[0]||0)+')'}
  if(e&&denied(e))return T('ما عندك صلاحية لهذي الخطوة');
  return T('صار خطأ، جرّب بعد شوي')+' ('+(e&&(e.code||e.st||e.message)||'?')+')'}
function oops(e){if(e&&e.code==='CANCEL')return;if(!e||!e.code&&e.st===undefined)console.error(e);snd('err');toast(why(e),3800)}

/* ===== حسابي ===== */
let ME=S.json('acct',null),TK=null,TKp=null,RV=null; /* RV: هل قواعد البيانات الجديدة شغالة؟ */
let OWN=S.get('own','');
const isOwner=()=>!!ME&&!!ME.o,isQuick=()=>!!ME&&(ME.e||'').endsWith('@'+QD),trusted=()=>!!ME&&(!!ME.ok||isOwner());
const HOOK=[];function keep(a){ME=a;if(a)S.put('acct',a);else S.del('acct');HOOK.forEach(f=>f())}
function out(){keep(null);TK=null;PRF={};S.del('prf');ecoOut();App.note('');S.del('noteOn')}
function tok(force){if(!force&&TK&&TK.e>Date.now())return Promise.resolve(TK.t);if(TKp)return TKp;if(!ME||!ME.r)return Promise.reject(err('login'));
  return TKp=http('POST',STK,{grant_type:'refresh_token',refresh_token:ME.r}).then(r=>{TK={t:r.id_token,e:Date.now()+50*6e4};if(r.refresh_token&&r.refresh_token!==ME.r)keep({...ME,r:r.refresh_token});return TK.t},
    e=>{if(/TOKEN_EXPIRED|USER_DISABLED|USER_NOT_FOUND|INVALID_REFRESH_TOKEN/.test(e.code||'')){const d=/DISABLED/.test(e.code);out();throw err(d?'USER_DISABLED':'SESSION')}throw e}).finally(()=>{TKp=null})}
/* وقت الخادم من التوكن، حتى لو ساعة الجوال غلط */
function srvNow(){try{return JSON.parse(atob(TK.t.split('.')[1].replace(/-/g,'+').replace(/_/g,'/'))).iat*1000+Date.now()-(TK.e-50*6e4)}catch(e){return Date.now()}}
/* المسار لازم يبدأ بـ / ، بدونها يخرب عنوان الخادم نفسه */
const url=async(p,q='')=>{if(p[0]!=='/')p='/'+p;return DBU+p+'.json?auth='+encodeURIComponent(await tok())+DBQ+q};
async function db(m,p,b,q,ms){if(!LIVE)throw err('OFF');try{return await http(m,await url(p,q),b,ms)}catch(e){if(e.st===401&&/expired|revoked|Could not parse/i.test(e.code||'')){await tok(true);return http(m,await url(p,q),b,ms)}throw e}}
const auth=(a,b)=>LIVE?http('POST',IDT+a+'?key='+FB.key,b):Promise.reject(err('OFF'));
const okName=u=>{if(!/^[a-z0-9_]{3,20}$/.test(u))throw err('NAME');if(/^(admin|owner|khayal|swifttype|support)/.test(u)&&!isOwner())throw err('RESERVED')};
const okShow=n=>{if(!n)throw err('NONAME');if(!isOwner()&&/^\s*(?:خيال|khayal)\s*$|المالك|المطو[ّ]?ر|swift\s*type|admin|owner/i.test(n))throw err('RESERVED')};
const NOWTS={'.sv':'timestamp'};

/* بعد أي دخول ناجح: نجيب كل شي يخص الحساب */
async function enter(r){
  TK={t:r.idToken,e:Date.now()+50*6e4};const uid=r.localId,old=ME&&ME.uid===uid?ME:{};ME={uid,r:r.refreshToken,e:r.email||''};
  const [p,o,l]=await Promise.all([db('GET','/p/'+uid),db('GET','/owner').catch(()=>null),auth('lookup',{idToken:r.idToken}).catch(()=>null)]);
  const x=l&&l.users&&l.users[0]||{};if(typeof o==='string'){OWN=o;S.set('own',o)}
  keep({...old,uid,r:r.refreshToken,e:x.email||r.email||'',u:p&&p.u||'',n:p&&p.n||[...(r.displayName||'')].slice(0,24).join(''),a:p&&p.a||'',o:o===uid?1:0,ok:x.emailVerified||r.emailVerified?1:0,pv:(x.providerUserInfo||[]).map(y=>y.providerId)});
  S.set('skip','1');await sync().catch(()=>{});return ME}
/* تحديث صامت: هل تأكد الإيميل؟ وش طرق الدخول؟ */
async function refreshMe(){if(!ME||!LIVE)return;const l=await auth('lookup',{idToken:await tok()}),x=l&&l.users&&l.users[0];if(!x)return;const ok=x.emailVerified?1:0,was=ME.ok;if(ok&&!was)await tok(true);
  const pv=(x.providerUserInfo||[]).map(y=>y.providerId);if(ok!==ME.ok||x.email&&x.email!==ME.e||JSON.stringify(pv)!==JSON.stringify(ME.pv))keep({...ME,ok,e:x.email||ME.e,pv});return !!ok}
/* أرقام الكتابة اللي تطلع بصفحتك (العدد بس، مو الكلام). RQ: هل القواعد فيها مكانها؟ */
let RQ=null;
async function pubStats(){if(!ME||!ME.u||!ME.pub||!RV)return;
  try{if(!S.on('pubst')){if(S.get('qsent','')!=='off'){await db('DELETE','/q/'+ME.uid);S.set('qsent','off')}return}
    const v={n:stat().t||0,w:clamp(Math.round((S.json('spd',{})||{}).best||0),0,220)},key=ME.uid+':'+v.n+':'+v.w;
    if(S.get('qsent','')===key&&RQ!==0)return;
    await db('PUT','/q/'+ME.uid,{...v,t:NOWTS});RQ=1;S.set('qsent',key)}catch(e){if(denied(e)){RQ=0;S.del('qsent')}}}
async function sync(){if(!ME)return;await probe();if(!RV)return;
  if(isOwner()){await db('GET','/mm/'+ME.uid,undefined,'&shallow=true').then(()=>{RM=1},e=>{if(denied(e))RM=0});await db('GET','/rt',undefined,'&shallow=true').then(()=>db('GET','/mu',undefined,'&shallow=true')).then(()=>db('GET','/rv')).then(()=>db('GET','/vc',undefined,'&shallow=true')).then(()=>{RT=1},e=>{if(denied(e))RT=0})}const [u]=await Promise.all([db('GET','/u/'+ME.uid),ecoSync().catch(()=>{})]);
  const g=S.json('guest',{})||{},w=k=>ME[k]||(g[k]&&ITEMS.some(i=>i.v===g[k]&&has(i.id))?g[k]:'');S.del('guest');
  if(u)keep({...ME,b:u.b||'',c:u.c||w('c'),f:u.f||w('f'),nc:u.nc||w('nc'),bb:u.bb||w('bb'),j:u.j||0,pubv:u.v||0,a:ME.a||u.a||'',pub:1});else keep({...ME,c:w('c'),f:w('f'),nc:w('nc'),bb:w('bb'),pub:0});
  await vipSync().catch(()=>{});await botSync().catch(()=>{});await pubStats()}
/* القواعد الجديدة موجودة؟ */
async function probe(){if(RV!==null)return RV;const o=db('GET','/owner').then(x=>{if(typeof x!=='string')return;OWN=x;S.set('own',x);const v=ME&&ME.uid===x?1:0;if(ME&&(ME.o||0)!==v)keep({...ME,o:v})}).catch(()=>{});try{CFG=await db('GET','/cfg')||{};await o;RV=1}catch(e){if(denied(e)){await o;RV=0}else throw e}return RV}
let CFG={};
const G_=()=>new Promise((ok,no)=>{window.onGoogle=(t,e,w)=>t?ok(t):no(err(e==='cancel'?'CANCEL':e==='none'?'NOGOOGLE':'GOOGLE',{why:w}));App.google(FB.g)});
const A={ /* الدخول والحساب */
  up:async(e,p)=>{const r=await auth('signUp',{email:e,password:p,returnSecureToken:true});await enter(r);A.mail().catch(()=>{});return ME},
  in:async(e,p)=>enter(await auth('signInWithPassword',{email:e,password:p,returnSecureToken:true})),
  quick:async(u,p)=>{okName(u);let r;try{r=await auth('signUp',{email:u+'@'+QD,password:p,returnSecureToken:true})}catch(x){throw /EMAIL_EXISTS/.test(x.code)?err('TAKEN'):x}
    await enter(r);try{await A.claim(u,u)}catch(x){await auth('delete',{idToken:r.idToken}).catch(()=>{});out();throw x}return ME},
  google:async link=>{const t=await G_(),b={postBody:'id_token='+encodeURIComponent(t)+'&providerId=google.com',requestUri:'http://localhost',returnSecureToken:true,returnIdpCredential:true};if(link)b.idToken=await tok();
    const r=await auth('signInWithIdp',b);if(r.errorMessage)throw err(r.errorMessage);return enter(r)},
  mail:async()=>auth('sendOobCode',{requestType:'VERIFY_EMAIL',idToken:await tok()}),
  forgot:e=>auth('sendOobCode',{requestType:'PASSWORD_RESET',email:e}),
  /* كلمة سر لحساب داخل عبر Google، أو تغيير القديمة */
  pass:async p=>{const f=async()=>auth('update',{idToken:await tok(),password:p,returnSecureToken:true});let r;try{r=await f()}catch(e){if(/TOO_OLD/.test(e.code||'')&&(ME.pv||[]).includes('google.com')){const u=ME.uid;await A.google();if(ME.uid!==u)throw err('CREDENTIAL_TOO_OLD_LOGIN_AGAIN');r=await f()}else throw e}
    if(r.idToken)TK={t:r.idToken,e:Date.now()+50*6e4};keep({...ME,r:r.refreshToken||ME.r,pv:[...new Set([...(ME.pv||[]),'password'])]})},
  newMail:async e=>auth('sendOobCode',{requestType:'VERIFY_AND_CHANGE_EMAIL',idToken:await tok(),newEmail:e}),
  /* حجز اسم المستخدم ثم حفظه */
  claim:async(u,n)=>{okName(u);if(u!==ME.u)try{await db('PUT','/n/'+u,ME.uid)}catch(x){throw denied(x)?err('TAKEN'):x}const old=ME.u;await db('PUT','/p/'+ME.uid,{u,n:n||'',a:ME.a||''});if(old&&old!==u)db('DELETE','/n/'+old).catch(()=>{});keep({...ME,u,n:n||''})},
  free:async u=>{const v=await db('GET','/n/'+u);return !v||v===ME.uid},
  save:async f=>{const x={...ME,...f};if(x.u!==ME.u)okName(x.u);okShow(x.n);await A.claim(x.u,x.n);if(x.a!==ME.a)await db('PUT','/p/'+ME.uid+'/a',x.a||'');keep({...ME,...f});if(ME.pub&&RV)await A.join()},
  /* الصفحة العامة: تنكتب أول ما تدخل الشات العام أو تشارك نتيجتك */
  join:async()=>{if(!await probe())throw err('OLDRULES');if(!ME.j){const j=await db('GET','/u/'+ME.uid+'/j');if(j)keep({...ME,j})}const v=Date.now(),o={u:ME.u,n:ME.n||ME.u,a:await small(ME.a),b:ME.b||'',c:ME.c||'',f:isOwner()?'owner':ME.f||'',nc:ME.nc||'',v:NOWTS,k:!!ME.ok||isOwner()};if(ME.bb)o.bb=ME.bb;if(!ME.j)o.j=NOWTS;
    await db('PATCH','/u/'+ME.uid,o);keep({...ME,pub:1,j:ME.j||v,pubv:v});PRF[ME.uid]={...o,v,j:ME.j}},
  remove:async()=>{const u=ME.uid,t=await tok(),d=p=>db('DELETE',p).catch(e=>{if(!denied(e))throw e});await d('/m/'+u);await d('/rt/'+u);await d('/hi/'+u);await d('/mm/'+u);await d('/i/'+u);await d('/vip/'+u);if(RV){const g=Object.entries(await db('GET','/g')||{}).filter(([,x])=>x&&x.u===u);for(let n=0;n<g.length;n+=8)await Promise.all(g.slice(n,n+8).map(([k,x])=>delMsg(k,x).catch(()=>d('/g/'+k))));await folWipe(u);for(const p of ['/q/','/u/','/e/','/s/','/o/','/gl/','/gk/'])await d(p+u)}if(ME.u)await d('/n/'+ME.u);await d('/p/'+u);await auth('delete',{idToken:t});out()}};
/* صورة صغيرة خفيفة، حتى ما يثقل الشات على الناس */
function small(a,S_=160,max=13000){return new Promise(ok=>{if(!okPic(a))return ok('');if(a.length<=max)return ok(a);const i=new Image();i.onerror=()=>ok('');i.onload=()=>{const c=document.createElement('canvas');c.width=c.height=S_;c.getContext('2d').drawImage(i,0,0,S_,S_);let q=.84,r;do{r=c.toDataURL('image/jpeg',q);q-=.1}while(r.length>max&&q>.25);ok(r.length<=max?r:'')};i.src=a})}

/* ===== صفحات الناس: تنحفظ مؤقتاً، وتتحدث لما يغير صاحبها شي ===== */
let PRF=S.json('prf',{})||{};const PRq={};
const savePrf=()=>{const k=Object.keys(PRF).sort((a,b)=>(PRF[b]._||0)-(PRF[a]._||0)).slice(0,40),o={};k.forEach(x=>o[x]=PRF[x]);if(!S.put('prf',o))S.del('prf')};let pT=0;
function profile(u,v){const p=PRF[u];if(p&&(!v||(p.v||0)>=v))return Promise.resolve(p);if(PRq[u])return PRq[u];
  return PRq[u]=db('GET','/u/'+u).then(x=>{if(x){x._=Date.now();if(v&&!(x.v>=v))x.v=v;PRF[u]=x;clearTimeout(pT);pT=setTimeout(savePrf,1500)}return x||null}).finally(()=>{delete PRq[u]})}

/* ===== قناة مفتوحة: الرسائل توصل لحظتها. لو انقطعت ترجع لحالها، ولو ما نفعت نسأل كل كم ثانية ===== */
const LV={};
window.onStream=(id,type,data)=>{const s=LV[id];if(s)s.got(type,data)};
function live(path,q,on,fail){let id='',dead=false,bad=0,poll=0,t=0,re=0;const st={v:null};
  const put=(p,d,patch)=>{const k=p.split('/').filter(Boolean);if(!k.length){if(patch)st.v={...(st.v||{}),...d};else st.v=d}else{if(!st.v||typeof st.v!=='object')st.v={};let o=st.v;k.slice(0,-1).forEach(x=>o=o[x]&&typeof o[x]==='object'?o[x]:o[x]={});const z=k[k.length-1];if(d===null)delete o[z];else if(patch&&o[z]&&typeof o[z]==='object')Object.assign(o[z],d);else o[z]=d}on(st.v,k[0]||'',k.length?own(st.v||{},k[0]):st.v)};
  const ask=async()=>{try{const v=await db('GET',path,undefined,q);if(dead)return;bad=0;st.v=v;on(v,'',v)}catch(e){if(!dead&&denied(e)&&fail){stop();fail(e)}else if(!st.v&&fail&&!dead)fail(e,true)}};
  const start=async()=>{if(dead)return;try{const u=await url(path,q);if(dead)return;id=mid();LV[id]={got};App.stream(id,u)}catch(e){if(fail&&!st.v)fail(e,true);again()}};
  const again=()=>{if(dead)return;bad++;clearTimeout(t);if(bad>2&&!poll){ask();poll=setInterval(()=>{if(!document.hidden)ask()},6000)}t=setTimeout(start,Math.min(60000,[400,2500,8000,25000][Math.min(3,bad-1)]))};
  const got=(type,data)=>{if(dead)return;if(type==='put'||type==='patch'){bad=re=0;if(poll){clearInterval(poll);poll=0}try{const j=JSON.parse(data);put(j.path,j.data,type==='patch')}catch(e){}}
    else if(type==='cancel'||type==='close'&&/^40[13]$/.test(data)){delete LV[id];if(type==='close'&&!re){re=1;tok(true).then(start,again);return}stop();if(fail)fail(err('',{st:401}))}
    else if(type==='auth_revoked'){App.unstream(id);delete LV[id];tok(true).then(start,again)}
    else if(type==='close'){delete LV[id];again()}};
  const stop=()=>{dead=true;clearTimeout(t);clearInterval(poll);if(id){delete LV[id];App.unstream(id)}};
  start();return {stop,st}}
