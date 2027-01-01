import sys;sys.path.insert(0,'t')
from dev import *
import time,json
boot()
sh('logcat -c');sh('settings put secure show_ime_with_hard_keyboard 1')
sh('am start -n com.mykb/.Main');ok(wait(lambda:H("typeof begin==='function'&&!!FULL"),60),'التطبيق يفتح',pages())
H("[...document.querySelectorAll('.full .btn')].pop().click()");ok(wait(lambda:H("document.querySelectorAll('.full .step').length===2")),'خطوات التشغيل')
ime();sh('am start -n com.mykb/.Main');ok(wait(lambda:H("App.state()===2&&now().name==='auth'"),25),'مفعّل')
H("S.set('skip','1');S.set('seenV','3.1.1');goBack()");time.sleep(1.5);ok(wait(lambda:H("now().name==='home'"),10),'الرئيسية');H("shut()")
tapjs("document.querySelector('main:not([hidden]) textarea')");ok(wait(lambda:K("keys.length>30&&!root.classList.contains('off')"),30),'الكيبورد طلع');time.sleep(3)
ps=pages();print('PAGES',[(p['url'][-40:],p['id'][:6],p.get('description','')[:160]) for p in ps])
kb=[p for p in ps if 'keyboard.html' in p['url']]
import websocket
def evp(p,js):
    w=websocket.create_connection(p['webSocketDebuggerUrl'],suppress_origin=True,timeout=30)
    w.send(json.dumps({'id':1,'method':'Runtime.evaluate','params':{'expression':js,'returnByValue':True}}))
    while True:
        r=json.loads(w.recv())
        if r.get('id')==1:break
    w.close();return r.get('result',{}).get('result',{}).get('value')
for p in kb:
    print('KB',p['id'][:6],evp(p,"JSON.stringify([innerWidth,innerHeight,devicePixelRatio,document.visibilityState,$('kb').getBoundingClientRect().top,$('k').getBoundingClientRect().top])"))
    evp(p,"window.__ev=[];['pointerdown','touchstart','click'].forEach(t=>addEventListener(t,e=>__ev.push([t,Math.round((e.clientY??e.touches?.[0]?.clientY)||0)]),{capture:true,passive:true}));1")
for y in [1383,1300,1200,1100,1000]:
    for p in kb:evp(p,"__ev.length=0")
    sh(f'input tap 360 {y}');time.sleep(1.5)
    print('TAP',y,[evp(p,"JSON.stringify(__ev)") for p in kb],'val=',H("document.querySelector('main:not([hidden]) textarea')?.value"),'shown=','mInputShown=true' in sh('dumpsys input_method | grep mInputShown'))
print('WIN',sh('dumpsys window windows | grep -A22 "InputMethod}" | grep -E "Window #|mFrame|frame=|Requested|touchable|Surface: shown|mHasSurface" | head -30'))
print('INPUT',sh('dumpsys input | grep -B1 -A6 "InputMethod" | grep -E "name=|frame=|touchableRegion|visible|flags|inputConfig" | head -40'))
sh('input tap 360 1383');time.sleep(1)
print('LOG',sh('logcat -d | grep -iE "InputDispatcher|Dropping|not responding|ANR|chromium.*touch" | tail -20'))
shot('d1');finish()
