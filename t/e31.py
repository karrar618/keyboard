import sys;sys.path.insert(0,'t')
from dev import *
import traceback,os,json,unicodedata
def _stop(t,v,tb):
    RES.append((False,'الفحص وقف'));print('✗✗ الفحص وقف',''.join(traceback.format_exception(t,v,tb))[-1500:])
    print('سجل النظام:',sh('logcat -d -b crash | tail -40')[-1500:],sh('logcat -d | grep -iE "mlkit|translate|SwiftType|lmkd|has died|FATAL|Renderer" | tail -30')[-3500:])
    try:shot('zz_stop');emit()
    except Exception as e:print(e)
    print('النتيجة',len(RES),'فشل',[n for c,n in RES if not c]);sys.stdout.flush();os._exit(1)
sys.excepthook=_stop
J=json.dumps
AR=lambda s:any('\u0600'<=c<='\u06ff' for c in s or '')
LAT=lambda s:any('a'<=c.lower()<='z' for c in s or '')
def btn(label):return f"[...document.querySelectorAll('#bar button')].find(b=>b.getAttribute('aria-label')===T({J(label)}))"
BOTTOM=None
def calib():
    """يعرف وين حافة الكيبورد السفلى بالشاشة من ضغطة إصبع حقيقية"""
    global BOTTOM
    for k in range(3):
        K("window.__ky=null;addEventListener('pointerdown',e=>{window.__ky=[e.clientY,innerHeight]},{capture:true,once:true});1")
        cy=1520-int(75*D);sh(f'input tap 360 {cy}');time.sleep(1);ky=K('window.__ky')
        if ky:BOTTOM=cy+(ky[1]-ky[0])*D;return ky
        kbup()
def scr(el):
    r=json.loads(K(f"(()=>{{const r=({el}).getBoundingClientRect();return JSON.stringify([r.left+r.width/2,r.top+r.height/2,innerHeight])}})()"))
    return int(r[0]*D),int(BOTTOM-(r[2]-r[1])*D)
def ktap(el,pause=1.2):
    x,y=scr(el);sh(f'input tap {x} {y}');time.sleep(pause)
def shown():return 'mInputShown=true' in sh('dumpsys input_method | grep mInputShown')
def kbup():
    """المحاكي أحياناً يسكّر الكيبورد (مثلاً بعد السكرين شوت)، نرجّعه بضغطة على الخانة"""
    for k in range(5):
        if shown():return True
        if H("!!document.querySelector('main:not([hidden]) textarea')")!=True:H("go('home');shut()");time.sleep(1)
        tapjs("(e=>e&&!e.hidden?e:document.querySelector('main:not([hidden]) textarea'))(document.querySelector('main:not([hidden]) .spb'))");time.sleep(2)
    return shown()
def bar(label):
    """يضغط زر بالشريط بالإصبع، ولو الشريط مخبّي ورا الاقتراحات يفتحه أول"""
    if not K(f"!!({btn(label)})") and K(f"!!({btn('الأدوات')})"):ktap(btn('الأدوات'))
    if not K(f"!!({btn(label)})"):return False
    ktap(btn(label));return True
val=lambda:H("document.querySelector('main:not([hidden]) textarea').value")
def field(text=''):
    H(f"document.querySelector('main:not([hidden]) textarea').value={J(text)}");K("clearLine()");time.sleep(.6)
boot()
import dev;D=dev.D;print('density',D)  # الكثافة تتعرف وقت التشغيل
sh('logcat -c');sh('settings put secure show_ime_with_hard_keyboard 1')
sh('am start -n com.mykb/.Main');ok(wait(lambda:H("typeof begin==='function'&&!!FULL"),60),'التطبيق يفتح',pages())
H("[...document.querySelectorAll('.full .btn')].pop().click()");ok(wait(lambda:H("document.querySelectorAll('.full .step').length===2")),'خطوات التشغيل')
ime();sh('am start -n com.mykb/.Main');ok(wait(lambda:H("App.state()===2&&now().name==='auth'"),25),'مفعّل',H("App.state()+' '+now().name"))
H("S.set('skip','1');S.set('seenV','3.1.1');goBack()");time.sleep(1.5);ok(wait(lambda:H("now().name==='home'"),10),'الرئيسية',H("now().name"));H("shut()")
print('جوال ضعيف؟',H('App.weak()'))
tapjs("(e=>e&&!e.hidden?e:document.querySelector('main:not([hidden]) textarea'))(document.querySelector('main:not([hidden]) .spb'))");ok(wait(lambda:K("keys.length>30&&!root.classList.contains('off')"),30),'الكيبورد طلع',K('keys.length'));time.sleep(2);shot('01_bar')
ok(K("BARDEF.every(id=>[...document.querySelectorAll('#bar button')].some(b=>b.getAttribute('aria-label')===T(TOOLS[id].n)))"),'ستة أزرار فوق',K("JSON.stringify([...document.querySelectorAll('#bar button')].map(b=>b.getAttribute('aria-label')))"))
ok(bool(calib()),'معايرة اللمس');field('')

