/* ===== أساس الواجهة ===== */
/* h('button.btn.s',{onclick},'نص',عنصر…) */
function h(sel,...a){const m=sel.match(/^([a-z0-9]*)(.*)$/i),e=document.createElement(m[1]||'div'),c=[];m[2].replace(/([.#])([\w-]+)/g,(_,t,n)=>{t==='.'?c.push(n):e.id=n});if(c.length)e.className=c.join(' ');if(m[1]==='button')e.type='button';
  let i=0;if(a[0]&&typeof a[0]==='object'&&!(a[0] instanceof Node)&&!Array.isArray(a[0])){const o=a[i++];for(const k in o){const v=o[k];if(v===undefined||v===null||v===false)continue;if(k==='html')e.innerHTML=v;else if(k==='style')e.style.cssText=v;else if(k.startsWith('on')||k==='value'||k==='disabled'||k==='checked')e[k]=v;else if(k==='cls')e.className+=' '+v;else e.setAttribute(k,v===true?'':v)}}
  for(;i<a.length;i++)add(e,a[i]);return e}
/* append تتجاهل الفاضي وتقبل القوائم، حتى تنكتب الصفحات بدون شروط كثيرة */
{const ap=Element.prototype.append;Element.prototype.append=function(...a){ap.apply(this,a.flat(9).filter(x=>x!==null&&x!==undefined&&x!==false&&x!==''))}}
function add(e,x){if(x===null||x===undefined||x===false||x==='')return e;if(Array.isArray(x))x.forEach(y=>add(e,y));else e.append(x instanceof Node?x:document.createTextNode(String(x)));return e}
const ic=(n,cls)=>{const t=document.createElement('template');t.innerHTML=svg(n);const s=t.content.firstChild;if(cls)s.setAttribute('class',cls);return s};
const ki=(n,cls='')=>h('i.ki'+(cls?'.'+cls:''),{html:I[n]?svg(n):n});
const clear=e=>{while(e.firstChild)e.firstChild.remove();return e};
const slow=matchMedia('(prefers-reduced-motion:reduce)').matches;
let calm=slow||lite();root.classList.toggle('lite',lite());
const setLite=v=>{S.set('lite',v?'1':'0');calm=slow||v;root.classList.toggle('lite',v)};
const num=n=>{try{return Number(n||0).toLocaleString('en-US')}catch(e){return String(n)}};
const LOC={ar:'ar-u-nu-latn',ckb:'ckb-u-nu-latn',fa:'fa-u-nu-latn'}[UI]||UI;
/* الكردي ما هو موجود بأغلب الجوالات، فالأيام والأشهر مكتوبة هنا */
const CK=UI==='ckb'&&!/ckb/.test((()=>{try{return new Intl.DateTimeFormat('ckb').resolvedOptions().locale}catch(e){return ''}})())?{d:'ی د س چ پ هـ ش'.split(' '),m:'کانوونی دووەم|شوبات|ئازار|نیسان|ئایار|حوزەیران|تەمموز|ئاب|ئەیلوول|تشرینی یەکەم|تشرینی دووەم|کانوونی یەکەم'.split('|')}:null;
const when=(t,o)=>{const x=new Date(t);if(CK){if(o.weekday)return CK.d[x.getDay()];if(!o.hour||o.month)return (o.day?x.getDate()+'ی ':'')+CK.m[x.getMonth()]+(o.year?' '+x.getFullYear():'')+(o.hour?' '+x.toLocaleTimeString('en-GB',{hour:'numeric',minute:'2-digit'}):'')}try{return x.toLocaleString(CK?'en-GB':LOC,o)}catch(e){return x.toLocaleString('en-GB',o)}};
const hm=t=>when(t,{hour:'numeric',minute:'2-digit'}),dstr=t=>new Date(t).toDateString();
const dayName=t=>{const y=new Date();y.setDate(y.getDate()-1);return dstr(t)===dstr(Date.now())?T('اليوم'):dstr(t)===y.toDateString()?T('أمس'):when(t,{day:'numeric',month:'long'})};
const ago=t=>{const m=Math.max(0,Math.round((Date.now()-t)/6e4));return m<1?T('الحين'):m<60?T('{n} د',{n:m}):m<1440?T('{n} س',{n:Math.floor(m/60)}):T('{n} ي',{n:Math.floor(m/1440)})};

/* يقص النص بدون ما يقسم إيموجي نصين */
const cut=(s,n)=>String(s).slice(0,n).replace(/[\ud800-\udbff]$/,'');
let tT=0;function toast(m,ms){const t=$('toast');t.firstElementChild.textContent=m;t.classList.add('s');clearTimeout(tT);tT=setTimeout(()=>t.classList.remove('s'),ms||1500+m.length*38)}
const coin=()=>h('i.coin');

/* ===== قطع جاهزة ===== */
const tx=(t,s)=>h('span.tx',h('b',t),s?h('small',s):null);
/* صف قائمة: {i أيقونة,c لونها,t,s,v قيمة,go,x عنصر آخر} */
function row(o){const b=h(o.go?'button.row':'div.row',{onclick:o.go,cls:(o.i?'':'ni')+(o.cls?' '+o.cls:'')});if(o.i)b.append(o.i instanceof Node?o.i:ki(o.i,o.c));b.append(tx(o.t,o.s));if(o.v!==undefined)b.append(h('span.val',o.v));if(o.x)b.append(o.x);else if(o.go&&o.arrow!==false)b.append(ic('go','fl'));if(o.red)b.classList.add('red');return b}
/* مفتاح: {i,t,s,on,set} */
function tog(o){let on=!!o.on;const b=h('button.row',{role:'switch',cls:o.i?'':'ni'});if(o.i)b.append(ki(o.i,o.c));b.append(tx(o.t,o.s),h('span.tog'));const f=v=>{on=v;b.classList.toggle('on',v);b.setAttribute('aria-checked',v)};f(on);b.onclick=()=>{const v=!on;if(o.set(v,f)!==false)f(v)};b.put=f;return b}
const keyTog=(k,o,d='1')=>tog({...o,on:S.on(k,d),set:v=>{S.set(k,v?'1':'0');if(o.then)o.then(v)}});
function rng(o){const out=h('output'),i=h('input',{type:'range',min:o.min,max:o.max,step:o.step||1,'aria-label':o.t,cls:o.cls||''}),f=()=>{out.textContent=o.f?o.f(+i.value):i.value;i.style.setProperty('--p',(i.value-o.min)/(o.max-o.min)*100+'%')};i.value=o.v;f();i.oninput=()=>{f();o.set(+i.value)};if(o.end)i.onchange=()=>o.end(+i.value);const b=h('label.rng',h('div',h('span',o.t),out),i);b.put=v=>{i.value=v;f()};return b}
/* أزرار جنب بعض: seg([[قيمة,نص]…],المختار,دالة) */
function seg(l,v,fn,cls='seg'){const s=h('div.'+cls,{role:'tablist'});l.forEach(([k,t])=>s.append(h('button',{role:'tab','aria-selected':k===v,cls:(cls==='seg'?'':'ch')+(k===v?' on':''),onclick:()=>{if(k===v&&cls==='seg')return;[...s.children].forEach((c,i)=>{const o=l[i][0]===k;c.classList.toggle('on',o);c.setAttribute('aria-selected',o)});v=k;fn(k)}},t)));return s}
const btn=(t,fn,cls='',i)=>{const b=h('button.btn',{cls,onclick:e=>fn(e,b)},i?ic(i):null,h('span',t));return b};
const list=(...a)=>h('div.list',a.flat().filter(Boolean));
const empty=(i,t,s,b)=>h('div.empty',ki(i),h('b',t),s?h('span',s):null,b||null);
function field(o){const i=h(o.rows?'textarea.in':'input.in',{type:o.rows?null:o.type||'text',rows:o.rows,placeholder:o.ph||'',maxlength:o.max,dir:o.dir||'auto',autocomplete:o.ac||'off',autocapitalize:o.ltr?'none':null,spellcheck:o.ltr?'false':null,inputmode:o.im,'aria-label':o.t||o.ph});i.value=o.v||'';
  const m=h('small.msg'),w=h('label.fld',o.t?h('span',h('span',o.t),o.hint?h('span',o.hint):null):null,h('span',{style:'position:relative;display:block;margin:0'},i));if(o.type==='password'){const e=h('button.eye',{'aria-label':T('إظهار كلمة السر'),html:svg('eye'),onclick:x=>{x.preventDefault();const s=i.type==='password';i.type=s?'text':'password';e.innerHTML=svg(s?'eyex':'eye')}});w.lastChild.append(e);i.dir='ltr';i.style.paddingRight='54px'}
  if(o.msg)w.append(m);w.i=i;w.say=(t,c)=>{m.textContent=t||'';m.className='msg '+(c||'dim')};return w}
/* زر يشتغل على مهلة: يدور لين يخلص، والأخطاء تطلع بكلام مفهوم */
async function busy(b,f){if(b.classList.contains('busy'))return;b.classList.add('busy');try{return await f()}catch(e){oops(e)}finally{b.classList.remove('busy')}}

/* ===== ورقة من تحت ===== */
let SH=null;
function sheet(...kids){shut();const s=h('div#sheet',{role:'dialog','aria-modal':'true'}),b=h('div.sh',kids);s.append(b);s.onclick=e=>{if(e.target===s)shut()};document.body.append(s);SH={s,b};let y0=null;b.addEventListener('touchstart',e=>{y0=b.scrollTop<=0?e.touches[0].clientY:null},{passive:true});b.addEventListener('touchmove',e=>{if(y0===null)return;const d=e.touches[0].clientY-y0;b.style.transform=d>0?`translateY(${d}px)`:''},{passive:true});b.addEventListener('touchend',e=>{if(y0===null)return;const d=e.changedTouches[0].clientY-y0;b.style.transform='';if(d>90)shut()});return SH}
function shut(){if(!SH)return false;const x=SH;SH=null;x.s.remove();if(x.off)x.off();return true}
/* سؤال قبل أي شي ما يرجع */
const sure=(t,s,yes,fn,cls='')=>sheet(h('h2',t),h('p.lead',s),btn(yes,(e,b)=>busy(b,async()=>{await fn();shut()}),cls),h('button.lk.q',{onclick:shut},T('إلغاء')));

/* ===== التنقل: كل صفحة تبقى حية لين ترجع منها ===== */
const PAGE={},TABS=[['home','home','الرئيسية'],['kbd','kbd','الكيبورد'],['look','theme','المظهر'],['social','people','المجتمع'],['me','user','حسابي']];
let ST_=[],tab='';
const now=()=>ST_[ST_.length-1];
function mount(name,arg,anim){const p=PAGE[name],m=h('main.pg',{'data-p':name,cls:(p.sub?'sub':'')+(anim&&!calm?' ani':'')}),e={name,m,arg,y:0,...(p.life||{})};
  if(p.sub&&!p.bare){const t=h('header.tb',h('button.kc',{'aria-label':T('رجوع'),html:svg('back'),onclick:()=>goBack()}),h('h1',p.t?T(p.t):''));t.querySelector('svg').setAttribute('class','fl');m.append(t);e.tb=t}
  const r=p.r(m,arg,e)||{};Object.assign(e,r);return e}
function park(e){if(!e)return;e.y=scrollY;e.m.hidden=true;if(e.hide)e.hide()}
function open_(name,arg){shut();const o=now();park(o);const e=mount(name,arg,true);ST_.push(e);$('view').append(e.m);$('nav').hidden=ST_.length>1;scrollTo(0,0);if(e.show)e.show(true)}
function drop(){const e=ST_.pop();if(!e)return;if(e.hide)e.hide();if(e.kill)e.kill();e.m.remove()}
function pop(){drop();const e=now();if(!e)return;e.m.classList.remove('ani');e.m.hidden=false;$('nav').hidden=ST_.length>1;scrollTo(0,e.y);if(e.show)e.show(false)}
const swap=(name,arg)=>{if(ST_.length>1)drop();open_(name,arg)};
function go(t){shut();while(ST_.length>1)drop();if(tab===t&&now()){scrollTo({top:0,behavior:calm?'auto':'smooth'});if(now().show)now().show(false);return}
  drop();tab=t;const e=mount(t);ST_=[e];$('view').append(e.m);$('nav').hidden=false;if(!navFit)fitNav();[...$('nav').firstElementChild.children].forEach(b=>{const o=b.dataset.t===t;b.classList.toggle('on',o);b.setAttribute('aria-current',o?'page':'false')});scrollTo(0,0);if(e.show)e.show(true)}
function drawNav(){const n=clear($('nav').firstElementChild);TABS.forEach(([k,i,t])=>n.append(h('button',{'data-t':k,cls:k===tab?'on':'',onclick:()=>go(k)},ic(i),h('span',T(t)))));fitNav()}
/* أسماء الأقسام الطويلة ببعض اللغات: الخط يصغر لين تكفي كلها */
let navFit=0;
function fitNav(){const l=[...$('nav').querySelectorAll('button>span')];if(!l.length||!l[0].clientWidth)return;navFit=1;let f=11;const s=()=>l.forEach(e=>e.style.fontSize=f+'px');s();while(f>8&&l.some(e=>e.scrollWidth>e.clientWidth)){f-=.5;s()}}
const dotOn=(t,v)=>{const b=$('nav').querySelector(`[data-t=${t}]`);if(!b)return;const d=b.querySelector('.dot');if(d)d.remove();if(v)b.append(h('b.dot',v===true?'':v>99?'99+':v))};
/* زر الرجوع في الجوال */
let FULL=null; /* شاشة تغطي كل شي: البداية */
function goBack(){if(shut())return 1;if(FULL)return FULL.back?FULL.back():0;const e=now();if(e&&e.back&&e.back())return 1;if(ST_.length>1){pop();return 1}if(tab!=='home'){go('home');return 1}return 0}
/* لما نرجع للتطبيق من مكان ثاني */
const WAKE=[];function onBack(){WAKE.forEach(f=>f());const e=now();if(e&&e.wake)e.wake()}
function onAway(){const e=now();if(e&&e.sleep)e.sleep()}
document.addEventListener('visibilitychange',()=>document.hidden?onAway():onBack());
/* لما يطلع الكيبورد: الشريط السفلي يختفي حتى تبان الخانة اللي تكتب فيها */
{let w=innerWidth,full=innerHeight;const f=()=>{if(innerWidth!==w){w=innerWidth;full=innerHeight;fitNav()}full=Math.max(full,innerHeight);const a=document.activeElement,up=innerHeight<full*.8&&!!a&&/^(INPUT|TEXTAREA)$/.test(a.tagName);if(up!==document.body.classList.contains('kbup')){document.body.classList.toggle('kbup',up);if(up)requestAnimationFrame(()=>a.scrollIntoView({block:'nearest'}))}};addEventListener('resize',f)}
/* زر يشتغل لحظة ما ترفع إصبعك، حتى لو الجوال ثقيل وحسبها ضغطة مطوّلة */
const quick=(b,fn)=>{let t=0;b.onpointerup=e=>{const r=b.getBoundingClientRect();if(e.clientX<r.left-24||e.clientX>r.right+24||e.clientY<r.top-24||e.clientY>r.bottom+24)return;t=Date.now();fn(e)};b.onclick=e=>{if(Date.now()-t>900)fn(e)}};

/* ===== خارج أندرويد (للتجربة على المتصفح) ===== */
const DEMO=!window.App;
if(DEMO)window.App={};
for(const [k,f] of Object.entries({state:()=>2,shotsState:()=>'off',info:()=>'SwiftType '+VER,device:()=>navigator.userAgent,crash:()=>'',canNote:()=>false}))if(!App[k])App[k]=f;
for(const k of 'enable pick loadApps shots appSettings share open mail lang crashDone http stream unstream askNote note google copy'.split(' '))if(!App[k])App[k]=()=>{};
const copy=(t,m)=>{App.copy(t);toast(m||T('تم النسخ'))};
