# فتح التطبيق من الصفر: الشعار ثم الصفحة بدون شاشة سودا
import sys;sys.path.insert(0,'t')
from dev import *
boot();sh('am start -n com.mykb/.Main');wait(lambda:H("typeof begin==='function'"),60);H("S.set('ob','x');S.set('skip','1');S.set('seenV',VER);S.set('ui','ar')");time.sleep(1)
for k in range(2):
    sh('am force-stop com.mykb');time.sleep(2);t=time.time();subprocess.Popen(['adb','shell','am start -n com.mykb/.Main'],stdout=subprocess.DEVNULL)
    for i in range(7):shot(f's{k}_{i}');print(k,i,round(time.time()-t,2))
    print('زمن',sh('logcat -d -s ActivityTaskManager | grep Displayed | tail -1').strip()[-60:]);ok(wait(lambda:H("!!now()"),20),'انفتح')
alive();finish()