# ===== الترجمة الحقيقية (ML Kit) =====
K("window.__ev=[];for(const t of ['pointerdown','pointerup','pointercancel','click'])addEventListener(t,e=>__ev.push([t,e.detail,(e.target.closest&&e.target.closest('button')||e.target).className,(e.target.closest&&(e.target.closest('button')||{}).getAttribute||(()=>0)).call(e.target.closest&&e.target.closest('button')||e.target,'aria-label'),Math.round(e.screenX),Math.round(e.screenY),innerHeight,Date.now()%100000]),true);1")
ok(bar('ترجمة'),'زر الترجمة');time.sleep(1);print('أحداث اللمسة:',K('JSON.stringify(__ev)'));ok(K("panel===''"),'ضغطة الترجمة ما تفتح شي ثاني',K('panel'));ok(wait(lambda:K("!document.getElementById('trb').hidden"),8),'مربع الترجمة',K('panel'))
K("[...'السلام عليكم'].forEach(type)");time.sleep(3);shot('02_tr_typing')
if K("!!document.querySelector('#trb .dl')"):
    print('ينزّل العربية',K("document.querySelector('#trb .note').textContent"));K("document.querySelector('#trb .dl').click()")
v=wait(lambda:(lambda x:x if LAT(x) else None)(val()),240,3)
ok(v,'الترجمة الحقيقية: عربي إلى إنجليزي',(val(),K("$('trb').textContent"),logs('mlkit|Tr|translate')));print('الترجمة:',v);time.sleep(1);shot('03_tr_done')
bar_swap="document.querySelector('.trh button[aria-label=\"'+T('بدّل اللغتين')+'\"]')"
K(f"(()=>{{const b={bar_swap};b.click()}})()");time.sleep(1);K("trClear()");time.sleep(.5);field('')
K("[...'Where is the shop'].forEach(type)");v=wait(lambda:(lambda x:x if AR(x) else None)(val()),60,2);ok(v,'إنجليزي إلى عربي',(val(),K("$('trb').textContent")));print('الترجمة:',v)
K("trClose()");time.sleep(1);ok(K("document.getElementById('trb').hidden"),'يتسكر')

# ===== رسالة منسوخة =====
field('');H("App.copy('Good night my friend, see you tomorrow')")
ok(wait(lambda:K("!!document.querySelector('#bar .pst.trc')"),10),'زر ترجم جنب النسخة',K("$('bar').textContent"));shot('04_chip')
ktap("document.querySelector('#bar .pst.trc')")
v=wait(lambda:(lambda x:x if AR(x) else None)(K("(document.querySelector('.rxt')||{}).textContent")),60,2);ok(v,'ترجمة المنسوخ للعربي',K("$('panel').textContent"));print('الترجمة:',v);time.sleep(.5);shot('05_rx')
K("open_('')");time.sleep(.8)

