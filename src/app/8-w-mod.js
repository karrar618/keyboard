/* ===== أدمن الشات: يرحّب بالجديد، ويسكّت السب والتكرار، والمالك يتحكم ===== */
const MUTE_MIN=10;
const norm=s=>String(s).toLowerCase().replace(/[\u064B-\u065F\u0670\u0640\u200c-\u200f]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه').replace(/(.)\1{2,}/g,'$1').replace(/[^\u0621-\u064aa-z0-9پچڤگ]+/g,' ').trim();
const BADW=new Set('كسمك كسختك شرموط شرموطه شراميط قحبه كحبه قحاب عرص معرص منيوك منيك متناك نيك انيك انيكك ينيك ديوث خول زب زبي طيز طيزك fuck fucking bitch motherfucker'.split(' ').map(norm));
const BADP=['كس امك','كس اختك','كس ام','ابن الكلب','ابن كلب','بن الكلب','ابن القحبه','ابن الشرموطه','يا كلب','يا حمار','يا حيوان','يا خنزير','يا زباله','يلعن ابوك','يلعن امك','يلعن دينك','يلعن ربك','انعل ابوك'].map(norm);
function badWord(t){const s=norm(t);if(!s)return false;return s.split(' ').some(w=>BADW.has(w)||BADW.has(w.replace(/^(و|يا|ال)/,'')))||BADP.some(p=>(' '+s+' ').includes(' '+p+' '))}
let HIST=[];
function spamHit(t){const now_=Date.now(),s=norm(t)||String(t);HIST=HIST.filter(x=>now_-x[0]<6e4);HIST.push([now_,s]);return HIST.filter(x=>x[1]===s).length>=4||HIST.filter(x=>now_-x[0]<2e4).length>=8}

let MUTED=null; /* إسكاتي أنا: {till,why} */
const mutedLeft=()=>MUTED&&MUTED.till>srvNow()?MUTED.till-srvNow():0;
async function loadMuted(){if(!ME||isOwner())return MUTED=null;MUTED=await db('GET','/mu/'+ME.uid).catch(()=>MUTED)||null;return MUTED}
const leftTxt=ms=>{const s=Math.ceil(ms/1000),d=Math.floor(s/86400),hh=Math.floor(s%86400/3600),mm=Math.floor(s%3600/60),p=n=>String(n).padStart(2,'0');return (d?T('{n} يوم',{n:d})+' ':'')+(hh?hh+':'+p(mm):mm)+':'+p(s%60)};
const whyTxt=w=>w==='sab'?T('السبب: كلام سيئ'):w==='spam'?T('السبب: تكرار وإزعاج'):T('السبب: قرار المطوّر');
/* يشيك على الرسالة قبل ما تنرسل */
async function guard(text,isText,sig){if(isOwner())return;
  const why=isText&&badWord(text)?'sab':spamHit(sig||text)?'spam':null;if(!why)return;
  const till=srvNow()+MUTE_MIN*6e4,rec={till,why,t:NOWTS,x:cut(text,200),n:cut(ME.n||ME.u,24)};
  try{await db('PUT','/mu/'+ME.uid,rec)}catch(e){if(denied(e))return;throw e}
  MUTED={...rec,t:srvNow()};HIST=[];tellOwner(why,text).catch(()=>{});throw err(why==='sab'?'MSAB':'MSPAM')}
/* رسالة تلقائية تطلع بصندوق المالك */
async function tellOwner(why,text){const u=ME.uid,x=cut('🔇 رسالة تلقائية من أدمن الشات: انكتم '+MUTE_MIN+' دقايق ('+(why==='sab'?'سب':'تكرار')+'): «'+text+'»',500),k=mid();
  await db('PATCH','/',{['m/'+u+'/'+k]:{f:'u',x,t:NOWTS},['i/'+u+'/l']:cut(x,100),['i/'+u+'/lf']:'u',['i/'+u+'/t']:NOWTS,['i/'+u+'/su']:NOWTS,['i/'+u+'/v']:'SwiftType 3.1',['i/'+u+'/s']:0})}
function mutedBar(redo){const t=h('b',{dir:'ltr'},leftTxt(mutedLeft())),el=h('div.mbar',h('p',ic('mute'),h('span',T('أنت ممنوع من الكلام'),' ',t),h('small',whyTxt(MUTED.why))),btn(T('راسل المطوّر واعتذر'),()=>open_('talk'),'s','talk'));
  const iv=setInterval(()=>{if(!el.isConnected)return clearInterval(iv);if(!mutedLeft()){clearInterval(iv);redo()}else t.textContent=leftTxt(mutedLeft())},1000);return el}

/* ترحيب بالعضو الجديد، مرة وحدة */
let hiBusy=false;
async function welcome(){if(hiBusy||!ME||!ME.pub||isOwner()||S.get('hi_'+ME.uid,'')||!ME.j||srvNow()-ME.j>3*864e5||mutedLeft())return;hiBusy=true;
  try{const k=mid();await db('PATCH','/',{['g/'+k]:{u:ME.uid,n:ME.n||ME.u,x:'انضم للشات، صلّوا على النبي ﷺ',k:'hi',v:ME.pubv||0,t:NOWTS},['gl/'+ME.uid]:NOWTS,['gk/'+ME.uid]:k,['hi/'+ME.uid]:k});S.put('hi_'+ME.uid,'1')}
  catch(e){if(denied(e)&&await db('GET','/hi/'+ME.uid).catch(()=>null))S.put('hi_'+ME.uid,'1')}finally{hiBusy=false}}
const sysMsg=x=>[h('b',ic('shield'),T('أدمن الشات')),h('span',{dir:'auto'},T('أهلاً {n} بالشات! صلّوا على النبي ﷺ',{n:x.n})),h('small',T('احترموا بعض، والسب والتكرار ممنوع'))];

/* المالك: يسكّت أي شخص بالمدة اللي يبيها */
function silence(u,n,done){const f=field({t:T('أو اكتب عدد الدقايق'),ph:'30'});f.i.inputMode='numeric';
  const go_=async m=>{if(!(m>0))return toast(T('اكتب عدد صحيح'));m=Math.min(m,525600);try{await db('PUT','/mu/'+u,{till:srvNow()+m*6e4,why:'owner',t:NOWTS,n:cut(n||'',24)});shut();toast(T('تم، ما يقدر يتكلم بالشات'));if(done)done()}catch(e){oops(denied(e)?err('OLDRULES'):e)}};
  sheet(h('h2',T('أسكت {n}',{n:n||''})),list([[10,'10 دقايق'],[60,'ساعة'],[1440,'يوم'],[10080,'أسبوع']].map(([m,t])=>row({i:'mute',t:T(t),arrow:false,go:()=>go_(m)}))),f,btn(T('أسكته'),()=>go_(parseInt(f.i.value,10)),'','mute'))}
PAGE.silenced={sub:1,t:'الممنوعين من الكلام',r(m){const box=h('div');m.append(box);const load=async()=>{try{const r=await db('GET','/mu')||{},l=Object.entries(r).filter(([,v])=>v&&v.till>srvNow()).sort((a,b)=>b[1].t-a[1].t);
  clear(box).append(...(l.length?l.map(([u,v])=>h('div.card',h('b',v.n||T('مستخدم')),h('p.dim',whyTxt(v.why),' — ',T('باقي'),' ',h('span',{dir:'ltr'},leftTxt(v.till-srvNow()))),v.x?h('p',{dir:'auto',style:'overflow-wrap:anywhere'},v.x):null,h('div.two',btn(T('فك الإسكات'),(e,b)=>busy(b,async()=>{await db('DELETE','/mu/'+u);load()}),'sm'),btn(T('راسله'),()=>open_('talk',u),'sm s')))):[empty('mute',T('محد ممنوع هسة'),T('اضغط مطوّل على أي رسالة حتى تسكّت صاحبها'))]))}catch(e){clear(box).append(empty('nowifi',why(e),'',btn(T('جرّب مرة ثانية'),load,'s')))}};return {show:load,wake:load}}};
Object.assign(MSG,{MSAB:'انكتمت 10 دقايق بسبب الكلام السيئ',MSPAM:'انكتمت 10 دقايق بسبب التكرار',MUTED:'أنت ممنوع من الكلام حالياً'});
