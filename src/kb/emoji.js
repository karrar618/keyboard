/* ===== الإيموجي والوجوه والرموز والزخرفة ===== */
let find=false,fq='',emoTab='emo',EMOJI=null,IDX=null,tones=S.json('tones',{})||{},varOn=null;
const CATS=['clock','emoji','people','paw','food','ball','car','bulb','heart','flag'],CNAME=['الأخيرة','وجوه ومشاعر','ناس وحركات','حيوانات وطبيعة','أكل وشرب','رياضة وألعاب','سفر وأماكن','أغراض','رموز','أعلام'];
const POPQ='😂❤️🤣👍😭🙏😘🥰😍😊🎉😁💕🥺😅🔥☺️🤦♥️🤷🙄😆🤗😉🎂🤔👏🙂😳🥳😎👌💜😔💪✨💖👀😋😏😢👉💗😩💯🌹💞🎈💙😃😡💐😜🙈🤞😄🤤🙌🤪❣️😀💋💀👇💔😌💓🤩🙃😬😱😴🤭😐🌞😒😇🌸😈🎶✌️🎊🥵😞💚☀️🖤💰😚👑🎁💥🙋☹️😑🥴👈💩✅👋🤮😤🤢🌟❗😥🌈💛😝😫😲‼️🔴🌻🤯💃👊🤬🏃😕👁️⚡☕🍀💦⭐🦋🤨🌺😹🤘🌷💝💤🤝🐰😓💘😟😣🧐😠🤠😻🌙😛🤙🙊🐈🐕🐺🦁🚗✈️🏠⚽🏆🎮📸🎵💻📱';
let POPR=null;
const POPE='😂 ❤️ 🔥 😍 😭 🙏 👍 🤣 😊 💀 😎 🥹 🤝 💪 👀 ✨'.split(' ');
/* أي إصدارات الإيموجي موجودة في هذا الجوال؟ حتى ما يطلع مربع فاضي */
function emoBad(v){
  const k=(navigator.userAgent.match(/Android [\d.]+|Chrome\/\d+/g)||[]).join(),c=S.json('ec_v',null);if(c&&c.k===k)return new Set(c.b);
  const cv=document.createElement('canvas');cv.width=cv.height=26;const x=cv.getContext('2d');x.textBaseline='top';x.font='18px sans-serif';
  const px=(s,c)=>{x.clearRect(0,0,26,26);x.fillStyle=c;x.fillText(s,0,2);return x.getImageData(0,0,26,26).data.join()},w=x.measureText('😀').width;
  const ok=s=>{if(x.measureText(s).width>w*1.35)return false;const a=px(s,'#000');return /[1-9]/.test(a)&&a===px(s,'#f00')};
  const b=ok('😀')?Object.keys(v).filter(n=>!ok(v[n].split(' ')[0])):[];S.put('ec_v',{k,b});return new Set(b)}
function loadEmo(cb){if(EMOJI)return cb();script('e/emoji.js',()=>{const E=window.EMO;if(!E)return;const bad=new Set();for(const n of emoBad(E.v))E.v[n].split(' ').forEach(e=>bad.add(e));
  const x={};for(const k in E.x)x[k]=E.x[k].split(' ').filter(e=>!bad.has(e));
  EMOJI={all:E.g.map(s=>s.split(' ')),t:new Set(E.t.split(' ')),x,bad};EMOJI.g=EMOJI.all.map(l=>l.filter(e=>!bad.has(e)));cb()})}
