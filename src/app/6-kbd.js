/* ===== إعدادات الكيبورد: كل ميزة في قسمها، وفوق خانة تدور لك على أي إعداد ===== */
const lname=g=>g==='ar'?'العربية':L[g][0];
const TTL=[[60,'دقيقة'],[120,'دقيقتين'],[300,'5 دقايق'],[0,'ما تختفي']],ttlName=()=>T((TTL.find(x=>x[0]===+S.get('chipT',120))||TTL[1])[1]);
const shotName=()=>({on:T('شغّال'),off:T('طافي'),ask:T('طافي'),part:T('ناقص إذن')})[App.shotsState()]||'';
/* الأرقام على الحروف تغني عن صف الأرقام: نشيله حتى يكبر الكيبورد، ونرجعه لو طفاها */
function setNk(v){if(v&&S.on('num')){S.set('num','0');S.set('numA','1');toast(T('شلنا صف الأرقام حتى تكبر الأزرار، وتقدر ترجعه بأي وقت'),4200)}else if(!v&&S.get('numA','')==='1'){S.set('num','1');S.del('numA')}else return;const e=now();if(e&&e.show)e.show()}
const GROUPS=()=>[
['الأداء',[
  ['bolt','وضع الجوال الضعيف','يطفي الحركات والإضاءة حتى يخف التطبيق والكيبورد',{k:'lite',d:WEAK?'1':'0',then:setLite}]]],
['الترجمة والمايك',[
  ['tr','الترجمة','تكتب بلغتك وتنرسل بلغة ثانية',{k:'trOn'}],
  ['mic','المايك','تتكلم ويصير كلامك كتابة',{k:'micOn'}],
  ['globe','لغات الترجمة والمايك','نزّل اللغات واختار لهجتك',{go:'tr'}]]],
['اللغات والكتابة',[
  ['globe','لغات الكيبورد','اللغات اللي تتنقل بينها وترتيبها',{go:'langs',v:String(myLangs().length)}],
  ['talk','عبارات جاهزة','جمل تكتبها دايم، تنرسل بضغطة',{go:'phr'}],
  ['short','الاختصارات','حرفين يصيرون جملة كاملة',{go:'short'}],
  ['dict','قاموسي','كلمات تعلّمها الكيبورد منك',{go:'dict'}],
  ['text','خانة الاقتراحات','تكمّل لك الكلمة وأنت تكتب',{k:'sug'}],
  ['star','تعلّم كلماتي','يحفظها بجوالك فقط',{k:'learn'}],
  ['emoji','إيموجي مع الكلمة','اكتب ضحك، وتطلع 😂 فوق تضغطها',{k:'emo'}],
  ['num','حاسبة سريعة','تكتب 25×4= ويطلع الجواب فوق',{k:'calc'}],
  ['abc','أول حرف كبير','باللغات اللاتينية، بداية كل جملة',{k:'caps'}],
  ['num','أرقام ١٢٣','صف الأرقام بالعربي أو الفارسي',{k:'dig',d:'0'}],
  ['move','المؤشر من المسافة','اضغط مطوّل على المسافة وحرّك إصبعك',{k:'spc'}]]],
['داخل الألعاب',[
  ['game','تصحيح العربي للألعاب','يصلّح الحروف المقطّعة والمقلوبة',{go:'games'}],
  ['swap','قلب اتجاه الكلام','خلّه شغال. طفّه بس لو لعبة تعرض الكلام مقلوب',{k:'rev'}],
  ['short','رتّب الأسطر الطويلة','الكلام الطويل ينقرا من فوق لتحت',{k:'wrap'}],
  ['size','طول السطر','غيّره لين تطلع الأسطر مرتبة بلعبتك',{f:'wrapN',v:T('{n} حرف',{n:+S.get('wrapN',22)||22})}],
  ['tune','طريقة فصل الأسطر','إذا الأسطر تلخبطت غيّر طول السطر، أو جرّب الطريقة الثانية',{f:'brk',v:T({u:'طريقة 2',s:'بدون سطر جديد'}[S.get('brk','')]||'طريقة 1')}]]],
['الحافظة والخصوصية',[
  ['clip','آخر نسخة فوق الأزرار','تنسخ أي شي وتلصقه بضغطة',{k:'chip'}],
  ['clock','تختفي بعد','لو ما لصقتها',{f:'ttl',v:ttlName()}],
  ['shot','السكرين شوت بالحافظة','تاخذ سكرين وتلصقه بأي مكان بضغطة',{go:'shots',v:shotName()}],
  ['mask','وضع التخفي','ما يحفظ كلماتك ولا نسخك لين تطفيه',{k:'inc',d:'0'}]]],
['الحجم والضغط',[
  ['size','حجم الكيبورد','الطول والعرض واليد الواحدة',{go:'size'}],
  ['num','صف الأرقام','طفّه وتكسب مساحة',{k:'num'}],
  ['abc','الأرقام على الحروف','اضغط مطوّل على الحرف ويصير رقم، مثل ض يصير 1',{k:'nk',d:'0',then:setNk}],
  ['emoji','زر إيموجي تحت','يطلع جنب زر اللغة',{k:'emk',d:'0'}],
  ['globe','الإيموجي من زر اللغة','اضغط مطوّل على زر اللغة ويفتح',{k:'emg',d:'0'}],
  ['sound','الصوت والهزاز','ثمان أصوات وثلاث قوى',{go:'press'}],
  ['up','تكبير الحرف عند الضغط','يطلع الحرف فوق إصبعك',{k:'tip'}]]],
['أدوات',[
  ['sound','أصوات التطبيق','نغمة لما تدخل قسم أو تضغط خانة',{k:'appSnd'}],
  ['kbd','غيّر الكيبورد','ارجع لكيبوردك القديم',{f:'pick'}],
  ['wand','زخرفة الأسماء','أشكال لاسمك في الألعاب',{go:'decor'}],
  ['bolt','اختبار السرعة','كم كلمة تكتب بالدقيقة',{go:'speed'}],
  ['stats','إحصائياتي','كم كتبت ووش أكثر كلماتك',{go:'stats'}],
  ['back_','نسخة احتياطية','احفظ إعداداتك وانقلها لجوال ثاني',{go:'backup'}]]]];
