'use strict';
/* ===== مشترك بين صفحة الكيبورد وصفحة التطبيق ===== */
if(!Object.hasOwn)Object.hasOwn=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);
const VER='3.1';
const MAKER={n:'خيال',r:'كرار',role:'OWNER',u:'https://github.com/karrar618',site:'https://karrar618.github.io/keyboard/'};
const $=i=>document.getElementById(i),root=document.documentElement;
const S={get(n,d){try{const v=localStorage.getItem(n);return v===null?d:v}catch(e){return d}},
  set(n,v){try{localStorage.setItem(n,v);return true}catch(e){return false}},
  del(n){try{localStorage.removeItem(n)}catch(e){}},
  json(n,d){try{const v=JSON.parse(S.get(n,'null'));return v===null?d:v}catch(e){return d}},
  put(n,v){return S.set(n,JSON.stringify(v))},
  on:(n,d='1')=>S.get(n,d)==='1'};
const own=(o,k)=>o&&Object.hasOwn(o,k)?o[k]:undefined; /* آمن مع كلمات مثل constructor */
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const _seg=self.Intl&&Intl.Segmenter&&new Intl.Segmenter(),graphemes=x=>_seg?Array.from(_seg.segment(x),v=>v.segment):x.match(/\P{M}\p{M}*|\p{M}+/gu)||[];
const dayKey=(d=new Date())=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');

/* ===== لغات الواجهة: [الاسم بلغته، الاتجاه] ===== */
const UIS={ar:['العربية','rtl'],en:['English','ltr'],tr:['Türkçe','ltr'],ckb:['کوردی','rtl'],fa:['فارسی','rtl'],fr:['Français','ltr'],de:['Deutsch','ltr'],es:['Español','ltr'],ru:['Русский','ltr'],id:['Indonesia','ltr']};
let UI=own(UIS,S.get('ui','ar'))?S.get('ui','ar'):'ar';
function T(s,o){let r=UI!=='ar'&&own(window.TR,s)||s;if(o)r=r.replace(/\{(\w+)\}/g,(m,k)=>k in o?o[k]:m);return r}
/* اسم المطوّر حسب خط لغة التطبيق */
const MN=/^(ar|fa|ckb)$/.test(UI)?[MAKER.n,MAKER.r]:['Khayal','Karrar'];

/* ===== لغات الكتابة ===== */
const L={tr:['Türkçe','qwertyuıopğü asdfghjklşi zxcvbnmöç'],en:['English','qwertyuiop asdfghjkl zxcvbnm'],fr:['Français','azertyuiop qsdfghjklm wxcvbnéèà'],de:['Deutsch','qwertzuiopü asdfghjklöä yxcvbnmß'],es:['Español','qwertyuiop asdfghjklñ zxcvbnm'],ru:['Русский','йцукенгшщзх фывапролджэ ячсмитьбю'],fa:['فارسی','ضصثقفغعهخحجچ شسیبلاتنمکگ ظطزرذدپوژ'],ckb:['کوردی','قوەرتیئحۆپ ئاسدفگهژکلڵ زخجچۆڤبنمێ'],az:['Azərbaycanca','qüertyuiopöğ asdfghjklıə zxcvbnmçş'],it:['Italiano','qwertyuiop asdfghjkl zxcvbnm'],pt:['Português','qwertyuiop asdfghjklç zxcvbnm'],id:['Indonesia','qwertyuiop asdfghjkl zxcvbnm'],nl:['Nederlands','qwertyuiop asdfghjkl zxcvbnm'],sv:['Svenska','qwertyuiopå asdfghjklöä zxcvbnm'],pl:['Polski','qwertyuiop asdfghjkl zxcvbnm'],uk:['Українська','йцукенгшщзхї фівапролджє ячсмитьбюґ']};
const LN={ar:'العربية',tr:'التركية',en:'الإنجليزية',fr:'الفرنسية',de:'الألمانية',es:'الإسبانية',ru:'الروسية',fa:'الفارسية',ckb:'الكردية (سوراني)',az:'الأذرية',it:'الإيطالية',pt:'البرتغالية',id:'الإندونيسية',nl:'الهولندية',sv:'السويدية',pl:'البولندية',uk:'الأوكرانية'};
/* لغات الترجمة (ML Kit من Google): الرمز ← اسم اللغة بلغتها */
const TL={ar:'العربية',en:'English',tr:'Türkçe',fa:'فارسی',ur:'اردو',fr:'Français',de:'Deutsch',es:'Español',ru:'Русский',it:'Italiano',pt:'Português',id:'Indonesia',hi:'हिन्दी',bn:'বাংলা',zh:'中文',ja:'日本語',ko:'한국어',nl:'Nederlands',pl:'Polski',uk:'Українська',sv:'Svenska',he:'עברית',el:'Ελληνικά',th:'ไทย',vi:'Tiếng Việt',ms:'Melayu',tl:'Filipino',ta:'தமிழ்',te:'తెలుగు',mr:'मराठी',gu:'ગુજરાતી',kn:'ಕನ್ನಡ',ka:'ქართული',sw:'Kiswahili',af:'Afrikaans',sq:'Shqip',be:'Беларуская',bg:'Български',ca:'Català',hr:'Hrvatski',cs:'Čeština',da:'Dansk',eo:'Esperanto',et:'Eesti',fi:'Suomi',gl:'Galego',ht:'Kreyòl ayisyen',hu:'Magyar',is:'Íslenska',ga:'Gaeilge',lv:'Latviešu',lt:'Lietuvių',mk:'Македонски',mt:'Malti',no:'Norsk',ro:'Română',sk:'Slovenčina',sl:'Slovenščina',cy:'Cymraeg'};
let _dn=null,_dnl='';
/* اسم اللغة بلغة التطبيق */
function trName(c){if(_dnl!==UI){_dnl=UI;try{_dn=new Intl.DisplayNames(UI==='ar'?['ar']:[UI,'ar'],{type:'language'})}catch(e){_dn=null}}
  let n='';try{n=_dn?_dn.of(c):''}catch(e){}return n&&n!==c?n:TL[c]||c}
