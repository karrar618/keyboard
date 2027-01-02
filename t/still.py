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
        if shown() and K("!root.classList.contains('off')"):time.sleep(.5);return True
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
H("S.set('skip','1');S.set('seenV','3.2');goBack()");time.sleep(1.5);ok(wait(lambda:H("now().name==='home'"),10),'الرئيسية',H("now().name"));H("shut()")

tapjs("(e=>e&&!e.hidden?e:document.querySelector('main:not([hidden]) textarea'))(document.querySelector('main:not([hidden]) .spb'))");ok(wait(lambda:K("keys.length>30&&!root.classList.contains('off')"),30),'الكيبورد طلع');time.sleep(2);calib() if 'calib' in globals() else None

# ===== الكيبورد ما ينام: كل مرة يطلع لازم يرسم بسرعة ويقبل الضغط، مهما كانت طريقة الفتح =====
LOG=lambda:sh("logcat -d -v time -s SwiftType")
def ev_():
    """كل فتحة وكم أخذت لين انرسمت، بالأجزاء من الألف"""
    import datetime
    o={};out=[];t0=lambda l:datetime.datetime.strptime(l[:18],'%m-%d %H:%M:%S.%f')
    for l in LOG().split('\n'):
        m=re.search(r'open (\d+)',l)
        if m:o[m[1]]=t0(l)
        m=re.search(r'painted (\d+)$',l.strip())
        if m and m[1] in o:out.append(round((t0(l)-o.pop(m[1])).total_seconds()*1000))
    return out,list(o)
def state(tag):
    v=K("new Promise(r=>{let n=0;const t=performance.now();(function f(){n++;if(performance.now()-t<600)requestAnimationFrame(f);else r(JSON.stringify([document.visibilityState,n]))})();setTimeout(()=>r(JSON.stringify([document.visibilityState,n,'timeout'])),1500)})");L=LOG()
    return ok('visible' in str(v) and 'timeout' not in str(v),tag+': صاحي ويرسم',(v,L[-900:]))
def press(tag,sel="document.querySelector('main:not([hidden]) textarea')"):
    """ضغطة إصبع حقيقية، وكم تأخذ لين تنكتب"""
    H(f"({sel}).value=''");K("clearLine()");time.sleep(.3);x,y=scr("keys.find(k=>k.label==='ب').el");t=time.time();sh(f'input tap {x} {y}');ok(wait(lambda:'ب' in (H(f"({sel}).value") or ''),6,.1),tag+': الضغطة تنكتب',(H(f"({sel}).value"),LOG()[-700:]));print('   ',tag,'وصلت بعد',round(time.time()-t,2),'ثانية')
ok(bool(calib()),'معايرة');MAXT=[]
for r in range(3):
    print('======== جولة',r)
    sh('logcat -c');sh('input keyevent 3');time.sleep(2.5);sh('am start -n com.mykb/.Main');time.sleep(2);ok(kbup(),f'{r} يرجع بعد الرئيسية');state(f'{r} بعد الرئيسية');press(f'{r} بعد الرئيسية')
    sh('input keyevent 4');time.sleep(.25 if r else 1.5);ok(kbup(),f'{r} بعد الإخفاء');state(f'{r} بعد الإخفاء');press(f'{r} بعد الإخفاء')
    H("open_('search')");time.sleep(1.2);tapjs("document.querySelector('main:not([hidden]) input')");time.sleep(1.5);ok(shown(),f'{r} خانة البحث');state(f'{r} خانة ثانية');press(f'{r} خانة ثانية',"document.querySelector('main:not([hidden]) input')")
    K("cfg.fix=cfg.rev=cfg.wrap=true;[...'هذي رسالة طويلة حتى نشوف هل الكيبورد ينزل سطر لحاله أو يبقى بنفس السطر وما يرسل شي'].forEach(type)");time.sleep(1);shot(f'{r}_one');K("loadCfg();clearLine()")
    for n in range(4):sh('input keyevent 4');time.sleep(.15);tapjs("document.querySelector('main:not([hidden]) input')") if H("now().name")=='search' else None
    time.sleep(1);H("go('home');shut()");time.sleep(1);ok(kbup(),f'{r} يرجع للرئيسية');state(f'{r} تبديل سريع');press(f'{r} تبديل سريع')
    field('');ok(bar('إعدادات سريعة'),f'{r} الإعدادات');time.sleep(1);ok(K("document.querySelectorAll('#panel .qs .mc').length===8"),f'{r} لوحة الإعدادات',K("[panel,root.classList.contains('off')].join()"));shot(f'{r}_set');K("open_('')");time.sleep(.6)
    T_,left=ev_();MAXT+=T_;L=LOG();print('الفتحات بالأجزاء من الألف:',T_,'بدون رسم',left);print('\n'.join(l for l in L.split('\n') if re.search('still|asleep|recover',l)))
MAXT.sort();print('كل الفتحات',len(MAXT),'الوسط',MAXT[len(MAXT)//2] if MAXT else '-','الأبطأ',MAXT[-3:]);ok(MAXT and MAXT[-1]<2500,'ولا فتحة تأخرت',MAXT)
finish()