const GCAP={'الأداء':'bolt','الترجمة والمايك':'tr','اللغات والكتابة':'text','داخل الألعاب':'game','الحافظة والخصوصية':'clip','الحجم والضغط':'size','أدوات':'tune'};
const pickOne=(title,lead,opts,cur,set)=>sheet(h('h2',title),h('p.lead',lead),list(opts.map(([v,n])=>row({t:n,x:v===cur?ic('done','red'):h('span'),go:()=>{set(v);shut();now().show()}}))));
const ACT={pick:()=>App.pick(),wrapN:()=>pickOne(T('طول السطر'),T('غيّره لين تطلع الأسطر مرتبة بلعبتك'),[16,18,20,22,24,26,28,32,36].map(n=>[n,T('{n} حرف',{n})]),+S.get('wrapN',22)||22,v=>S.set('wrapN',v)),
  brk:()=>pickOne(T('طريقة فصل الأسطر'),T('إذا الأسطر تلخبطت غيّر طول السطر، أو جرّب الطريقة الثانية'),[['n',T('طريقة 1')],['u',T('طريقة 2')],['s',T('بدون سطر جديد'),T('لو اللعبة ترسل الرسالة لحالها')]],({u:'u',s:'s'})[S.get('brk','')]||'n',v=>S.set('brk',v)),
  ttl:()=>sheet(h('h2',T('تختفي بعد')),h('p.lead',T('آخر شي نسخته يطلع فوق الأزرار، ويروح لحاله لو ما لصقته. يبقى موجود في الحافظة.')),list(TTL.map(([v,n])=>{const on=+S.get('chipT',120)===v;return row({t:T(n),x:on?ic('done','red'):h('span'),go:()=>{S.set('chipT',v);shut();now().show()}})})))};