const recent=e=>S.put('rec',[e,...S.json('rec',[]).filter(y=>y!==e)].slice(0,32));
function pickE(e){buzz(8);if(find){const f=find;find=false;type(e);find=f}else type(e);recent(e)}
/* اللون يدخل بعد أول رمز مباشرة */
const toned=(e,n)=>{const c=[...e],r=c.slice(1);if(r[0]==='\uFE0F')r.shift();return c[0]+String.fromCodePoint(0x1F3FA+n)+r.join('')};
const variants=e=>{const v=EMOJI.x[e]||[],b=[e,...v].slice(0,v.length>3?26:3);return EMOJI.t.has(e)?b.map(q=>[q,...(EMOJI.t.has(q)?[1,2,3,4,5].map(n=>toned(q,n)):[])]):v.length?[b]:null};
function closeVar(){if(varOn){varOn.remove();varOn=null}}
function openVar(a,base){const v=variants(base);if(!v)return;buzz(35);closeVar();const p=varOn=el('div','v','',$('kb'));p.id='pop';const n=v[0].length>6?7:Math.max(...v.map(r=>r.length));p.style.gridTemplateColumns=`repeat(${n},42px)`;
  v.flat().forEach(q=>{const b=el('button','',q,p);b.onclick=()=>{closeVar();if(q===base)delete tones[base];else tones[base]=q;S.put('tones',tones);if(a.isConnected)a.textContent=q;pickE(q)}});
  const r=a.getBoundingClientRect(),w=p.offsetWidth,h=p.offsetHeight,top=$('kb').getBoundingClientRect().top;p.style.left=clamp(r.left+r.width/2-w/2,2,Math.max(2,innerWidth-w-2))+'px';p.style.top=clamp(r.top-h-6,top+2,innerHeight-h-2)+'px'}
addEventListener('pointerdown',e=>{if(varOn&&!varOn.contains(e.target)){e.preventDefault();e.stopPropagation();closeVar()}},true);
/* ضغطة = يكتب، ضغطة مطوّلة = الألوان والأشكال */
function emoTouch(g){let h=null;const off=()=>{if(h){clearTimeout(h.t);h.a.classList.remove('hit');h=null}};
  g.onpointerdown=e=>{const a=e.target.closest('a');if(!a||!a.dataset.e)return;off();h={a,x:e.clientX,y:e.clientY,t:setTimeout(()=>{const b=h&&h.a;off();if(b)openVar(b,b.dataset.e)},340)};a.classList.add('hit')};
  g.onpointermove=e=>{if(h&&Math.hypot(e.clientX-h.x,e.clientY-h.y)>10)off()};g.onpointercancel=g.onpointerleave=off;g.addEventListener('scroll',off,{passive:true});
  g.onpointerup=()=>{if(!h)return;const a=h.a;off();pickE(a.textContent)};g.oncontextmenu=e=>e.preventDefault()}
const cellE=e=>`<a data-e="${e}"${EMOJI.t.has(e)||EMOJI.x[e]&&EMOJI.x[e].length?' class="v"':''}>${tones[e]||e}</a>`;
function emojiPanel(P){
  const w=el('div','emo','',P);
  ({emo:emoTabE,face:emoTabF,sym:emoTabS,deco:emoTabD})[emoTab](w);
  const d=el('div','ebot','',w),abc=el('button','key fn',lastLetters==='ar'||CASELESS[lastLetters]?'أ ب ت':'abc',d);abc.onclick=()=>{buzz(8);open_('')};
  const t=el('div','tabs','',d);t.setAttribute('role','tablist');[['emo','إيموجي'],['face','وجوه'],['sym','رموز'],['deco','زخرفة']].forEach(([k,n])=>{const b=el('button',emoTab===k?'on':'',T(n),t);b.setAttribute('role','tab');b.setAttribute('aria-selected',emoTab===k);b.onclick=()=>{buzz(8);emoTab=k;drawPanel();drawBar()}});
  const x=el('button','key fn','',d);x.innerHTML=svg('del');x.setAttribute('aria-label',T('حذف'));let a,r;const stop=()=>{clearTimeout(a);clearInterval(r)};x.onpointerdown=e=>{e.preventDefault();stop();buzz(16);back();a=setTimeout(()=>r=setInterval(()=>{if(!x.isConnected||document.hidden)return stop();back()},70),380)};x.onpointerup=x.onpointerleave=x.onpointercancel=stop}
