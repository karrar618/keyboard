# تحديث حقيقي من نسخة لنسخة: الجوال ينزّلها ويركّبها لحاله، والكيبورد والإعدادات يبقون
import sys;sys.path.insert(0,'t')
from dev import *
import traceback,threading,http.server,functools,shutil
def _stop(t,v,tb):
    ok(False,'الفحص وقف',''.join(traceback.format_exception(t,v,tb))[-1200:]);print(sh('logcat -d | grep -iE "PackageInstaller|PackageManager|com.mykb|SwiftType" | tail -40')[-5000:])
    try:shot('zz');emit()
    except Exception as e:print(e)
    print('النتيجة',len(RES),'فشل',[n for c,n in RES if not c]);sys.stdout.flush();os._exit(1)
sys.excepthook=_stop
os.rename('t/up/SwiftType.bin','t/up/SwiftType.apk');NOTE={'ar':'نسخة الفحص'}
def publish(v):json.dump({'v':v,'n':NOTE},open('t/up/version.json','w'))
publish('3.1.1')
HITS=[]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):HITS.append(s.path)
threading.Thread(target=http.server.ThreadingHTTPServer(('0.0.0.0',8123),functools.partial(Q,directory='t/up')).serve_forever,daemon=True).start()
import dev
boot();API=dev.API;H=lambda c,t=30:ev('home.html',c,t);K=lambda c:ev('keyboard.html',c)
ver=lambda:(re.search(r'versionName=(\S+)',sh('dumpsys package com.mykb')) or [0,''])[1]
def app(extra=''):sh('am start -n com.mykb/.Main '+extra);return wait(lambda:H("typeof begin==='function'"),60)
def noask():return sh('dumpsys window | grep -iE "mCurrentFocus" | head -2')
CASE=os.environ.get('CASE','x')
if API<31: # متصفح هذا المحاكي قديم وما يفتح الصفحة: نفحص التنزيل والإشعار
    sh('am start -n com.mykb/.Main');time.sleep(6);sh('appops set com.mykb REQUEST_INSTALL_PACKAGES allow');time.sleep(2);sh('am start -n com.mykb/.Main');time.sleep(5);publish('9.9');sh('svc wifi enable')
    def go():
        sh('cmd jobscheduler run -f com.mykb 8');time.sleep(6);return 'النسخة الجديدة جاهزة' in sh('dumpsys notification --noredact')
    ok(wait(go,120,2),'أندرويد قديم: ينزل لحاله ويطلع إشعار «جاهزة»',(HITS[-4:],sh('dumpsys jobscheduler com.mykb | head -40')));ok(ver()=='3.1.1','وما يتركّب بدون موافقة',ver());alive()
    print('النتيجة',len(RES),'فشل',[n for c,n in RES if not c]);sys.exit(0 if all(c for c,n in RES) else 1)
app();ime();app();sh('pm grant com.mykb android.permission.POST_NOTIFICATIONS')
H("S.set('ui','ar');S.set('ob','x');S.set('seenV','3.1.1');S.set('skip','1');S.set('theme','neon2');location.reload()");time.sleep(5);ok(ver()=='3.1.1','النسخة القديمة شغالة',ver())
st=lambda:json.loads(H('App.upState()') or '{}')
print('الحالة',st());ok(st()['auto'] and not st()['can'],'قبل الإذن',st())
H("open_('update')");time.sleep(2);shot('01_page');H('App.upAllow()');time.sleep(4);shot('02_allow');ok('Settings' in noask() or 'settings' in noask(),'صفحة إذن أندرويد تنفتح',noask());sh('input keyevent 4');time.sleep(1)
# بدون إذن: إشعار بس
publish('9.9');print(sh('cmd jobscheduler run -f com.mykb 8'));time.sleep(8);n=sh('dumpsys notification --noredact | grep -iE "android.title|android.text" | head -20');ok('نزلت نسخة جديدة' in n and ver()=='3.1.1','بدون إذن: إشعار فقط',n)
sh('appops set com.mykb REQUEST_INSTALL_PACKAGES allow');time.sleep(3);app();time.sleep(3);ok(st()['can'],'بعد الإذن',st());H("App.upSet(true,false)");time.sleep(1)
if CASE=='ask':
    H("App.lang('ar',JSON.stringify({ask:'1'}));open_('update');checkUpdate(true)");time.sleep(1);H('App.upNow()');time.sleep(25);shot('03_ask');ok('nstaller' in noask(),'لو أندرويد يسأل: يطلع سؤال التحديث',noask())
    x=sh('uiautomator dump /sdcard/u.xml >/dev/null; cat /sdcard/u.xml');m=re.search(r'text="(?:UPDATE|Update|INSTALL|Install)"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',x);ok(m,'زر التحديث',x[-800:])
    a=list(map(int,m.groups()));sh(f'input tap {(a[0]+a[2])//2} {(a[1]+a[3])//2}');ok(wait(lambda:ver()=='9.9',90,2),'تحدّث بعد الضغطة',ver())
