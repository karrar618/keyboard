/* ===== التشغيل ===== */
document.documentElement.lang=UI;document.documentElement.dir=UIS[UI][1];
drawNav();
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>fitNav());
const dots=()=>dotOn('me',ready().length);
ecoHook.push(dots);HOOK.push(()=>{dots();badge()});
/* «موجود»: أول ما يفتح التطبيق، وكل دقيقة وهو قدامك */
if(!DEMO){setTimeout(beat,2500);setInterval(beat,6e4);WAKE.push(beat)}
window.openPage=p=>{if(FULL||!p)return;if(p==='new'){go('home');return whatsNew()}if(p==='talk'){go('social');return open_(isOwner()?'inbox':'talk')}if(TABS.some(t=>t[0]===p))return go(p);if(PAGE[p])open_(p)};
WAKE.push(()=>{dots();badge();if(S.on('noteOn','0')&&ME)App.note(noteJson())});
if(S.get('ui',null)===null)begin(1);
else{App.lang(UI,JTX());const ob=S.get('ob','');
  if(ob==='2')begin(2);else if(ob==='3')begin(3);
  else if(!ob&&App.state()<2)begin(2);
  else{S.set('ob','x');go('home');if(S.get('seenV','')!==VER)setTimeout(()=>{if(!SH&&!FULL)whatsNew()},700)}}
if(!now())go('home');
/* الصفحة انرسمت فعلاً: يختفي الشعار */
requestAnimationFrame(()=>requestAnimationFrame(()=>{if(App.shown)App.shown()}));
/* بعد ما تطلع الشاشة: الحساب والتحديث بهدوء */
setTimeout(()=>{if(LIVE&&ME)refreshMe().then(sync).then(()=>{badge(true);const e=now();if(e&&(e.name==='me'||e.name==='home')&&e.show)e.show(false)}).catch(()=>{});if(!DEMO)checkUpdate().catch(()=>{});dots()},400);