const setRow=([i,t,s,o])=>o.k?keyTog(o.k,{i,t:T(t),s:T(s),then:o.then},o.d||'1'):row({i,t:T(t),s:T(s),v:o.v,go:()=>o.f?ACT[o.f]():open_(o.go)});
/* ===== البحث: كل شي بالتطبيق، بالاسم أو بكلمات ثانية يدور فيها الناس ===== */
const ALSO={'الترجمة':'ترجم translate translation','المايك':'ميكروفون تسجيل صوتي voice mic','إيموجي مع الكلمة':'ايموجي سمايل وجوه ضحك emoji','لغات الكيبورد':'لغه لغات language','حجم الكيبورد':'ارتفاع عرض طول يد size height','الصوت والهزاز':'اهتزاز رجه vibration sound','تصحيح العربي للألعاب':'مقلوب مقطع العاب لعبه game','رتّب الأسطر الطويلة':'سطر اسطر line','قلب اتجاه الكلام':'مقلوب معكوس reverse','السكرين شوت بالحافظة':'لقطه شاشه screenshot','آخر نسخة فوق الأزرار':'حافظه نسخ لصق clipboard paste','وضع الجوال الضعيف':'ثقيل يعلق بطيء لاق تهنيق lag slow lite','وضع التخفي':'خصوصيه سري incognito','نسخة احتياطية':'نقل حفظ backup','زخرفة الأسماء':'زخرفه اسم decor','اختبار السرعة':'سرعه speed wpm','الأرقام على الحروف':'رقم ارقام ضغطه مطوله number long press','صف الأرقام':'رقم ارقام number row','قاموسي':'كلمات dictionary'};
/* وين تأشر: بعد ما تنفتح الصفحة نوصل للسطر المطلوب ونحدده */
function spot(t){setTimeout(()=>{const e=now(),w=T(t),x=e&&[...e.m.querySelectorAll('b,h2,span')].find(b=>b.textContent===w);if(!x)return;const r=x.closest('.row,.set,button,label')||x;r.scrollIntoView({block:'center'});r.classList.add('spot');setTimeout(()=>r.classList.remove('spot'),2400)},450)}
/* من «اسأل» تنفتح المظهر فوق المحادثة، وزر الرجوع يرجعه لها */
const look_=t=>()=>{lookTab=t;if(now()&&now().name==='ask')open_('lookin');else go('look')},at_=(p,t)=>()=>{PAGE[p].sub?open_(p):go(p);if(t)spot(t)},mine_=p=>()=>open_(ME?p:'auth');
const FEATS=()=>[
  ['theme','سمات','ثيم سمه الوان theme themes',look_('th')],['theme','لون الكيبورد','لون الوان color colour',look_('col')],
  ['light','الإضاءة','rgb اضاءه لايت حركه light',look_('fx')],['kbd','شكل الأزرار','مفاتيح حواف حجم الاحرف keys',look_('key')],
  ['key','كيبورد خاص','رمز باسورد ابيض خاص code white private',()=>open_('vip')],['text','خط الأزرار','خط فونت font',look_('font')],['img','صورة الخلفية','خلفيه صوره wallpaper background',look_('bg')],
  ['share','مشاركة السمة','ارسل ثيم share',look_('th')],
  ['sound','مستوى الصوت','صوت اصوات sound volume',at_('press','مستوى الصوت')],['vib','الهزاز','هزاز اهتزاز رجه قوه vibration',at_('press','الهزاز')],
  ['abc','ترتيب الأحرف العربية','حروف كيبورد عربي arabic layout',at_('langs','ترتيب الأحرف العربية')],
  ['clock','مدة الضغط المطوّل','ضغطه مطوله long press',at_('press','مدة الضغط المطوّل')],
  ['tr','اللغات المنزّلة','تنزيل لغه ترجمه download',at_('tr','اللغات المنزّلة')],['mic','لهجتك بالمايك','لهجه عراقي سعودي خليجي مصري شامي dialect',at_('tr','لهجتك بالمايك')],
  ['dots','ترتيب أزرار الشريط','ازرار فوق ترتيب سحب toolbar',at_('tr','رجّع ترتيب أزرار الشريط')],
  ['globe','لغة التطبيق','لغه عربي انجليزي تركي language',()=>open_('lang')],
  ['people','الشات العام','دردشه سوالف مجتمع chat',()=>open_('chat')],['cup','المتصدرين','ترتيب اسرع leaderboard top',()=>open_('top')],
  ['bag','متجر الإطارات','اطارات اطار غلاف لون الاسم frames shop',()=>open_('shop')],['tasks','المهام','مهام نقاط حضور tasks points coins',()=>open_('tasks')],
  ['user','تعديل البروفايل','صوره اسم نبذه يوزر حساب profile avatar',()=>open_(!ME?'auth':ME.u?'edit':'name')],
  ['people','المتابعين','متابعه يتابع تابع followers follow',()=>ME&&ME.u?open_('fol',{u:ME.uid,k:'fr'}):open_(ME?'name':'auth')],
  ['crown','المطوّر','خيال كرار صاحب التطبيق developer owner',()=>open_('maker')],
  isOwner()?['people','المستخدمين','متصل متصلين عدد users online',()=>open_('crowd')]:['talk','مراسلة المطوّر','تواصل اقتراح دعم support contact',()=>open_('talk')],
  ['bulb','اسأل سويفت','مساعده ذكاء اصطناعي ai سؤال استفسار كيف تعليم شرح help',()=>open_('ask')],['bug','عندك مشكلة؟','خلل تعليق مشكله bug',()=>problem()],
  ['lock','كلمة السر','باسورد رمز password',mine_('password')],['mail','الإيميل','ايميل بريد email',mine_('email')],
  ['bell','الإشعارات','اشعارات تنبيه notifications',ME?at_('settings',isOwner()?'إشعار بالرسائل الجديدة':'إشعار لما يرد المطوّر'):()=>open_('auth')],
  ...(ME?[['back_','تسجيل الخروج','خروج logout sign out',at_('settings','تسجيل الخروج')],['user','حذف حسابي','مسح الغاء حساب delete account',at_('settings','حذف حسابي')],
    ...(LIVE?[['people','أبين إني متصل','متصل اونلاين اخفاء online خصوصيه',at_('settings','أبين إني متصل')]]:[])]:[['user','دخول أو حساب جديد','تسجيل دخول جوجل حساب login google',()=>open_('auth')]]),
  ['shield','وش يعرف عنك الكيبورد؟','خصوصيه امان privacy',()=>open_('privacy')],['mute','المكتومين','كتم حظر mute block',()=>open_('muted')],
  ['load','التحديثات','تحديث نسخه اصدار update version',()=>open_('update')],['star','سجل التحديثات','وش الجديد جديد ميزات changelog whats new',()=>whatsNew()],['info','عن التطبيق','حول رخص about',()=>open_('about')],
  ['share','أرسل التطبيق لربعك','مشاركه رابط تحميل share link',shareApp],['heart','ادعم خيال','دعم تقييم قيم نجوم rate support',()=>supportSheet()],['gear','الإعدادات','اعدادات settings',()=>open_('settings')]];
function findList(f){const words=f.split(/\s+/),out=[],seen=new Set();
  /* «الحافظة» تلقى «حافظة» */
  const in_=(s,w)=>s.includes(w)||w.startsWith('ال')&&w.length>4&&s.includes(w.slice(2));
  const score=(t,more)=>{const a=nrm(T(t)+' '+t),b=a+' '+nrm(more);return !words.every(w=>in_(b,w))?0:a.startsWith(f)||nrm(T(t)).startsWith('ال'+f)?3:words.every(w=>in_(a,w))?2:1};
  for(const x of GROUPS().flatMap(([,l])=>l)){const s=score(x[1],T(x[2])+' '+x[2]+' '+(ALSO[x[1]]||''));if(s){seen.add(x[1]);out.push([s,()=>setRow(x)])}}
  for(const [i,t,k,go_] of FEATS()){if(seen.has(t))continue;const s=score(t,k);if(s)out.push([s,()=>row({i,t:T(t),go:go_})])}
  return out.sort((a,b)=>b[0]-a[0]).map(x=>x[1]())}
