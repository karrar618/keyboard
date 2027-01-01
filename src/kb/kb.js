/* ===== صفحة الكيبورد ===== */
const PV=/^#preview/.test(location.hash); /* معاينة داخل التطبيق: نفس الكيبورد بالضبط، بس ما يكتب */
if(!window.Android)window.Android={};
for(const k of 'height tint del compose commit finish recompose send cursor edit picker openApp shotPin shotDel shotPaste painted translate trGet trModels trEnd identify copy gt micStart micDone micStop micAllow snap shotScan'.split(' '))if(!Android[k])Android[k]=()=>{};
for(const k of ['clips','shots'])if(!Android[k])Android[k]=()=>'[]';
if(!Android.clip)Android.clip=()=>'';
if(!Android.shotsState)Android.shotsState=()=>'ask';
function el(tag,cls,txt,parent){const e=document.createElement(tag);if(cls)e.className=cls;if(txt)e.textContent=txt;if(parent)parent.append(e);return e}
function script(src,cb){const s=document.createElement('script');s.src=src;s.onload=s.onerror=()=>{s.remove();if(cb)cb()};document.head.append(s)}

const NUM='1234567890',ARN='١٢٣٤٥٦٧٨٩٠',FAN='۱۲۳۴۵۶۷۸۹۰';
const ALTS={'ى':'ئ','ك':'گک','ب':'پ','ج':'چ','ز':'ژ','ف':'ڤ','ا':'أإآء','ي':'ئىی','و':'ؤ','ه':'ة','ت':'ةـ',a:'âàáäãåą',e:'éèêëę',i:'ıîíìï',o:'öôóòõø',u:'üûúù',s:'şßś',c:'çć',g:'ğ',n:'ñń',z:'żź',l:'ł',y:'ý','е':'ё','ь':'ъ','"':'«»“”'};
/* الأرقام: صغير فوق، صغير تحت، عربي */
[...'0123456789'].forEach((n,i)=>ALTS[n]='⁰¹²³⁴⁵⁶⁷⁸⁹'[i]+'₀₁₂₃₄₅₆₇₈₉'[i]+'٠١٢٣٤٥٦٧٨٩'[i]);
const DOT=['\u064E','\u064B','\u064F','\u064C','\u0652','\u0650','\u064D','\u0651','؟','،'];

/* ===== الحالة ===== */
let cfg={},page='ar',lastLetters='ar',shift=0,capped=false,buf='',ctx='',stale=0,autoSp=false,undo=null;
let app={pkg:'',name:'',game:false},kind='',raw=false,canImg=false,priv=false,soft=false,one=false,act='enter';
let scr={w:innerWidth,h:innerHeight},panel='',resizing=false,bar='auto',lastTotal=0,look=null;
if(PV){const m=location.hash.match(/(\d+)x(\d+)/);if(m)scr={w:+m[1],h:+m[2]}}
const quiet=()=>priv||cfg.inc;

function loadCfg(){
  const G=(k,d)=>look&&k in look?(look[k]===''?d:look[k]):S.get(k,d),on=(n,d='1')=>S.get(n,d)==='1',old=clamp(+S.get('h',46)||46,34,60);
  const sz=(n,d)=>{const v=S.json(n,d)||d;return {k:+v.k||d.k,l:+v.l||0,r:+v.r||0}};
  const ov=own(S.json('apps',{}),app.pkg);
  let th=look?look.theme:S.json('theme',TH[0][1]);if(!goodTheme(th))th=TH[0][1];
  cfg={fix:!SOCIAL.test(app.pkg)&&(ov===undefined?app.game:!!ov),rev:on('rev'),wrap:on('wrap'),wrapN:clamp(+S.get('wrapN',22)||22,12,40),brk:own({u:1,s:1},S.get('brk',''))?S.get('brk',''):'n',snd:on('snd'),vib:on('vib'),sug:on('sug'),learn:on('learn'),emo:on('emo'),caps:on('caps'),calc:on('calc'),spc:on('spc'),inc:on('inc','0'),dig:on('dig','0'),
    lite:lite(),ar:on('ar'),trOn:on('trOn'),micOn:on('micOn'),chip:on('chip'),chipT:clamp(+S.get('chipT',120)||0,0,3600),delay:clamp(+S.get('delay',250)||250,100,600),layout:AR[S.get('layout','')]?S.get('layout',''):'',
    langs:(S.json('langs',['tr','en'])||[]).filter(x=>L[x]),theme:th,dim:clamp(+S.get('bgdim',25),0,85),ka:clamp(+G('keya',62),10,100),rad:clamp(+G('rad',9),0,24),fs:clamp(+G('fscale',100),80,125),
    fx:G('fx',''),ks:G('ks','flat'),kf:G('kf',''),sndt:S.get('sndt','click'),vol:clamp(+S.get('vol',60),5,100),vibs:clamp(+S.get('vibs',1)||1,.5,3),num:on('num'),tip:on('tip'),abbr:S.json('abbr',{})||{},
    szP:sz('szP',{k:old,l:0,r:0}),szL:sz('szL',{k:36,l:4,r:4})};
  if(PV){cfg.szP={k:46,l:0,r:0};cfg.num=on('num')}
  paint();
}