# ===== الحافظة: نصوص وسكرينات بصفحتين، والسحب من فوق الصور =====
H("App.shots(true)");time.sleep(2);field('')
for i in range(5):sh('input keyevent 120');time.sleep(2.2)
n=wait(lambda:(lambda x:x if len(x)>=3 else None)(json.loads(K("Android.shots(12,0)") or '[]')),20,1);ok(n,'السكرينات وصلت',K("Android.shots(12,0).length"));time.sleep(9);ok(kbup(),'الكيبورد يرجع بعد السكرين')
K("for(let i=0;i<6;i++)clips.push('نص '+i);1");ok(bar('الحافظة'),'زر الحافظة');time.sleep(1.5)
ok(K("document.querySelectorAll('.ctabs button').length===2&&!!document.querySelector('.clip')"),'النصوص أول',K("$('panel').textContent"));shot('05_clip')
ktap("document.querySelectorAll('.ctabs button')[1]",1);ok(K("document.querySelectorAll('.sh .im').length>=3"),'صفحة السكرينات');shot('06_shots')
print('ارتفاع اللوحة',K("[$('panel').scrollHeight,$('panel').clientHeight].join()"))
K("open_('')");ok(K("!TOOLS.shot&&!('ocr' in Android&&/native/.test(Android.ocr))"),'ترجمة الصور انشالت')
K("emoTab='face';open_('emoji')");time.sleep(1);shot('06_faces');K("open_('')");time.sleep(1)
# خانة السطر الجديد فيها يرسل: الكيبورد يعرفها من أندرويد وما ينزّل سطر
field('');ok(K("one===false"),'الخانة الكبيرة: أسطر',K('one'))
H("open_('search')");time.sleep(1.5);tapjs("document.querySelector('main:not([hidden]) input')");time.sleep(2.5)
ok(wait(lambda:K("one===true"),10),'خانة سطر واحد انعرفت',(K('one'),H("now().name")))
K("cfg.fix=cfg.rev=cfg.wrap=true;[...'هذي رسالة طويلة حتى نشوف هل الكيبورد ينزل سطر لحاله أو يبقى بنفس السطر وما يرسل شي'].forEach(type)");time.sleep(1.5)
v=H("document.querySelector('main:not([hidden]) input').value");ok(len(v)>60 and '\n' not in v and '\u2028' not in v and '\n' not in K("convert(buf)") and K("!root.classList.contains('off')"),'رسالة طويلة بدون سطر جديد',(v,K('convert(buf)')));shot('06_one')
K("loadCfg();clearLine()");H("go('home');shut()");time.sleep(1);ok(kbup(),'الكيبورد يرجع')
# الإعدادات السريعة: شاشة وحدة
field('');ok(bar('إعدادات سريعة'),'الإعدادات السريعة');time.sleep(1)
ok(K("document.querySelectorAll('#panel .qs .mc').length===8&&$('panel').scrollHeight<=$('panel').clientHeight+2"),'٨ مربعات بشاشة وحدة',K("[$('panel').scrollHeight,$('panel').clientHeight].join()"));shot('07_set');K("open_('')");time.sleep(1)
# التطبيق يعيد تشغيل الخانة وهو يكتب: ما تنحط صورة فوق الكيبورد، والضغطة توصل فوراً
field('');sh('logcat -c');K("window.K0=keys[0].el;1")
H("(()=>{const t=document.querySelector('main:not([hidden]) textarea');t.setAttribute('autocorrect','off');t.spellcheck=!t.spellcheck;t.setAttribute('autocapitalize','characters')})()");time.sleep(.3)
ktap("keys.find(k=>k.label==='ب').el",.4);ok(val()=='ب','ضغطة وقت إعادة التشغيل توصل',val())
time.sleep(1.5);log=sh('logcat -d -s SwiftType');print('إعادة تشغيل الخانة:',log[-600:]);ok('still shown' not in log,'بدون صورة فوق الكيبورد وهو يكتب',log)

ok(K("page==='ar'"),'بعد الترجمة ترجع لوحتك',K('page'))

# ===== المايك =====
ok(kbup(),'الكيبورد طالع');field('');ok(bar('المايك'),'زر المايك');time.sleep(5);print('المايك:',K("(document.querySelector('.mst')||{}).textContent"));shot('07_mic')
ok(K("panel==='mic'"),'لوحة المايك',K('panel'));K("open_('')");time.sleep(1);alive('المايك ما يطيّح شي')

# ===== ترتيب الأزرار بالسحب الحقيقي =====
ok(kbup(),'الكيبورد طالع');field('')
ok(bar('المزيد'),'زر المزيد');time.sleep(1);shot('08_more')
a=scr("document.querySelector('.mg [data-id=theme]')");b=scr("document.querySelector('#bar [data-id=clip]')");sh(f'input swipe {a[0]} {a[1]} {b[0]} {b[1]} 900');time.sleep(1.5)
t=K("localStorage.getItem('tools')");ok(t and 'theme' in json.loads(t)['b'],'السحب بالإصبع الحقيقي',(t,a,b));shot('09_moved')
K("localStorage.removeItem('tools');open_('')");time.sleep(1)