const noFind=q=>empty('search',T('ما لقيت هذا الإعداد'),T('جرّب كلمة ثانية، أو خلّ سويفت يعلّمك'),btn(T('اسأل سويفت'),()=>open_('ask',q&&q.trim()?{q:q.trim()}:null),'s','bulb'));
PAGE.search={sub:1,t:'بحث',r(m){const q=h('input.in',{type:'search',placeholder:T('دور على أي ميزة'),'aria-label':T('بحث'),dir:'auto'}),box=h('div',{style:'margin-top:14px'});
  m.append(h('div.srch',ic('search'),q),box);
  const draw=()=>{clear(box);const f=nrm(q.value.trim());
    if(!f)return box.append(list(askRow()),h('div.chips',{style:'margin-top:14px'},['الترجمة','المايك','سمات','حجم الكيبورد','مستوى الصوت','المتابعين','الشات العام'].map(x=>h('button.ch',{onclick:()=>{q.value=T(x);draw()}},T(x)))));
    const l=findList(f);box.append(l.length?list(l):noFind(q.value),l.length?h('button.lk.q',{style:'margin-top:16px',onclick:()=>open_('ask',{q:q.value.trim()})},T('مو هذا؟ اسأل سويفت')):'')};
  q.oninput=draw;return {show(first){draw();if(first)setTimeout(()=>{if(!q.value)q.focus()},300)}}}};
PAGE.kbd={r(m){const q=h('input.in',{type:'search',placeholder:T('دور على أي إعداد'),'aria-label':T('بحث'),dir:'auto'}),box=h('div');
  m.append(h('div.hd',h('h1',T('الكيبورد')),cap('kbd',52)),h('div.srch',ic('search'),q),box);
  const draw=()=>{clear(box);const f=nrm(q.value.trim());const G=GROUPS();
    if(!f)return G.forEach(([t,l])=>box.append(h('h2',cap(GCAP[t]||'kbd',36),T(t)),list(l.map(setRow))));
    const l=findList(f);box.append(h('div',{style:'height:14px'}),l.length?list(l):noFind(q.value))};
  q.oninput=draw;return {show:draw}}};

/* ===== الترجمة والمايك ===== */
const JOBS=new Map();let jobN=0;
window.onJob=(id,a,b)=>{const f=JOBS.get(id);if(f){JOBS.delete(id);f(a,b)}};
const job=(send,done)=>{const id=++jobN;JOBS.set(id,done);send(id)};
PAGE.tr={sub:1,t:'الترجمة والمايك',r(m){const box=h('div'),q=h('input.in',{type:'search',placeholder:T('ابحث عن لغة'),'aria-label':T('ابحث عن لغة')}),off=h('div',{style:'margin-top:10px'});
  let have=null;const busy_=new Set();
  const pick=(title,ids,cur,name,set)=>sheet(h('h2',title),list(ids.map(x=>row({t:name(x),x:x===cur?ic('done','red'):h('span'),go:()=>{set(x);shut();draw()}}))));
  const mine=()=>{const v=S.get('trMine','');return TL[v]?v:TL[UI]?UI:'ar'};
  const load=()=>job(id=>App.trModels(id),s=>{try{have=JSON.parse(s)}catch(e){have=[]}draw()});
  const get=x=>{busy_.add(x);draw();job(id=>App.trGet(id,x),(a,e)=>{busy_.delete(x);if(e)toast(T('ما قدر ينزّلها. تأكد من النت'));else toast(T('نزلت {l}',{l:trName(x)}));load()})};
  const drop=x=>sure(T('تحذف {l}؟',{l:trName(x)}),T('تقدر تنزّلها مرة ثانية بأي وقت.'),T('احذف'),async()=>{await new Promise(ok=>job(id=>App.trDelete(id,x),ok));load()});
  const draw=()=>{clear(box).append(
    list(keyTog('trOn',{i:'tr',t:T('زر الترجمة'),s:T('تكتب بلغتك وتنرسل بلغة ثانية')}),keyTog('micOn',{i:'mic',t:T('زر المايك'),s:T('تتكلم ويصير كلامك كتابة')})),
    h('div.how',{style:'margin-top:14px'},h('div',h('span',T('بالكيبورد اضغط زر الترجمة، واكتب بلغتك، والترجمة تنكتب بالخانة وأنت تكتب'))),h('div',h('span',T('رسالة بلغة ثانية: انسخها واضغط «ترجم» فوق الأزرار'))),h('div',h('span',T('تبي ترتب الأزرار؟ اضغط ⋯ واسحبها وين ما تبي')))),
    h('h2',T('اختياراتك')),list(row({i:'talk',t:T('ترجم الرسائل إلى'),v:trName(mine()),go:()=>pick(T('ترجم الرسائل إلى'),Object.keys(TL).sort((a,b)=>trName(a).localeCompare(trName(b),UI)),mine(),trName,x=>S.set('trMine',x))}),
      row({i:'mic',t:T('لهجتك بالمايك'),v:sttName(arTag()),go:()=>pick(T('لهجتك بالمايك'),ARS,arTag(),sttName,x=>S.set('sttAr',x))}),
      row({i:'dots',t:T('رجّع ترتيب أزرار الشريط'),arrow:false,go:()=>{S.del('tools');toast(T('رجع الترتيب الأصلي'))}})),
    h('h2',T('اللغات المنزّلة')),have===null?h('p.note',T('لحظة...')):list([...new Set(['en',...have])].filter(x=>TL[x]).map(x=>x==='en'?row({i:'globe',t:trName(x),s:T('تجي جاهزة'),x:ic('done')}):row({i:'globe',t:trName(x),x:btn(T('احذف'),()=>drop(x),'sm s')}))),
    h('p.note',T('كل لغة حوالي 30 ميجا، تنزل مرة وحدة وبعدها تترجم بدون نت. الكوردية والأذربيجانية مو متوفرة للترجمة.')),
    h('h2',T('نزّل لغة')),h('div.srch',ic('search'),q),off,
    h('p.note',{style:'margin-top:16px'},T('الترجمة تصير داخل جوالك بمكتبة ML Kit من Google، ونصك ما ينرسل لأي مكان.')),
    h('button.lk.q',{dir:'ltr',onclick:()=>App.open('https://translate.google.com')},'powered by Google Translate'),
    h('button.lk.q',{dir:'ltr',onclick:()=>App.open('https://cloud.google.com/translate')},'Cloud Translation'));find()};
  const find=()=>{const f=nrm(q.value.trim()),all=have===null?[]:Object.keys(TL).filter(x=>x!=='en'&&!have.includes(x)).sort((a,b)=>trName(a).localeCompare(trName(b),UI)),l=f?all.filter(x=>nrm(trName(x)+' '+TL[x]+' '+x).includes(f)):all.slice(0,8);
    clear(off).append(l.length?list(l.map(x=>row({i:'globe',t:trName(x),s:TL[x]!==trName(x)?TL[x]:undefined,x:busy_.has(x)?h('span.val',T('ينزّل...')):btn(T('نزّلها'),()=>get(x),'sm')}))):h('p.note',have===null?'':T('ما لقيت لغة بهذا الاسم')))};
  q.oninput=find;m.append(box);
  return {show(){draw();load()},wake:load}}};

