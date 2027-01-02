/* ===== الكيبورد الأبيض: نسخة خاصة تنفتح برمز =====
   المالك يسوي الرمز ويرسله. الرمز لشخص واحد، وبعد ما ينفتح يبقى بجواله وبحسابه حتى لو غيّر جواله */
Object.assign(MSG,{VCODE:'الرمز غلط، أو استخدمه شخص قبلك'});
const vipOn=()=>S.get('vip','')!==''||isOwner(),vipUse=()=>S.get('skin','')==='white'&&S.get('vip','')!=='';
const vShow=c=>c.slice(0,4)+'-'+c.slice(4);
function vipWear(on){if(on&&!S.get('vip',''))S.set('vip',ME?ME.uid:'x');S.set('skin',on?'white':'');ecoHook.forEach(f=>f())}
async function vipOpen(text){const c=String(text).toUpperCase().replace(/[^A-Z0-9]/g,'');if(c.length!==8)throw err('VCODE');
  try{await db('PATCH','/',{['vc/'+c+'/u']:ME.uid,['vc/'+c+'/n']:cut(ME.n||ME.u||'؟',24),['vip/'+ME.uid]:c})}catch(e){throw denied(e)?err('VCODE'):e}
  S.set('vip',ME.uid);vipWear(true)}
/* مع كل دخول: يرجع له لو غيّر جواله، وينشال لو المالك سحبه منه */
async function vipSync(){if(!ME||isOwner())return;const v=await db('GET','/vip/'+ME.uid).catch(e=>{if(denied(e))return undefined;throw e});
  if(v)S.set('vip',ME.uid);else if(v===null&&S.get('vip','')===ME.uid){S.del('vip');S.set('skin','')}}
/* بدون الحروف والأرقام اللي تتشابه: O و 0، I و 1 */
const vNew=()=>{const A_='ABCDEFGHJKMNPQRSTUVWXYZ23456789',r=crypto.getRandomValues(new Uint32Array(8));return [...r].map(x=>A_[x%A_.length]).join('')};
PAGE.vip={sub:1,t:'كيبورد خاص',r(m){const box=h('div');m.append(box);let typed='',codes=null;
  const locked=()=>{const f=field({t:T('الرمز'),ph:'XXXX-XXXX',max:12,dir:'ltr',ltr:1,v:typed});f.i.style.cssText='text-align:center;font-size:22px;letter-spacing:2px;text-transform:uppercase';
    const go_=btn(T('افتحه'),(e,b)=>{typed=f.i.value;if(!typed.trim())return f.i.focus();
      if(!ME){toast(T('ادخل لحسابك أول، حتى يبقى لك للأبد'),4000);return open_('auth')}
      busy(b,async()=>{await vipOpen(typed);snd('buy');toast(T('انفتح! صار كيبوردك من الحين'),3800);draw()})},'','key');
    f.i.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();go_.click()}};
    box.append(h('div.c',{style:'margin:18px 0 6px'},h('div',{style:'display:inline-block'},ki('key','r'))),h('p.lead.c',T('هذا الكيبورد ينفتح برمز يرسله لك خيال. الرمز لشخص واحد، وبعد ما تفتحه يبقى لك دايم.')),f,go_)};
  const open=()=>{const pv=preview({skin:'white'},.34);
    box.append(h('div',{style:'margin:4px 0 16px'},pv),list(tog({i:'kbd',t:T('استخدم الكيبورد الأبيض'),s:T('طفّه ويرجع شكلك القديم مثل ما كان'),on:vipUse(),set:v=>vipWear(v)})),
      h('h2',T('كيف يشتغل')),h('div.how',[T('الأرقام: اضغط مطوّل على حروف الصف الأول'),T('الإيموجي: اضغط مطوّل على 123'),T('المايك: اضغط مطوّل على المسافة'),T('تبديل اللغة: من آخر الشريط اللي فوق، أو اسحب على المسافة')].map(x=>h('div',h('span',x)))));
    if(isOwner())owner()};
  /* للمالك بس: يسوي رموز ويشوف منو فتحها */
  const owner=()=>{const l=h('div');box.append(h('h2',T('الرموز')),h('p.lead',T('كل رمز يشتغل لشخص واحد بس.')),btn(T('سوّي رمز جديد'),(e,b)=>busy(b,async()=>{const c=vNew();
      try{await db('PUT','/vc/'+c,{t:NOWTS})}catch(x){if(denied(x)){rulesSheet(1);throw err('OWNRULES')}throw x}
      const tx_=T('رمز الكيبورد الخاص: {c}',{c:vShow(c)})+'\n'+T('افتح SwiftType ← المظهر ← «عندك رمز خاص؟» واكتبه');
      sheet(h('h2',T('الرمز جاهز')),h('div.card.c',{style:'font:700 30px/1.4 Roboto,monospace;letter-spacing:3px',dir:'ltr'},vShow(c)),h('p.lead',T('أرسله لصاحبك. أول واحد يكتبه ينفتح له، وما يشتغل مع غيره.')),btn(T('أرسله'),()=>App.share(tx_),'','share'),btn(T('نسخ'),()=>copy(tx_),'s','copy'));load()}),'','plus'),l);
    const paint=()=>{const a=Object.entries(codes||{}).filter(x=>x[1]&&x[1].t).sort((x,y)=>y[1].t-x[1].t);clear(l);if(a.length)l.append(h('div',{style:'height:12px'}),list(a.map(([c,v])=>row({i:v.u?'user':'key',c:v.u?'g':'',t:h('span.ltr',vShow(c)),s:v.u?T('انفتح عند {n}',{n:v.n||'؟'}):T('لسه محد استخدمه'),x:h('button.act',{'aria-label':T('حذف'),html:svg('trash'),onclick:()=>sure(T(v.u?'تسحب الكيبورد منه؟':'تحذف الرمز؟'),T(v.u?'ينشال من عنده أول ما يفتح التطبيق.':'ما يشتغل بعدها مع أحد.'),T('احذفه'),async()=>{await db('PATCH','/',{['vc/'+c]:null,...(v.u?{['vip/'+v.u]:null}:{})});await load()})})}))))};
    const load=()=>db('GET','/vc').then(x=>{codes=x||{};paint()}).catch(()=>{});paint();load()};
  const draw=()=>{clear(box);vipOn()?open():locked()};
  return {show:draw}}};
/* آخر صفحة المظهر */
const vipEntry=()=>vipOn()?h('button.ban',{style:'margin:18px 0 0;background:var(--plate);box-shadow:none',onclick:()=>open_('vip')},ki('kbd',vipUse()?'r':''),tx(T('الكيبورد الأبيض'),vipUse()?T('شغّال الحين'):T('نسخة خاصة فيك')),ic('go','fl')):h('button.lk.q',{style:'margin-top:18px',onclick:()=>open_('vip')},T('عندك رمز خاص؟'));