else:
    # والشاشة شغالة: ينزّل بس، ما يركّب
    print(sh('cmd jobscheduler run -f com.mykb 8'));ok(wait(lambda:st().get('ready')=='9.9',90,2),'نزل لحاله',(st(),HITS[-4:]));time.sleep(6);ok(ver()=='3.1.1','ما يركّب والشاشة شغالة',ver())
    sh('logcat -c');sh('input keyevent 223');r=wait(lambda:ver()=='9.9',90,2);ok(r,'الشاشة انطفت: تركّب لحاله بدون سؤال',(ver(),sh('logcat -d | grep -iE "PackageInstaller|installer" | tail -15')))
    sh('input keyevent 224');sh('wm dismiss-keyguard');time.sleep(5);shot('03_after')
time.sleep(4);ok(sh('settings get secure default_input_method').strip()=='com.mykb/.Kb','الكيبورد يبقى المختار',sh('settings get secure default_input_method'))
n=sh('dumpsys notification --noredact | grep -iE "android.title|android.text" | head -20');ok('تحدّث SwiftType إلى 9.9' in n.replace('String (','').replace(')',''),'إشعار «تحدّث»',n)
app('--es go new');ok(wait(lambda:H("!!SH&&document.body.innerText.includes('وش الجديد في 9.9')"),25),'قائمة الجديد تطلع',H('document.body.innerText.slice(0,300)'));time.sleep(1);shot('04_list')
ok(H("S.get('theme')")=='neon2' and H('VER')=='9.9','الإعدادات باقية',(H("S.get('theme')"),H('VER')));ok(st()['ready']=='','الملف القديم انمسح',st())
H("shut();S.set('seenV','3.1.1')");K("S.set('seenV','3.1.1')");H("go('home')");time.sleep(1)
def up():
    for k in range(4):
        r=json.loads(H("(()=>{const e=document.querySelector('.spb')&&!document.querySelector('.spb').hidden?document.querySelector('.spb'):document.querySelector('main:not([hidden]) textarea');const r=e.getBoundingClientRect();return JSON.stringify([r.left+r.width/2,r.top+r.height/2])})()"))
        tapjs("(e=>e&&!e.hidden?e:document.querySelector('main:not([hidden]) textarea'))(document.querySelector('main:not([hidden]) .spb'))");time.sleep(3)
        if 'mInputShown=true' in sh('dumpsys input_method | grep mInputShown'):return True
ok(up() and wait(lambda:K('keys.length>20'),25),'الكيبورد يشتغل بعد التحديث');ok('تحدّث التطبيق' in str(K("$('bar').textContent")),'وفوق الأزرار سطر الجديد',K("$('bar').textContent"));shot('05_kb')
# زر «حدّث هسة» لما ما فيه جديد
emit();print('النتيجة',len(RES),'فشل',[n for c,n in RES if not c]);sys.exit(0 if all(c for c,n in RES) else 1)