/* ===== لغات الكيبورد ===== */
PAGE.langs={sub:1,t:'لغات الكيبورد',r(m){m.append(h('p.lead',T('زر الكرة يبدّل بين لغاتك بهذا الترتيب. اضغط على اسم اللغة وتشوف أزرارها.')));const on=h('div'),lay=h('div'),q=h('input.in',{type:'search',placeholder:T('ابحث عن لغة'),'aria-label':T('ابحث عن لغة')}),off=h('div',{style:'margin-top:10px'});
  m.append(on,lay,h('h2',T('أضف لغة')),h('div.srch',ic('search'),q),off);
  let ls=(S.json('langs',['tr','en'])||[]).filter(x=>L[x]),ar=S.on('ar')||!ls.length;const save=()=>{S.put('langs',ls);S.set('ar',ar?'1':'0');draw()};
  const map=g=>h('div.kmap',(g==='ar'?AR[S.get('layout','')]||AR['']:L[g][1].split(' ')).map(r=>h('div',[...r].map(c=>h('u',c)))));
  const one=(g,...a)=>{const w=h('div'),r=h('div.row',{style:'padding-block:4px'},ki(g.toUpperCase()));const n=h('button.tx',{'aria-expanded':'false',style:'min-height:52px;text-align:start',onclick:()=>{const k=w.querySelector('.kmap');n.setAttribute('aria-expanded',!k);if(k)k.remove();else w.append(map(g))}},h('b',lname(g)),UI==='ar'&&g!=='ar'||UI!=='ar'?h('small',T(LN[g])):null);r.append(n,...a);w.append(r);return w};
  const A_=(i,l,f)=>h('button.act',{'aria-label':l,html:svg(i),onclick:f});
  const draw=()=>{const total=ls.length+(ar?1:0);clear(on).append(list(ar?one('ar',total>1?A_('x',T('إزالة')+' '+lname('ar'),()=>{ar=false;save()}):null):null,ls.map((g,i)=>one(g,i?A_('up',T('قدّم')+' '+lname(g),()=>{ls.splice(i-1,0,ls.splice(i,1)[0]);save()}):null,total>1?A_('x',T('إزالة')+' '+lname(g),()=>{ls.splice(i,1);save()}):null))));
    clear(lay);if(ar)lay.append(h('h2',T('ترتيب الأحرف العربية')),seg([['',T('الأصلي')],['alt',T('الشكل الثاني')],['abc','أ ب ت']],S.get('layout',''),v=>{S.set('layout',v);draw()}));
    const f=q.value.trim().toLowerCase(),o=Object.keys(L).filter(g=>!ls.includes(g)&&(L[g][0]+' '+LN[g]+' '+T(LN[g])).toLowerCase().includes(f));clear(off).append(!ar&&(!f||'العربية arabic'.includes(f))?list(one('ar',btn(T('إضافة'),()=>{ar=true;save()},'sm s'))):'',o.length?list(o.map(g=>one(g,btn(T('إضافة'),()=>{ls.push(g);save();toast(T('انضافت {n}',{n:lname(g)}))},'sm s')))):h('p.note',T(f?'ما لقيت هذي اللغة':'كل اللغات مضافة')))};
  q.oninput=draw;draw()}};

/* ===== العبارات والاختصارات والقاموس ===== */
PAGE.phr={sub:1,t:'عبارات جاهزة',r(m){let l=S.json('phr',PHR);const f=field({ph:T('اكتب عبارة تستخدمها كثير'),max:200}),box=h('div',{style:'margin-top:14px'});const save=()=>{S.put('phr',l);ecoHook.forEach(x=>x());draw()};
  const add_=()=>{const v=f.i.value.trim();if(!v)return f.i.focus();l=[v,...l.filter(x=>x!==v)];f.i.value='';save();toast(T('انضافت'))};f.i.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();add_()}};m.append(h('p.lead',T('تلقاها في الكيبورد عند زر الفقاعة. اضغط على العبارة تنكتب، أو على السهم وتنرسل على طول.')),f,btn(T('إضافة'),add_,'','plus'),box);
  const draw=()=>{clear(box).append(l.length?list(l.map((x,i)=>h('div.row.ni',{style:'padding-block:5px'},h('span.tx',{dir:'auto'},x),i?h('button.act',{'aria-label':T('ارفع'),html:svg('up'),onclick:()=>{l.splice(i-1,0,l.splice(i,1)[0]);save()}}):null,h('button.act',{'aria-label':T('حذف'),html:svg('trash'),onclick:()=>{l.splice(i,1);save()}})))):empty('talk',T('ما عندك عبارات'),T('أضف أول وحدة من فوق')))};draw()}};