function emoTabE(w){
  const c=el('div','cats','',w),g=el('div','eg','',w);
  loadEmo(()=>{if(!g.isConnected)return;
    const cols=Math.max(6,Math.floor((g.clientWidth||scr.w-8)/43));g.style.setProperty('--ec',cols);
    const rec=S.json('rec',[]).filter(e=>!EMOJI.bad.has(e)),lists=[[...rec,...POPE.filter(e=>!rec.includes(e)&&!EMOJI.bad.has(e))].slice(0,cols*(isLand()?2:3)),...EMOJI.g],secs=[],btns=[];
    const io=new IntersectionObserver(l=>l.forEach(x=>{if(!x.isIntersecting||x.target._f)return;x.target._f=1;x.target.insertAdjacentHTML('beforeend',lists[x.target._i].map(cellE).join(''))}),{root:g,rootMargin:'320px 0px'});
    lists.forEach((l,i)=>{const s=el('section','','',g);s._i=i;s.style.minHeight=22+Math.ceil(l.length/cols)*44+'px';el('h4','',T(CNAME[i]),s);secs.push(s);
      const b=el('button',i?'':'on','',c);b.innerHTML=svg(CATS[i]);b.setAttribute('aria-label',T(CNAME[i]));btns.push(b);b.onclick=()=>{buzz(8);g.scrollTop=s.offsetTop;mark_(i)};io.observe(s)});
    let cur=0;const mark_=i=>{if(i===cur)return;btns[cur].classList.remove('on');btns[i].classList.add('on');cur=i};
    let q=0;g.addEventListener('scroll',()=>{if(q)return;q=requestAnimationFrame(()=>{q=0;const y=g.scrollTop+30;let i=secs.length-1;while(i&&secs[i].offsetTop>y)i--;if(g.scrollTop+g.clientHeight>=g.scrollHeight-2)i=secs.length-1;mark_(i)})},{passive:true});
    emoTouch(g)})}
/* خطوط الألعاب ما فيها إلا الحروف والأرقام والعلامات العادية، وغيرها يطلع مربعات: فهذي كلها من أزرار الكيبورد العادي */
const GFACES=[['ضحك وفرح','^_^|(^_^)|^o^|(^o^)/|:)|:D|=D|xD|XD|:P|;)|(n_n)|\\(^o^)/|(*^_^*)'],['حب','<3|<3 <3 <3|(^3^)|:*|(*_*)|*_*|</3'],['حماس وقتال','(>_<)|>:)|>:D|B)|(-_-)|o_O|O_O|(o_o)|!!!|GG|EZ|d(^_^)b|(9_9)|9(>_<)9'],['زعل وتعب','T_T|(T_T)|;_;|(;_;)|:(|:\'(|>_<|-_-|(-_-) zZz|u_u|(x_x)|x_x|._.'],['حيوانات','=^_^=|(=^.^=)|<*))><|(o.o)|(\")_(\")|@(^_^)@|~(^._.)']];
const GSYMS=[['للأسماء واللعب','xX Xx -= =- << >> >>> <<< [ ] { } | || ~ ~~ * ** *** # ## @ $ $$ % & + ++ = == ^ _ __ !! ?! ... -- /// \\\\ :: <3'],['أسهم','-> <- => <= --> <-- ==> <== >> << ^ v'],['حساب','+ - * / = % < > ( ) 1/2 1/4 x2 x3 10/10 100%'],['ممكن تشتغل بأغلب الألعاب','« » ° ± × ÷ • © ® € £ ½']];
/* more = الأشكال الثانية: تطلع بالتطبيقات، وبالألعاب ورا زر لأنها غالباً مربعات */
let emoAll=false;
function gSets(f,safe,rest,put){const g=app.game;
  const add=l=>l.forEach(([n,s])=>{el('h4','',T(n),f);put(s)});
  if(!g){add(rest);el('h4','',T('تشتغل داخل الألعاب'),f);add(safe);return}
  add(safe);if(emoAll)return add(rest);
  const b=el('button','oth',T('أشكال ثانية (أغلب الألعاب تطلعها مربعات)'),f);b.onclick=()=>{buzz(8);b.remove();emoAll=true;add(rest)}}
