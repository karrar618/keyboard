# الأذونات كما يشوفها الناس: بدون أي إذن ممنوح من قبل
import sys;sys.path.insert(0,'t')
import dev
from dev import *
from fbx import *
dev.install=lambda apk:print(subprocess.run(['adb','install','-r',apk],capture_output=True,text=True).stdout.strip())
ready();boot();from dev import API
def ui():
    sh('uiautomator dump /sdcard/u.xml');x=sh('cat /sdcard/u.xml');return [(m[1],[int(v) for v in re.findall(r'\d+',m[2])]) for m in re.finditer(r'text="([^"]+)"[^>]*?bounds="([^"]+)"',x)]
def press(*names):
    for _ in range(6):
        l=ui()
        for n in names:
            for t,b in l:
                if t.lower()==n.lower():sh(f'input tap {(b[0]+b[2])//2} {(b[1]+b[3])//2}');time.sleep(1.5);return t
        time.sleep(1)
    print('ما لقيت',names,[t for t,_ in l][:20]);return None
sh('am start -n com.mykb/.Main');wait(lambda:H("typeof begin==='function'&&!!FULL"),60);H("S.set('ob','x');S.set('skip','1');S.set('seenV',VER);S.set('ui','ar');location.reload()");time.sleep(4)
ime();sh('am start -n com.mykb/.Main');time.sleep(2)
print('قبل',H('App.shotsState()'),H('App.canNote()'));H("open_('shots')");time.sleep(1);shot('p1')
tapjs("document.querySelector('main:not([hidden]) button.row')");time.sleep(2);shot('p2_dialog');print('ضغطت',press('Allow all','Allow'));time.sleep(1.5);shot('p3_after');ok(H('App.shotsState()')=='on','السكرين يشتغل بعد السماح',H('App.shotsState()'))
if API>=34:
    sh('pm revoke com.mykb android.permission.READ_MEDIA_IMAGES');time.sleep(1);sh('am start -n com.mykb/.Main');wait(lambda:H("typeof go==='function'&&!!now()"),30);H("open_('shots')");time.sleep(1);print('بعد السحب',H('App.shotsState()'));shot('p4_revoked')
H("open_('settings')");time.sleep(1);H("App.askNote()");time.sleep(2);shot('p5_note')
if API>=33:print('ضغطت',press('Allow'));time.sleep(1);ok(H('App.canNote()')==True,'الإشعارات تشتغل بعد السماح',H('App.canNote()'))
alive();finish()