PAGE.short={sub:1,t:'الاختصارات',r(m){let a=S.json('abbr',{})||{};const k=field({t:T('الاختصار'),ph:T('مثل: سع'),max:12}),v=field({t:T('العبارة'),ph:T('مثل: السلام عليكم ورحمة الله'),max:300,rows:2}),box=h('div',{style:'margin-top:14px'});
  m.append(h('p.lead',T('اكتب الاختصار ثم مسافة، وتطلع العبارة كاملة.')),k,v,btn(T('إضافة'),()=>{const x=k.i.value.trim(),y=v.i.value.trim();if(!/^[\p{L}\p{M}]+$/u.test(x))return toast(T('الاختصار حروف بس، بدون مسافة'));if(!y)return toast(T('اكتب العبارة'));a[x]=y;S.put('abbr',a);k.i.value=v.i.value='';draw();toast(T('انضاف'))},'','plus'),box);
  const draw=()=>{const l=Object.keys(a);clear(box).append(l.length?list(l.map(x=>h('div.row.ni',{style:'padding-block:6px'},tx(x,a[x]),h('button.act',{'aria-label':T('حذف'),html:svg('trash'),onclick:()=>{delete a[x];S.put('abbr',a);draw()}})))):empty('short',T('ما عندك اختصارات'),T('جرّب «سع» للسلام عليكم')))};draw()}};
PAGE.dict={sub:1,t:'قاموسي',r(m){const f=field({ph:T('كلمة جديدة'),max:24}),box=h('div',{style:'margin-top:14px'});const add_=()=>{const w=f.i.value.trim();if(!/^[\p{L}\p{M}]{2,}$/u.test(w))return toast(T('اكتب كلمة وحدة، حرفين أو أكثر'));const ls=S.json('langs',['tr','en'])||[],g=/[\u0600-\u06ff]/.test(w)?'ar':/[а-яёіїєґ]/i.test(w)?(ls.find(x=>x==='ru'||x==='uk')||'ru'):(ls.find(x=>!['ru','uk','fa','ckb'].includes(x))||'en'),u=S.json('user',{})||{};u[g]=u[g]||{};u[g][w]=Math.max(5,u[g][w]||0);S.put('user',u);f.i.value='';draw();toast(T('انضافت للاقتراحات'))};
  f.i.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();add_()}};
  m.append(h('p.lead',T('أضف أسماء ربعك وكلمات ألعابك حتى تطلع بالاقتراحات. واضغط على أي كلمة ما تبيها وتنحذف.')),f,btn(T('إضافة'),add_,'','plus'),box);
  const draw=()=>{const l=topWords().slice(0,200);clear(box).append(l.length?h('div.chips',l.map(([x,,g])=>h('button.ch',{'aria-label':T('حذف')+' '+x,onclick:()=>{const u=S.json('user',{}),p=S.json('pairs',{});if(u[g])delete u[g][x];for(const q in p[g]||{})delete p[g][q][x];S.put('user',u);S.put('pairs',p);draw()}},x,ic('x')))):empty('dict',T('ما فيه كلمات للحين'),T('الكيبورد يتعلمها وأنت تكتب')),
    l.length?h('button.lk',{onclick:()=>sure(T('تمسح كل الكلمات؟'),T('الاقتراحات ترجع مثل أول يوم.'),T('امسحها'),()=>{S.put('user',{});S.put('pairs',{});draw();toast(T('انمسحت'))})},T('مسح كل الكلمات')):'')};draw()}};

/* ===== الألعاب ===== */
let APS=null;window.onApps=l=>{APS=Array.isArray(l)?l.sort((x,y)=>y.g-x.g||String(x.n).localeCompare(y.n)):[];const e=now();if(e&&e.name==='games')e.show()};
PAGE.games={sub:1,t:'داخل الألعاب',r(m){let only=true;const q=h('input.in',{type:'search',placeholder:T('ابحث عن لعبة أو تطبيق'),'aria-label':T('بحث')}),box=h('div',{style:'margin-top:10px'});
  m.append(h('p.lead',T('الكيبورد يعرف الألعاب لحاله ويصلّح العربي فيها بس. لو غلط بلعبة أو تطبيق، غيّره من هنا مرة وحدة.')),seg([[true,T('الألعاب')],[false,T('كل التطبيقات')]],only,v=>{only=v;draw()}),h('div',{style:'height:10px'}),h('div.srch',ic('search'),q),box);
  const draw=()=>{clear(box);if(!APS)return box.append(...[1,2,3,4].map(()=>h('div.sk',{style:'height:62px;margin-bottom:8px'})));const f=q.value.trim().toLowerCase(),ov=S.json('apps',{})||{},l=APS.filter(x=>!SOCIAL.test(x.p)&&(f||!only||x.g||own(ov,x.p)!==undefined)&&String(x.n).toLowerCase().includes(f));
    box.append(l.length?list(l.map(x=>tog({t:x.n,s:x.g?T('لعبة'):null,on:own(ov,x.p)===undefined?x.g:!!ov[x.p],set:v=>{const a=S.json('apps',{})||{};if(v===x.g)delete a[x.p];else a[x.p]=v?1:0;S.put('apps',a)}}))):empty('game',T(APS.length?'ما لقيت شي بهذا الاسم':'ما قدرت أقرأ التطبيقات'),T('تقدر تغيّرها وأنت داخل اللعبة: افتح الإعدادات السريعة من الكيبورد')))};
  q.oninput=draw;if(!APS)App.loadApps();return {show:draw}}};

