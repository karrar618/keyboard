"""صور وفيديو المراسلة على أندرويد: الإرسال من الجوال عبر القواعد الحقيقية، وملف كبير يمر بالجسر رايح وراجع"""
import sys;sys.path.insert(0,'t')
from dev import *
from fbx import *
import traceback,os,json,subprocess
def _stop(t,v,tb):
    RES.append((False,'الفحص وقف'));print('✗✗ الفحص وقف',''.join(traceback.format_exception(t,v,tb))[-1500:])
    print('سجل النظام:',sh('logcat -d -b crash | tail -40')[-1500:],sh('logcat -d | grep -iE "SwiftType|lmkd|has died|FATAL|Renderer|chromium" | tail -30')[-3500:])
    try:shot('zz_stop');emit()
    except Exception as e:print(e)
    print('النتيجة',len(RES),'فشل',[n for c,n in RES if not c]);sys.stdout.flush();os._exit(1)
sys.excepthook=_stop
PICK=r"""window.__pick=make=>{const old=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type!=='file')return old.call(this);HTMLInputElement.prototype.click=old;
 make().then(f=>{window.__size=f.size;const d=new DataTransfer();d.items.add(f);this.files=d.files;this.dispatchEvent(new Event('change'))},e=>{window.__size='ERR '+e})}};1"""
PHOTO="""__pick(()=>new Promise(ok=>{const c=document.createElement('canvas');c.width=3000;c.height=2000;const g=c.getContext('2d');g.fillStyle='#1e5aa0';g.fillRect(0,0,3000,2000);
 g.fillStyle='#f0c83c';g.fillRect(300,200,900,700);g.fillStyle='#c83250';g.fillRect(1600,900,1000,800);c.toBlob(b=>ok(new File([b],'s.jpg',{type:'image/jpeg'})),'image/jpeg',.92)}));1"""
NOISE="""(()=>{const c=document.createElement('canvas');c.id='nz';c.width=270;c.height=480;c.style.cssText='position:fixed;inset:0;width:100%;height:100%;z-index:99999';document.body.append(c);
 const g=c.getContext('2d'),id=g.createImageData(270,480);let k=0;(function f(){if(!c.isConnected)return;k++;for(let i=0;i<id.data.length;i+=4){const v=(Math.random()*255)|0;id.data[i]=v;id.data[i+1]=(v+k*9)&255;id.data[i+2]=255-v;id.data[i+3]=255}g.putImageData(id,0,0);requestAnimationFrame(f)})();return 1})()"""
def top():return sh('dumpsys activity activities | grep -E "topResumedActivity|mResumedActivity" | head -1')
def row_video():H("[...document.querySelectorAll('.sh .row')].find(r=>r.textContent.includes(T('فيديو قصير'))).click()")
def back_to_app():
    for _ in range(3):
        sh('input keyevent 4')
        if wait(lambda:'com.mykb/.Main' in top(),8):return True
    return False
def pick_then(path):
    """يفتح اختيار النظام مثل المستخدم، يرجع، وبعدين يعطي التطبيق الملف"""
    H("document.querySelector('.cmp .att').click()");time.sleep(1);row_video();wait(lambda:'com.mykb' not in top(),20);time.sleep(1);back_to_app();time.sleep(1)
    H("window.__seen=[];window.__ov=window.__ov||window.onVideo;window.onVideo=x=>{__seen.push(x.st+':'+(x.p??x.why??''));__ov(x)};App.testVideo(%s);1"%J(path))
send="[...document.querySelectorAll('.sh .btn')].find(b=>b.textContent.includes(T('أرسل'))).click()"
img_ok="(()=>{const i=[...document.querySelectorAll('.m .bb.md img')];return i.length>0&&i.every(x=>x.naturalWidth>0)})()"
J=json.dumps
ok(ready(),'خادم التجربة');db('PUT','/cfg',None)
O,ot=up('own@x.com','secret1',ok=True);db('PUT','/owner',O);db('PUT','/n/khayal',O);db('PUT','/p/'+O,{'u':'khayal','n':'خيال','a':''})
boot()
sh('logcat -c');sh('settings put secure show_ime_with_hard_keyboard 1')
sh('am start -n com.mykb/.Main');ok(wait(lambda:H("typeof begin==='function'&&!!FULL"),60),'التطبيق يفتح',pages())
H("[...document.querySelectorAll('.full .btn')].pop().click()");ok(wait(lambda:H("document.querySelectorAll('.full .step').length===2")),'خطوات التشغيل')
ime();sh('am start -n com.mykb/.Main');ok(wait(lambda:H("App.state()===2&&now().name==='auth'"),25),'صفحة الحساب',H("App.state()+' '+now().name"))
H("[...document.querySelectorAll('.full .btn')].find(b=>b.textContent.includes('سريع')).click()");time.sleep(.6)
H("(()=>{const i=document.querySelectorAll('.full input.in');i[0].value='media_one';i[1].value='secret1';document.querySelector('.full .btn').click()})()")
ok(wait(lambda:H("!!ME&&ME.u==='media_one'"),30),'حساب سريع',H("$('toast').textContent"));u=H('ME.uid');H("S.set('noteNo','1');S.set('seenV','3.1.1')");H(PICK)