# ===== أسطر الألعاب على خانة حقيقية =====
ok(kbup(),'الكيبورد طالع');H("S.put('apps',{'com.mykb':1})");time.sleep(1);field('');ok(wait(lambda:K('cfg.fix===true'),10),'وضع اللعبة',K('cfg.fix'))
S_='يصير ينقرا من فوق لا تحت يا ريت تعدلها وتخلي الكلام اذا صار اكثر من سطر يظهر مرتب'
for c in S_:K(f"type({J(c)})");time.sleep(.04)
time.sleep(1.5);v=val();shot('10_wrap')
def back(line):
    out=[]
    for ch in line:
        if unicodedata.combining(ch) and out:out[-1]+=ch
        else:out.append(ch)
    return unicodedata.normalize('NFKC',''.join(reversed(out)))
got=' '.join(back(x).strip() for x in v.split('\n'))
ok(v.count('\n')>=3 and got==S_,'خانة حقيقية: أسطر مرتبة بدون تكرار',(v.split('\n'),got))
K("(()=>{const m=buf.match(/\\S+\\s*$/);buf=buf.slice(0,-m[0].length);show()})()");time.sleep(1)
got=' '.join(back(x).strip() for x in val().split('\n'));ok(got==S_.rsplit(' ',1)[0],'المسح يبقى مرتب',got)
H("S.put('apps',{});S.set('brk','u')");H("S.put('apps',{'com.mykb':1})");time.sleep(1);field('')
K(f"[...{J(S_)}].forEach(type)");time.sleep(1.5);v=val();ok('\u2028' in v and ' '.join(back(x).strip() for x in v.split('\u2028'))==S_,'الطريقة الثانية على خانة حقيقية',v)
H("S.set('brk','n');S.put('apps',{})");time.sleep(1);field('')

# ===== صفحة الترجمة بالتطبيق =====
sh('input keyevent 4');time.sleep(1.5)
H("open_('tr')");ok(wait(lambda:H("document.querySelector('main:not([hidden])').innerText.includes(trName('ar'))&&!!document.querySelector('main:not([hidden]) .btn')"),20),'اللغة المنزّلة تطلع بالتطبيق',H("document.querySelector('main:not([hidden])').innerText"));time.sleep(1);shot('11_trpage')
H("[...document.querySelectorAll('main:not([hidden]) .btn')].find(b=>b.textContent===T('احذف')).click()");time.sleep(1);H("[...document.querySelectorAll('.sh .btn')].find(b=>b.textContent===T('احذف')).click()");time.sleep(3)
ok(H("![...document.querySelectorAll('main:not([hidden]) .btn')].some(b=>b.textContent===T('احذف'))"),'حذف اللغة',H("document.querySelector('main:not([hidden])').innerText"))

# ===== بدون إذن المايك =====
sh('pm revoke com.mykb android.permission.RECORD_AUDIO');time.sleep(3)
sh('am start -n com.mykb/.Main');ok(wait(lambda:H("typeof go==='function'&&!!now()"),30),'التطبيق يرجع بعد سحب الإذن',pages());H("go('home');shut()");time.sleep(1)
tapjs("(e=>e&&!e.hidden?e:document.querySelector('main:not([hidden]) textarea'))(document.querySelector('main:not([hidden]) .spb'))");wait(lambda:K("keys.length>30&&!root.classList.contains('off')"),30);time.sleep(2)
ok(bar('المايك'),'زر المايك بدون إذن');time.sleep(3);print('بدون إذن:',K("(document.querySelector('.mst')||{}).textContent"));ok(K("!!document.querySelector('.micp .dl')"),'يطلع زر اسمح',K("$('panel').textContent"));shot('12_noperm')
ktap("document.querySelector('.micp .dl')",.5);time.sleep(4);shot('13_permdialog');alive('طلب الإذن ما يطيّح');sh('input keyevent 4');time.sleep(2)
ok(H('App.crash()')=='','بدون انهيار أو تعليق',H('App.crash()'));alive('التطبيق حي للنهاية')