/* ===== السكرين شوت ===== */
let shotBlocked=false;window.onShots=(s,b)=>{shotBlocked=!!b;S.set('shotsOn',s==='on'?'1':'0');const e=now();if(e&&e.show)e.show();if(s==='on')toast(T('تمام! خذ سكرين وافتح الكيبورد'))};
PAGE.shots={sub:1,t:'السكرين شوت بالحافظة',r(m){const box=h('div');m.append(box);
  const draw=()=>{const s=App.shotsState();S.set('shotsOn',s==='on'?'1':'0');clear(box).append(h('div.how',h('div',h('span',T('خذ سكرين شوت بشكل عادي'))),h('div',h('span',T('افتح الكيبورد بأي محادثة، ويطلع لك السكرين فوق الأزرار'))),h('div',h('span',T('اضغط عليه وينلصق على طول')))),
    list(tog({i:'shot',c:s==='on'?'r':'',t:T('احفظ السكرينات بالحافظة'),s:T('آخر 12 سكرين، وتقدر تثبّت اللي تبيه'),on:s==='on',set:v=>{App.shots(v);return false}})),
    s==='part'?h('p.note',T('جوالك سمح بصور محددة فقط. اضغط التفعيل واختر «السماح للكل» حتى يقدر يشوف السكرينات الجديدة.')):null,
    s!=='on'&&shotBlocked?h('div',{style:'margin-top:14px'},h('p.lead',T('الإذن مرفوض من قبل. افتح إعدادات التطبيق، ثم الأذونات، ثم الصور، واسمح للكل.')),btn(T('افتح إعدادات التطبيق'),()=>App.appSettings(),'s','gear')):null,
    h('p.note',T('السكرينات تبقى بجوالك، ما تنرفع لأي مكان. التطبيقات اللي تقبل صور مثل واتساب وتيليجرام تنلصق فيها مباشرة، وغيرها تنتسخ لك وتلصقها بضغطة مطوّلة.')))};
  return {show:draw,wake:draw}}};

/* ===== الحجم ===== */
const SZ={P:{lo:34,hi:68,base:46,pre:[['صغير',38],['وسط',46],['كبير',54]],w:104,h:188,f:1.42},L:{lo:24,hi:54,base:36,pre:[['صغير',28],['وسط',36],['كبير',42]],w:300,h:146,f:2.05}};
PAGE.size={sub:1,t:'حجم الكيبورد',r(m){let o='P';const kp=h('div.kp',[10,11,11,10,6].map(n=>h('div',Array.from({length:n},()=>h('u'))))),ph=h('div',kp),box=h('div');m.append(seg([['P',T('الجوال بالطول')],['L',T('الجوال بالعرض')]],o,v=>{o=v;draw()}),h('div.phn',{style:'margin-top:14px'},ph),box);
  const get=()=>{const d={k:o==='P'?clamp(+S.get('h',46)||46,34,60):36,l:o==='P'?0:4,r:o==='P'?0:4};return {...d,...(S.json('sz'+o,{})||{})}},put=s=>{S.put('sz'+o,s);pic()};
  const pic=()=>{const s=get(),r=SZ[o];ph.style.cssText=`width:${r.w}px;height:${r.h}px`;kp.style.cssText=`height:${s.k*r.f}px;width:${100-s.l-s.r}%;margin-left:${s.l}%`;kp.firstChild.hidden=!S.on('num')};
  const draw=()=>{const s=get(),r=SZ[o],one=Math.max(s.l,s.r)>=14;pic();const hh=rng({t:T('الارتفاع'),min:r.lo,max:r.hi,step:.5,v:s.k,f:v=>Math.round(v/r.base*100)+'%',set:k=>put({...get(),k})});
    clear(box).append(seg(r.pre.map(([t,k])=>[k,T(t)]),s.k,k=>{put({...get(),k});hh.put(k)}),h('div',{style:'height:10px'}),h('div.list',hh,rng({t:T('العرض'),min:55,max:100,v:100-s.l-s.r,f:v=>v+'%',set:w=>{const q=get(),g=100-w,e=Math.abs(q.l-q.r)>8;put({...q,l:e?(q.l>q.r?g:0):g/2,r:e?(q.r>q.l?g:0):g/2})}})),
      list(tog({i:'hand',t:T('يد واحدة'),s:T('الكيبورد يصغر ويقرب من إصبعك'),on:one,set:v=>{const b=o==='P'?0:4;put({...get(),...(v?{l:o==='P'?22:40,r:0}:{l:b,r:b})});draw()}}),one?row({i:'swap',t:T('انقله للجهة الثانية'),arrow:false,go:()=>{const q=get();put({...q,l:q.r,r:q.l});draw()}}):null,keyTog('num',{i:'num',t:T('صف الأرقام'),s:T('طفّه وتكسب مساحة، خصوصاً والجوال بالعرض'),then:pic})),
      h('p.note',T('تقدر تضبطه بالسحب وأنت تكتب: افتح الإعدادات السريعة من الكيبورد واختر «اضبط الارتفاع والعرض بالسحب».')))};draw()}};

