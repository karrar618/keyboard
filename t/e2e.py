import sys;sys.path.insert(0,'t')
from dev import *
from fbx import *
import traceback,os
def _stop(t,v,tb):
    RES.append((False,'الفحص وقف'));print('✗✗ الفحص وقف',''.join(traceback.format_exception(t,v,tb))[-1500:])
    print('سجل النظام:',sh('logcat -d -b crash | tail -40')[-1500:],sh('logcat -d | grep -iE "SwiftType|lmkd|lowmemory|has died|am_kill|FATAL|Renderer|tombstone|recover" | tail -25')[-3500:])
    try:shot('zz_stop');emit()
    except Exception as e:print(e)
    print('النتيجة',len(RES),'فشل',[n for c,n in RES if not c]);sys.stdout.flush();os._exit(1)
sys.excepthook=_stop
REC=r"""window.__log=[];(()=>{const t=$('toast'),L=x=>__log.push(x);new MutationObserver(()=>L('TOAST '+t.textContent)).observe(t,{childList:true,subtree:true,characterData:true});
['pointerdown','pointerup','pointercancel','click','focusin','focusout','touchstart','touchend','touchcancel','contextmenu','input','compositionstart','compositionend'].forEach(n=>addEventListener(n,e=>L(n+':'+(e.target.className&&e.target.className.baseVal===undefined?e.target.className:e.target.tagName)+(e.clientX!==undefined?'@'+Math.round(e.clientX)+','+Math.round(e.clientY):'')),true));
addEventListener('unhandledrejection',e=>L('REJ '+(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>L('ERR '+e.message));
const s=document.querySelector('.snd'),o=s.onpointerup,a=s.parentNode.querySelector('textarea');s.onpointerup=e=>{const r=s.getBoundingClientRect();L('PU '+[e.clientX,e.clientY,r.left,r.top,r.right,r.bottom,innerHeight,scrollY,visualViewport.offsetTop,document.querySelectorAll('.snd').length].map(x=>Math.round(x)).join()+' '+typeof o);const v=a.value;let z;try{z=o.call(s,e)}catch(x){L('رمى '+x.stack)}L('بعد '+JSON.stringify(v)+' → '+JSON.stringify(a.value));if(z&&z.then)z.then(()=>L('خلص '+a.value),x=>L('فشل '+(x.code||x)+' '+(x.stack||'')));return z}})();1"""
ok(ready(),'خادم التجربة');db('PUT','/owner','ownerX');db('PUT','/cfg',None)
boot();from dev import API
sh('logcat -c');sh('settings put secure show_ime_with_hard_keyboard 1')
sh('am start -n com.mykb/.Main');ok(wait(lambda:H("typeof begin==='function'&&!!FULL"),60),'يفتح على اختيار اللغة',pages());time.sleep(1);shot('01_lang')
H("[...document.querySelectorAll('.full .btn')].pop().click()");ok(wait(lambda:H("S.get('ob')==='2'&&document.querySelectorAll('.full .step').length===2")),'خطوات التشغيل');shot('02_steps')
ime();sh('am start -n com.mykb/.Main');ok(wait(lambda:H("App.state()===2&&now().name==='auth'"),25),'يعرف إنه تفعّل وينتقل للحساب',H("App.state()+' '+now().name"));time.sleep(1);shot('03_auth')
# حساب سريع على محاكي Firebase الرسمي
H("[...document.querySelectorAll('.full .btn')].find(b=>b.textContent.includes('سريع')).click()");time.sleep(.5)
H("(()=>{const i=document.querySelectorAll('.full input.in');i[0].value='player_one';i[1].value='secret1';document.querySelector('.full .btn').click()})()")
ok(wait(lambda:H("!!ME&&ME.u==='player_one'"),30),'حساب سريع من الجوال',H("$('toast').textContent+JSON.stringify(ME)"));u=H('ME.uid');ok(db('GET','/n/player_one')[1]==u,'الاسم انحجز بالخادم');time.sleep(1);shot('04_home')
# الشات العام: إرسال واستقبال لحظي
db('PUT','/u/a1',{'u':'sara','n':'سارة','a':'','f':'sakura','nc':'rose','c':'sea','v':1,'j':1,'k':True});db('PUT','/g/x1',{'u':'a1','n':'سارة','x':'هلا بالجدد 🌸','t':int(time.time()*1000)-60000,'v':1})
H("open_('chat')");ok(wait(lambda:H("document.querySelectorAll('.m').length===1")),'الشات يفتح',H("document.querySelector('.chat').innerText"))
db('PUT','/g/x2',{'u':'a1','n':'سارة','x':'توصل لحظتها؟','t':int(time.time()*1000),'v':1});ok(wait(lambda:H("document.querySelectorAll('.m').length===2"),8),'الرسالة توصل لحظتها')
# الكيبورد الحقيقي داخل الشات
tapjs("document.querySelector('.cmp textarea')");ok(wait(lambda:K("keys.length>30&&!root.classList.contains('off')"),25),'الكيبورد طلع',K('keys.length'));time.sleep(2);shot('05_chat_kb')
K("[...'السلام عليكم'].forEach(type)");ok(wait(lambda:H("document.querySelector('.cmp textarea').value==='السلام عليكم'"),8),'الكتابة توصل',H("document.querySelector('.cmp textarea').value"))
time.sleep(.5);print('اقتراحات',K("[...document.querySelectorAll('.sg')].map(e=>e.textContent).join('|')"));sh('logcat -c');H(REC);tapjs("document.querySelector('.snd')");time.sleep(1);print('أحداث الإرسال',H("__log.join(' | ')"),'| القيمة:',H("document.querySelector('.cmp textarea').value"));ok(wait(lambda:any(x.get('x')=='السلام عليكم' for x in (db('GET','/g')[1] or {}).values()),15),'رسالتي وصلت الخادم',db('GET','/g')[1]);time.sleep(3)
sk=sh(f'logcat -d --pid={pid()} | grep Skipped | tail');mx=max([int(x) for x in re.findall(r'Skipped (\d+) frames',sk)] or [0]);print('أطول تجمّد بعد الإرسال (إطارات):',mx);ok(mx<120,'بدون تعليق بعد الإرسال',sk);ok(K("buf===''&&ctx===''"),'الكيبورد نسي الرسالة المرسلة',K("JSON.stringify([buf,ctx])"))
K("type('هلا')");ok(wait(lambda:H("document.querySelector('.cmp textarea').value==='هلا'"),6),'يكتب من جديد بدون القديم',H("document.querySelector('.cmp textarea').value"))
# إيموجي وإضاءة
K("open_('emoji')");time.sleep(2);shot('06_emoji');ok(K("document.querySelectorAll('.eg a').length>40"),'لوحة الإيموجي',K("$('panel').innerHTML.length"));print('إصدارات إيموجي ناقصة',K("S.get('ec_v')"));K("openFind();1");time.sleep(1.2);K("[...'ضحك'].forEach(type)");time.sleep(.6);shot('07_find');ok(K("$('res').children[0].textContent==='😂'"),'بحث الإيموجي',K("$('res').textContent"));K("$('res').children[0].click();closeFind()");ok(wait(lambda:'😂' in (H("document.querySelector('.cmp textarea').value") or ''),5),'الإيموجي ينكتب')
H("S.set('fx','wave');S.set('ks','cap')");time.sleep(1.5);shot('08_rgb');ok(K("cfg.fx==='wave'"),'تغيير المظهر يوصل للكيبورد');H("S.set('fx','');S.set('ks','flat')")
# المؤشر من المسافة
K("clearLine()");H("document.querySelector('.cmp textarea').value=''");time.sleep(.5)
# الحافظة
K("cfg.chipT=6;S.set('chipT','6')");H("App.copy('نص منسوخ للتجربة')");ok(wait(lambda:K("!!fresh&&fresh.x==='نص منسوخ للتجربة'"),8),'النسخة تطلع فوق الأزرار',K('JSON.stringify(fresh)'));time.sleep(.6);shot('09_chip');time.sleep(7);ok(K("!document.querySelector('.pst')&&clips[0]==='نص منسوخ للتجربة'"),'تختفي لحالها وتبقى بالحافظة',K("[!!document.querySelector('.pst'),clips[0]].join()"));K("S.set('chipT','120');loadCfg()")
# السكرين شوت
P='android.permission.READ_MEDIA_IMAGES' if API>=33 else 'android.permission.READ_EXTERNAL_STORAGE'
print(sh(f'pm grant com.mykb {P}'));H("App.shots(true)");time.sleep(2);ok(H("App.shotsState()")=='on','ميزة السكرين شغالة',H("App.shotsState()"))
sh('input keyevent 120');n=wait(lambda:json.loads(K("Android.shots(5,0)") or '[]'),12,1)
if not n:print('المحاكي ما أخذ سكرين، نحط صورة بنفس المكان');sh('mkdir -p /sdcard/Pictures/Screenshots;screencap -p /sdcard/Pictures/Screenshots/Screenshot_20270101.png;am broadcast -a android.intent.action.MEDIA_SCANNER_SCAN_FILE -d file:///sdcard/Pictures/Screenshots/Screenshot_20270101.png');n=wait(lambda:json.loads(K("Android.shots(5,0)") or '[]'),15,1)
ok(n and n[0]['w']>300 and n[0]['th'].startswith('data:image/jpeg'),'السكرين وصل للحافظة',(str(n)[:200],sh('ls -la /sdcard/Pictures/Screenshots /sdcard/DCIM/Screenshots 2>&1 | tail -5')))
K("canImg=true;onShot()");time.sleep(1);shot('10_shotchip');K("open_('clip')");time.sleep(1);shot('11_clip');ok(K("document.querySelectorAll('.sh div').length>=1"),'السكرين داخل الحافظة')
if n:
    K(f"pasteShot('{n[0]['id']}')");time.sleep(2);print('لصق:',K("$('toast').textContent"));ok('com.mykb.files' in sh('dumpsys clipboard | head -60') or K("$('toast').textContent"),'اللصق في خانة ما تقبل صور ينسخها')