/* ===== الألوان ===== */
let bgLast=null,tintLast='';
function paint(){
  const c=cfg.theme,img=look?'':S.get('bgimg',''),st=root.style,set=(k,v)=>st.setProperty('--'+k,v),light=lum(c[0])>.4,fx=!soft&&!cfg.lite&&cfg.fx&&FX.some(x=>x[0]===cfg.fx)?cfg.fx:'';
  root.classList.toggle('lite',cfg.lite);
  /* مع الإضاءة لازم الزر يكون معتم، حتى يطلع اللون من الفراغات بس */
  const solid=x=>{const m=rgba(x);return m[3]>=.99&&!img?x:mix(css([m[0],m[1],m[2],1]),img?'#101014':c[0],Math.max(m[3],.12))};
  let key=c[1],fn=c[2];
  if(fx){key=alpha(solid(key),.93);fn=alpha(solid(fn),.93)}
  else if(img){key=alpha(key,cfg.ka/100);fn=alpha(fn,Math.min(1,cfg.ka/100+.06))}
  set('bg',c[0]);set('key',key);set('fn',fn);set('ink',c[3]);set('hi',c[4]);set('hiink',lum(c[4])>.5?'#111':'#fff');
  const pop=mix(solid(c[2]),c[0],.9);set('pop',pop);set('tipc',solid(c[1]));set('fnx',img||c[5]?alpha(light?'#fff':'#000',light?.5:.42):c[2]);
  set('soft',alpha(c[3],.1));set('line',alpha(c[3],.09));set('line2',alpha(c[3],.24));set('mut',alpha(c[3],light?.72:.66));set('hi16',alpha(c[4],light?.16:.24));set('hi50',alpha(c[4],.62));set('keyl',alpha(c[3],.05));set('veil',alpha(c[0],.8));
  const f=FONTS.find(x=>x[0]===cfg.kf)||FONTS[0];set('kf',(f[0]?f[2]+',':'')+FONTS[0][2]);set('rad',cfg.rad+'px');
  root.dataset.ks=cfg.ks;root.classList.toggle('lt',light);
  const F=$('fx');if(F.className!==fx){F.className=fx;F.textContent='';F.hidden=!fx;if(fx)for(let i=0;i<(fx==='touch'?6:1);i++)el('i','','',F)}
  const gr=!img&&c[5]||'',bg=img?cfg.dim+img:gr;
  if(bg!==bgLast){bgLast=bg;const s=$('kb').style,d=`rgba(0,0,0,${cfg.dim/100})`;s.backgroundImage=img?`linear-gradient(${d},${d}),url(${img})`:gr}
  /* لون شريط النظام تحت الكيبورد: نفس آخر لون في التدرج */
  const last=gr&&(gr.match(/#[0-9a-f]{3,8}/gi)||[]).pop()||c[0],hex='#'+rgba(last).slice(0,3).map(x=>Math.round(x).toString(16).padStart(2,'0')).join('');
  if(hex!==tintLast){tintLast=hex;Android.tint(hex,light)}
}
let burst=0;
function glow(k){if(cfg.fx!=='touch'||soft)return;const a=$('fx').children;if(!a.length)return;const r=k.el.getBoundingClientRect(),o=$('fx').getBoundingClientRect(),e=a[burst++%a.length],t=`translate(${r.left+r.width/2-o.left}px,${r.top+r.height/2-o.top}px) `;
  e.animate([{transform:t+'scale(.25)',opacity:1},{transform:t+'scale(1)',opacity:.75,offset:.35},{transform:t+'scale(1.5)',opacity:0}],{duration:620,easing:'ease-out'})}

/* ===== المقاس: يُحسب من مقاس الشاشة الحقيقي فقط، وليس من ارتفاع النافذة ===== */
const isLand=()=>scr.w>scr.h,sz=()=>isLand()?cfg.szL:cfg.szP;
function dims(){const land=isLand(),b=land?38:46,g=land?4:6,pad=land?4:8,max=scr.h*(land?.7:.62),R=cfg.num?5:4;
  const lo=land?24:34,hi=Math.max(lo,Math.min(land?54:68,Math.floor((max-b-pad-R*g)/R)));
  return {land,b,g,pad,lo,hi,R,total:k=>Math.round(b+R*g+R*k+pad)}}
function layout(){
  const d=dims(),s=sz(),k=clamp(s.k,d.lo,d.hi),st=root.style,total=d.total(k)+(find?50:0)+(tm?trH():0);
  root.classList.toggle('land',d.land);
  st.setProperty('--k',k+'px');st.setProperty('--gap',d.g+'px');st.setProperty('--kbpad',d.pad+'px');st.setProperty('--bar',d.b+'px');st.setProperty('--total',total+'px');st.setProperty('--trh',trH()+'px');
  st.setProperty('--fs',(Math.min(k*.54,scr.w*(1-(s.l+s.r)/100)/11*.62)*cfg.fs/100).toFixed(1)+'px');
  st.setProperty('--ml',s.l+'%');st.setProperty('--mr',s.r+'%');
  rects=null;
  const side=$('side'),big=Math.max(s.l,s.r)>=14;side.hidden=!big||resizing;
  if(big){const left=s.l>=s.r;side.style.left=left?0:'auto';side.style.right=left?'auto':0;side.style.width=Math.max(s.l,s.r)+'%'}
  const want=resizing?d.total(d.hi)+34:total;
  if(want!==lastTotal){lastTotal=want;Android.height(want)}
}
function saveSize(){S.put(isLand()?'szL':'szP',sz())}

/* ===== تشبيك العربي ===== */
const F='ء1آ2أ2ؤ2إ2ئ4ا2ب4ة2ت4ث4ج4ح4خ4د2ذ2ر2ز2س4ش4ص4ض4ط4ظ4ع4غ4ف4ق4ك4ل4م4ن4ه4و2ى2ي4',G={'ـ':[0x640,4]},LA={'آ':0xFEF5,'أ':0xFEF7,'إ':0xFEF9,'ا':0xFEFB};
for(let i=0,q=0xFE80;i<F.length;i+=2){G[F[i]]=[q,+F[i+1]];q+=+F[i+1]}
for(const [x,n,len] of [['پ',0xFB56,4],['چ',0xFB7A,4],['ژ',0xFB8A,2],['ڤ',0xFB6A,4],['ک',0xFB8E,4],['گ',0xFB92,4],['ی',0xFBFC,4],['ۆ',0xFBD9,2],['ە',0xFEE9,2]])G[x]=[n,len];
function shape(s){const m=s.match(/[^\u064B-\u0652][\u064B-\u0652]*|[\u064B-\u0652]+/gu)||[],c=m.map(x=>[...x][0]),mk=m.map(x=>x.slice([...x][0].length));let out='',prev=false;
  for(let i=0;i<c.length;i++){const ch=c[i],g=G[ch],n=G[c[i+1]];if(!g){out+=ch+mk[i];prev=false;continue}
    if(ch==='ل'&&LA[c[i+1]]){out+=String.fromCharCode(LA[c[i+1]]+(prev?1:0))+mk[i]+mk[i+1];i++;prev=false;continue}
    const b=prev&&g[1]>1,f=g[1]===4&&!!n&&n[1]>1;out+=ch==='ـ'?ch:String.fromCharCode(g[0]+(b&&f?3:f?2:b?1:0));out+=mk[i];prev=f}
  return out}
const MIR={'(':')',')':'(','[':']',']':'[','{':'}','}':'{','<':'>','>':'<','«':'»','»':'«','꧁':'꧂','꧂':'꧁','༺':'༻','༻':'༺','『':'』','』':'『','⟪':'⟫','⟫':'⟪','◤':'◥','◥':'◤','◢':'◣','◣':'◢'};
/* وجوه مثل :) و<3 تبقى مثل ما هي وسط الكلام المقلوب */
let FSET=null;const flip=x=>{if(!FSET)FSET=new Set(GFACES.flatMap(g=>g[1].split(/[| ]/)).filter(f=>/[^\p{L}\p{N}]/u.test(f)));const keep=[];
  return flip0(x.replace(/\S+/g,w=>FSET.has(w)?String.fromCharCode(0xE000+keep.push(w)-1):w)).replace(/[\uE000-\uE0FF]/g,c=>keep[c.charCodeAt(0)-0xE000]||c)};
const flip0=x=>graphemes(x).reverse().join('').replace(/[\p{Script=Latin}\p{Script=Cyrillic}0-9٠-٩۰-۹⁰¹²³⁴-⁹₀-₉]+([ .,:\/_@'-][\p{Script=Latin}\p{Script=Cyrillic}0-9٠-٩۰-۹⁰¹²³⁴-⁹₀-₉]+)*/gu,m=>graphemes(m).reverse().join('')).replace(/[()[\]{}<>«»꧁꧂༺༻『』⟪⟫◤◥◢◣]/g,m=>MIR[m]);
/* اللعبة تلف الكلام الطويل بنفسها، ولأنه مقلوب يطلع آخر الكلام فوق. عشان كذا نقسمه أسطر إحنا قبل ما نقلبه */
const vlen=s=>s.replace(/\p{M}/gu,'').length;
/* الطول يقاس بعرض الحروف الحقيقي بخط الجوال العربي (أغلب الألعاب تعرض بيه)، و«الحرف» = متوسط عرض حرف */
const MC=document.createElement('canvas').getContext('2d'),wid=s=>{MC.font='40px sans-serif';return MC.measureText(s).width};
const REF='شلونك اخبارك انت اعز صديق عندي خيال واحبك بس الكلام اذا صار طويل';
let MU=null;const unit=()=>MU||(MU={u:wid(shape(REF))/vlen(REF),sp:wid(' ')});
function rows(l){if(!cfg.wrap)return [l];const max=wN()*unit().u,fits=x=>wid(shape(x.trimEnd()))<=max;if(fits(l))return [l];const out=[];let cur='';
  for(const w of l.match(/\s*\S+\s*/g)||[l]){if(cur&&!fits(cur+w)){out.push(cur.trimEnd());cur=w}else cur+=w}
  out.push(cur);return out}
/* بعض الألعاب تمسح فاصل السطر وتلف الكلام على كيفها، فتلزق الكلمات ويتلخبط الترتيب.
   عشان كذا نملا آخر كل سطر فراغات لين ما تسع أول كلمة من اللي بعده، فتنزل اللعبة سطر بنفس المكان. الفراغ آخر السطر ما يبان */
const pad=(x,next)=>{const t=(next.match(/\S+/)||[''])[0];return x+' '.repeat(Math.max(1,Math.floor(((wN()+6)*unit().u-wid(x)-wid(t))/unit().sp)+2))};
/* خانة من سطر واحد: السطر الجديد فيها يعني «أرسل»، فنكتفي بالفراغات واللعبة تنزّل السطر لحالها.
   ولو لعبة قالت إن خانتها أسطر وأرسلت مع أول سطر جديد، نتعلمها ونوقفه فيها (sentBy) */
const noBr=()=>cfg.brk==='s'||cfg.brk==='n'&&(one||!!own(S.json('nobr',{}),app.pkg));
/* نفس اللعبة فيها خانات ضيقة (الشات) وعريضة (صفحة اللاعب). أندرويد ما يقول عرضها، فالأصل «شات»،
   ويطلع زر فوق لما يطول الكلام. نتذكر العريضة ببصمتها (1). ولو نفس البصمة طلعت للاثنين (2) نبدأ دايماً بالشات */
let wide=false,sig='';
const wKey=()=>app.pkg+'|'+sig;
const wN=()=>noBr()&&wide?clamp(+own(S.json('wn',{}),app.pkg)||58,24,80):cfg.wrapN;
function setWide(v){if(v===wide)return;const a=S.json('wide',{}),k=wKey(),o=own(a,k);wide=v;
  if(v&&!o)a[k]=1;else if(!v&&o===1)a[k]=2;S.put('wide',a);if(buf)show();else drawBar()}
const longNow=()=>{if(!noBr()||!cfg.fix||!cfg.rev||!cfg.wrap||tm||priv||PV)return false;const l=buf.split('\n').pop();return /[\u0600-\u06FF]/.test(l)&&wid(shape(l.trimEnd()))>cfg.wrapN*unit().u};
let brN=0,brT=0;
function sentBy(){if(brT&&Date.now()-brT<900&&app.pkg&&cfg.fix&&cfg.brk==='n'){const a=S.json('nobr',{});a[app.pkg]=1;S.put('nobr',a)}brN=brT=0}
function convert(s){if(!cfg.fix)return s;const no=noBr(),br=no?' ':cfg.brk==='u'?'\u2028':'\n',P=[];
  for(const l of s.split('\n')){const ar=/[\u0600-\u06FF]/.test(l),r=ar&&cfg.rev?rows(l).map(x=>flip(shape(x))):[ar?shape(l):l];r.forEach((y,i)=>P.push({y,br:i||no?br:'\n',fill:ar&&cfg.rev&&cfg.wrap}))}
  return P.map((p,i)=>(i?p.br:'')+(p.fill&&i<P.length-1?pad(p.y,P[i+1].y):p.y)).join('')}
/* كم حرف بآخر النص b هو اللي كتبناه. بعض الألعاب تشيل فاصل السطر أو تقلبه مسافة فلا نحسبه تغيير من برا */
function tail(b,s){if(b.endsWith(s))return s.length;
  if(/[\n\u2028]/.test(s))for(const x of ['',' ']){const t=s.replace(/[\n\u2028]/g,x);if(b.endsWith(t))return t.length}
  return -1}

/* ===== الكتابة ===== */
const AW=/[\p{Script=Arabic}\p{M}ـ]+$/u,LW=/[\p{Script=Latin}\p{Script=Cyrillic}]+(?:['’]\p{L}+)*$/u;
const lastWord=()=>{const w=(buf.match(AW)||buf.match(LW)||[''])[0];return /\p{L}/u.test(w)?w:''};
const full=()=>ctx+buf;
/* الاختصارات: تكتب «سع» ثم مسافة وتطلع العبارة كاملة */
function expand(){const w=lastWord(),v=w&&!midWord()&&own(cfg.abbr,w);if(v)buf=buf.slice(0,-w.length)+v}
let ST=S.json('stats',{t:0,s:0,d:{}});
function count(){const k=dayKey();ST.t=(ST.t||0)+1;ST.d=ST.d||{};ST.d[k]=(ST.d[k]||0)+1;const o=Object.keys(ST.d).sort();while(o.length>60)delete ST.d[o.shift()];saveUser()}
/* في التطبيقات العادية تتثبت كل كلمة أول ما تخلص، مثل أي كيبورد. في الألعاب يبقى السطر كله حتى ينقلب صح */
function show(){
  if(stale){const n=stale;stale=0;Android.recompose(n,convert(buf));later();return}
  if(!cfg.fix&&!autoSp){const m=buf.match(/^[\s\S]*\s/);if(m){Android.commit(m[0]);ctx=(ctx+m[0]).slice(-2000);buf=buf.slice(m[0].length);if(!buf){later();return}}}
  const c=convert(buf),n=c.split('\n').length-1;if(n>brN)brT=Date.now();brN=n;Android.compose(c);later()}
function onMoved(){if(tm){if(tm.shown){Android.finish();tm.text=tm.out=tm.src=tm.shown='';ctx='';drawTr()}return}if(!cfg.fix&&buf){Android.finish();buf='';ctx='';autoSp=false;stale=0;later()}}
function type(s){
  if(find){fq+=s;drawFind();later();return}
  if(PV)return;
  if(tm){tm.text+=s;bar='auto';trChanged();return}
  undo=null;
  if(raw){Android.commit(s);ctx=(ctx+s).slice(-200);bar='auto';later();return}
  const letter=/^[\p{L}\p{M}ـ'’]/u.test(s);
  if(!letter){expand();learn()}
  if(autoSp&&/^[.،,؟?!؛:)]/.test(s)&&buf.endsWith(' '))buf=buf.slice(0,-1)+s+' ';else{buf+=s;autoSp=false}
  if(autoSp&&!/^[.،,؟?!؛:)]/.test(s))autoSp=false;
  bar='auto';show();
}
let wiped='';
function back(){
  if(find){fq=graphemes(fq).slice(0,-1).join('');drawFind();later();return}
  if(PV)return;
  if(tm){if(tm.text){tm.text=graphemes(tm.text).slice(0,-1).join('');trChanged()}else{const g=graphemes(ctx);g.pop();ctx=g.join('');Android.del()}return}
  autoSp=false;bar='auto';
  if(!buf){const g=graphemes(ctx),l=g.pop()||'';wiped=l+wiped;ctx=g.join('');Android.del();later();return}
  const g=graphemes(buf),l=g.pop(),keep=/^\p{L}\p{M}+$/u.test(l)?[...l].slice(0,-1).join(''):''; /* التشكيل يُحذف وحده قبل الحرف */
  wiped=l.slice(keep.length)+wiped;buf=g.join('')+keep;show()}
function backWord(){if(find||PV)return back();if(tm){if(!tm.text)return back();tm.text=tm.text.replace(/\s*\S+\s*$/u,'');trChanged();return}if(!buf){const w=(ctx.match(/\S*\s*$/)||[''])[0];if(w.length<2)return back();for(const _ of graphemes(w).slice(0,24))back();return}
  const m=buf.match(/\s*\S+\s*$/u)||[buf];wiped=m[0]+wiped;buf=buf.slice(0,-m[0].length);show()}
/* مسحت كثير بالغلط؟ يطلع زر تراجع */
function wipeEnd(){if(graphemes(wiped).length>=6&&!quiet()){undo={x:wiped,t:Date.now()};bar='auto';later();setTimeout(later,8100)}wiped=''}
function doUndo(){const x=undo.x;undo=null;buf+=x;autoSp=false;show()}
/* بعض الألعاب تدعم العربي أصلاً فينعكس لو أصلحناه. ما فيه طريقة نعرف من برا، فنسأل مرة وحدة بعد أول رسالة ونحفظ الجواب */
let ask=S.json('ask',{});
/* بعد كل تحديث: سطر واحد فوق الأزرار لين يفتح قائمة الجديد أو يخفيه */
const newVer=()=>!priv&&!raw&&S.get('ob','')==='x'&&S.get('seenV','')!==''&&S.get('seenV','')!==VER&&S.get('newHide','')!==VER;
const asking=()=>cfg.fix&&app.game&&!priv&&app.pkg&&own(S.json('apps',{}),app.pkg)===undefined&&own(ask,app.pkg)>0;
function askAfter(t){if(!cfg.fix||!app.game||!app.pkg||priv||!/[\u0621-\u064A]{2}/.test(t)||own(S.json('apps',{}),app.pkg)!==undefined)return;ask[app.pkg]=1;S.put('ask',ask)}
function answer(ok){const a=S.json('apps',{});a[app.pkg]=ok?1:0;S.put('apps',a);delete ask[app.pkg];S.put('ask',ask);cfg.fix=ok;bar='auto';drawBar();toast(ok?T('تمام، حفظتها لهذي اللعبة'):T('عدّلتها. أرسل مرة ثانية وشوف'))}
function send(){if(find){closeFind();return}if(PV)return;if(tm){trSend();return}const b0=buf;expand();if(buf!==b0)Android.compose(convert(buf));learn();askAfter(full());Android.send();clearLine()}
function clearLine(){sentBy();buf='';ctx='';stale=0;autoSp=false;undo=null;bar='auto';later()}

/* ===== الاقتراحات ===== */
const NC=new Map(),nc=w=>{let v=NC.get(w);if(v===undefined){if(NC.size>4000)NC.clear();NC.set(w,v=norm(w))}return v};
const norm=s=>s.normalize('NFD').replace(/[\u064B-\u0655\u0300-\u036fـ]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ة/g,'ه').replace(/[ىی]/g,'ي').replace(/ؤ/g,'و').replace(/ئ/g,'ي').replace(/ک/g,'ك').replace(/İ|I|ı/g,'i').toLowerCase();
const D={};window.WX={};
function dict(lang){
  if(D[lang])return D[lang];
  const d=D[lang]={w:[],n:[],by:new Map(),has:new Set(),nx:{}};
  const add=w=>{if(!w||d.has.has(w))return;d.has.add(w);const n=norm(w);if(!n)return;const i=d.w.length;d.w.push(w);d.n.push(n);const c=n[0];if(!d.by.has(c))d.by.set(c,[]);d.by.get(c).push(i)};
  (WORDS[lang]||'').split(/\s+/).forEach(add);
  (PAIRS[lang]||'').split('|').forEach(p=>{const [a,b]=p.split('>');if(b)(d.nx[norm(a)]=d.nx[norm(a)]||[]).push(b)});
  /* القاموس الكبير يدخل على دفعات صغيرة حتى ما يثقل أول فتحة */
  if(!PV)setTimeout(()=>script('w/'+lang+'.js',()=>{const a=(WX[lang]||'').split(' ');WX[lang]='';let i=0;(function some(){const e=Math.min(a.length,i+1500);for(;i<e;i++)add(a[i]);if(i<a.length)setTimeout(some,30)})()}),250);
  return d}
let U=S.json('user',{}),B=S.json('pairs',{}),saveT=0;
const curLang=()=>L[lastLetters]?lastLetters:'ar';
function saveUser(now){if(PV)return;clearTimeout(saveT);const f=()=>{saveT=0;S.put('user',U);S.put('pairs',B);S.put('stats',ST)};if(now)f();else saveT=setTimeout(f,1500)}
function trim(o,max){const k=Object.keys(o);if(k.length>max){k.sort((a,b)=>score(o[a])-score(o[b]));k.slice(0,k.length-max*.8|0).forEach(x=>delete o[x])}}
const score=v=>typeof v==='number'?v:Object.values(v).reduce((a,b)=>a+b,0);
function learn(n=1){
  const w=lastWord();if(!w||midWord()||quiet())return;count();if(!cfg.learn||w.length<2||w.length>24||/(.)\1\1\1/u.test(w))return;
  const g=curLang(),u=U[g]=U[g]||{},b=B[g]=B[g]||{};
  u[w]=Math.min(999,(own(u,w)||0)+n);trim(u,1500);
  const p=(full().slice(0,-w.length).match(/([\p{L}\p{M}]+)\s+$/u)||[])[1];
  if(p){const q=norm(p);b[q]=own(b,q)||{};b[q][w]=Math.min(999,(own(b[q],w)||0)+1);trim(b[q],12);trim(b,800)}
  saveUser()}
const midWord=()=>/\p{L}$/u.test(ctx); /* يكمل كلمة مثبّتة بعد المسح */
function near(a,b){ /* فرق حرف واحد كحد أقصى */
  const x=a.length,y=b.length;if(Math.abs(x-y)>1)return false;let i=0;while(i<x&&i<y&&a[i]===b[i])i++;
  let p=x-1,q=y-1;while(p>=i&&q>=i&&a[p]===b[q]){p--;q--}
  return (p-i<=0&&q-i<=0)||(p-i===1&&q-i===1&&a[i]===b[i+1]&&a[i+1]===b[i])}
function suggest(){
  const g=curLang(),d=dict(g),u=U[g]||{},b=B[g]||{},w=lastWord();
  if(!w){
    const p=(full().match(/([\p{L}\p{M}]+)\s+$/u)||[])[1],out=[];
    if(p){const q=norm(p);Object.entries(own(b,q)||{}).sort((x,y)=>y[1]-x[1]).forEach(x=>out.push(x[0]));(own(d.nx,q)||[]).forEach(x=>out.push(x))}
    return {typed:'',list:[...new Set(out)].slice(0,3)}}
  const n=norm(w);if(!n||midWord())return {typed:w,list:[]};
  const sc=new Map(),put=(x,s)=>{if(x!==w&&(!sc.has(x)||sc.get(x)<s))sc.set(x,s)};
  const p=(full().slice(0,-w.length).match(/([\p{L}\p{M}]+)\s+$/u)||[])[1],pb=p?own(b,norm(p))||{}:{},pn=p?own(d.nx,norm(p))||[]:[];
  const bonus=x=>1.6*Math.log(1+(own(u,x)||0))+(own(pb,x)?3:0)+(pn.includes(x)?2.5:0);
  let c=0;for(const i of d.by.get(n[0])||[]){const m=d.n[i];if(m.startsWith(n)){const x=d.w[i];put(x,-Math.log(i+12)+(m===n?2.5:0)+bonus(x));if(++c>400)break}}
  for(const x in u)if(u[x]>1&&nc(x).startsWith(n))put(x,-7+bonus(x));
  if(sc.size<2&&g==='ar'){ /* حروف متصلة بأول الكلمة: و، ف، ب، ل، ال... */
    const m=w.match(/^(وال|بال|فال|كال|ال|لل|و|ف|ب|ل)(.{3,})$/u);
    if(m){const r=norm(m[2]);let z=0;for(const i of d.by.get(r[0])||[])if(d.n[i].startsWith(r)&&!d.w[i].startsWith('ال')){put(m[1]+d.w[i],-Math.log(i+12)-3);if(++z>5)break}}}
  if(sc.size<2&&n.length>3){let z=0;for(let i=0,e=Math.min(d.n.length,9000);i<e&&z<4;i++)if(near(n,d.n[i])){z++;put(d.w[i],-Math.log(i+12)-5)}}
  if(own(cfg.abbr,w))put(cfg.abbr[w],99);
  const seen=new Set();let list=[...sc].sort((x,y)=>y[1]-x[1]).map(x=>x[0]).filter(x=>{const q=norm(x);if(seen.has(q))return false;seen.add(q);return true}).slice(0,3);
  if(!CASELESS[g]&&g!=='ar'&&w[0]!==w[0].toLocaleLowerCase(g)){const all=w.length>1&&w===w.toLocaleUpperCase(g);list=list.map(x=>all?x.toLocaleUpperCase(g):x[0].toLocaleUpperCase(g)+x.slice(1))}
  return {typed:w,list}}
function choose(x,typed){const w=lastWord();if(w)buf=buf.slice(0,-w.length);buf+=x;learn(typed?2:1);if(!typed&&!quiet())ST.s=(ST.s||0)+1;buf+=' ';autoSp=true;bar='auto';undo=null;show()}
function forget(x){const g=curLang();if(U[g])delete U[g][x];for(const k in B[g]||{})delete B[g][k][x];saveUser(true);toast(T('نسيت كلمة «{x}»',{x}));later()}
let raf=0;function later(){if(!raf)raf=requestAnimationFrame(()=>{raf=0;autoShift();drawBar()})}

/* كلمة ← إيموجي، تطلع آخر الاقتراحات */
const EMS={'😂':'ضحك ضحكتني ضحكت اضحك lol haha hahaha lmao komik güldüm',"❤️":'حب احبك احبج احبكم حبيبي حبيبتي قلبي قلب love aşk aşkım seviyorum kalp','😍':'جميل جميله يجنن تجنن حلو حلوه beautiful güzel','🔥':'نار حماس اسطوري رهيب خرافي fire lit ateş efsane','👍':'تمام اوكي طيب زين موافق ok okay good tamam olur','🙏':'شكرا مشكور مشكوره تسلم يسلمو بليز رجاء thanks thank please teşekkürler sağol lütfen','😭':'ابكي بكيت دموع حزين حزينه زعلان cry crying ağladım üzgün','😡':'معصب معصبه غضب angry mad kızgın sinir','👋':'هلا مرحبا اهلا هاي hi hello hey selam merhaba','🤝':'اتفقنا صفقه deal anlaştık','💀':'متت dead rip öldüm','😴':'نوم نايم نعسان sleep uyku','🌙':'ليل تصبح تصبحون رمضان night gece ramazan','☀️':'صباح شمس morning günaydın güneş','🎉':'مبروك congratulations congrats tebrikler','🎂':'ميلاد birthday doğum','🎮':'لعبه العب نلعب game play oyun oynayalım','🏆':'فزنا فوز win won kazandık','😔':'خسرنا خساره lose lost kaybettik','🤔':'افكر ليش لماذا why think neden','😎':'كفو cool','👑':'ملك king kral','💪':'قوه اقوي strong güç','⚽':'كره مباراه football futbol maç','🍔':'جوعان اكل hungry food açım yemek','☕':'قهوه coffee kahve','🍵':'شاي tea çay','🚗':'سياره car araba','🏠':'بيت home house ev','⏰':'وقت time saat','💰':'فلوس money para','🌹':'ورد ورده rose gül','🥺':'اسف اسفه sorry özür تكفي','👀':'شوف look bak','🤫':'سر اسكت secret','🌧️':'مطر rain yağmur','❄️':'ثلج snow kar','👏':'برافو احسنت bravo aferin','🎁':'هديه gift hediye','📸':'صوره سكرين photo foto screenshot','🎵':'اغنيه موسيقي song music şarkı müzik','✈️':'سفر مسافر travel flight uçak','📚':'دراسه امتحان study exam sınav ders','😱':'خوف خفت scary korktum','🤡':'مهرج clown palyaço','🐺':'ذيب ذئب wolf kurt','🇮🇶':'العراق iraq ırak','🇸🇦':'السعوديه saudi','🇹🇷':'تركيا turkey türkiye','🇪🇬':'مصر egypt mısır','🇸🇾':'سوريا syria suriye','🇵🇸':'فلسطين palestine filistin','🇰🇼':'الكويت kuwait','🇦🇪':'الامارات','🇶🇦':'قطر qatar','🇯🇴':'الاردن jordan','🇱🇧':'لبنان lebanon','🇲🇦':'المغرب morocco','🇩🇿':'الجزائر algeria','🇹🇳':'تونس tunisia','🇱🇾':'ليبيا libya','🇾🇪':'اليمن yemen','🇸🇩':'السودان sudan','🇴🇲':'عمان oman','🇧🇭':'البحرين bahrain'};
let EMM=null;
function wordEmoji(w){if(!cfg.emo||cfg.fix||app.game||w.length<2)return '';if(!EMM){EMM=new Map();for(const e in EMS)EMS[e].split(' ').forEach(x=>{const n=norm(x);if(!EMM.has(n))EMM.set(n,e)})}
  if(/^ه{3,}$|^خ{3,}$/.test(w))return '😂';return EMM.get(norm(w))||''}

/* حاسبة سريعة: تكتب 25*4= ويطلع الجواب فوق */
function calc(t){
  const m=t.match(/([(\-−]?[\d٠-٩۰-۹(][\d٠-٩۰-۹\s.,٫+\-−–×xX*÷/%^()]*)=\s*$/);if(!m)return '';
  const ar=/[٠-٩]/.test(m[1]),s=m[1].replace(/[٠-٩]/g,d=>d.charCodeAt(0)-0x660).replace(/[۰-۹]/g,d=>d.charCodeAt(0)-0x6F0).replace(/[×xX]/g,'*').replace(/÷/g,'/').replace(/[−–]/g,'-').replace(/٫/g,'.').replace(/[\s,]/g,'');
  if(s.length>80||!/[+\-*/%^(]/.test(s.slice(1)))return '';
  let i=0;const E=()=>{let v=M();while(s[i]==='+'||s[i]==='-'){const o=s[i++],r=M();v=o==='+'?v+r:v-r}return v},M=()=>{let v=P();for(;;){if(s[i]==='*'){i++;v*=P()}else if(s[i]==='/'){i++;v/=P()}else if(s[i]==='('||/\d/.test(s[i]||''))v*=P();else return v}},P=()=>{let v=N();if(s[i]==='^'){i++;v=Math.pow(v,P())}return v},N=()=>{let v;if(s[i]==='-'){i++;return -P()}if(s[i]==='+'){i++;return P()}if(s[i]==='('){i++;v=E();if(s[i]===')')i++;else if(i<s.length)throw 0}else{const n=s.slice(i).match(/^\d+(\.\d+)?|^\.\d+/);if(!n)throw 0;i+=n[0].length;v=+n[0]}while(s[i]==='%'){i++;v/=100}return v};
  try{const v=E();if(i<s.length||!isFinite(v)||Math.abs(v)>1e15)return '';const r=String(+v.toFixed(8));return ar?r.replace(/\d/g,d=>'٠١٢٣٤٥٦٧٨٩'[d]).replace('.','٫'):r}catch(e){return ''}}

/* ===== الشريط العلوي ===== */
/* الأزرار تشتغل أول ما ينرفع الإصبع، وأندرويد يرسل «نقرة» بعدها بشوي على اللي صار تحت الإصبع.
   لو الشاشة تغيّرت (مثل ما تنفتح لوحة)، النقرة توقع على زر ما انضغط أصلاً، فنرميها. */
let downEv=null,downAt=0,upAt=0;
addEventListener('pointerdown',e=>{downEv=e;downAt=Date.now()},true);
addEventListener('pointerup',()=>{upAt=Date.now()},true);
addEventListener('click',e=>{if(!e.isTrusted||!downEv||Date.now()-Math.max(downAt,upAt)>1000)return;const t=e.target,d=downEv.target;
  /* صدى: لمسة مسكناها بأنفسنا (المتصفح القديم يرسل بعدها نقرة ثانية فينكتب الحرف مرتين)، أو نقرة وقعت على زر ما انضغط */
  if(e.detail===0&&downEv.defaultPrevented||t!==d&&!t.contains(d)&&!d.contains(t)){e.stopImmediatePropagation();e.preventDefault()}},true);
function tap(b,fn,hold){let t=0,held=false,down=false;
  b.onpointerdown=e=>{e.preventDefault();down=true;held=false;b.classList.add('dn');buzz(8);if(hold)t=setTimeout(()=>{held=true;buzz(35);hold()},450)};
  b.onpointerup=e=>{clearTimeout(t);b.classList.remove('dn');if(!down)return;down=false;const r=b.getBoundingClientRect();if(!held&&e.clientX>=r.left-8&&e.clientX<=r.right+8&&e.clientY>=r.top-12&&e.clientY<=r.bottom+12)fn()};
  b.onpointercancel=()=>{down=false;clearTimeout(t);b.classList.remove('dn')};b.onpointerleave=()=>{clearTimeout(t);b.classList.remove('dn')};
  b.onclick=e=>{if(e.detail===0)fn()};b.oncontextmenu=e=>e.preventDefault();return b}
function ib(icon,label,fn,cls=''){const b=el('button','ib '+cls,'',$('bar'));b.innerHTML=svg(icon);b.setAttribute('aria-label',label);return tap(b,fn)}
const TITLES={lines:'أسطر اللعبة',clip:'الحافظة',set:'إعدادات سريعة',theme:'لون الكيبورد',phr:'عبارات جاهزة',rx:'ترجمة رسالة',trl:'اختار اللغة',mic:'المايك',micl:'لغة الكلام',more:'ترتيب الأزرار'};
let chipT=0;
function drawBar(){
  if(drag)return; /* لا نعيد الرسم وهو يسحب أيقونة */
  const B0=$('bar');B0.textContent='';clearTimeout(chipT);
  if(find)return findBar(B0);
  if(panel==='emoji')return emojiBar(B0);
  if(panel==='more')return moreBar(B0);
  if(tm&&!panel)return trBar(B0);
  if(panel){ib('go',T('رجوع'),()=>open_({theme:'set',micl:'mic',trl:rx&&!tm?'rx':'',lines:'set'}[panel]||''),'tg');el('div','ti',T(TITLES[panel]),B0);
    if(panel==='clip'&&(clips.length||shotN))ib('trash',T('مسح غير المثبت'),()=>{clips=[];S.put('clips',clips);Android.shotDel('');setFresh(null);drawPanel();drawBar();toast(T('انمسحت الحافظة'))},'tg');else el('div','tg','',B0).style.flex='0 0 42px';return}
  const none=!full()&&!PV,tl=()=>ib('tools',T('الأدوات'),()=>{bar='tools';drawBar()},'tg'),mid=()=>el('div','mid','',B0);
  if((bar==='paste'||bar==='auto'&&none)&&freshOn()){
    tl();const f=fresh,w=mid(),can=!f.id||canImg&&!raw,left=cfg.chipT*1000-(Date.now()-f.t);
    if(cfg.chipT)chipT=setTimeout(()=>{setFresh(null);bar='auto';later()},Math.max(50,left+30));
    if(can){const b=el('button','pst'+(cfg.chipT?' tm':''),'',w);if(cfg.chipT)b.style.setProperty('--left',Math.max(0,left)+'ms');
      if(f.id){const i=el('img','','',b);i.src=f.th;i.alt='';el('span','',T('لصق السكرين'),b);tap(b,()=>pasteShot(f.id))}
      else{const x=f.x,t=x.trim().replace(/\s+/g,' ');b.innerHTML=svg('clip');el('span','',t.length>80?t.slice(0,80)+'…':t,b).dir='auto';b.setAttribute('aria-label',T('لصق'));tap(b,()=>paste(x))}}
    /* ترجمة اللي نسخته (أو السكرين) بضغطة */
    if(cfg.trOn&&!priv&&!f.id&&/\p{L}/u.test(f.x)){const r=el('button','pst trc','',w);r.innerHTML=svg('tr');el('span','',T('ترجم'),r);tap(r,()=>rxOpen(f.x))}
    ib('x',T('إخفاء'),()=>{setFresh(null);bar='auto';drawBar()},'tg');return}
  if(undo&&Date.now()-undo.t<8000&&bar==='auto'){tl();const b=el('button','pst','',mid());b.innerHTML=svg('undo');el('span','',T('تراجع عن المسح'),b);tap(b,doUndo);el('div','tg','',B0).style.flex='0 0 42px';return}
  if(bar==='auto'&&none&&newVer()){
    tl();const b=el('button','pst','',mid());b.innerHTML=svg('star');el('span','',T('تحدّث التطبيق! شوف وش الجديد'),b);tap(b,()=>{S.set('newHide',VER);Android.openApp('new')});
    ib('x',T('إخفاء'),()=>{S.set('newHide',VER);drawBar()},'tg');return}
  if(bar==='auto'&&none&&asking()){
    tl();const w=el('div','ask','',B0);w.dir=UIS[UI][1];el('span','',T('كيف طلع الكلام؟'),w);
    tap(el('button','',T('مضبوط'),w),()=>answer(true));tap(el('button','',T('معكوس'),w),()=>answer(false));return}
  if(bar==='auto'&&cfg.calc&&!priv&&/=\s*$/.test(buf.slice(-3)||ctx.slice(-3))){const r=calc(full());if(r){tl();const b=el('button','pst','',mid());b.dir='ltr';el('span','','= '+r,b).style.fontWeight=700;tap(b,()=>type(r));el('div','tg','',B0).style.flex='0 0 42px';return}}
  const s=cfg.sug&&!priv&&!raw&&kind!=='num'&&kind!=='phone'&&bar!=='tools'&&(L[page]||page==='ar'||isSym(page))?suggest():null;
  /* الكلام طال بخانة ما تقبل سطر جديد: يختار عرضها بضغطة، والكلام يترتب قدامه */
  if(bar!=='tools'&&longNow()){tl();const w=el('div','wsw','',B0);w.dir=UIS[UI][1];
    const em=s&&s.typed&&!isLand()?null:s;if(em)for(const x of [s.typed,...s.list].filter((x,i,a)=>x&&a.indexOf(x)===i).slice(0,isLand()?3:1)){const o=el('button','sg',x,w);o.dir='auto';tap(o,()=>choose(x,x===s.typed))}
    else if(s&&s.list[0]){const o=el('button','sg',s.list[0],w);o.dir='auto';tap(o,()=>choose(s.list[0],false))}
    const g=el('div','seg2','',w);g.setAttribute('role','radiogroup');g.setAttribute('aria-label',T('عرض الخانة'));
    [[false,'شات'],[true,'خانة عريضة']].forEach(([v,n])=>{const b=el('button',wide===v?'on':'',T(n),g);b.setAttribute('role','radio');b.setAttribute('aria-checked',wide===v);tap(b,()=>setWide(v))});return}
  let show_=s&&(s.typed||s.list.length);
  if(s&&bar==='sug'&&!show_){s.list=(({ar:['السلام','مرحبا','شكرا'],en:['hello','thanks','ok'],tr:['merhaba','selam','tamam']})[curLang()]||dict(curLang()).w.slice(0,3));show_=s.list.length}
  if(show_){
    tl();const [a,b,c]=s.list,slot=s.typed?(a?[s.typed,a,b]:['',s.typed,'']):[b,a,c],em=s.typed?wordEmoji(s.typed):'';
    slot.forEach((x,i)=>{if(i)el('i','sp','',B0);const o=el('button','sg'+(i===1&&a?' best':''),x||'',B0);o.dir='auto';
      if(x){const mine=x===s.typed;tap(o,()=>choose(x,mine),()=>forget(x))}});
    if(em){el('i','sp','',B0);tap(el('button','sg em',em,B0),()=>{type(' '+em+' ');recent(em)})}
    return}
  if(cfg.sug&&!priv)ib('text',T('الاقتراحات'),()=>{bar='sug';drawBar()},'tg');
  const l=toolsLayout().b;l.filter(usable).forEach(toolBtn);
  if(cfg.inc&&!l.includes('inc'))ib('mask',T('وضع التخفي'),()=>setInc(false),'on');
  ib('dots',T('المزيد'),()=>open_('more'),'tg');
}
let toastT=0;function toast(m){const t=$('toast');t.textContent=m;t.classList.add('show');clearTimeout(toastT);toastT=setTimeout(()=>t.classList.remove('show'),1400+m.length*28)}

/* ===== رسم الأزرار ===== */
let keys=[],rects=null;
function K(row,k){const b=el('button','key '+(k.cls||''),k.icon?'':k.label,row);if(k.icon){b.innerHTML=svg(k.icon);b.setAttribute('aria-label',k.name||'')}if(k.hint)b.dataset.h=k.hint;k.el=b;keys.push(k);
  b.onclick=e=>{if(e.detail===0)fire(k)} /* قارئ الشاشة */;return b}
const ch=(c,x={})=>({label:c,out:c,tip:1,...x});
const DEL=cls=>({icon:'del',name:T('حذف'),rep:back,cls:'fn '+(cls||'w')});
function charKey(c){const low=c.toLowerCase();let a=c==='ل'?['لا','لأ','لإ','لآ']:[...(ALTS[low]||'')];if(low!==c)a=a.map(x=>x==='ß'?x:x.toLocaleUpperCase(curLang()));
  if(a.length===0)a=null;return ch(c,{alts:a,hint:c==='ا'?'أ':c==='ى'?'ئ':''})}
const SITE=['.com','.net','.org','www.'],MAILS=['@gmail.com','@hotmail.com','@icloud.com','.com'];
const dotKey=()=>kind==='email'?ch('.',{alts:MAILS,wide:1}):kind==='url'?ch('.',{alts:SITE,wide:1}):ch('.',{alts:DOT,grid:5,start:9,hint:'\u25CC\u0651'});
const comma=c=>kind==='email'?ch('@'):kind==='url'?ch('/'):ch(c);
const arrows=()=>({icon:'move',name:T('أسهم'),cls:'fn',out:'→',alts:['←','↑','↓','→'],start:3});
const sendKey=()=>({icon:find?'done':act,name:T('إرسال'),cls:'fn w send',act:send});
const toSym=()=>({label:'!#1',cls:'fn w',act:()=>go('s1')});
const globe=()=>({icon:'globe',name:T('تغيير اللغة'),cls:'fn',act:()=>nextLang(1),hold:()=>Android.picker()});
const space=t=>({label:t,cls:'space',out:' ',swipe:nextLang,cur:1});
function go(p,tmp){page=p;if(p==='ar'||L[p]){lastLetters=p;if(!tmp&&!PV)S.set('lastLang',p);dict(curLang())}shift=0;capped=false;draw()}
const order=()=>cfg.ar||!cfg.langs.length?['ar',...cfg.langs]:cfg.langs;
function nextLang(d=1){const o=order();if(o.length<2&&lastLetters===o[0])return;go(o[(Math.max(0,o.indexOf(lastLetters))+d+o.length)%o.length]);if(tm)tm.back='';trFollow()}
let shiftAt=0,capSkip=null;
const said=()=>tm?tm.text:full();
function setShift(){const n=Date.now(),was=shift;shift=was===0?1:(was===1&&!capped&&n-shiftAt<350?2:0);if(was&&!shift)capSkip=said();capped=false;shiftAt=n;draw()}
/* أول حرف بالجملة كبير، في اللغات اللاتينية والتطبيقات العادية فقط */
function autoShift(){if(!L[page]||CASELESS[page]||shift===2||TCH.size)return;const t=said(),want=cfg.caps&&capSkip!==t&&(tm||!cfg.fix&&!raw&&kind==='')&&!priv&&!find&&/(^|[.!?؟]\s+|\n\s*)$/.test(t);
  if(want&&!shift&&!capped){shift=1;capped=true;draw()}else if(!want&&capped){if(shift===1&&!/[\p{Lu}]$/u.test(said())){shift=0;draw()}capped=false}}
const digits=()=>!cfg.dig?NUM:lastLetters==='fa'?FAN:lastLetters==='ar'||lastLetters==='ckb'?ARN:NUM;
/* صورة للأزرار وهي نظيفة: أندرويد يعرضها فوراً المرة الجاية لين الصفحة تجهز */
let snapT=0,snapped='',snapAsk='';
/* التصوير يوقف كرت الشاشة لحظة، فنصوّر بس لما يتغيّر شكل الأزرار (الجوال يبلّغنا لما تنحفظ الصورة) */
const snapKey=()=>[JSON.stringify(cfg),S.get('bgimg','').length,page,UI,act,scr.w,scr.h,soft].join();
function snapSoon(){clearTimeout(snapT);snapT=setTimeout(()=>{const k=$('k');if(!root.classList.contains('off')&&!k.hidden&&!panel&&!find&&!tm&&!mc&&!resizing&&!kind&&!priv&&!shift&&page===lastLetters&&!$('pop')){const s=snapKey();if(s!==snapped){snapAsk=s;Android.snap(k.getBoundingClientRect().top)}}},700)}
function onSnap(){snapped=snapAsk}
function draw(){
  snapSoon();const k=$('k');k.textContent='';keys=[];rects=null;closePop();k.className='';
  const row=()=>el('div','row','',k),num=()=>{const r=row(),N=digits();[...N].forEach((c,i)=>{const w=NUM[i],a=[...ALTS[w]];K(r,ch(c,c===w?{alts:a,hint:a[0]}:{alts:[w,a[0],a[1]],hint:w}))})};
  if(page==='np'){k.className='num';const P=kind==='phone'?['+','*','#']:['-','.',','],N=digits();
    [[0,1,2],[3,4,5],[6,7,8]].forEach((r,i)=>{const d=row();r.forEach(x=>K(d,ch(N[x],{tip:0,now:1})));K(d,i?ch(P[i-1],{tip:0,now:1,cls:'fn'}):DEL(' '))});
    const d=row();K(d,{label:'أ ب ت',cls:'fn',act:()=>go(lastLetters,1)});K(d,ch(N[9],{tip:0,now:1}));K(d,ch(P[2],{tip:0,now:1,cls:'fn'}));K(d,{...sendKey(),cls:'fn send'})
  }else if(isSym(page)){
    const P=page==='s1'?['+×÷=/_€£¥₩','!@#$%^&*()','-\'":;,؟']:['`~\\|<>{}[]','°•○●□■♤♡◇♧','☆▪¤«»¡¿'];num();
    P.forEach((r,i)=>{const d=row();if(i===2)K(d,{label:page==='s1'?'1/2':'2/2',cls:'fn w',act:()=>go(page==='s1'?'s2':'s1')});[...r].forEach(c=>K(d,ch(c)));if(i===2)K(d,DEL())});
    const d=row();K(d,{label:lastLetters==='ar'||CASELESS[lastLetters]?'أ ب ت':'abc',cls:'fn w',act:()=>go(lastLetters,1)});K(d,ch('،'));K(d,space(name()));K(d,dotKey());K(d,sendKey());
  }else{if(cfg.num)num();
    if(page==='ar')AR[cfg.layout].forEach(r=>{const d=row();[...r].forEach(c=>K(d,c==='⌫'?DEL():charKey(c)))});
    else L[page][1].split(' ').forEach((r,i)=>{const d=row();if(i===2&&!CASELESS[page])K(d,{icon:shift===2?'caps':'shift',name:'Shift',cls:'fn w'+(shift?' on':''),act:setShift});
      [...r].forEach(c=>K(d,charKey(shift?c.toLocaleUpperCase(page):c)));if(i===2)K(d,DEL())});
    const d=row();K(d,toSym());K(d,globe());K(d,comma(page==='ar'||CASELESS[page]?'،':','));K(d,space(name()));K(d,dotKey());K(d,arrows());K(d,sendKey());
  }
  paintSign();later()}
const isSym=p=>p==='s1'||p==='s2';
const name=()=>lastLetters==='ar'?'العربية':L[lastLetters][0];

/* ===== اللمس: كل إصبع له حالته، وأقرب زر هو اللي ينضغط حتى لو لمست الفراغ ===== */
const TCH=new Map();let popK=null,opts=[],sel=null;
function nearest(x,y){if(!rects)rects=keys.map(k=>k.el.getBoundingClientRect());let m=null,d=1e9;rects.forEach((r,i)=>{const dx=Math.max(r.left-x,0,x-r.right),dy=Math.max(r.top-y,0,y-r.bottom),q=dx*dx+dy*dy;if(q<d){d=q;m=keys[i]}});return m}
function fire(k){if(k.act)k.act();else if(k.rep){wiped='';k.rep();wiped=''}else{type(k.out);if(shift===1&&/^\p{L}/u.test(k.out)){shift=0;capped=false;draw()}}}
function done(t){if(t.fired)return;t.fired=true;fire(t.k)}
function stopT(t){clearTimeout(t.tm);clearInterval(t.iv);if(t.k.el)t.k.el.classList.remove('dn');if(t.cur){t.cur=null;$('k').classList.remove('cur')}}
function closePop(){const p=$('pop');if(p)p.remove();popK=null;opts=[];sel=null}
function openPop(t){const k=t.k,r=k.el.getBoundingClientRect(),n=k.grid||k.alts.length,p=el('div','','',$('kb'));p.id='pop';p.style.gridTemplateColumns=k.wide?'repeat('+n+',auto)':'repeat('+n+',44px)';
  opts=k.alts.map(c=>{const o=el('span','',/^\p{M}$/u.test(c)?'\u25CC'+c:c,p);if(k.wide)o.style.cssText='width:auto;padding:0 10px;font-size:15px';o._v=c;return o});
  const w=p.offsetWidth,h=p.offsetHeight,top=$('kb').getBoundingClientRect().top;
  p.style.left=clamp(r.left+r.width/2-w/2,2,Math.max(2,innerWidth-w-2))+'px';p.style.top=Math.max(top+2,r.top-h-6)+'px';popK=t;mark(opts[k.start||0])}
function mark(o){sel=o;opts.forEach(x=>x.classList.toggle('on',x===o))}
function tip(k){const t=$('tip');if(!k||!cfg.tip){t.style.display='none';return}const r=k.el.getBoundingClientRect(),top=$('kb').getBoundingClientRect().top;t.textContent=k.label;t.style.display='grid';t.style.left=clamp(r.left+r.width/2-26,2,innerWidth-54)+'px';t.style.top=Math.max(top+1,r.top-54)+'px'}
function initTouch(){const k=$('k');
  k.onpointerdown=e=>{e.preventDefault();
    for(const t of TCH.values()){if(popK!==t&&!t.k.rep&&!t.cur)done(t);if(popK!==t)stopT(t)}
    const key=nearest(e.clientX,e.clientY);if(!key)return;try{k.setPointerCapture(e.pointerId)}catch(x){}
    const t={k:key,x:e.clientX,y:e.clientY,fired:false};TCH.set(e.pointerId,t);key.el.classList.add('dn');buzz(key.rep?16:8);glow(key);
    if(key.tip)tip(key);
    if(key.rep){t.fired=true;wiped='';key.rep();let n=0;t.tm=setTimeout(()=>{t.iv=setInterval(()=>{n++;if(n>25){if(n%4===0)backWord()}else key.rep()},60)},380)}
    else if(key.alts||key.hold)t.tm=setTimeout(()=>{if(t.fired)return;t.fired=true;buzz(35);tip();if(key.alts)openPop(t);else key.hold()},cfg.delay);
    else if(key.cur&&cfg.spc&&!cfg.fix&&!find&&!raw&&!tm)t.tm=setTimeout(()=>{if(t.fired)return;t.fired=true;buzz(30);t.cur={x:t.lx||t.x,y:t.ly||t.y};k.classList.add('cur');if(buf){Android.finish();learn();buf='';ctx='';stale=0}},cfg.delay+120);
    else if(key.tip||key.now){done(t)}
  };
  k.onpointermove=e=>{const t=TCH.get(e.pointerId);if(!t)return;t.lx=e.clientX;t.ly=e.clientY;
    if(t.cur){const dx=Math.trunc((e.clientX-t.cur.x)/10),dy=Math.trunc((e.clientY-t.cur.y)/26);if(dx||dy){t.cur.x+=dx*10;t.cur.y+=dy*26;Android.cursor(dx,dy);buzz(4)}return}
    if(popK!==t){if(t.k.swipe&&t.tm&&!t.fired&&Math.abs(e.clientX-t.x)>14){clearTimeout(t.tm);t.tm=0}return}
    if(Math.hypot(e.clientX-t.x,e.clientY-t.y)<8)return;
    const at=o=>{const r=o.getBoundingClientRect();return Math.hypot(e.clientX-r.left-r.width/2,(e.clientY-r.top-r.height/2)*(t.k.grid?1:.05))};mark(opts.reduce((m,o)=>at(o)<at(m)?o:m))};
  const up=(e,ok)=>{const t=TCH.get(e.pointerId);if(!t)return;TCH.delete(e.pointerId);stopT(t);tip();if(t.k.rep)wipeEnd();
    if(popK===t){const v=sel&&sel._v;closePop();if(ok&&v){type(v);if(shift===1){shift=0;capped=false;draw()}}return}
    if(!ok)return;const dx=e.clientX-t.x;
    if(t.k.swipe&&!t.fired&&Math.abs(dx)>45){t.fired=true;t.k.swipe(dx>0?1:-1);return}
    done(t);later()};
  k.onpointerup=e=>up(e,true);k.onpointercancel=e=>up(e,false);k.oncontextmenu=e=>e.preventDefault()}
function stopAll(){for(const t of TCH.values())stopT(t);TCH.clear();closePop();tip()}
let ac=null;
function sound(){if(!ac)try{ac=new AudioContext()}catch(e){}return ac}
function buzz(n){
  if(cfg.vib&&navigator.vibrate)try{navigator.vibrate(Math.max(1,Math.round(n*cfg.vibs)))}catch(e){}
  if(cfg.snd&&n>5&&sound())try{if(ac.state!=='running')ac.resume();playSnd(ac,cfg.sndt,cfg.vol)}catch(e){}}

/* ===== الحافظة ===== */
let clips=S.json('clips',[]),pins=S.json('pins',[]),shotN=0;
const keepClips=()=>{let n=0;clips=clips.filter(y=>(n+=y.length)<500000).slice(0,30);while(!S.put('clips',clips)&&clips.length)clips=clips.slice(0,clips.length>>1)};
function addClip(x){if(!x||!x.trim())return;clips=[x,...clips.filter(y=>y!==x)].filter(y=>!pins.includes(y));keepClips()}
/* آخر شي نسخته: يطلع فوق الأزرار وينلصق بضغطة. يختفي لحاله بعد دقيقتين (أو المدة اللي تختارها) */
let fresh=null;{const f=S.json('fresh',null);if(f&&typeof f.x==='string'&&f.t)fresh=f}
function setFresh(f){fresh=f;if(f&&f.x&&f.x.length<=5000)S.put('fresh',f);else S.del('fresh')}
const freshOn=()=>{if(!fresh||!cfg.chip||quiet()||(fresh.id?!canImg||raw:raw||!fresh.x||!fresh.x.trim()))return false;const a=Date.now()-fresh.t;if(a>-5000&&(!cfg.chipT||a<cfg.chipT*1000))return true;setFresh(null);return false};
function paste(x){if(fresh&&fresh.x===x)setFresh(null);type(x)}
const sigOf=x=>x.length+':'+x.slice(0,80);
function pullClip(){
  let q=[];try{q=JSON.parse(Android.clips()||'[]')}catch(e){}
  if(quiet()||PV)return;
  if(Array.isArray(q)&&q.length){q.slice().reverse().forEach(c=>addClip(c[0]));const [x,t]=q[0];S.set('last',sigOf(x));if(!fresh||t>=fresh.t)setFresh({x,t});return}
  let c=null;try{c=JSON.parse(Android.clip()||'null')}catch(e){}
  if(c&&c[0]&&sigOf(c[0])!==S.get('last','')&&c[0]!==S.get('last','')){addClip(c[0]);S.set('last',sigOf(c[0]));const t=c[1]>0?c[1]:Date.now();if(!fresh||t>=fresh.t)setFresh({x:c[0],t})}}
function pullShot(){if(!cfg.chip||quiet()||PV)return;let a=[];try{a=JSON.parse(Android.shots(1,Date.now()-(cfg.chipT||600)*1000)||'[]')}catch(e){}
  const s=a[0];if(s&&s.id!==S.get('shotSeen','')&&(!fresh||s.t>=fresh.t))setFresh({id:s.id,t:s.t,th:s.th})}
function clipNow(){const o=fresh;pullClip();if(panel==='clip')drawPanel();else if(fresh&&fresh!==o&&!panel&&!resizing&&!find){bar='paste';later()}}
function onShot(){const o=fresh;pullShot();if(panel==='clip')drawPanel();else if(fresh&&fresh!==o&&canImg&&!raw&&!panel&&!resizing&&!find){bar='paste';later()}}
function pasteShot(id){S.set('shotSeen',id);if(fresh&&fresh.id===id)setFresh(null);if(panel)open_('');if(buf){Android.finish();ctx+=buf;buf=''}Android.shotPaste(id);later()}
function onPasted(r){if(r==='copied')toast(T('الخانة هذي ما تقبل صور. انتسخت لك، الصقها بضغطة مطوّلة بأي مكان'));else if(r==='gone')toast(T('الصورة انحذفت'))}
function open_(p){if(p==='clip'){pullClip();Android.shotScan();clipTab=''}if(find){find=false;layout()}endDrag();
  if(mc&&p!=='mic'&&p!=='micl'){micStop();mc=null}
  if(tm&&p&&p!=='trl')trClose();
  panel=p;stopAll();closeVar();$('k').hidden=!!p;$('panel').hidden=!p;$('res').hidden=true;bar='auto';if(p){drawPanel();$('panel').scrollTop=0}else{rects=null;draw()}drawTr();drawBar()}
function drawPanel(){const P=$('panel');P.textContent='';P.style.overflowY=panel==='emoji'?'hidden':'auto';P.style.paddingBottom=panel==='emoji'?'0':'';({clip:clipPanel,set:setPanel,lines:linesPanel,theme:themePanel,emoji:emojiPanel,phr:phrPanel,rx:rxPanel,trl:trlPanel,mic:micPanel,micl:miclPanel,more:morePanel})[panel](P)}
/* الحافظة: النصوص بصفحة والسكرينات بصفحة، فالسحب لفوق وتحت يشتغل من أي مكان */
let clipTab='';
function clipPanel(P){
  let sh=[];try{sh=JSON.parse(Android.shots(24,0)||'[]')}catch(e){}shotN=sh.length;
  const txt=clips.length||pins.length,tab=!sh.length?'t':clipTab||(txt?'t':'s');
  if(sh.length){const w=el('div','ctabs','',P);w.setAttribute('role','tablist');[['t','النصوص',clips.length+pins.length],['s','السكرينات',sh.length]].forEach(([k,n,c])=>{const b=el('button',tab===k?'on':'',T(n),w);el('i','',String(c),b);b.setAttribute('role','tab');b.setAttribute('aria-selected',tab===k);b.onclick=()=>{buzz(8);clipTab=k;drawPanel();P.scrollTop=0}})}
  if(tab==='s'){const r=el('div','sh','',P);
    sh.forEach(s=>{const d=el('div','','',r),b=el('button','im','',d),i=el('img','','',b);i.src=s.th;i.alt='';b.setAttribute('aria-label',T('لصق السكرين'));b.onclick=()=>{buzz(8);pasteShot(s.id)};
      const a=(ic,l,c,fn)=>{const o=el('button','op '+c,'',d);o.innerHTML=svg(ic);o.setAttribute('aria-label',l);o.onclick=()=>{buzz(8);fn();const y=P.scrollTop;clipTab='s';drawPanel();P.scrollTop=y;drawBar()}};
      a('pin',s.p?T('إلغاء التثبيت'):T('تثبيت'),'p'+(s.p?' on':''),()=>Android.shotPin(s.id,!s.p));a('trash',T('حذف'),'d',()=>{Android.shotDel(s.id);if(fresh&&fresh.id===s.id)setFresh(null)})});return}
  if(!sh.length&&S.get('shotsOn','')!=='1'&&S.get('shotHint','')!=='x'){const b=el('button','hintc','',P);b.innerHTML=svg('shot');el('b','',T('خلّ السكرينات تطلع هنا وتلصقها بضغطة'),b);el('span','',T('تفعيل'),b).style.color='var(--hi)';b.onclick=()=>Android.openApp('shots');b.style.marginBottom='8px'}
  if(!clips.length&&!pins.length){el('div','empty',T('الحافظة فاضية. أي نص تنسخه يطلع هنا.'),P);return}
  const grid=(items,pinned)=>{const g=el('div','clips','',P);items.forEach(x=>{const c=el('div','clip','',g),b=el('button','',x.length>240?x.slice(0,240)+'…':x,c);b.dir='auto';b.onclick=()=>{buzz(8);open_('');paste(x)};const d=el('div','','',c);
    if(cfg.trOn&&!priv&&/\p{L}/u.test(x)){const o=el('button','','',d);o.innerHTML=svg('tr');o.setAttribute('aria-label',T('ترجم'));o.onclick=()=>{buzz(8);rxOpen(x)}}
    const a=(i,l,fn,on)=>{const o=el('button',on?'on':'','',d);o.innerHTML=svg(i);o.setAttribute('aria-label',l);o.onclick=()=>{buzz(8);fn();keepClips();S.put('pins',pins);drawPanel();drawBar()}};
    a('trash',T('حذف'),()=>{if(pinned)pins=pins.filter(y=>y!==x);else clips=clips.filter(y=>y!==x);if(fresh&&fresh.x===x)setFresh(null)});
    a('pin',pinned?T('إلغاء التثبيت'):T('تثبيت'),()=>{if(pinned){pins=pins.filter(y=>y!==x);clips=[x,...clips]}else{clips=clips.filter(y=>y!==x);pins=[x,...pins]}},pinned)})};
  if(pins.length){el('h3','',T('المثبتة'),P);grid(pins,true)}
  if(clips.length){el('h3','',T('الأخيرة'),P);grid(clips,false)}}
function phrPanel(P){const list=S.json('phr',PHR),c=el('div','card','',P);
  if(!list.length)el('div','empty',T('ما عندك عبارات. أضف أول وحدة من التطبيق.'),c);
  list.forEach(x=>{const r=el('div','phc','',c),b=el('button','',x,r),s=el('button','snd','',r);b.dir='auto';b.onclick=()=>{buzz(8);open_('');type(x)};s.innerHTML=svg('send');s.setAttribute('aria-label',T('إرسال مباشر')+': '+x);s.onclick=()=>{buzz(8);open_('');type(x);send()}});
  const b=el('button','li','',c);b.style.color='var(--mut)';b.innerHTML=svg('plus');el('b','',T('إضافة وتعديل العبارات'),b);b.onclick=()=>Android.openApp('phr')}

/* ===== الإعدادات السريعة ===== */
const PRE={P:[['صغير',38],['وسط',46],['كبير',54]],L:[['صغير',28],['وسط',36],['كبير',42]]};
function presets(parent,after){const s=el('div','seg','',parent),d=dims();PRE[isLand()?'L':'P'].forEach(([n,k])=>{const v=clamp(k,d.lo,d.hi),b=el('button',Math.round(clamp(sz().k,d.lo,d.hi))===v?'on':'',T(n),s);b.onclick=()=>{buzz(8);sz().k=v;saveSize();layout();after()}});return s}
/* الإعدادات السريعة: شاشة وحدة بمربعات. الباقي داخل التطبيق («كل الإعدادات») */
function setPanel(P){
  const g=el('div','mg qs','',P);
  const tile=(ic,label,on,fn)=>{const b=el('button','mc'+(on?' act':''),'',g);b.innerHTML=svg(ic);el('span','',T(label),b);if(on!==null)b.setAttribute('aria-pressed',!!on);b.onclick=()=>{buzz(8);fn()};return b};
  const flip=n=>()=>{cfg[n]=!cfg[n];S.set(n,cfg[n]?1:0);drawPanel()};
  tile('abc','الاقتراحات',cfg.sug,flip('sug'));
  tile('sound','الصوت',cfg.snd,flip('snd'));
  tile('vib','الهزاز',cfg.vib,flip('vib'));
  if(SOCIAL.test(app.pkg))tile('game','وضع الألعاب',false,()=>toast(T('هذا التطبيق يعرض العربي صح، ما يحتاج وضع الألعاب'))).classList.add('dim');
  else tile('game','وضع الألعاب',cfg.fix,()=>{const v=cfg.fix=!cfg.fix,a=S.json('apps',{});if(v===app.game)delete a[app.pkg];else a[app.pkg]=v?1:0;S.put('apps',a);if(buf)show();drawPanel();toast(v?T('أكتب له بطريقة الألعاب'):T('أكتب له بشكل عادي'))});
  tile('theme','المظهر',null,()=>open_('theme'));
  tile('size','تعديل الحجم',null,startResize);
  tile('hand','يد واحدة',Math.max(sz().l,sz().r)>=14,()=>{oneHand();drawPanel()});
  tile('gear','كل الإعدادات',null,()=>Android.openApp('kbd'));
  if(cfg.fix&&cfg.rev){const r=el('button','li','',el('div','card lines','',P));el('b','',T('ضبط أسطر اللعبة'),r);r.insertAdjacentHTML('beforeend',svg('tune'));r.onclick=()=>{buzz(8);open_('lines')}}
  const mk=el('div','maker',T('من صنع')+' ',P);el('b','',MN[0],mk)}
/* ترتيب أسطر اللعبة (لو تلخبطت) */
function linesPanel(P){
  const c=el('div','card','',P);
  const row=el('button','li'+(cfg.wrap?' on':''),'',c),x=el('b','',T('رتّب الأسطر الطويلة'),row);el('small','',T('الكلام الطويل ينقرا من فوق لتحت'),x);el('span','tog','',row);
  row.setAttribute('role','switch');row.setAttribute('aria-checked',cfg.wrap);row.onclick=()=>{buzz(20);cfg.wrap=!cfg.wrap;S.set('wrap',cfg.wrap?1:0);if(buf)show();drawPanel()};
  if(!cfg.wrap)return;
  const w=el('label','li','',c);el('b','',T('طول السطر'),w);const r=el('input','','',w);r.type='range';const wd=noBr()&&wide;r.min=wd?24:12;r.max=wd?80:40;r.value=wN();const m=el('small','',T('{n} حرف',{n:wN()}),w);
  r.oninput=()=>{if(wd){const a=S.json('wn',{});a[app.pkg]=+r.value;S.put('wn',a)}else{cfg.wrapN=+r.value;S.set('wrapN',cfg.wrapN)}m.textContent=T('{n} حرف',{n:+r.value});if(buf)show()};
  const g=el('div','seg','',c);[['n','طريقة 1'],['u','طريقة 2'],['s','بدون سطر جديد']].forEach(([v,n])=>{const b=el('button',cfg.brk===v?'on':'',T(n),g);b.onclick=()=>{buzz(8);cfg.brk=v;S.set('brk',v);if(buf)show();drawPanel()}});
  el('p','empty',T('إذا الأسطر تلخبطت غيّر طول السطر، أو جرّب الطريقة الثانية'),c)}
function themePanel(P){
  const g=el('div','ths','',P);g.style.paddingTop='4px';
  const set=c=>{cfg.theme=c;S.put('theme',c);paint()};
  TH.forEach(([n,c])=>{const b=el('button','th'+(JSON.stringify(cfg.theme)===JSON.stringify(c)?' on':''),'',g);b.style.background=c[5]||c[0];b.setAttribute('aria-label',T(n));for(let i=0;i<12;i++)el('span','','',b).style.background=i===11?c[4]:i>7?c[2]:c[1];b.onclick=()=>{buzz(8);const t=$('panel').scrollTop;set(c);drawPanel();$('panel').scrollTop=t}});
  el('h3','',T('لون خاص'),P);const c=el('div','card','',P),l=el('label','li','',c),r=el('input','','',l);r.type='range';r.max=360;r.value=S.get('hue',350);r.setAttribute('aria-label',T('لون خاص'));r.style.cssText='flex:1;height:28px;appearance:none;-webkit-appearance:none;border-radius:10px;background:linear-gradient(90deg,red,#ff0,#0f0,#0ff,#00f,#f0f,red)';
  r.oninput=()=>{const h=r.value;S.set('hue',h);set([`hsl(${h}, 50%, 7%)`,`hsl(${h}, 38%, 28%)`,`hsl(${h}, 42%, 16%)`,'#fff',`hsl(${h}, 80%, 52%)`]);g.querySelectorAll('.on').forEach(x=>x.classList.remove('on'))};
  el('h3','',T('الإضاءة'),P);{const s=el('div','seg','',P);s.style.flexWrap='wrap';FX.forEach(([v,n])=>{const b=el('button',cfg.fx===v?'on':'',T(n),s);b.style.cssText='flex:1 0 30%';b.onclick=()=>{buzz(8);cfg.fx=v;S.set('fx',v);paint();const t=$('panel').scrollTop;drawPanel();$('panel').scrollTop=t}});if(soft)el('p','empty',T('الإضاءة طافية لأن كرت الشاشة في جوالك ما يتحملها مع الألعاب'),P);else if(cfg.lite)el('p','empty',T('الإضاءة طافية لأن وضع الجوال الضعيف شغّال'),P)}
  if(S.get('bgimg','')){const d=el('div','card','',P);d.style.marginTop='8px';const b=el('button','li','',d);el('b','',T('إزالة صورة الخلفية'),b);b.insertAdjacentHTML('beforeend',svg('trash'));b.onclick=()=>{S.del('bgimg');paint();drawPanel()}}}

/*EMOJI*/
/*TOOLS*/
/* ===== تغيير الحجم بالسحب ===== */
function startResize(){if(panel)open_('');resizing=true;layout();drawResize()}
function endResize(){resizing=false;$('rz').hidden=true;saveSize();layout();draw()}
function drawResize(){const R=$('rz');R.hidden=false;R.textContent='';const f=el('div','fr','',R),d=dims(),n=el('div','num','',f);
  const num=()=>{const s=sz();n.textContent=T('الارتفاع {h}٪، العرض {w}٪',{h:Math.round(clamp(s.k,d.lo,d.hi)/(d.land?36:46)*100),w:Math.round(100-s.l-s.r)})};num();
  presets(f,drawResize);
  const a=el('div','act','',f),b=(i,t,fn,c)=>{const o=el('button',c||'','',a);o.innerHTML=svg(i);el('span','',T(t),o);o.onclick=()=>{buzz(8);fn()}};
  b('reset','الأصلي',()=>{Object.assign(sz(),d.land?{k:36,l:4,r:4}:{k:46,l:0,r:0});layout();drawResize()});b('done','تم',endResize,'ok');
  const drag=(c,label,fn)=>{const h=el('div','hd '+c,'',f);h.setAttribute('aria-label',T(label));let o=null;
    h.onpointerdown=e=>{e.preventDefault();buzz(10);h.setPointerCapture(e.pointerId);o={x:e.clientX,y:e.clientY,s:{...sz()}};o.s.k=clamp(o.s.k,d.lo,d.hi)};
    h.onpointermove=e=>{if(!o)return;fn(o.s,e.clientX-o.x,e.clientY-o.y);layout();num()};
    h.onpointerup=h.onpointercancel=()=>{if(o){o=null;saveSize();drawResize()}}};
  const W=()=>$('kb').offsetWidth,snap=v=>v<1.5?0:Math.round(v*10)/10;
  drag('t','اسحب لتغيير الارتفاع',(s,x,y)=>{sz().k=Math.round(clamp(s.k-y/d.R,d.lo,d.hi)*2)/2});
  drag('l','اسحب الحافة اليسار',(s,x)=>{sz().l=snap(clamp(s.l+x/W()*100,0,45-s.r))});
  drag('r','اسحب الحافة اليمين',(s,x)=>{sz().r=snap(clamp(s.r-x/W()*100,0,45-s.l))})}
function oneHand(){const s=sz(),on=Math.max(s.l,s.r)>=14,b=isLand()?4:0;Object.assign(s,on?{l:b,r:b}:{l:isLand()?40:22,r:0});saveSize();layout();drawBar()}
function swapHand(){const s=sz();[s.l,s.r]=[s.r,s.l];saveSize();layout();drawBar()}

/* ===== الربط مع أندرويد ===== */
const ACTS={2:'next',3:'search',4:'send',5:'next',6:'done',7:'prev'};
const latin=()=>L[lastLetters]&&!CASELESS[lastLetters]&&!/^(ru|uk)$/.test(lastLetters)?lastLetters:cfg.langs.find(x=>!CASELESS[x]&&!/^(ru|uk)$/.test(x))||'en';
function startPage(){const s=S.get('lastLang','ar');lastLetters=order().includes(s)?s:order()[0];
  if(kind==='num'||kind==='phone')return 'np';if(kind==='email'||kind==='url'||priv&&kind!=='num')return lastLetters=latin();return lastLetters}
function onOpen(o){ /* ينادى كل ما ينفتح الكيبورد أو تدور الشاشة، بدون إعادة تحميل */
  o=o||{};
  const was=app.pkg+'|'+kind+'|'+priv,look0=[act,raw,canImg,soft,scr.w,scr.h].join();
  if(o.w>0&&o.h>0)scr={w:o.w,h:o.h};
  soft=!!o.soft;
  if(o.pkg!==undefined)app={pkg:o.pkg,name:o.name||'',game:!!o.game};
  if(!o.keep){act=ACTS[o.act]||'enter';priv=!!o.priv;kind=o.kind||'';raw=!!o.raw;canImg=!!o.img;one=!!o.one;sig=o.sg||'';if(!o.re)wide=own(S.json('wide',{}),wKey())===1}
  /* التطبيق أعاد تشغيل الخانة وأنت تكتب وما تغيّر شكلها: ما نعيد رسم الكيبورد، حتى ما يتهنج ولا تضيع ضغطتك */
  if(o.re&&!o.keep&&was===app.pkg+'|'+kind+'|'+priv&&look0===[act,raw,canImg,soft,scr.w,scr.h].join()&&!resizing&&!root.classList.contains('off')){
    toolsReset(true);loadCfg();buf='';ctx='';stale=0;autoSp=false;bar='auto';undo=null;wiped='';drawTr();later();return}
  root.classList.remove('off');
  if(resizing){resizing=false;$('rz').hidden=true}
  stopAll();closeVar();endDrag();
  loadCfg();lastTotal=0;
  if(!o.keep){
    toolsReset(o.re&&was===app.pkg+'|'+kind+'|'+priv);
    buf='';ctx='';stale=0;autoSp=false;bar='auto';undo=null;wiped='';
    if(!(o.re&&was===app.pkg+'|'+kind+'|'+priv)){panel='';find=false;shift=0;capped=false;page=startPage();$('panel').hidden=true;$('res').hidden=true;$('k').hidden=false}
    clips=S.json('clips',[]);pins=S.json('pins',[]);
    if(!saveT){U=S.json('user',{});B=S.json('pairs',{});ST=S.json('stats',{t:0,s:0,d:{}})}
    setTimeout(()=>{const f=fresh;pullClip();pullShot();if(fresh!==f)later();if(cfg.snd)sound()},0)
  }else if((page==='ar'||L[page])&&!order().includes(page)&&kind===''&&!priv)page=lastLetters=order()[0];
  layout();draw();if(panel)drawPanel();dict(curLang());if(!o.keep){sign();toolsBack()}else drawTr()}
/* رجع من المعرض ومعه صورة: نترجمها على طول */
/* النص اللي قبل المؤشر، يوصل بعد الفتح بلحظة */
function onAround(b){if(cfg.fix||buf||raw||tm)return;ctx=b.slice(-2000);later()}
/* التطبيق أعاد تشغيل نفس الخانة: نشوف هل اللي كتبناه لسه موجود */
function onRestart(b){
  if(tm){if(tm.shown){const n=tail(b,tm.shown);if(n>=0)tm.stale=n;else if(!b)trClear();else tm.shown=''}return}
  if(!buf){if(!cfg.fix)ctx=b.slice(-2000);else if(!b)ctx='';stale=0;later();return}
  const s=convert(buf);
  if(!b)return clearLine();
  const n=tail(b,s);
  if(n>=0){stale=n;if(!cfg.fix)ctx=b.slice(0,-n).slice(-2000)}else{buf='';ctx=cfg.fix?'':b.slice(-2000);stale=0}
  later()}
/* الخانة فضت من برا (أرسلت الرسالة من زر اللعبة) */
function onCleared(){if(tm){if(tm.shown)trClear();return}if(buf||ctx)clearLine()}
/* توقيع الصانع: يطلع على زر المسافة أول مرة ينفتح الكيبورد كل يوم */
let signT=0;
function sign(){const d=dayKey();if(S.get('sign','')===d)return;S.set('sign',d);signT=Date.now()+2600;paintSign();setTimeout(()=>{signT=0;const k=keys.find(x=>x.cls==='space');if(k)k.el.textContent=k.label},2600)}
function paintSign(){const k=keys.find(x=>x.cls==='space');if(!k||Date.now()>signT)return;k.el.textContent='';const g=el('span','sig',T('من صنع')+' ',k.el);el('b','',MN[0],g)}
function onHide(){sentBy();stopAll();toolsHide();saveUser(true);buf='';ctx='';stale=0;if(resizing)endResize();if(ac&&ac.state==='running')ac.suspend();root.classList.add('off')}
addEventListener('blur',stopAll);addEventListener('resize',()=>{rects=null});
function redraw(){loadCfg();if(tm&&!cfg.trOn)trClose();if(mc&&!cfg.micOn)micStop();layout();if(!panel)draw();else drawBar();drawTr()}
let stT=0;addEventListener('storage',e=>{if(/^(user|pairs|stats|clips|pins|fresh|last|rec|ec_|acct|sign|lastLang|shotSeen)/.test(e.key||''))return;
  if(e.key==='ui'&&own(UIS,e.newValue||'')){UI=e.newValue;setDir();if(UI!=='ar'){script('l/'+UI+'.js',redraw);return}}
  clearTimeout(stT);stT=setTimeout(redraw,PV?20:120)});
function setDir(){root.lang=UI;root.dir=UIS[UI][1]}
setDir();initTouch();
{const s=$('side'),a=el('button','','',s),b=el('button','','',s);a.innerHTML=svg('swap');a.setAttribute('aria-label',T('نقل للجهة الثانية'));tap(a,swapHand);b.innerHTML=svg('full');b.setAttribute('aria-label',T('عرض كامل'));tap(b,oneHand)}
if(PV)addEventListener('message',e=>{const d=e.data||{};if('look' in d)look=d.look;if(d.w)scr={w:d.w,h:d.h};redraw()});
onOpen({w:PV?scr.w:screen.width,h:PV?scr.h:screen.height,keep:PV?0:1});