# ===== صورة من المستخدم =====
H("while(FULL||ST_.length>1)goBack();shut();open_('talk')");ok(wait(lambda:H("!!document.querySelector('.cmp .att')"),30),'زر الإرفاق',H("now().name+' '+document.body.innerText.slice(0,300)"))
H(PHOTO);H("document.querySelector('.cmp .att').click()")
ok(wait(lambda:H("!!document.querySelector('.sh .mpv img')"),40),'معاينة الصورة',H("$('toast').textContent+' '+window.__size"));time.sleep(1);shot('01_preview')
H(send)
ok(wait(lambda:db('GET','/mm/'+u)[1],40),'الصورة وصلت للخادم عبر القواعد',H("$('toast').textContent"))
m=db('GET','/m/'+u)[1] or {};mm=db('GET','/mm/'+u)[1] or {};mc=db('GET','/mc/'+u)[1] or {}
v=list(m.values())[0] if m else {}
ok(v.get('k')=='i' and v.get('f')=='u' and list(mm.values())[0].startswith('data:image/jpeg;base64,') and mc.get('n')==1,'الرسالة والعداد',(v,mc,[len(x) for x in mm.values()]))
ok(wait(lambda:H(img_ok),20),'الصورة تبان بالمحادثة',H("document.querySelector('.msgs').innerHTML.slice(-300)"));time.sleep(1);shot('02_user_photo')
H("document.querySelector('.m .bb.md .mdb').click()");time.sleep(1.2);ok(H("!!document.querySelector('#sheet.view img')"),'تكبر بالشاشة');shot('03_view')
sh('input keyevent 4');time.sleep(1.2);ok(H("!SH&&now().name==='talk'"),'زر الرجوع يسكّر الصورة بس',H("now().name"))

# ===== المالك: فيديو كبير =====
r=H("(async()=>{out();RV=null;await A.in('own@x.com','secret1');RV=null;await probe();return isOwner()})()");ok(r is True,'دخول المالك',r);H(PICK)
H("while(FULL||ST_.length>1)goBack();shut();open_('talk',%s)"%J(u));ok(wait(lambda:H(img_ok),40),'المالك يشوف صورة المستخدم',H("document.body.innerText.slice(0,300)"))
H("document.querySelector('.cmp .att').click()");time.sleep(1);ok(H("document.querySelectorAll('.sh .row').length===2"),'صورة أو فيديو')
row_video()
ok(wait(lambda:'com.mykb' not in top(),20),'ينفتح اختيار الفيديو من النظام',top());time.sleep(2);shot('04a_picker')
ok(back_to_app(),'رجوع بدون اختيار',top());time.sleep(1.2);ok(H("!SH&&now().name==='talk'"),'الإلغاء بدون إزعاج',H("now().name+' '+$('toast').textContent"))
# تسجيل شاشة حقيقي: صغير يمشي مثل ما هو، وكبير ينضغط
H(NOISE);time.sleep(1.5);r=sh('screenrecord --bit-rate 16000000 --time-limit 12 /sdcard/Download/big.mp4; ls -l /sdcard/Download/big.mp4',90);H("document.getElementById('nz').remove();1");print('تسجيل كبير',r.strip()[-200:])
time.sleep(1);r=sh('screenrecord --bit-rate 400000 --size 720x1280 --time-limit 3 /sdcard/Download/small.mp4; ls -l /sdcard/Download/small.mp4',60);print('تسجيل صغير',r.strip()[-200:])
subprocess.run(['adb','root'],capture_output=True,timeout=60);time.sleep(4);subprocess.run(['adb','wait-for-device'],timeout=60)
own=sh('stat -c %U /data/user/0/com.mykb').strip()
print(sh('cp /sdcard/Download/big.mp4 /sdcard/Download/small.mp4 /data/user/0/com.mykb/cache/ && chown %s:%s /data/user/0/com.mykb/cache/*.mp4 && restorecon /data/user/0/com.mykb/cache/*.mp4; ls -lZ /data/user/0/com.mykb/cache/*.mp4'%(own,own)))
BIG=int(sh('stat -c %s /sdcard/Download/big.mp4').strip() or 0);SMALL=int(sh('stat -c %s /sdcard/Download/small.mp4').strip() or 0)
ok(BIG>5*1024*1024 and 0<SMALL<5*1024*1024,'ملفين للفحص',(BIG,SMALL))
def videos():return [x for x in (db('GET','/m/'+u)[1] or {}).items() if x[1].get('k')=='v']
def send_video(name,n):
    got=wait(lambda:H("!!document.querySelector('.sh .mpv video')"),150,1)
    ok(got,name+': معاينة',(H("window.__seen.join(' ')"),H("$('toast').textContent")))
    ok(wait(lambda:H("document.querySelector('.sh .mpv video').readyState>=2"),30),name+': المعاينة تشتغل')
    t0=time.time();H(send)
    ok(wait(lambda:len(videos())==n and len([s for s in (db('GET','/mm/'+u)[1] or {}).values() if s.startswith('data:video/')])==n,90,2),name+': وصل للخادم',H("$('toast').textContent"));print(name,'وقت الرفع',round(time.time()-t0,1))
    ok(wait(lambda:H("!SH"),15),name+': انسكّرت المعاينة')