# خلط الخانات: نفس الخطأ القديم
sh('input keyevent 4');time.sleep(1);H("while(ST_.length>1)pop();const me0=ME;open_('auth',{mode:'in'})");time.sleep(1)
tapjs("document.querySelectorAll('.full input.in')[0]");time.sleep(3);K("[...'user@gmail.com'].forEach(type)");time.sleep(1);tapjs("document.querySelectorAll('.full input.in')[1]");time.sleep(3);print('حالة الكيبورد بعد التبديل',K("JSON.stringify([buf,ctx,priv,kind,page])"));ok(K('priv')==True,'يعرف خانة كلمة السر');K("[...'secret1'].forEach(type)");time.sleep(1.5)
a,b=H("document.querySelectorAll('.full input.in')[0].value"),H("document.querySelectorAll('.full input.in')[1].value");ok(a=='user@gmail.com' and b=='secret1','الإيميل ما ينخلط بكلمة السر',(a,b));shot('12_login');H("pop()")
# رسالة للمطوّر، ورده بإشعار
sh('pm grant com.mykb android.permission.POST_NOTIFICATIONS');H("S.set('noteNo','1');open_('talk')");wait(lambda:H("!!document.querySelector('.cmp textarea')"));H("document.querySelector('.cmp textarea').value='عندي سؤال';document.querySelector('.snd').click()");ok(wait(lambda:db('GET','/m/'+u)[1] or {},12),'رسالة المطوّر توصل (كانت خربانة)',H("$('toast').textContent"));time.sleep(1);shot('13_talk')
H("setNotes(true)");time.sleep(2);sh('input keyevent 3');time.sleep(1);T0=int(time.time()*1000)+2000;db('PATCH','/i/'+u,{'l':'انحلت مشكلتك','lf':'o','t':T0,'so':T0});print(sh('cmd jobscheduler run -f com.mykb 7'));ok(wait(lambda:'انحلت مشكلتك' in sh('dumpsys notification --noredact'),20,2),'إشعار الرد',sh('dumpsys jobscheduler com.mykb | head -30')[:600])
sh('am start -n com.mykb/.Main --es go talk');ok(wait(lambda:H("now().name==='talk'"),10),'الإشعار يفتح المحادثة',H('now().name'))
# Google بدون حساب بالجوال: ما يطيح
H("while(ST_.length>1)pop();window.__g=0;A.google().catch(e=>window.__g=e.code+' '+(e.why||''));1");time.sleep(8);shot('14_google');print('Google:',H('window.__g'));sh('input keyevent 4');time.sleep(2);alive('Google ما يطيّح التطبيق')
# اللعبة: السطر ينقلب، ثم تدوير الشاشة
sh('am start -n com.mykb/.Main');H("while(ST_.length>1)pop();S.put('apps',{'com.mykb':1});go('home')");time.sleep(1);tapjs("(e=>e&&!e.hidden?e:document.querySelector('main:not([hidden]) textarea'))(document.querySelector('main:not([hidden]) .spb'))");time.sleep(3);K("[...'سلام هلا'].forEach(type)");time.sleep(1);v=H("document.querySelector('main:not([hidden]) textarea').value");ok(v and v==K("convert('سلام هلا')") and v!='سلام هلا','وضع اللعبة',v);shot('15_game')
sh('settings put system accelerometer_rotation 0; settings put system user_rotation 1');time.sleep(4);shot('16_land');ok(K('scr.w>scr.h'),'الكيبورد بالعرض',K('JSON.stringify(scr)'));ok(K("$('kb').offsetHeight<scr.h*.72"),'طوله مناسب');sh('settings put system user_rotation 0');time.sleep(3);H("S.del('apps')")
# كل صفحات التطبيق تنفتح بدون أخطاء
H("window.__e=[];addEventListener('error',e=>__e.push(e.message));1");
for g in ('kbd','look','social','me'):H(f"go('{g}')");time.sleep(1.6);shot('2_'+g)
for g in ('shop','tasks','settings','langs','size','press','speed','maker','top'):ms=H(f"(async()=>{{const t=performance.now();open_('{g}');await new Promise(r=>requestAnimationFrame(()=>setTimeout(r,0)));return Math.round(performance.now()-t)}})()");print('فتح',g,ms,'ms');time.sleep(1.4);shot('3_'+g);H('goBack()')
ok(H("__e.length")==0,'بدون أخطاء بالصفحات',H('__e.join()'));alive();ok(H('App.crash()')=='','بدون انهيار أو تعليق',H('App.crash()'));print('تجمّدات التطبيق:',sh(f'logcat -d --pid={pid()} | grep -E "Skipped|ANR|FATAL" | tail -20'));print('إصلاحات الكيبورد:',sh('logcat -d -s SwiftType | tail -8'));print('عمليات ثانية:',sh('logcat -d | grep Skipped | grep -v " '+pid()+' " | tail -4'))
# تغيير لغة التطبيق بزر التأكيد، والكيبورد يتبعها
H("open_('lang')");time.sleep(1);H("[...document.querySelectorAll('.lgs button')].find(b=>b.textContent.includes('Türkçe')).click()");time.sleep(.6);ok(H("UI")=='ar','ما تتغير اللغة قبل التأكيد');shot('5_lang_pick')
H("[...document.querySelectorAll('main:not([hidden]) .btn')].pop().click()");ok(wait(lambda:H("UI==='tr'&&document.documentElement.dir==='ltr'&&typeof go==='function'&&!!now()"),20),'اللغة تتغير بعد التأكيد',H('UI'));time.sleep(1.5);shot('6_tr_home')
H("go('social')");time.sleep(2);shot('6_tr_social');H("go('home')");time.sleep(.5);tapjs("(e=>e&&!e.hidden?e:document.querySelector('main:not([hidden]) textarea'))(document.querySelector('main:not([hidden]) .spb'))");time.sleep(3);ok(wait(lambda:K("UI==='tr'"),10),'الكيبورد يتبع لغة التطبيق',K('UI'));K("open_('set')");time.sleep(1);shot('6_tr_kb')
sh('input keyevent 3');time.sleep(2);sh('input swipe 360 1300 360 300 300');time.sleep(3);shot('7_drawer');sh('am start -n com.mykb/.Main');time.sleep(2)
ok(H('App.crash()')=='','بدون انهيار بالنهاية',H('App.crash()'));alive('التطبيق حي للنهاية')
finish()