/* ===== الصوت والهزاز ===== */
let AC=null;const beep=(k,v)=>{try{AC=AC||new AudioContext();AC.resume();playSnd(AC,k,v)}catch(e){}};
PAGE.press={sub:1,t:'الصوت والهزاز',r(m){const sn=h('div.chips',{style:'margin:10px 0'}),draw=()=>{const c=S.get('sndt','click');clear(sn).append(...Object.keys(SND).map(k=>h('button.ch',{cls:c===k?'on':'',onclick:()=>{S.set('sndt',k);S.set('snd','1');st.put(true);beep(k,+S.get('vol',60));draw()}},T(SND[k][0]))))},st=keyTog('snd',{i:'sound',t:T('صوت الأزرار')});draw();
  m.append(h('h2',{style:'margin-top:6px'},T('الصوت')),list(st),sn,h('div.list',rng({t:T('مستوى الصوت'),min:5,max:100,v:+S.get('vol',60),f:v=>v+'%',set:v=>S.set('vol',v),end:v=>beep(S.get('sndt','click'),v)})),
    h('h2',T('الهزاز')),list(keyTog('vib',{i:'vib',t:T('هزاز الأزرار')})),h('div',{style:'height:10px'}),seg([['0.6',T('خفيف')],['1',T('وسط')],['2',T('قوي')]],S.get('vibs','1'),v=>{S.set('vibs',v);if(navigator.vibrate)navigator.vibrate(16*v)}),
    h('h2',T('الضغط')),h('div.list',rng({t:T('مدة الضغط المطوّل'),min:100,max:600,step:50,v:+S.get('delay',250),f:v=>T('{n} ث',{n:v/1000}),set:v=>S.set('delay',v)})),list(keyTog('tip',{i:'up',t:T('تكبير الحرف عند الضغط'),s:T('يطلع الحرف فوق إصبعك')})))}};

/* ===== الزخرفة ===== */
PAGE.decor={sub:1,t:'زخرفة الأسماء',r(m){const f=field({ph:T('اكتب اسمك بالعربي أو بالإنجليزي'),max:24}),box=h('div',{style:'margin-top:14px'});m.append(f,box);
  const draw=()=>{clear(box).append(list(decorate(f.i.value.trim()||(UI==='ar'?'خيال':'Shadow')).map(x=>h('div.row.ni',{style:'padding-block:5px'},h('span.tx',{dir:'auto',style:'font:19px/1.6 Roboto,sans-serif'},x),h('button.act',{'aria-label':T('أضف للعبارات'),html:svg('plus'),onclick:()=>{S.put('phr',[x,...S.json('phr',PHR).filter(y=>y!==x)]);toast(T('انضاف لعباراتك الجاهزة'))}}),h('button.act',{'aria-label':T('نسخ'),html:svg('copy'),onclick:()=>copy(x)})))),h('p.note',T('وأسرع: اكتب اسمك باللعبة، افتح الإيموجي من الكيبورد، واختر «زخرفة».')))};f.i.oninput=draw;draw()}};

/* ===== النسخة الاحتياطية ===== */
const BK='ui phr abbr user pairs langs layout ar theme hue hue2 szP szL apps pins snd sndt vol vib vibs delay sug learn rev wrap wrapN wn wide brk num nk emk emg tip bgdim keya rad fscale stats chip chipT emo caps calc spc dig fx ks kf lastLang spd cnt trOn micOn tools trFrom trTo trMine trRec sttAr lite pubst'.split(' '),RESET='layout ar theme hue hue2 szP szL h apps snd sndt vol vib vibs delay sug learn rev wrap wrapN wn wide brk num nk numA skin emk emg tip bgdim keya rad fscale langs bgimg chip chipT emo caps calc spc dig inc fx ks kf lastLang ask nobr trOn micOn tools trFrom trTo trMine trRec sttAr lite'.split(' ');
PAGE.backup={sub:1,t:'نسخة احتياطية',r(m){const f=field({t:T('استرجاع'),ph:T('الصق الرمز هنا'),rows:4,ltr:1,dir:'ltr'});
  m.append(h('p.lead',T('رمز واحد فيه إعداداتك وعباراتك وكلماتك. احفظه عندك، والصقه لو غيّرت جوالك. الصورة والحافظة والسكرينات ما تدخل فيه.')),
  btn(T('نسخ رمز الإعدادات'),()=>{const o={};BK.forEach(k=>{const v=S.get(k,null);if(v!==null)o[k]=v});let s='';new TextEncoder().encode(JSON.stringify(o)).forEach(c=>s+=String.fromCharCode(c));copy('ST1:'+btoa(s),T('انتسخ الرمز. الصقه بمكان ما يضيع'))},'','copy'),h('div',{style:'height:22px'}),f,
  btn(T('رجّع إعداداتي'),()=>{try{const v=f.i.value.replace(/\s/g,'');if(!v.startsWith('ST1:'))throw 0;const o=JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(v.slice(4)),c=>c.charCodeAt(0))));if(o.theme&&!goodTheme(JSON.parse(o.theme)))delete o.theme;if(o.ui&&!own(UIS,o.ui))delete o.ui;for(const k of ['phr','pins','langs'])if(o[k]&&!Array.isArray(JSON.parse(o[k])))delete o[k];for(const k of ['abbr','user','pairs','stats','apps','szP','szL','spd','cnt'])if(o[k]&&(typeof JSON.parse(o[k])!=='object'||!JSON.parse(o[k])))delete o[k];BK.forEach(k=>{if(typeof o[k]==='string')S.set(k,o[k])});toast(T('رجعت إعداداتك'));setTimeout(()=>location.reload(),900)}catch(e){toast(T('الرمز ناقص أو مو صحيح'))}},'s','reset'),
  h('button.lk',{onclick:()=>sure(T('ترجع كل الإعدادات الأصلية؟'),T('عباراتك وكلماتك وحسابك ما ينمسحون.'),T('رجّعها'),()=>{RESET.forEach(S.del);toast(T('رجعت الإعدادات الأصلية'));setTimeout(()=>location.reload(),900)})},T('رجّع كل الإعدادات الأصلية')))}};