# ===== فتح فوري: صورة الكيبورد تبان والضغطة عليها تنحسب =====
still_log=lambda:sh('logcat -d -s SwiftType')
sh('am start -n com.mykb/.Main');wait(lambda:H("typeof go==='function'&&!!now()"),30);H("go('home');shut()");time.sleep(1)
ok(kbup(),'الكيبورد طالع');K("open_('')");K("go('ar')");field('');time.sleep(3)
ok(K("panel===''&&page==='ar'"),'لوحة الحروف العربية',K("panel+' '+page"))
key=scr("keys.find(k=>k.label==='ب').el")
sh('input keyevent 4');time.sleep(2)
K("onOpen=()=>{throw new Error('فحص')}");sh('logcat -c')
tapjs("(e=>e&&!e.hidden?e:document.querySelector('main:not([hidden]) textarea'))(document.querySelector('main:not([hidden]) .spb'))");time.sleep(1.2)
ok(wait(lambda:'still shown' in still_log(),10),'تبان صورة الكيبورد بدل الانتظار',still_log());shot('14_still')
sh(f'input tap {key[0]} {key[1]}')
ok(wait(lambda:val()=='ب',30),'الضغطة على الصورة تنكتب أول ما تجهز الصفحة',(val(),still_log()));time.sleep(1);shot('15_after')
print(still_log())

# ===== العرض مات أو النظام طفّى التطبيق والكيبورد مخفي: يتجهّز من نفسه =====
kb_page=lambda:any('keyboard.html' in p.get('url','') for p in pages())
sh('input keyevent 4');time.sleep(2)
# ===== الرسالة الصوتية بالشات: التسجيل الحقيقي من المايك =====
sh('pm grant com.mykb android.permission.RECORD_AUDIO');sh('am start -n com.mykb/.Main');wait(lambda:H("typeof go==='function'&&!!now()"),30);H("go('home');shut()");K("open_('')") if K("panel!==''") else None
H("window.__rec=[];window.onRec=(s,d,n)=>__rec.push([s,(d||'').slice(0,30),(d||'').length,n]);App.recStart();1");ok(wait(lambda:H("__rec.length")>0,8),'التسجيل يبدأ',H("JSON.stringify(__rec)"));time.sleep(3);H("App.recStop(true);1");wait(lambda:H("__rec.length")>1,10)
r=json.loads(H("JSON.stringify(__rec)"));print('التسجيل:',r);ok(len(r)>1 and r[-1][0]=='ok' and r[-1][1].startswith('data:audio/mp4;base64,') and 2000<r[-1][2]<400000 and r[-1][3]>=2,'الصوت يطلع ملف صغير',r)
ok(H("new Promise(res=>{const a=new Audio();let d='';window.onRec=(s,x)=>{if(s==='ok'){a.onloadedmetadata=()=>res('ok '+a.duration);a.onerror=()=>res('err');a.src=x}};App.recStart();setTimeout(()=>App.recStop(true),2500);setTimeout(()=>res('timeout'),9000)})").startswith('ok'),'الصوت يشتغل بالمشغّل')
H("window.onRec=()=>{};attachSheet(()=>{},()=>{});1");time.sleep(1.5);shot('12_stickers');H("shut()")
subprocess.run(['adb','root'],capture_output=True);time.sleep(4);subprocess.run(['adb','wait-for-device'],timeout=60)
sh("for p in $(ps -A -o PID,NAME | grep sandboxed_process | awk '{print $1}'); do kill -9 $p; done");time.sleep(6)
ok(wait(kb_page,15),'بعد موت العرض ينبني من نفسه',pages())
old=pid();sh(f'kill -9 {old}');time.sleep(8)
ok(wait(lambda:pid() not in ('',old) and kb_page(),25),'بعد إطفاء التطبيق يتجهّز من نفسه',(old,pid(),sh('logcat -d | grep -iE "SwiftType|has died|InputMethod" | tail -20')))
sh('am start -n com.mykb/.Main');wait(lambda:H("typeof go==='function'&&!!now()"),40);H("go('home');shut()");time.sleep(1)
ok(kbup(),'الكيبورد يطلع بعد الإطفاء');field('');time.sleep(.5);ktap("keys.find(k=>k.label==='ب').el");ok(val()=='ب','ويكتب',val())
finish()