pick_then('/data/user/0/com.mykb/cache/small.mp4');send_video('الصغير',1);shot('04b_small')
m=videos();mm=db('GET','/mm/'+u)[1] or {}
ok(H("window.__seen.join(' ')")=='ok:' and m and m[0][1]['s']==SMALL and mm.get(m[0][0],'').startswith('data:video/mp4;base64,'),'الصغير يمشي بدون ضغط',(H("window.__seen.join(' ')"),m,SMALL))
t0=time.time();pick_then('/data/user/0/com.mykb/cache/big.mp4')
ok(wait(lambda:H("!!document.querySelector('.sh .vwk')||!!document.querySelector('.sh .mpv video')"),20,.3),'ورقة الضغط');shot('04c_work')
ok(wait(lambda:H("!!document.querySelector('.sh .mpv video')"),150,1),'الضغط يخلص',(H("window.__seen.join(' ')"),H("$('toast').textContent")));print('وقت الضغط',round(time.time()-t0,1),H("window.__seen.join(' ')")[:300])
ok('work' in H("window.__seen.join(' ')"),'انضغط فعلاً',H("window.__seen.join(' ')"))
shot('04d_vpreview');send_video('الكبير',2)
m=sorted(videos(),key=lambda x:x[1]['t']);mv=m[-1][1] if m else {};mm=db('GET','/mm/'+u)[1] or {};vid=mm.get(m[-1][0],'') if m else ''
size=len(vid.split(',',1)[-1])*3//4;print('حجم الأصلي',BIG,'بعد الضغط',mv.get('s'))
ok(mv.get('f')=='o' and vid.startswith('data:video/mp4;base64,') and 100000<mv.get('s',0)<=5*1024*1024 and abs(size-mv['s'])<=3 and .4<mv.get('r',0)<.62,'رسالة الفيديو المضغوط',(mv,size))
ok(H("document.querySelectorAll('#sheet').length")==0,'ما بقت ورقة')

# ===== المستخدم ينزّله ويشغّله =====
r=H("(async()=>{out();RV=null;await A.in('media_one@swifttype-bd50e.firebaseapp.com','secret1');await probe();return ME.uid})()");ok(r==u,'رجوع للمستخدم',r)
H("while(FULL||ST_.length>1)goBack();shut();open_('talk')");ok(wait(lambda:H("document.querySelectorAll('.mdb.vid').length===2"),30),'الفيديو وصل للمستخدم',H("document.body.innerText.slice(0,300)"));time.sleep(1);shot('05_user_video')
t0=time.time();H("[...document.querySelectorAll('.mdb.vid')].pop().click()")
ok(wait(lambda:H("(()=>{const v=document.querySelector('#sheet.view video');return !!v&&v.videoWidth>0&&v.videoWidth<v.videoHeight&&v.videoHeight<=854&&v.duration>9})()"),90,1),'الفيديو ينزل وينفتح',(H("$('toast').textContent"),H("document.querySelector('#sheet.view')?.innerHTML.slice(0,200)")));print('وقت التنزيل',round(time.time()-t0,1))
ok(wait(lambda:H("document.querySelector('#sheet.view video').currentTime>0.4"),30),'الفيديو يشتغل');time.sleep(.5);shot('06_video')
sh('input keyevent 4');time.sleep(1.2);ok(H("!SH&&now().name==='talk'"),'الرجوع يسكّر الفيديو بس',H("now().name"))
ok(H('App.crash()')=='','بدون انهيار أو تعليق',H('App.crash()'));alive('التطبيق حي للنهاية')
finish()
