/* ===== صور وفيديو بمراسلة المطوّر =====
   الرسالة تبقى خفيفة بـ /m، والملف نفسه بمكان ثاني /mm وما ينزل إلا لما تشوفه */
const MEDIA=new Map();
let RM=null; /* هل قواعد Firebase فيها مكان الصور؟ */
const isMedia=x=>x&&(x.k==='i'||x.k==='v'),caption=x=>x.x!=='📷'&&x.x!=='🎬'?String(x.x):'';
const mediaOk=d=>typeof d==='string'&&/^data:(image\/jpeg|audio\/mp4|video\/[\w.+-]+);base64,/.test(d);
const megs=n=>T('{n} ميغا',{n:Math.max(.1,n/1048576).toFixed(1)});

/* الصورة تنضغط قبل الإرسال حتى توصل بسرعة وما تاخذ مساحة */
function pickPhoto(cb,o={}){const side=o.side||1280,max=o.max||390000;pickImg(c=>{const x=document.createElement('canvas');let k=Math.min(1,side/Math.max(c.width,c.height)),q=.82,d='';
  for(let i=0;i<12;i++){x.width=Math.max(1,Math.round(c.width*k));x.height=Math.max(1,Math.round(c.height*k));x.getContext('2d').drawImage(c,0,0,x.width,x.height);d=x.toDataURL('image/jpeg',q);if(d.length<=max)break;q>.55?q-=.09:k*=.82}
  if(d.length>max)return toast(T('الصورة كبيرة، جرّب غيرها'));
  cb({k:'i',d,r:x.width/x.height,s:Math.round(d.length*.75)})})}
/* التطبيق هو اللي يختار الفيديو ويضغطه لو كبير، ويرجع لنا الجاهز */
let VCB=null,VSH=null,VPC=null;
function pickVideo(cb){if(!App.pickVideo)return;VCB=cb;App.pickVideo()}
function vclose(){const s=VSH;VSH=null;if(s&&SH===s)shut()}
window.onVideo=x=>{if(!VCB||!x)return;
  if(x.st==='work'){if(!VSH||SH!==VSH){VPC=h('b',{dir:'ltr'});const s=sheet(h('div.vwk',h('i.wt'),VPC),h('p.lead.c',T('لحظة، نضغط الفيديو حتى ينرسل بسرعة…')),h('button.lk.q',{onclick:shut},T('إلغاء')));VSH=s;
        /* لو سكّرها بنفسه نوقف الضغط */
        s.off=()=>{if(VSH===s){VSH=null;VCB=null;App.cancelVideo()}}}
    VPC.textContent=(x.p|0)+'%';return}
  vclose();if(x.st==='cancel')return;const cb=VCB;VCB=null;
  if(x.st==='ok'&&mediaOk(x.d))return cb({k:'v',d:x.d,r:+x.r||.5625,s:x.s|0});
  toast(T(x.why==='long'?'الفيديو طويل. لازم أقل من دقيقة، قصّره من المعرض وجرّب':x.why==='big'?'الفيديو كبير حتى بعد الضغط، قصّره وجرّب':'ما قدرت أفتح الفيديو'),5200)};

const toBlob=d=>{const i=d.indexOf(','),s=atob(d.slice(i+1)),a=new Uint8Array(s.length);for(let n=0;n<s.length;n++)a[n]=s.charCodeAt(n);return new Blob([a],{type:d.slice(5,d.indexOf(';'))})};
function loadMedia(u,k){let p=MEDIA.get(k);if(!p){p=db('GET','/mm/'+u+'/'+k,undefined,'',90000).then(d=>{if(!mediaOk(d))throw err('NOMEDIA');return d});MEDIA.set(k,p);p.catch(()=>MEDIA.delete(k))}return p}
const videoEl=src=>h('video',{src,controls:true,playsinline:true,controlslist:'nofullscreen nodownload noremoteplayback'});
/* عرض كبير: زر الرجوع يسكّره مثل أي ورقة */
function viewMedia(k,d){const url_=k==='v'?URL.createObjectURL(toBlob(d)):'',e=k==='v'?videoEl(url_):h('img',{src:d,alt:T('صورة')});
  if(k==='v')e.autoplay=true;const s=sheet(h('button.kc.vx',{'aria-label':T('إغلاق'),html:svg('x'),onclick:shut}),e);s.s.classList.add('view');if(url_)s.off=()=>URL.revokeObjectURL(url_)}

/* ما ننزّل الصورة إلا لما تقرب تبان على الشاشة */
const SEE=window.IntersectionObserver?new IntersectionObserver(l=>l.forEach(x=>{if(x.isIntersecting){SEE.unobserve(x.target);x.target.load()}}),{rootMargin:'300px'}):null;
function mediaBubble(u,k,x){const w=Math.round(Math.min(250,innerWidth*.62)),r=clamp(+x.r||1,.6,1.9),box=h('div.mdb',{style:`width:${w}px;height:${Math.round(w/r)}px`}),cap=caption(x);
  if(x.k==='i'){box.load=()=>{clear(box).append(h('i.wt'));box.onclick=null;loadMedia(u,k).then(d=>{clear(box).append(h('img',{src:d,alt:T('صورة')}));box.onclick=()=>{if(!SH)viewMedia('i',d)}},()=>{clear(box).append(h('small',T('ما تحمّلت. اضغط وجرّب')));box.onclick=()=>box.load()})};
    MEDIA.has(k)||!SEE?box.load():SEE.observe(box)}
  else{box.classList.add('vid');box.append(h('span.pl',ic('play')),h('small',T('فيديو')+(x.s?' · '+megs(x.s):'')));
    box.onclick=()=>{if(SH||box.classList.contains('busy'))return;box.classList.add('busy');loadMedia(u,k).then(d=>{box.classList.remove('busy');if(box.isConnected||!SH)viewMedia('v',d)},e=>{box.classList.remove('busy');oops(e)})}}
  return h('div.bb.md',box,cap?h('div.cap',{dir:'auto'},cap):null)}

/* قبل الإرسال: تشوف اللي اخترته وتكتب معه لو تبي */
function mediaSheet(md,send){const cap=field({ph:T('اكتب شي معها (اختياري)'),max:300});
  sheet(h('div.mpv',md.k==='i'?h('img',{src:md.d,alt:''}):videoEl(md.d)),cap,btn(T('أرسل'),(e,b)=>busy(b,async()=>{await send(cap.i.value.trim());shut()}),'','fly'),h('button.lk.q',{onclick:shut},T('إلغاء')))}