/* الجوال الضعيف: بدون حركات ولا إضاءة. تلقائي على حسب ذاكرة الجوال، والمستخدم يقدر يغيّره */
const WEAK=(()=>{try{const a=self.App||self.Android;return !!(a&&a.weak&&a.weak())}catch(e){return false}})();
const lite=()=>{const v=S.get('lite','');return v?v==='1':WEAK};
/* لهجات المايك العربية */
/* تطبيقات تعرض العربي صح بنفسها: ما ينقلب فيها الكلام مهما صار، حتى لو انضغط المفتاح بالغلط */
const SOCIAL=/^(com\.instagram\.|com\.whatsapp(\.|$)|org\.telegram\.|org\.thunderdog\.challegram|com\.facebook\.(katana|lite|orca|mlite)$|com\.snapchat\.android$|com\.zhiliaoapp\.musically|com\.ss\.android\.ugc\.trill|com\.twitter\.android$|com\.discord$|com\.google\.android\.(youtube|gm|apps\.messaging|googlequicksearchbox)$|com\.samsung\.android\.messaging$|com\.android\.mms$|com\.viber\.voip$|org\.thoughtcrime\.securesms$|com\.imo\.android\.imoim|com\.reddit\.frontpage$|com\.linkedin\.android$)/;
const ARS='IQ SA KW AE QA BH OM YE JO SY LB PS EG SD LY TN DZ MA'.split(' ').map(r=>'ar-'+r);
const arTag=()=>{const s=S.get('sttAr','');return ARS.includes(s)?s:ARS.find(x=>(navigator.language||'').startsWith(x))||'ar-SA'};
function sttName(tag){const [l,r]=tag.split('-');let n=l==='ckb'?'کوردی':trName(l);if(l==='ar'&&r){let c=r;try{c=new Intl.DisplayNames([UI==='ckb'?'ar':UI],{type:'region',style:'short'}).of(r)}catch(e){}n+=' ('+c.replace('المملكة العربية السعودية','السعودية').replace('الإمارات العربية المتحدة','الإمارات')+')'}return n}
const AR={'':['ضصثقفغعهخحج','شسيبلاتنمكة','ذءرزظطؤودى⌫'],abc:['ابتثجحخدذرز','سشصضطظعغفقك','لمنهويةىءؤ⌫'],alt:['ضصثقفغعهخحج','شسيبلاتنمكط','ذءؤرىةوزظد⌫']};
const CASELESS={fa:1,ckb:1};
const PHR=[T('السلام عليكم'),T('هلا شباب'),T('يلا نبدأ'),T('انتظروني شوي'),T('وين انتم؟'),T('تعالوا عندي'),T('لعبة حلوة، شكرا'),T('أشوفكم بعدين')];