const FACES=[['فرح','ヽ(^o^)丿|(＾▽＾)|(≧▽≦)|٩(◕‿◕)۶|(o^▽^o)|(✿◠‿◠)|(¬‿¬)|(◕‿◕)|ʘ‿ʘ|(ﾉ◕ヮ◕)ﾉ*:･ﾟ✧'],['حب','(♥‿♥)|(◍•ᴗ•◍)❤|(づ￣ ³￣)づ|♡(˃͈ દ ˂͈ ༶ )|(｡♥‿♥｡)|( ˘ ³˘)♥'],['حماس وقتال','(ง •̀_•́)ง|ᕦ(ò_óˇ)ᕤ|(⌐■_■)|(•_•)|(ಠ_ಠ)|╰(‵□′)╯|(ノಠ益ಠ)ノ|(╯°□°)╯︵ ┻━┻|┬─┬ノ( º _ ºノ)|▄︻デ══━一'],['زعل وتعب','(╥﹏╥)|(ಥ﹏ಥ)|(T_T)|(｡•́︿•̀｡)|(×_×)|(-_-) zzz|(；一_一)|¯\\_(ツ)_/¯'],['حيوانات','ʕ•ᴥ•ʔ|(=^･ω･^=)|(•ㅅ•)|ʕ￫ᴥ￩ʔ|૮₍ ˃ ⤙ ˂ ₎ა|(◕ᴥ◕)|<º)))><']];
const press=(b,fn)=>{b.onclick=()=>{buzz(8);fn()};return b};
function emoTabF(w){const g=el('div','eg','',w),f=el('div','fc','',g);f.style.padding='0 6px';gSets(f,GFACES,FACES,s=>s.split('|').forEach(x=>{const b=el('button','',x,f);b.dir='ltr';press(b,()=>type(x))}))}
const SYMS=[['للأسماء','꧁ ꧂ ༒ ☬ ツ 亗 ღ 彡 〆 ϟ ψ メ 々 ♛ ♕ ♔ ♚ ☠ ⚔ ⚡ ✞ ࿐ ᭄ ༺ ༻ 『 』 【 】 「 」 《 》 ⟪ ⟫ ◥ ◤ ◢ ◣ ▓ ▒ ░ ﹏ ෴ ×͜×'],['نجوم وقلوب','★ ☆ ✦ ✧ ✪ ✯ ✰ ✿ ❀ ❁ ❖ ♡ ♥ ❥ ❣ ☾ ☽ ☼ ❄ ♪ ♫'],['أسهم','← → ↑ ↓ ➜ ➤ ➥ ↩ ↪ ⇄ ⇅ ⟳ » «'],['أشكال','● ○ ■ □ ▪ ▫ ▲ ▼ ◆ ◇ ◉ ◎ ✔ ✖ ✘ ☑ ∞ • ° ┃ ━ ═ ║'],['حساب وعملات','± × ÷ ≈ ≠ ≤ ≥ √ π Ω µ ½ ¼ ¾ ‰ € £ ¥ ₺ ₽ ₹ ₿ © ® ™']];
function emoTabS(w){const g=el('div','eg','',w),f=el('div','sy','',g);f.style.padding='0 6px';
  const b=el('button','',T('اسم فاضي: اضغط هنا ينكتب حرف مخفي'),f);b.style.cssText='grid-column:1/-1;font:14px/1.5 "ST Sans",sans-serif;background:var(--hi16);margin-top:4px';press(b,()=>{type('\u3164');toast(T('انكتب حرف مخفي، ما يبان بس محسوب'))});
  gSets(f,GSYMS,SYMS,s=>s.split(' ').forEach(x=>{const b=el('button',x.length>2?'sm':'',x,f);b.dir='ltr';press(b,()=>type(x))}))}
