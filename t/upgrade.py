# تحديث فوق النسخة المنشورة 3.1.1 مثل ما يسوي الناس
import sys;sys.path.insert(0,'t')
import dev
from dev import *
from fbx import *
import urllib.request
urllib.request.urlretrieve('https://github.com/karrar618/keyboard/releases/download/v3.1.1-112/SwiftType.apk','t/old.apk')
dev.install=lambda apk:print(subprocess.run(['adb','install','-r',apk],capture_output=True,text=True).stdout.strip())
ready();boot('t/old.apk')
def ui():
    sh('uiautomator dump /sdcard/u.xml');x=sh('cat /sdcard/u.xml');return [(m[1] or m[2],[int(v) for v in re.findall(r'\d+',m[3])]) for m in re.finditer(r'text="([^"]*)"[^>]*?content-desc="([^"]*)"[^>]*?bounds="([^"]+)"',x) if m[1] or m[2]]
def press(*names,tries=4):
    l=[]
    for _ in range(tries):
        l=ui()
        for n in names:
            for t,b in l:
                if n in t:sh(f'input tap {(b[0]+b[2])//2} {(b[1]+b[3])//2}');time.sleep(2);return t
        time.sleep(1.5)
    print('ما لقيت',names,[t[:30] for t,_ in l][:30]);return None
ver=lambda:sh('dumpsys package com.mykb | grep -m2 -E "versionName|versionCode"').split()
print('قبل',ver());sh('am start -n com.mykb/.Main');time.sleep(7);shot('u1');print('نصوص',[t[:24] for t,_ in ui()][:25]);print('ضغط',press('العربية'),press('تأكيد'));time.sleep(1.5);print('ضغط',press('تخطي'));time.sleep(1);shot('u2')
ime();sh('am start -n com.mykb/.Main');time.sleep(3);shot('u3');print('نصوص',[t[:24] for t,_ in ui()][:25])
print('ضغط',press('تخطي'));time.sleep(1.5);shot('u4');sh('input keyevent 4');time.sleep(1)
print(subprocess.run(['adb','install','-r','t/app.apk'],capture_output=True,text=True).stdout.strip());v=ver();print('بعد',v);ok(any('3.2' in x for x in v),'انثبتت فوق القديمة',v)
ok('com.mykb/.Kb' in sh('settings get secure default_input_method'),'الكيبورد يبقى مختار',sh('settings get secure default_input_method'))
sh('am start -n com.mykb/.Main');ok(wait(lambda:H("typeof go==='function'&&VER==='3.2'&&!!now()"),30),'التطبيق يفتح',pages());time.sleep(2.5);shot('u5')
print('محفوظ',H("JSON.stringify(Object.fromEntries(Object.keys(localStorage).map(k=>[k,String(localStorage.getItem(k)).slice(0,40)])))"));print('الشاشة',H("(window.SH?'ورقة ':'')+(FULL?'بداية ':'')+now().name"),H('UI'))
ok(H("!FULL&&S.get('ob','')==='x'"),'ما يرجع من البداية: اللي سواه بالنسخة القديمة محفوظ');ok(H("UI==='ar'&&App.state()===2"),'الإعدادات باقية',H("UI+App.state()"));H("shut();if(FULL)FULL.close();go('home')");time.sleep(1)
tapjs("(e=>e&&!e.hidden?e:document.querySelector('main:not([hidden]) textarea'))(document.querySelector('main:not([hidden]) .spb'))");ok(wait(lambda:K("keys.length>30&&!root.classList.contains('off')"),25),'الكيبورد يطلع بعد التحديث');time.sleep(1);K("[...'هلا'].forEach(type)");ok(wait(lambda:H("document.querySelector('main:not([hidden]) textarea').value")=='هلا',6),'يكتب بعد التحديث',H("document.querySelector('main:not([hidden]) textarea').value"));shot('u6')
print('إصلاحات',sh('logcat -d -s SwiftType | tail -5'));alive();finish()