/* ===== المظهر ===== */
/* [الخلفية، الزر، زر الأوامر، الحرف، اللون المميز، تدرج] */
const TH=[['ليل SwiftType',['#0d0a10','#332c3c','#1d1824','#f7f4f9','#f0233f']],['أسود',['#000','#3a3a3c','#1a1a1c','#fff','#e11d3f']],['رمادي',['#1f2125','#4a4e55','#33363c','#fff','#4d8dff']],['أزرق',['#08132e','#1d3f8f','#122a60','#fff','#4d8dff']],['أخضر',['#07200f','#1c6340','#113f29','#fff','#22b573']],['بنفسجي',['#160d2b','#4f3391','#33205f','#fff','#a56bff']],['وردي',['#2a0f1b','#8f3259','#5a1f39','#fff','#ff5c9d']],['فاتح',['#dfe2e8','#ffffff','#c3c8d2','#15171c','#d81b3c']],
['ذهب أسود',['#0c0a06','#2b2415','#1a160c','#ffe2a0','#c98f1c']],['سايبر',['#070318','rgba(120,80,255,.3)','rgba(255,0,140,.2)','#eafcff','#e4007c','linear-gradient(140deg,#090320,#1a0a4a 55%,#052c45)']],['نيون',['#05060f','#171c42','#0d1029','#e8f0ff','#00a894']],['لافندر',['#e6dff7','#ffffff','#cfc3ec','#2b2142','#7a4fe0']],['نعناع',['#d5efe4','#ffffff','#b6e0cf','#0f3327','#0d8a5f']],['قهوة',['#1c120c','#4a3324','#2e1f15','#fff3e6','#c96f25']],['رملي',['#e9d8b8','#fff7e6','#d3bd95','#3a2a14','#b5541c']],['سماوي',['#cfe4f7','#ffffff','#b2d0ea','#10283d','#0f6fc0']],
['غروب',['#3b0d3f','rgba(255,255,255,.2)','rgba(0,0,0,.3)','#fff','#e1452f','linear-gradient(165deg,#2c0b45,#8f2456 55%,#c9583a)']],['بحر',['#06283d','rgba(255,255,255,.2)','rgba(0,0,0,.3)','#fff','#0b8fb3','linear-gradient(165deg,#04202f,#0b5a78 60%,#1a8c8c)']],['مجرة',['#120a2e','rgba(255,255,255,.2)','rgba(0,0,0,.3)','#fff','#8f4be8','linear-gradient(165deg,#0a0820,#33206b 55%,#7a2f86)']],['لافا',['#1a0508','rgba(255,255,255,.2)','rgba(0,0,0,.3)','#fff','#e8392a','linear-gradient(165deg,#0f0305,#5c0c18 60%,#a82a1a)']],['شفق',['#041a22','rgba(255,255,255,.18)','rgba(0,0,0,.32)','#fff','#17a97a','linear-gradient(160deg,#03121f,#0b4a55 45%,#1c7a5c 75%,#5a3a8c)']],['ساكورا',['#3a1428','rgba(255,255,255,.22)','rgba(60,8,34,.42)','#fff','#e0447f','linear-gradient(160deg,#4a1838,#a5426f 60%,#d98aa0)']],['كرز',['#14060a','#4a1522','#2a0c14','#fff','#ff2f52']],['ورق',['#efe9dd','#fffdf7','#d9cfbb','#2b2620','#8a3b2a']]];
/* خطوط الأزرار: [الرمز، الاسم، العائلة] */
const FONTS=[['','خط الجوال','"Segoe UI",Roboto,Tahoma,sans-serif'],['ui','حديث','"ST Sans"'],['lal','ملصق','"ST Poster"'],['cha','مربّع','"ST Changa"'],['kuf','كوفي','"ST Kufi"'],['ruq','رقعة','"ST Ruqaa"'],['rak','رشيق','"ST Rakkas"']];
const FX=[['','بدون'],['wave','موجة ألوان'],['spin','دوّامة'],['breath','نبض'],['touch','مع اللمس']];
const KS=[['flat','ناعم'],['cap','مجسّم'],['line','حدود'],['bare','بدون خلفية']];
const SND={click:['نقرة','sine',1100,1100,.03],soft:['ناعم','sine',520,420,.04],mech:['ميكانيكي'],wood:['خشب','triangle',480,160,.05],pop:['فقاعة','sine',320,980,.055],drop:['قطرة','sine',1500,380,.07],type:['آلة كاتبة','square',1900,240,.022],laser:['ليزر','sawtooth',1800,120,.06]};
let _nz=null;
function playSnd(ac,t,v){const n=ac.currentTime,g=ac.createGain();g.connect(ac.destination);
  if(t==='mech'){ /* طقّة قصيرة + صوت القاع، مثل كيبورد ميكانيكي */
    if(!_nz||_nz.sampleRate!==ac.sampleRate){_nz=ac.createBuffer(1,ac.sampleRate*.05|0,ac.sampleRate);const d=_nz.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/d.length,6)}
    const s=ac.createBufferSource(),f=ac.createBiquadFilter();s.buffer=_nz;f.type='bandpass';f.frequency.value=2300+Math.random()*500;f.Q.value=.9;g.gain.value=.55*v/60;s.connect(f).connect(g);s.start(n);
    const o=ac.createOscillator(),q=ac.createGain();o.frequency.setValueAtTime(190,n);o.frequency.exponentialRampToValueAtTime(75,n+.05);q.gain.setValueAtTime(.3*v/60,n);q.gain.exponentialRampToValueAtTime(.001,n+.06);o.connect(q).connect(ac.destination);o.start(n);o.stop(n+.06);return}
  const [,w,a,b,d]=own(SND,t)||SND.click,o=ac.createOscillator();o.type=w;o.frequency.setValueAtTime(a,n);o.frequency.exponentialRampToValueAtTime(b,n+d);g.gain.setValueAtTime((w==='square'||w==='sawtooth'?.05:.16)*v/60,n);g.gain.exponentialRampToValueAtTime(.001,n+d);o.connect(g);o.start(n);o.stop(n+d)}

