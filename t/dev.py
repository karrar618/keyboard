import subprocess,re,time,json,urllib.request,websocket,os
os.makedirs('t/out',exist_ok=True)
def sh(c,t=60):
    try:
        r=subprocess.run(['adb','shell',c],capture_output=True,text=True,timeout=t);return r.stdout+(('[err] '+r.stderr) if r.stderr.strip() else '')
    except Exception as e:return 'ERR '+str(e)
def pid():return sh('pidof com.mykb').strip().split(' ')[0]
def pages():
    for k in range(4): # المحاكي أحياناً يقطع الاتصال لحظة
        try:
            subprocess.run(['adb','forward','tcp:9222','localabstract:webview_devtools_remote_'+pid()],capture_output=True)
            return json.load(urllib.request.urlopen('http://127.0.0.1:9222/json',timeout=15))
        except Exception:
            if k==3:raise
            time.sleep(1.5)
def ev(which,js,timeout=30):
    for k in range(3):
        p=[x for x in pages() if which in x.get('url','')]
        if not p:return 'NO PAGE '+which
        try:w=websocket.create_connection(p[0]['webSocketDebuggerUrl'],suppress_origin=True,timeout=timeout);break
        except Exception:
            if k==2:raise
            time.sleep(1.5)
    w.send(json.dumps({'id':1,'method':'Runtime.evaluate','params':{'expression':js,'returnByValue':True,'awaitPromise':True}}))
    while True:
        r=json.loads(w.recv())
        if r.get('id')==1:break
    w.close();r=r.get('result',{})
    if 'exceptionDetails' in r:return 'EXC '+str(r['exceptionDetails'].get('exception',{}).get('description'))[:300]
    return r.get('result',{}).get('value')
SHOTS=[]
def shot(n,w=480):
    from PIL import Image
    import io
    b=subprocess.run(['adb','exec-out','screencap','-p'],capture_output=True,timeout=60).stdout
    try:
        i=Image.open(io.BytesIO(b)).convert('RGB');i=i.resize((w,round(i.height*w/i.width)) if i.height>i.width else (round(i.width*w/i.height),w));i.save(f't/out/{n}.jpg',quality=72);SHOTS.append(n)
    except Exception as e:print('shot fail',n,repr(e))
def emit():
    import base64
    for n in SHOTS:
        b=base64.b64encode(open(f't/out/{n}.jpg','rb').read()).decode();print('@@FILE '+n+'.jpg')
        for k in range(0,len(b),4000):print(b[k:k+4000])
        print('@@END')
def ime():
    sh('settings put secure show_ime_with_hard_keyboard 1')
    print('list',sh('ime list -a -s').split())
    for k in range(12):
        r=sh('ime enable com.mykb/.Kb')
        if 'now enabled' in r or 'already' in r:break
        time.sleep(3)
    print('try',k,r.strip(),'|',sh('ime set com.mykb/.Kb').strip(),'|',sh('settings get secure default_input_method').strip())
    if k==11:print(sh('dumpsys package com.mykb | grep -iE -A4 "InputMethod|stopped|userState|User 0" | head -40'),sh('dumpsys input_method | head -60'),sh('logcat -d | grep -iE "InputMethod|com.mykb" | tail -30'))
def install(apk):print(subprocess.run(['adb','install','-r','-g',apk],capture_output=True,text=True).stdout.strip())

API=0;D=1.0;RES=[];TOP=None
def boot(apk='t/app.apk'):
    global API,D
    sh('settings put global hide_error_dialogs 1');sh('wm size 720x1520');sh('wm density 293');time.sleep(6)
    install(apk);API=int(sh('getprop ro.build.version.sdk').strip() or 0);D=float(re.search(r'(\d+)\s*$',sh('wm density')).group(1))/160
    print('android',sh('getprop ro.build.version.release').strip(),'API',API,'webview',sh('dumpsys package com.google.android.webview | grep versionName | head -1').strip(),'density',D)
def ok(c,name,info=''):
    RES.append((bool(c),name));print(('  ok ' if c else '✗✗ ')+name,'' if c else str(info)[:400],flush=True);return c
def wait(f,t=20,step=.5):
    e=time.time()+t;v=None
    while time.time()<e:
        try:
            v=f()
            if v and not (isinstance(v,str) and v.startswith(('NO PAGE','EXC'))):return v
        except Exception as x:v=repr(x)
        time.sleep(step)
    return None
H=lambda js,**k:ev('home.html',js,**k)
K=lambda js,**k:ev('keyboard.html',js,**k)
def tapjs(expr,active=True):
    """يضغط على منتصف عنصر بالشاشة الفعلية. أول مرة يعرف ارتفاع شريط الحالة من مكان الضغطة نفسها"""
    global TOP
    H(f"({expr}).scrollIntoView({{block:'center'}})");time.sleep(.3)
    r=json.loads(H(f"(()=>{{const r=({expr}).getBoundingClientRect();return JSON.stringify([r.left+r.width/2,r.top+r.height/2,r.width,r.height])}})()"))
    for off in ([TOP] if TOP is not None else [])+[0,24*D,28*D,36*D,48*D,52*D,66,132]:
        H("window.__hit=null;window.__hy=0;addEventListener('pointerdown',e=>{window.__hit=e.target;window.__hy=e.clientY},{capture:true,once:true});1");sh(f'input tap {int(r[0]*D)} {int(r[1]*D+off)}');time.sleep(.8)
        if H(f"(()=>{{const e={expr};return !!window.__hit&&(e===window.__hit||e.contains(window.__hit))}})()")==True:
            if TOP is None:TOP=off+(r[1]-float(H('window.__hy')))*D
            return True
    print('tap failed',expr[:80],r);return False
def logs(p):return sh(f'logcat -d | grep -E "{p}" | tail -20')
def alive(name='التطبيق حي'):
    c=sh('logcat -d -b crash | tail -40').strip();return ok(pid() and 'com.mykb' not in c,name,c[-900:])
def finish():
    emit();b=[n for c,n in RES if not c];print('النتيجة',len(RES),'فشل',len(b),b);sys.exit(1 if b else 0)
import sys