/* الزخرفة تشتغل على آخر سطر كتبته */
const lineNow=()=>{const l=full().split('\n').pop();return [...l].length<=40?l:buf};
function emoTabD(w){const g=el('div','eg','',w),f=el('div','fc dc','',g),s=lineNow();f.style.padding='0 6px';
  if(!s.trim()||raw){el('div','empty',T('اكتب اسمك أول، وبعدها افتح الزخرفة وتلقاه هنا بأشكال كثيرة'),g);return}
  el('h4','',T('اضغط على شكل ويتبدل مكان اللي كتبته'),f);
  const safe=decoSafe(s),fancy=decorate(s).filter(x=>!safe.includes(x));
  const put=l=>l.forEach(x=>{const b=el('button','',x,f);b.dir='auto';press(b,()=>{const old=lineNow(),inBuf=buf.length>=old.length;
    if(inBuf){buf=buf.slice(0,buf.length-old.length)+x;stale=0;autoSp=false;Android.compose(convert(buf))}else{const n=old.length-buf.length;ctx=ctx.slice(0,-n);buf=x;Android.recompose(n,x)}
    open_('');later()})});
  if(!app.game){put(fancy);el('h4','',T('تشتغل داخل الألعاب'),f);put(safe)}
  else{put(safe);if(emoAll)put(fancy);else{const b=el('button','oth',T('أشكال ثانية (أغلب الألعاب تطلعها مربعات)'),f);b.onclick=()=>{buzz(8);b.remove();emoAll=true;put(fancy)}}}}
function emojiBar(B){ib('go',T('رجوع'),()=>open_(''),'tg');
  if(emoTab!=='emo'){el('div','ti',T({face:'وجوه نصية',sym:'رموز للألعاب',deco:'زخرفة الأسماء'}[emoTab]),B);el('div','tg','',B).style.flex='0 0 42px';return}
  const b=el('button','fq','',B);b.innerHTML=svg('search');el('span','',T('ابحث: ضحك، قلب، نار…'),b);tap(b,openFind)}
/* البحث */
function openFind(){loadEmo(()=>script_words(()=>{closeVar();panel='';find=true;fq='';$('panel').hidden=true;$('k').hidden=false;$('res').hidden=false;layout();draw();drawFind()}))}
function script_words(cb){if(IDX)return cb();script('e/words.js',()=>{const K=window.EMK||{},all=EMOJI.all.flat(),p=['ar','en','tr'].map(l=>(K[l]||'').split('|'));IDX=all.map((e,i)=>({e,s:' '+p.map(a=>a[i]||'').join(' ')+' '})).filter(x=>!EMOJI.bad.has(x.e));window.EMK=null;cb()})}
function closeFind(){find=false;fq='';$('res').hidden=true;layout();draw()}
function lookup(q){POPR=POPR||new Map(graphemes(POPQ).map((e,i)=>[e,i]));const t=norm(q).trim().split(/\s+/).filter(Boolean);if(!t.length)return [];const out=[];let top=wordEmojiAny(q.trim());if(EMOJI.bad.has(top))top='';if(top)out.push([99,-1,top]);
  IDX.forEach((x,i)=>{let s=POPR.has(x.e)?1.4-POPR.get(x.e)/250:0;for(const w of t){const v=x.s.includes(' '+w+' ')?3:x.s.includes(' '+w)?2:w.length>2&&x.s.includes(w)?1:0;if(!v)return;s+=v}if(x.e!==top)out.push([s,i,x.e])});
  return out.sort((a,b)=>b[0]-a[0]||a[1]-b[1]).slice(0,60).map(x=>x[2])}
function wordEmojiAny(w){const f=cfg.fix,g=app.game,e=cfg.emo;cfg.fix=app.game=false;cfg.emo=true;const r=wordEmoji(w);cfg.fix=f;app.game=g;cfg.emo=e;return r}
function drawFind(){const R=$('res');R.textContent='';R.scrollLeft=0;const l=fq.trim()?lookup(fq):[...new Set([...S.json('rec',[]),...POPE])].filter(e=>!EMOJI.bad.has(e)).slice(0,24);
  if(!l.length){el('p','',T('ما لقيت إيموجي بهذا الاسم'),R);return}
  l.forEach(e=>{const v=tones[e]||e,b=el('button','',v,R);b.onclick=()=>pickE(v)})}
function findBar(B){ib('go',T('رجوع'),()=>{closeFind();emoTab='emo';open_('emoji')},'tg');const b=el('div','fq','',B);b.innerHTML=svg('search');if(fq)el('b','',fq,b);el('u','','',b);if(!fq)el('span','',T('ابحث: ضحك، قلب، نار…'),b);
  ib('x',T('مسح'),()=>{if(fq){fq='';drawFind();drawBar()}else closeFind()},'tg')}
