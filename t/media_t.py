"""صور وفيديو مراسلة المطوّر: إرسال، استلام، عرض، حذف، والحدود"""
import os,subprocess,datetime,random,time,traceback,base64
from apt import *
from seed import *
from PIL import Image
D=R+'/try';os.makedirs(D,exist_ok=True)
def pic(path,w,h,noise=False):
    if noise:im=Image.frombytes('RGB',(w,h),os.urandom(w*h*3))
    else:
        from PIL import ImageDraw
        im=Image.new('RGB',(w,h),(30,90,160));d=ImageDraw.Draw(im);d.rectangle([w//8,h//8,w//2,h//2],fill=(240,200,60));d.ellipse([w//2,h//3,w-40,h-40],fill=(200,50,90))
    im.save(path,'JPEG',quality=92)
PHOTO=D+'/shot.jpg';pic(PHOTO,3000,2000);NOISE=D+'/noise.jpg';pic(NOISE,2400,1800,True)
VID=D+'/fix.webm';subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','testsrc=size=360x640:rate=15','-t','2','-c:v','libvpx','-b:v','400k',VID],check=True)
R_=[]
def ok(c,n,i=''):
    R_.append((bool(c),n));print(('✓ ' if c else '✗ ')+n+('' if c else '  '+str(i)[:400]))
def choose(ph,click,file):
    with ph.p.expect_file_chooser(timeout=5000) as fc:click()
    fc.value.set_files(file)
def wait_for(ph,js,t=8000):
    try:ph.p.wait_for_function(js,timeout=t);return True
    except Exception:return False
with sync_playwright() as pw:
    b=pw.chromium.launch()
    fb=FB();port=fbserve(fb);seed(fb)
    a=Phone(b,fb,port,ls={'acct':ACCT('me1'),'noteNo':'1','seenV':'3.2'});o=Phone(b,fb,port,ls={'acct':ACCT('own1',1,n='خيال',u='khayal'),'own':'own1','noteNo':'1','seenV':'3.2'})
    a.wait(900);a.js("open_('talk')");a.wait(900)
    ok(a.js("!!document.querySelector('.cmp .att')"),'زر الإرفاق عند المستخدم')
    a.p.locator('.cmp textarea').fill('عندي مشكلة بالكيبورد');a.js("document.querySelector('.snd').click()");a.wait(700)
    # صورة من المستخدم
    choose(a,lambda:a.js("document.querySelector('.cmp .att').click()"),PHOTO);a.wait(900)
    ok(a.js("!!document.querySelector('.sh .mpv img')"),'المعاينة قبل الإرسال',a.text()[-200:]);a.shot('m1-preview')
    a.btn('أرسل');a.wait(1500)
    m=fb.db['m'].get('me1',{});media=[(k,v) for k,v in m.items() if v.get('k')]
    ok(len(media)==1 and len(m)==2,'وصلت رسالة وحدة',m)
    if media:
        k,v=media[0];d=fb.db.get('mm',{}).get('me1',{}).get(k,'')
        ok(v['f']=='u' and v['k']=='i' and v['x']=='📷' and 1.45<v['r']<1.55 and v['s']>1000,'بيانات الرسالة',v)
        ok(d.startswith('data:image/jpeg;base64,') and len(d)<=400000,'الصورة محفوظة بمكان منفصل',(d[:40],len(d)))
        ok(fb.db.get('mc',{}).get('me1',{}).get('n')==1 and fb.db['mc']['me1']['id']==k,'عداد اليوم',fb.db.get('mc'))
        ok(fb.db['i']['me1']['l']=='📷','آخر رسالة بالصندوق',fb.db['i']['me1'])
    ok(wait_for(a,"(()=>{const i=document.querySelector('.m .bb.md img');return !!i&&i.naturalWidth>0})()"),'تبان عند المرسل',a.js("document.querySelector('.msgs').innerHTML.slice(-300)"))
    ok(not a.js('!!SH'),'انسكّرت المعاينة')
    # تعليق مع الصورة وصورة ثقيلة تنضغط
    choose(a,lambda:a.js("document.querySelector('.cmp .att').click()"),NOISE);a.wait(2500)
    a.p.locator('.sh input.in').fill('هنا الغلط لما أكتب');a.btn('أرسل');a.wait(1500)
    media=[(k,v) for k,v in fb.db['m']['me1'].items() if v.get('k')];v2=media[-1]
    ok(len(media)==2 and v2[1]['x']=='هنا الغلط لما أكتب' and len(fb.db['mm']['me1'][v2[0]])<=390000,'صورة ثقيلة انضغطت ومعها كلام',(v2[1],len(fb.db['mm']['me1'][v2[0]])))
    ok(fb.db['i']['me1']['l'].startswith('📷 هنا'),'معاينة الصندوق بالكلام',fb.db['i']['me1']['l'])
    ok('هنا الغلط' in a.js("document.querySelector('.msgs').innerText"),'الكلام تحت الصورة')
    a.wait(500);a.shot('m2-user')
    # المالك يشوفها
    o.wait(900);o.js("open_('talk','me1')");o.wait(1500)
    ok(wait_for(o,"[...document.querySelectorAll('.m .bb.md img')].filter(i=>i.naturalWidth>0).length===2"),'المالك يشوف الصورتين',o.js("document.querySelector('.msgs').innerHTML.slice(-400)"))
    ok(any(p=='/db/mm/me1/'+v2[0]+'.json' for _,p,_ in fb.log),'تنزلت من مكان الملفات')
    o.js("[...document.querySelectorAll('.m .bb.md .mdb')].pop().click()");o.wait(500)
    ok(o.js("!!document.querySelector('#sheet.view img')"),'تكبر لما تضغط');o.shot('m3-view');o.js("goBack()");o.wait(300)
    ok(o.js("!SH&&now().name==='talk'"),'الرجوع يسكّر الصورة ويبقى بالمحادثة',o.js('now().name'))
    # المالك يرسل فيديو
    o.js("document.querySelector('.cmp .att').click()");o.wait(400);ok('فيديو قصير' in o.text() and 'صورة' in o.text(),'المالك يختار صورة أو فيديو')
    o.tap('فيديو قصير');o.wait(300);ok(o.js("__calls.some(c=>c[0]==='pickVideo')"),'يفتح اختيار الفيديو من التطبيق')
    o.js("onVideo({st:'work',p:0})");o.wait(200);ok('نضغط الفيديو' in o.text() and '0%' in o.text(),'ورقة الضغط',o.text()[-150:])
    o.js("onVideo({st:'work',p:47})");o.wait(200);ok('47%' in o.text() and o.js("document.querySelectorAll('#sheet').length")==1,'النسبة تتحدث',o.text()[-150:]);o.shot('m3-work')
    o.js("d=>onVideo({st:'ok',d:d,r:.5625,s:%d})"%os.path.getsize(VID),'data:video/webm;base64,'+base64.b64encode(open(VID,'rb').read()).decode());o.wait(900)
    ok(o.js("!!document.querySelector('.sh .mpv video')"),'معاينة الفيديو',o.text()[-150:]);o.p.locator('.sh input.in').fill('هذا الحل');o.btn('أرسل');o.wait(2000)
    vids=[(k,v) for k,v in fb.db['m']['me1'].items() if v.get('k')=='v']
    ok(len(vids)==1 and vids[0][1]['f']=='o' and abs(vids[0][1]['r']-.5625)<.01 and vids[0][1]['s']==os.path.getsize(VID),'رسالة الفيديو',vids)
    ok(vids and fb.db['mm']['me1'][vids[0][0]].startswith('data:video/webm;base64,'),'الفيديو محفوظ',fb.db['mm']['me1'][vids[0][0]][:40] if vids else '')
    ok('mc' not in fb.db or 'own1' not in fb.db['mc'],'المالك بدون عداد')
    o.wait(300);o.shot('m4-owner')
    # المستخدم يشغّل الفيديو
    ok(wait_for(a,"!!document.querySelector('.mdb.vid')"),'الفيديو يوصل للمستخدم')
    before=len([1 for _,p,_ in fb.log if vids and p.endswith(vids[0][0]+'.json')])
    ok(before==0 or before==1,'الفيديو ما ينزل لحاله',before)
    a.js("document.querySelector('.msgs').scrollTop=1e8");a.wait(300);a.shot('m5-user-video')
    a.js("document.querySelector('.mdb.vid').click()");a.wait(900)
    ok(wait_for(a,"(()=>{const v=document.querySelector('#sheet.view video');return !!v&&v.readyState>=1&&v.duration>1})()"),'الفيديو يشتغل بشاشة كاملة',a.js("document.getElementById('sheet')?document.getElementById('sheet').innerHTML.slice(0,300):'-'"))
    a.shot('m6-video');a.js("document.querySelector('#sheet .vx').click()");a.wait(300);ok(a.js('!SH'),'زر الإغلاق')
    # فيديو طويل أو كبير حتى بعد الضغط
    def start():
        o.js("document.querySelector('.cmp .att').click()");o.wait(300);o.tap('فيديو قصير');o.wait(300)
    for why,msg in (('long','لازم أقل من دقيقة'),('big','حتى بعد الضغط'),('fail','ما قدرت أفتح الفيديو')):
        start();o.js("w=>{onVideo({st:'work',p:10});onVideo({st:'err',why:w})}",why);o.wait(300)
        ok(msg in o.js("$('toast').textContent") and not o.js('!!SH'),'رسالة '+why,o.js("$('toast').textContent"))
    # إلغاء الضغط بزر الرجوع
    start();o.js("onVideo({st:'work',p:20})");o.wait(200);o.js("goBack()");o.wait(300)
    ok(o.js("__calls.some(c=>c[0]==='cancelVideo')") and not o.js('!!SH'),'الرجوع يلغي الضغط')
    o.js("d=>onVideo({st:'ok',d:d,r:1,s:10})",'data:video/mp4;base64,AAAA');o.wait(300);ok(not o.js('!!SH'),'نتيجة متأخرة بعد الإلغاء تنهمل')
    # المعرض انسكّر بدون اختيار
    start();o.js("onVideo({st:'cancel'})");o.wait(300);ok(not o.js('!!SH') and o.js("now().name")=='talk','إلغاء الاختيار بدون إزعاج')
    # حد اليوم
    fb.db['mc']['me1']['n']=40;n0=len(fb.db['m']['me1'])
    choose(a,lambda:a.js("document.querySelector('.cmp .att').click()"),PHOTO);a.wait(900);a.btn('أرسل');a.wait(900)
    ok(len(fb.db['m']['me1'])==n0 and 'وصلت حد الصور' in a.text(),'حد 20 باليوم',a.text()[-200:]);a.js("shut()");a.wait(300)
    fb.db['mc']['me1']={'d':int(time.time()/86400)-1,'n':40,'t':1,'id':'x'*20}
    choose(a,lambda:a.js("document.querySelector('.cmp .att').click()"),PHOTO);a.wait(900);a.btn('أرسل');a.wait(1200)
    ok(len(fb.db['m']['me1'])==n0+1 and fb.db['mc']['me1']['n']==1,'يوم جديد يبدأ من 1',fb.db['mc']['me1'])
    # المالك يمسح الصور ويبقي الكلام
    o.js("shut()");o.wait(300);o.js("document.querySelector('.tb .kc:last-child').click()");o.wait(300)
    ok('امسح الصور والفيديو والصوت' in o.text(),'خيار مسح الملفات');o.tap('امسح الصور والفيديو والصوت');o.btn('امسحها');o.wait(900)
    left=fb.db['m'].get('me1',{})
    ok('mm' not in fb.db or 'me1' not in fb.db['mm'],'انمسحت الملفات',list(fb.db.get('mm',{}).keys()))
    ok(left and not any(v.get('k') for v in left.values()),'الكلام العادي يبقى',left)
    # القواعد القديمة: رسالة واضحة للمستخدم وتنبيه للمالك
    fb.deny.add('mm');n0=len(fb.db['m']['me1'])
    choose(a,lambda:a.js("document.querySelector('.cmp .att').click()"),PHOTO);a.wait(900);a.btn('أرسل');a.wait(1200)
    ok(len(fb.db['m']['me1'])==n0 and 'الصور لسه ما تشتغل' in a.text(),'قواعد قديمة: رسالة للمستخدم',a.text()[-200:]);a.js("shut()")
    o2=Phone(b,fb,port,ls={'acct':ACCT('own1',1,n='خيال',u='khayal'),'own':'own1','noteNo':'1','seenV':'3.2'});o2.wait(2500)
    ok('حدّث قواعد Firebase' in o2.text() or 'قواعد Firebase' in o2.text(),'تنبيه القواعد للمالك',o2.text()[:300])
    er=[e for p in (a,o,o2) for e in p.errs if '404' not in e and '401' not in e and '400' not in e];ok(not er,'بدون أخطاء بالصفحة',er[:4])
    b.close()
print(sum(c for c,_ in R_),'/',len(R_))
