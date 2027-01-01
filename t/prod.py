# النسخة المنشورة نفسها: تنزل من رابط الناس، تتثبت، تفتح، وتشيك على التحديثات. بدون أي حساب
import sys;sys.path.insert(0,'t')
import dev
from dev import *
import urllib.request
urllib.request.urlretrieve('https://github.com/karrar618/keyboard/releases/latest/download/SwiftType.apk','t/live.apk');print('حجم',os.path.getsize('t/live.apk'))
dev.install=lambda apk:print(subprocess.run(['adb','install','-r',apk],capture_output=True,text=True).stdout.strip())
boot('t/live.apk')
def ui():
    sh('uiautomator dump /sdcard/u.xml');x=sh('cat /sdcard/u.xml');return [(m[1] or m[2],[int(v) for v in re.findall(r'\d+',m[3])]) for m in re.finditer(r'text="([^"]*)"[^>]*?content-desc="([^"]*)"[^>]*?bounds="([^"]+)"',x) if m[1] or m[2]]
def press(*names,tries=5):
    l=[]
    for _ in range(tries):
        l=ui()
        for n in names:
            for t,b in l:
                if n in t:sh(f'input tap {(b[0]+b[2])//2} {(b[1]+b[3])//2}');time.sleep(2);return t
        time.sleep(1.5)
    print('ما لقيت',names,[t[:26] for t,_ in l][:30]);return None
seen=lambda:[t[:40] for t,_ in ui()]
sh('am start -n com.mykb/.Main');time.sleep(9);shot('v1');print(press('تأكيد'));time.sleep(1);shot('v2');ime();sh('am start -n com.mykb/.Main');time.sleep(3);shot('v3');print('بعد التفعيل',seen()[:14])
print(press('تخطي'));time.sleep(1);shot('v4');l=seen();print('الرئيسية',l[:20]);ok(any('مهام اليوم' in x for x in l),'الرئيسية تفتح',l)
print(press('المجتمع'));time.sleep(1.5);print(press('ادخل الشات'));time.sleep(2);shot('v5');l=seen();print('الشات',l[:10]);ok(any('دخول أو حساب جديد' in x for x in l),'الخادم مربوط ويطلب حساب',l)
sh('input keyevent 4');time.sleep(1);print(press('حسابي'));print(press('الإعدادات'));time.sleep(1);sh('input swipe 360 1200 360 700 300');time.sleep(1);print(press('التحديثات'));time.sleep(5);shot('v6');print('التحديث',seen()[:16])
sh('am start -a android.intent.action.INSERT -t vnd.android.cursor.dir/contact');time.sleep(4);press('CANCEL','Cancel','NO THANKS',tries=1);print(press('First name',tries=3));time.sleep(4);shot('v7')
print('إصلاحات',sh('logcat -d -s SwiftType | tail -5'));alive();finish()