/* ===== ألوان: بدون color-mix حتى يشتغل على الجوالات القديمة ===== */
const _cx=document.createElement('canvas').getContext('2d'),_cc={};
function rgba(c){if(own(_cc,c))return _cc[c];_cx.fillStyle='#000';_cx.fillStyle=c;const s=_cx.fillStyle,m=s[0]==='#'?[1,3,5].map(i=>parseInt(s.slice(i,i+2),16)).concat(1):s.match(/[\d.]+/g).map(Number);return _cc[c]=m}
const css=m=>`rgba(${m.slice(0,3).map(Math.round)},${+m[3].toFixed(3)})`;
const alpha=(c,a)=>{const m=rgba(c);return css([m[0],m[1],m[2],m[3]*a])};
const mix=(a,b,p)=>{const x=rgba(a),y=rgba(b);return css(x.map((v,i)=>v*p+y[i]*(1-p)))};
const lum=c=>{const m=rgba(c).map((v,i)=>i<3?(v/=255)<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4):v);return .2126*m[0]+.7152*m[1]+.0722*m[2]};
const goodTheme=t=>Array.isArray(t)&&t.length>4&&t.length<7&&t.every(x=>typeof x==='string'&&x.length<160&&!/[;{}<>"'\\]|url/i.test(x));
/* السمة كاملة في رمز قصير، للمشاركة */
const LOOK=['theme','rad','keya','fscale','fx','ks','kf'];
function lookCode(){const o=LOOK.map(k=>k==='theme'?S.json('theme',TH[0][1]):S.get(k,''));return 'ST1.'+btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'')}
function readLook(s){const m=String(s).match(/ST1\.([\w-]{20,900})/);if(!m)return null;try{const a=JSON.parse(decodeURIComponent(escape(atob(m[1].replace(/-/g,'+').replace(/_/g,'/')))));
  if(!goodTheme(a[0]))return null;const n=(v,lo,hi)=>v===''||v===undefined?'':String(clamp(+v||0,lo,hi)),pick=(v,l)=>l.some(x=>x[0]===v)?v:l[0][0];
  return {theme:a[0],rad:n(a[1],0,24),keya:n(a[2],10,100),fscale:n(a[3],80,125),fx:pick(a[4],FX),ks:pick(a[5],KS),kf:pick(a[6],FONTS)}}catch(e){return null}}
function wearLook(o){S.put('theme',o.theme);for(const k of LOOK.slice(1))o[k]===''&&k!=='fx'&&k!=='kf'?S.del(k):S.set(k,o[k])}

/* ===== الأيقونات ===== */
const I={
home:'<path d="M4 11 12 4l8 7v7.500a1.500 1.500 0 0 1-1.500 1.500h-13A1.500 1.500 0 0 1 4 18.500zM9.500 20v-6h5v6"/>',
kbd:'<rect x="2.500" y="6" width="19" height="12.500" rx="3"/><path d="M6.500 10h.01M10.200 10h.01M13.800 10h.01M17.500 10h.01M8 14.500h8"/>',
theme:'<path d="M12 3a9 9 0 1 0 0 18c1.600 0 2.100-1 1.700-2.200-.5-1.500.4-2.800 2-2.800H18a3 3 0 0 0 3-3.200C20.600 7 16.800 3 12 3z"/><path d="M7.600 12.500v.01M9.600 8v.01M14.400 7.600v.01"/>',
people:'<circle cx="9" cy="8.500" r="3.600"/><path d="M2.500 19.500c.7-3.600 3.200-5 6.500-5s5.800 1.400 6.500 5M15.800 5.200a3.600 3.600 0 0 1 0 6.600M18.300 15c1.800.7 2.800 2.200 3.200 4.500"/>',
user:'<circle cx="12" cy="8.500" r="4"/><path d="M4.500 20c1-4 4-5.500 7.500-5.500s6.500 1.500 7.500 5.500"/>',
bell:'<path d="M6 16.500V11a6 6 0 0 1 12 0v5.500l1.500 2h-15zM10 21.300h4"/>',
lock:'<rect x="5" y="10.500" width="14" height="10" rx="3"/><path d="M8 10.500V8a4 4 0 0 1 8 0v2.500M12 14.500V17"/>',
mail:'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7.500 8 6 8-6"/>',
key:'<circle cx="8" cy="15.500" r="4.200"/><path d="m11 12.500 9-9M16.500 7l3 3M13.500 10l2 2"/>',
play:'<path d="M8 5.500v13l10-6.500z"/>',
cam:'<path d="M4 8.500h3l1.800-3h6.400l1.800 3h3a1.500 1.500 0 0 1 1.500 1.500v8.500A1.500 1.500 0 0 1 20 20H4a1.500 1.500 0 0 1-1.500-1.500V10A1.500 1.500 0 0 1 4 8.500z"/><circle cx="12" cy="13.800" r="3.500"/>',
bag:'<path d="M5.200 8h13.600l1.200 11a1.500 1.500 0 0 1-1.500 1.600h-13A1.500 1.500 0 0 1 4 19zM8.500 10.500V7a3.500 3.500 0 0 1 7 0v3.500"/>',
tasks:'<path d="M11 6.500h9M11 12h9M11 17.500h9M4 6.500l1.300 1.300L7.600 5.300M4 12l1.300 1.300 2.300-2.500M4 17.500l1.300 1.300 2.300-2.500"/>',
cup:'<path d="M7.500 4h9v5.500a4.500 4.500 0 0 1-9 0zM7.500 5.500H4c0 3 1.300 5 3.800 5.300M16.500 5.500H20c0 3-1.300 5-3.800 5.300M12 14v3.500M8 20.500h8M9.500 20.500c0-2 1-3 2.500-3s2.500 1 2.500 3"/>',
bolt:'<path d="M13 3 5.500 13.500H11L10 21l8-11h-5.500z"/>',
wand:'<path d="m12 3 2.300 5.700L20 11l-5.700 2.300L12 19l-2.300-5.700L4 11l5.700-2.300zM19 16.500v4M17 18.500h4"/>',
stats:'<path d="M5 20v-7M12 20V5M19 20V10"/>',
clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.200 2"/>',
clip:'<rect x="5" y="4.500" width="14" height="16.500" rx="3"/><rect x="9" y="2.500" width="6" height="4" rx="1.500"/><path d="M9 11.500h6M9 15.500h4"/>',
img:'<rect x="3" y="4.500" width="18" height="15" rx="3"/><circle cx="8.500" cy="9.500" r="1.600"/><path d="m4 17.500 5-4.500 3.500 3 3-2.500 4.500 4"/>',
pictr:'<path d="M4 8V5.500A1.500 1.500 0 0 1 5.500 4H8M16 4h2.500A1.500 1.500 0 0 1 20 5.500V8M20 16v2.500a1.500 1.500 0 0 1-1.500 1.500H16M8 20H5.500A1.500 1.500 0 0 1 4 18.500V16M8.500 16.500 12 7.500l3.500 9M9.800 13.500h4.400"/>',
shot:'<path d="M4 8V5.500A1.500 1.500 0 0 1 5.500 4H8M16 4h2.500A1.500 1.500 0 0 1 20 5.500V8M20 16v2.500a1.500 1.500 0 0 1-1.500 1.500H16M8 20H5.500A1.500 1.500 0 0 1 4 18.500V16"/><rect x="8" y="8" width="8" height="8" rx="1.800"/>',
game:'<path d="M7.500 7.500h9a5 5 0 0 1 5 5.300c-.2 3.400-1.300 5-2.700 5-1.800 0-2.300-2.700-4-2.700H9.200c-1.700 0-2.200 2.700-4 2.700-1.400 0-2.500-1.600-2.700-5a5 5 0 0 1 5-5.300zM8 10v3M6.500 11.500h3M15.500 10.500v.01M17.500 12.500v.01"/>',
size:'<rect x="3" y="12" width="18" height="8.500" rx="2.500"/><path d="M12 9V3M9.500 5.200 12 2.700l2.500 2.500M7 16.200h10"/>',
sound:'<path d="M4 10v4h3.500L12 18V6L7.500 10zM15.500 9a4.200 4.200 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/>',
mute:'<path d="M4 10v4h3.500L12 18V6L7.500 10zM16 9.800l4.500 4.500M20.500 9.800 16 14.300"/>',
vib:'<rect x="7.500" y="4.500" width="9" height="15" rx="2.200"/><path d="M4 9v6M20 9v6"/>',
more:'<path d="M12 5.500v.01M12 12v.01M12 18.500v.01" stroke-width="3"/>',
reply:'<path d="M9 7 4 12l5 5M4.500 12H14a6 6 0 0 1 6 6v.500"/>',
heart:'<path d="M12 20S4 15 4 9.300A4.300 4.300 0 0 1 12 7a4.300 4.300 0 0 1 8 2.300C20 15 12 20 12 20z"/>',
flag:'<path d="M6 21V4M6 5c4-2.500 7 2 12 0v8.500c-5 2-8-2.500-12 0"/>',
ban:'<circle cx="12" cy="12" r="9"/><path d="m5.800 5.800 12.400 12.400"/>',
edit:'<path d="m4 20 1-4.500L16.500 4a2.100 2.100 0 0 1 3 3L8 18.500zM14.500 6l3 3"/>',
share:'<circle cx="6" cy="12" r="2.600"/><circle cx="17.500" cy="5.500" r="2.600"/><circle cx="17.500" cy="18.500" r="2.600"/><path d="m8.300 10.800 6.900-4M8.300 13.200l6.900 4"/>',
load:'<path d="M12 4v11M7.500 10.500 12 15l4.500-4.500M4.500 20h15"/>',
star:'<path d="m12 3.500 2.600 5.400 5.900.8-4.300 4.100 1 5.900-5.200-2.800-5.200 2.800 1-5.900-4.300-4.100 5.900-.8z"/>',
info:'<circle cx="12" cy="12" r="9"/><path d="M12 11v5.500M12 7.500v.01"/>',
bug:'<path d="M8.500 9.500a3.500 3.500 0 0 1 7 0M7.500 10h9v4.500a4.500 4.500 0 0 1-9 0zM12 10v9M4 8l3.500 2.500M20 8l-3.500 2.500M3.500 14.500h4M20.500 14.500h-4M4.500 20 8 17.500M19.500 20 16 17.500"/>',
shield:'<path d="m12 3 7.500 2.800V11c0 5-3.200 8.300-7.500 10-4.300-1.700-7.500-5-7.500-10V5.800z"/>',
out:'<path d="M10 4.500H6A1.500 1.500 0 0 0 4.500 6v12A1.500 1.500 0 0 0 6 19.500h4M15 8l4 4-4 4M19 12H9.500"/>',
plus:'<path d="M12 5v14M5 12h14"/>',minus:'<path d="M5 12h14"/>',
crown:'<path d="M4.500 18.500h15M4.500 15 3.500 7l5 4L12 5l3.500 6 5-4-1 8z"/>',
eye:'<path d="M2.500 12S6 5.500 12 5.500 21.500 12 21.500 12 18 18.500 12 18.500 2.500 12 2.500 12z"/><circle cx="12" cy="12" r="3"/>',
eyex:'<path d="M4 4l16 16M9.500 6A9 9 0 0 1 12 5.500c6 0 9.500 6.500 9.500 6.500a17 17 0 0 1-3 3.700M6.300 7.800A16 16 0 0 0 2.500 12S6 18.500 12 18.500a9 9 0 0 0 4.500-1.200M10 10a3 3 0 0 0 4 4.200"/>',
light:'<circle cx="12" cy="12" r="3.300"/><path d="M12 3v2.500M12 18.500V21M3 12h2.500M18.500 12H21M5.600 5.600l1.800 1.800M16.600 16.600l1.800 1.800M5.600 18.400l1.800-1.800M16.600 7.400l1.800-1.800"/>',
font:'<path d="M5 19 11 5h2l6 14M7.500 14h9"/>',
cap:'<rect x="4" y="4" width="16" height="16" rx="4.500"/><path d="M7 16.500h10"/>',
mask:'<path d="M3.500 11h17M6.500 11 8 5.500l2.500 1h3l2.500-1 1.500 5.500"/><circle cx="7.500" cy="16" r="2.900"/><circle cx="16.500" cy="16" r="2.900"/><path d="M10.400 15.500c1-.6 2.200-.6 3.200 0"/>',
num:'<path d="M4 9l2-1.500v9M10 9.500a2 2 0 0 1 4 0c0 2-4 4-4 7h4M17.300 7.500h3.200l-2 3.300a2.700 2.700 0 1 1-1.700 4.700"/>',
abc:'<path d="M3 18 7.500 6 12 18M4.500 14h6"/><circle cx="17" cy="15" r="3"/><path d="M20 11.500V18"/>',
dict:'<path d="M5 4.500h11a3 3 0 0 1 3 3V20H8a3 3 0 0 1-3-3zM5 17a3 3 0 0 1 3-3h11M9 8.500h6"/>',
short:'<path d="M4 7h7M4 12h4M4 17h7M14 8l4 4-4 4M10.500 12H18"/>',
back_:'<path d="M12 4v10M8 10.500l4 4 4-4M4.500 16v2a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2v-2"/>',
copy:'<rect x="8.500" y="8.500" width="12" height="12" rx="2.500"/><path d="M15.500 8.500V6A2.500 2.500 0 0 0 13 3.500H6A2.500 2.500 0 0 0 3.500 6v7A2.500 2.500 0 0 0 6 15.500h2.500"/>',
nowifi:'<path d="m3 3 18 18M8.500 15.500a5 5 0 0 1 7 0M5.500 12.300a9 9 0 0 1 3.300-2M18.500 12.300A9.200 9.200 0 0 0 13 9.600M2.500 8.800a14 14 0 0 1 3.600-2.300M21.500 8.800A13.800 13.800 0 0 0 10.500 5M12 19v.01"/>',
phr:'<path d="M5 4.500h14a2 2 0 0 1 2 2V15a2 2 0 0 1-2 2h-7l-4.500 3.500V17H5a2 2 0 0 1-2-2V6.500a2 2 0 0 1 2-2z"/><path d="m12.800 7-3 4h4.400l-3 4"/>',
talk:'<path d="M5 4.500h14a2 2 0 0 1 2 2V15a2 2 0 0 1-2 2h-7l-4.500 3.500V17H5a2 2 0 0 1-2-2V6.500a2 2 0 0 1 2-2zM8 9h8M8 12.500h5"/>',
x:'<path d="m7 7 10 10M17 7 7 17"/>',
tr:'<path d="M3 5.500h10M8 3.500v2M11.500 5.500C10.500 10 7.500 13 3.500 14.500M5.500 9c1.300 2.400 3.300 4.100 6 5.300M12 20.500l4.500-10 4.500 10M13.700 17h5.600"/>',
mic:'<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.500 11a6.500 6.500 0 0 0 13 0M12 17.500V21M8.500 21h7"/>',
dots:'<path d="M5.500 12h.01M12 12h.01M18.500 12h.01" stroke-width="3"/>',stop:'<rect x="6.500" y="6.500" width="11" height="11" rx="2.500"/>',up:'<path d="m6 14.500 6-6 6 6"/>',dn:'<path d="m6 9.500 6 6 6-6"/>',
go:'<path d="m14.500 6-6 6 6 6"/>',back:'<path d="m9.500 6 6 6-6 6"/>',
emoji:'<circle cx="12" cy="12" r="9"/><path d="M8.200 14.200a4.600 4.600 0 0 0 7.600 0M9 9.400v.6M15 9.400v.6"/>',
tune:'<path d="M4 7h9M19 7h1M4 17h1M11 17h9"/><circle cx="16" cy="7" r="2.600"/><circle cx="8" cy="17" r="2.600"/>',
hand:'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 5v14M17.500 9.500 15 12l2.500 2.500"/>',
tools:'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m13.500 9-3 3 3 3"/>',text:'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m10.500 9 3 3-3 3"/>',
del:'<path d="M9 5h9.500A2.500 2.500 0 0 1 21 7.500v9a2.500 2.500 0 0 1-2.500 2.500H9l-6-7zM11.500 9.500l5 5M16.500 9.500l-5 5"/>',
globe:'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c5 5.500 5 12.500 0 18M12 3c-5 5.500-5 12.500 0 18"/>',
move:'<path d="M12 3v18M3 12h18M9.500 5.500 12 3l2.500 2.500M9.500 18.500 12 21l2.500-2.500M5.500 9.500 3 12l2.500 2.500M18.500 9.500 21 12l-2.500 2.500"/>',
send:'<path d="M4 12 20 4.500 15.500 20l-4-6.500zM11.500 13.500 20 4.500"/>',enter:'<path d="M19 5v6a3 3 0 0 1-3 3H5M9 10l-4 4 4 4"/>',
search:'<circle cx="11" cy="11" r="6.500"/><path d="m16 16 4.500 4.500"/>',fly:'<path d="M12 19.500V5M5.800 11.200 12 5l6.200 6.200"/>',next:'<path d="M4 12h15M13 6l6 6-6 6"/>',prev:'<path d="M20 12H5M11 6l-6 6 6 6"/>',done:'<path d="m5 12.500 4.500 4.500L19 7.500"/>',
shift:'<path d="M12 4 4.500 12H9v7h6v-7h4.500z"/>',caps:'<path d="M12 3 4.500 11H9v5h6v-5h4.500zM9 20h6"/>',
pin:'<path d="M9 3.500h6M10 3.500v6L7 13.500h10L14 9.500v-6M12 13.500V21"/>',trash:'<path d="M4.500 7h15M9.500 7V4.500h5V7M6.500 7l1 13h9l1-13M10.300 11v5M13.700 11v5"/>',
reset:'<path d="M4 5v5h5M4.600 10A8 8 0 1 1 4 13.500"/>',undo:'<path d="M8.500 5.500 4 10l4.500 4.500M4.500 10H14a5.500 5.500 0 0 1 0 11h-3"/>',
full:'<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',swap:'<path d="M4 8h15M15.500 4.500 19 8l-3.500 3.500M20 16H5M8.500 12.500 5 16l3.500 3.500"/>',
paw:'<circle cx="5.800" cy="11.200" r="1.700"/><circle cx="9.700" cy="6.800" r="1.900"/><circle cx="14.300" cy="6.800" r="1.900"/><circle cx="18.200" cy="11.200" r="1.700"/><path d="M12 11.500c2.600 0 5 2.900 5 5.200 0 1.700-1.300 2.600-2.700 2.200-1.600-.4-3-.4-4.600 0-1.400.4-2.700-.5-2.700-2.200 0-2.300 2.400-5.200 5-5.200z"/>',
food:'<path d="M4 10.500C4 7 7.500 5 12 5s8 2 8 5.500zM3.500 14h17M5 17.300h14c0 1.600-1.300 2.700-3 2.700H8c-1.700 0-3-1.100-3-2.700z"/>',
ball:'<circle cx="12" cy="12" r="9"/><path d="m12 8.200 3.600 2.600-1.400 4.300H9.800l-1.400-4.300zM12 3v5.200M20.600 9.300l-5 1.500M17.300 19.300l-3.100-4.200M6.700 19.300l3.100-4.200M3.400 9.300l5 1.500"/>',
car:'<path d="M4 16.500v-3.800l2.200-5.400A2 2 0 0 1 8 6h8a2 2 0 0 1 1.800 1.300l2.200 5.400v3.800zM4 12.500h16M7 16.500v2.200M17 16.500v2.200M7.500 14.500v.01M16.500 14.500v.01"/>',
bulb:'<path d="M9.500 17.500h5M10.500 20.500h3M8.500 14.300a5.800 5.800 0 1 1 7 0c-.7.600-1 1.300-1 2v1.200h-5v-1.200c0-.7-.3-1.400-1-2z"/>'};
/* الترس */{let d='';for(let i=0;i<8;i++)[[-.27,7],[-.17,9.4],[.17,9.4],[.27,7]].forEach(([a,r],j)=>{const t=i*Math.PI/4+a;d+=(i||j?'L':'M')+(12+r*Math.sin(t)).toFixed(2)+' '+(12-r*Math.cos(t)).toFixed(2)});I.gear='<path d="'+d+'z"/><circle cx="12" cy="12" r="3"/>'}
const svg=n=>'<svg viewBox="0 0 24 24" aria-hidden="true">'+I[n]+'</svg>';
