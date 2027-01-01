from apt import *
from seed import *
bad=[];n=0
def ok(c,name,info=''):
    global n;n+=1
    if not c:bad.append(name);print('✗',name,str(info)[:300])
import traceback
def part(f):
    try:f()
    except Exception as e:bad.append(f.__name__);print('✗✗',f.__name__,str(e)[:500]);traceback.print_exc(limit=2)
with sync_playwright() as pw:
    b=pw.chromium.launch();ALL=[]
    def world(old=False):
        fb=FB();port=fbserve(fb);seed(fb);fb.old=old;return fb,port
    def phone(fb,port,**k):
        a=Phone(b,fb,port,**k);ALL.append(a);return a
    def first():
        fb,port=world();a=phone(fb,port,ls={'ui':None,'ob':None,'skip':None,'seenV':None},st={'state':0})
        ok('اختر لغة التطبيق' in a.text(),'شاشة اللغة');a.js("document.querySelector('[data-l=en]').click()");ok(a.js("UI+S.get('ui','-')")=='ar-','ما تتغير قبل التأكيد');ok('Choose' in a.text() and 'Confirm' in a.text(),'النص يتبدل')
        a.btn('Confirm');a.wait(600);ok(a.js('UI')=='en' and a.js('document.documentElement.dir')=='ltr','بعد التأكيد',a.js('UI'));ok(a.js("S.json('langs').join()")=='en' and a.js("S.get('lastLang')")=='en','لغة الكيبورد')
        ok(a.js("__calls.some(c=>c[0]==='lang'&&c[1]==='en')"),'الجافا تعرف اللغة');ok(a.js("document.querySelectorAll('.full .step').length")==2,'خطوتين')
        a.js("document.querySelectorAll('.full .step')[0].click()");ok(a.js("__calls.some(c=>c[0]==='enable')"),'تفعيل');a.js("__app.state=1;onBack()");a.js("document.querySelectorAll('.full .step')[1].click()");ok(a.js("__calls.some(c=>c[0]==='pick')"),'اختيار')
        a.js("__app.state=2;onBack()");a.wait(300);ok(a.js('now().name')=='auth','صفحة الحساب بعدها',a.js('now().name'));a.js("goBack()");ok(a.js('now().name')=='home' and a.js("S.get('skip')")=='1','تخطي');a.load();ok(a.js('now().name')=='home' and not a.js('!!FULL'),'ما ترجع البداية')
    part(first)
    def quick():
        fb,port=world();a=phone(fb,port);a.js("open_('auth')");a.btn('حساب سريع بدون إيميل');f=a.p.locator('.full input.in');f.nth(0).fill('Ali King');f.nth(1).fill('123456');a.btn('سوّ الحساب');a.wait(200);ok('اسم المستخدم من 3' in a.text(),'اسم غلط',a.text()[-200:])
        f.nth(0).fill('sara_x');a.btn('سوّ الحساب');a.wait(500);ok('مأخوذ' in a.text() and not a.js('!!ME'),'اسم مأخوذ');ok(len([u for u in fb.users.values() if QD in u['email']])==0,'الحساب الناقص انحذف')
        f.nth(0).fill('ali_king');f.nth(1).fill('123');a.btn('سوّ الحساب');a.wait(200);ok('6 أحرف' in a.js("$('toast').textContent"),'كلمة قصيرة');f.nth(1).fill('secret1');a.btn('سوّ الحساب');a.wait(700)
        ok(a.js('ME&&ME.u')=='ali_king','حساب سريع',a.js('ME'));ok(fb.db['n'].get('ali_king'),'انحجز الاسم');ok(a.js('now().name')=='home','رجع لمكانه',a.js('now().name'))
        a.js("open_('chat')");a.wait(700);ok(a.js("document.querySelectorAll('.m').length")==8,'رسائل الشات',a.js("document.querySelectorAll('.m').length"));a.p.locator('.cmp textarea').fill('سلام عليكم');a.js("document.querySelector('.snd').click()");a.wait(600)
        g=[x for x in fb.db['g'].values() if x['x']=='سلام عليكم'];ok(len(g)==1 and g[0]['u']==a.js('ME.uid') and isinstance(g[0]['t'],int),'رسالة بالخادم',g);ok(a.js('ME.uid') in fb.db['u'],'صفحته العامة');ok(a.js("document.querySelectorAll('.m.me').length")==1 and not a.js("!!document.querySelector('.pend')"),'رسالتي طالعة')
        ok(a.js("got(TASKS.find(x=>x.id==='msg'))")==False and a.js("TASKS.find(x=>x.id==='msg').done()"),'مهمة أول رسالة');a.p.locator('.cmp textarea').fill('ادخل www.scam.com');a.js("document.querySelector('.snd').click()");a.wait(600);ok(a.p.locator('.msgs .lnk').count()>0,'الرابط ينرسل وينضغط');ok(a.p.locator('.cmp textarea').input_value()=='','الخانة تفضى');a.wait(1600)
        a.js("goBack();open_('settings')");a.wait(200);a.tap('تسجيل الخروج');a.btn('خروج');a.wait(400);ok(not a.js('!!ME') and a.js('now().name')=='me','خروج')
        a.js("open_('auth',{mode:'in'})");f=a.p.locator('.full input.in');f.nth(0).fill('ali_king');f.nth(1).fill('wrong12');a.js("document.querySelector('.full .btn').click()");a.wait(300);ok('لو سجلت بالإيميل' in a.text(),'تلميح الغلط',a.text()[-300:]);f.nth(1).fill('secret1');a.js("document.querySelector('.full .btn').click()");a.wait(600);ok(a.js('ME&&ME.u')=='ali_king','دخول بالاسم',a.js('ME'))
    QD='swifttype-bd50e.firebaseapp.com'
    part(quick)
    def email():
        fb,port=world();a=phone(fb,port);a.js("open_('auth')");a.btn('بالإيميل');f=a.p.locator('.full input.in');f.nth(0).fill('bad');f.nth(1).fill('secret1');a.btn('سوّ الحساب');a.wait(150);ok('اكتب الإيميل كامل' in a.js("$('toast').textContent"),'إيميل غلط')
        f.nth(0).fill('new@x.com');a.btn('سوّ الحساب');a.wait(700);ok(a.js('now().name')=='name','يطلب الاسم',a.js('now().name'));ok(any(o['requestType']=='VERIFY_EMAIL' for o in fb.oob),'رابط التأكيد');i=a.p.locator('main:not([hidden]) input.in');i.nth(0).fill('نور');i.nth(1).fill('sara_x');a.wait(800);ok('مأخوذ' in a.text(),'فحص الاسم مباشر',a.text()[-200:]);i.nth(1).fill('noor_1');a.wait(800);ok('متاح' in a.text(),'متاح');a.btn('تمام');a.wait(500);ok(a.js('now().name')=='verify','صفحة التأكيد',a.js('now().name'));a.btn('فتحت الرابط، كمّل');a.wait(200);ok('لسه ما تأكد' in a.js("$('toast').textContent"),'لسه')
        fb.users[a.js('ME.uid')]['ok']=True;a.js('onBack()');a.wait(500);ok(a.js('ME.ok')==1 and a.js('now().name')=='home','تأكد لحاله لما يرجع',a.js('[ME.ok,now().name]'))
        # نفس الإيميل مرة ثانية
        z=phone(fb,port);z.js("open_('auth',{mode:'up'})");f=z.p.locator('.full input.in');f.nth(0).fill('new@x.com');f.nth(1).fill('secret1');z.btn('سوّ الحساب');z.wait(400);ok('عنده حساب من قبل' in z.text() and z.p.locator('.full input.in').nth(0).input_value()=='new@x.com','ينقله للدخول',z.text()[-200:]);z.p.locator('.full input.in').nth(1).fill('secret1');z.js("document.querySelector('.full .btn').click()");z.wait(500);ok(z.js('ME&&ME.u')=='noor_1','دخل',z.js('ME'))
    part(email)
    def google():
        fb,port=world();a=phone(fb,port,st={'gmail':''});a.js("open_('auth')");a.btn('المتابعة عبر Google');a.wait(200);ok(not a.js("$('toast').classList.contains('s')"),'الإلغاء بدون إزعاج');a.js("__app.gmail='lami@x.com'");a.btn('المتابعة عبر Google');a.wait(700);ok(a.js('ME&&ME.u')=='karrar_l' and a.js('ME.ok')==1,'Google',a.js('ME'))
        a.js("open_('settings')");a.wait(300);a.tap('كلمة السر');a.wait(200);i=a.p.locator('main:not([hidden]) input.in');i.nth(0).fill('newpass1');i.nth(1).fill('newpass2');a.btn('حفظ');a.wait(150);ok('مو نفس' in a.js("$('toast').textContent"),'مختلفتين');i.nth(1).fill('newpass1');fb.users['me1']['stale']=True;a.btn('حفظ');a.wait(250);ok(fb.users['me1'].get('pw')!='newpass1','جلسة قديمة',a.js("$('toast').textContent"));fb.users['me1']['stale']=False;a.btn('حفظ');a.wait(400);ok(fb.users['me1'].get('pw')=='newpass1','انحفظت كلمة السر')
        z=phone(fb,port);fb.users['g9']={'email':'only@g.com','ok':True,'pv':['google.com']};z.js("open_('auth',{mode:'in'})");f=z.p.locator('.full input.in');f.nth(0).fill('only@g.com');f.nth(1).fill('whatever');z.js("document.querySelector('.full .btn').click()");z.wait(300);ok('ما له كلمة سر' in z.text(),'يشرح سبب فشل الإيميل',z.text()[-300:])
        z.js("mode_=1");z.btn('نسيت كلمة السر');z.wait(150);z.btn('أرسل الرابط');z.wait(300);ok(any(o['requestType']=='PASSWORD_RESET' and o['email']=='only@g.com' for o in fb.oob),'رابط كلمة السر',fb.oob)
        z.js("shut()");f.nth(0).fill('lami@x.com');f.nth(1).fill('newpass1');z.js("document.querySelector('.full .btn').click()");z.wait(500);ok(z.js('ME&&ME.u')=='karrar_l','الدخول بالإيميل بعد كلمة السر')
        n_=phone(fb,port,st={'gmail':'fresh@g.com'});n_.js("open_('auth')");n_.btn('المتابعة عبر Google');n_.wait(700);ok(n_.js('now().name')=='name','حساب Google جديد يختار اسم',n_.js('now().name'));ok(n_.p.locator('main:not([hidden]) input.in').nth(0).input_value()=='Karrar Test','اسمه من Google');n_.wait(600);n_.btn('تمام');n_.wait(400);ok(n_.js('ME.u')=='fresh','اسم مقترح',n_.js('ME.u'))
    part(google)
    def owner_talk():
        fb,port=world();a=phone(fb,port,ls={'acct':ACCT('me1'),'noteNo':'1'});o=phone(fb,port,ls={'acct':ACCT('own1',1,n='خيال',u='khayal'),'own':'own1'})
        a.js("open_('talk')");a.wait(600);a.btn('عندي مشكلة');v=a.p.locator('.cmp textarea');ok(v.input_value().startswith('عندي مشكلة'),'موضوع جاهز');v.fill('الكيبورد يعلق');a.js("document.querySelector('.snd').click()");a.wait(500)
        ok(any(p[0]=='PATCH' and p[1]=='/db/.json' for p in fb.log),'مسار التحديث الصحيح');m=fb.db['m'].get('me1',{});ok(len(m)==1 and list(m.values())[0]['x']=='الكيبورد يعلق' and isinstance(list(m.values())[0]['t'],int),'وصلت للخادم',m);ok(fb.db['i']['me1']['lf']=='u' and fb.db['i']['me1']['v'].startswith('SwiftType'),'الفهرس',fb.db['i'].get('me1'));ok('وصلت' in a.text(),'علامة وصلت')
        o.js("go('social')");o.wait(500);ok('2' in o.js("document.querySelector('[data-t=social]').textContent"),'عداد المالك',o.js("document.querySelector('[data-t=social]').textContent"));o.js("open_('inbox')");o.wait(500);ok('الكيبورد يعلق' in o.text(),'صندوق المالك');o.tap('الكيبورد يعلق');o.wait(600);o.p.locator('.cmp textarea').fill('انصلحت بالنسخة 3');o.js("document.querySelector('.snd').click()");o.wait(400)
        a.wait(300);ok('انصلحت بالنسخة 3' in a.text(),'الرد يوصل لحظته',a.text()[-200:]);o.wait(300);ok('شافها' in o.text(),'شافها',o.text()[-100:]);a.js("goBack();go('home')");o.p.locator('.cmp textarea').fill('كيف الحين؟');o.js("document.querySelector('.snd').click()");o.wait(400);a.js("badge(true)");a.wait(300);ok(a.js("!!document.querySelector('[data-t=social] .dot')"),'نقطة رد جديد')
        o.js("document.querySelector('.tb .kc:last-child').click()");o.wait(150);o.tap('حذف المحادثة');o.btn('احذفها');o.wait(400);ok('me1' not in fb.db['m'] and 'me1' not in fb.db['i'],'حذف المحادثة',fb.db['m'].keys())
    part(owner_talk)
    def chat():
        fb,port=world();a=phone(fb,port,ls={'acct':ACCT('me1')});o=phone(fb,port,ls={'acct':ACCT('own1',1,n='خيال',u='khayal'),'own':'own1'});a.js("open_('chat')");o.js("open_('chat')");a.wait(900)
        say=lambda p,t:(p.p.locator('.cmp textarea').fill(t),p.js("document.querySelector('.snd').click()"),p.wait(500))
        say(a,'مرحبا يا مالك');o.wait(200);ok('مرحبا يا مالك' in o.text(),'توصل للكل لحظتها');say(o,'أهلاً بالجميع');a.wait(200);ok('أهلاً بالجميع' in a.text() and a.js("!!document.querySelector('.m.ow')"),'شكل رسالة المالك')
        k=[k for k,x in fb.db['g'].items() if x['x']=='أهلاً بالجميع'][0];hold=lambda p,k:(p.js("k=>{const r=document.querySelector(`[data-k=\"${k}\"] .bb`).getBoundingClientRect();window.__q=[r.x+20,r.y+12]}",k),p.p.mouse.move(*p.js('__q')),p.p.mouse.down(),p.wait(460),p.p.mouse.up(),p.wait(250))
        hold(a,k);ok(a.js("document.querySelectorAll('.emr button').length")==6,'قائمة الضغط المطوّل');a.js("document.querySelectorAll('.emr button')[2].click()");a.wait(400);ok(fb.db['g'][k].get('h')=={'me1':'🔥'},'تفاعل',fb.db['g'][k]);o.wait(200);ok('🔥' in o.js("document.querySelector(`[data-k=\"%s\"]`).textContent"%k),'التفاعل يوصل')
        hold(a,k);a.tap('رد',exact=True);say(a,'هلا فيك');r=[x for x in fb.db['g'].values() if x['x']=='هلا فيك'][0];ok(r.get('r')==k and r['rn']=='خيال','رد',r);ok(not a.js("!!document.querySelector('.rep:not([hidden])')"),'ينقفل الرد')
        a.p.mouse.dblclick(*[x for x in a.js("(()=>{const r=document.querySelector(`[data-k=\"%s\"] .bb`).getBoundingClientRect();return[r.x+20,r.y+12]})()"%k)]);a.wait(400);ok(fb.db['g'][k]['h'].get('me1')=='❤️','ضغطتين قلب',fb.db['g'][k].get('h'))
        k2=[k for k,x in fb.db['g'].items() if x['x']=='مرحبا يا مالك'][0];hold(o,k2);ok('حظر من المجتمع' in o.text() and 'ثبّتها فوق' in o.text(),'أدوات المالك');o.tap('حذف الرسالة');o.wait(400);ok(k2 not in fb.db['g'],'المالك يحذف');a.wait(200);ok('مرحبا يا مالك' not in a.text(),'تختفي عند الكل')
        hold(a,k);ok('حظر من المجتمع' not in a.text() and 'بلاغ' not in a.js("document.querySelector('.sh').innerText"),'ما يبلّغ على المالك');a.js('shut()');hold(a,'m7');a.tap('بلاغ',exact=True);a.btn('أرسل البلاغ');a.wait(400);ok(fb.db['r']['m7']['me1']['u']=='a7','بلاغ',fb.db.get('r'));o.js("goBack();open_('reports')");o.wait(400);ok('حلو الإطار' in o.text(),'صفحة البلاغات');o.btn('احذفها');o.wait(400);ok('m7' not in fb.db['g'] and 'r' not in fb.db or not fb.db.get('r'),'حذف من البلاغ')
        o.js("goBack();open_('modset')");o.wait(400);o.tap('قفل الشات');o.wait(300);ok(fb.db['cfg'].get('lock')==True,'قفل',fb.db.get('cfg'));a.js("goBack();RV=null;open_('chat')");a.wait(700);ok('قفل الكلام' in a.text(),'المقفول يقرأ بس');o.tap('قفل الشات');o.wait(200)
        # صفحة شخص، كتم
        a.js("goBack();RV=null;open_('chat')");a.wait(700);a.js("document.querySelector('.m .nm').click()");a.wait(500);ok(a.js('now().name')=='user' and '@' in a.text(),'صفحة شخص');a.tap('كتم',exact=True);a.wait(200);a.js('goBack()');a.wait(500);nm=a.js("S.json('mute')");ok(len(nm)==1 and not any(x in a.js("[...document.querySelectorAll('.nm')].map(e=>e.innerText).join('|')") for x in nm.values()),'الكتم يخفي رسائله',nm)
        # رسائل قديمة
        t=int(time.time()*1000)
        for i in range(120):fb.db['g']['z%03d'%i]={'u':'a1','n':'سارة','x':'قديمة %d'%i,'t':t-9e6-(120-i)*1000,'v':1}
        z=phone(fb,port,ls={'acct':ACCT('me1')});z.js("open_('chat')");z.wait(900);c0=z.js("document.querySelectorAll('.m').length");z.js("document.querySelector('.msgs').scrollTop=0");z.wait(700);c1=z.js("document.querySelectorAll('.m').length");ok(c0==60 and c1==100,'تحميل الأقدم',(c0,c1))
        # انقطاع القناة ثم رجوع
        for s in list(fb.subs):s['out'].put(None)
        z.wait(900);fb.db['g']['zz']={'u':'a1','n':'سارة','x':'بعد الانقطاع','t':t+5000,'v':1};fb.fire(None);z.js("document.querySelector('.msgs').scrollTop=1e8");z.wait(500);ok('بعد الانقطاع' in z.text(),'ترجع القناة لحالها')
    part(chat)
    def offline():
        fb,port=world();a=phone(fb,port,ls={'acct':ACCT('me1')},st={'offline':True});a.js("open_('talk')");a.wait(400);ok('ما وصل للخادم' in a.text(),'رسالة خطأ صادقة',a.text()[-300:]);a.js("goBack();open_('chat')");a.wait(400);ok('ما وصل للخادم' in a.text() and 'جرّب مرة ثانية' in a.text(),'الشات بدون نت',a.text()[-200:]);a.js("__app.offline=false");a.btn('جرّب مرة ثانية');a.wait(900);ok(a.js("document.querySelectorAll('.m').length")==8,'يرجع يشتغل',a.js("document.querySelectorAll('.m').length"))
    part(offline)
    def oldrules():
        fb,port=world(True);a=phone(fb,port,ls={'acct':ACCT('me1'),'noteNo':'1'});a.wait(300);a.js("open_('chat')");a.wait(600);ok('يفتح قريب' in a.text(),'قواعد قديمة',a.text()[-200:]);a.btn('أنا المطوّر');a.btn('نسخ القواعد');c=a.js("__calls.filter(c=>c[0]==='copy').pop()[1]");ok(json.loads(c)['rules']['g'],'نسخ القواعد');a.js("shut();goBack();open_('talk')");a.wait(500);a.p.locator('.cmp textarea').fill('تجربة');a.js("document.querySelector('.snd').click()");a.wait(400);ok('me1' in fb.db['m'],'مراسلة المالك تشتغل مع القواعد القديمة',a.js("$('toast').textContent"))
        a.js("goBack();open_('edit')");a.wait(200);a.p.locator('main:not([hidden]) input.in').nth(0).fill('كرار الجديد');a.btn('حفظ');a.wait(500);ok(fb.db['p']['me1']['n']=='كرار الجديد','تعديل الاسم مع القديمة',a.js("$('toast').textContent"));fb.old=False;a.js("rulesSheet()");a.tap('خلصت، افحصها');a.wait(500);ok(a.js('RV')==1,'يكتشف القواعد الجديدة')
        o=phone(fb,port,ls={'acct':ACCT('own1',1,n='خيال',u='khayal'),'own':'own1'});fb.old=True;o.js("RV=null;open_('inbox')");o.wait(600);ok('سارة' in o.text(),'صندوق المالك مع القديمة',o.text()[-200:])
    part(oldrules)
    def shop():
        fb,port=world();a=phone(fb,port,ls={'stats':stats(),'spd':{'best':41}});a.js("open_('tasks')");c0=a.js('coins()');k=0
        while a.js("!!document.querySelector('main:not([hidden]) .row .gd')") and k<12:a.js("document.querySelector('main:not([hidden]) .row .gd').click()");k+=1
        ok(c0==0 and a.js('coins()')==30+50+60+150+10+25,'نقاط المهام',(a.js('coins()'),k,a.js('ECO')));ok(a.js('streak()')==1,'سلسلة');a.js("goBack();open_('shop')");a.wait(200);a.js("[...document.querySelectorAll('.it')].find(e=>e.textContent.includes('لهب')).querySelector('.gd').click()");a.wait(150);ok('باقي لك 125' in a.text(),'ما يكفي',a.text()[-200:]);a.js("shut();[...document.querySelectorAll('.it')].find(e=>e.textContent.includes('جليد')).querySelector('.gd').click()");a.wait(150);a.btn('اشترِ بـ');a.wait(300);ok(a.js("has('ice')") and a.js('coins()')==125 and a.js('mine().f')=='ice','شراء ولبس بدون حساب',a.js('[coins(),mine()]'))
        a.js("goBack();open_('auth')");a.js("__app.gmail='lami@x.com'");a.btn('المتابعة عبر Google');a.wait(1700);ok(a.js('ME.f')=='ice' and fb.db.get('e',{}).get('me1',{}).get('o')=={'ice':True},'ينتقل للحساب',(a.js('ME.f'),fb.db.get('e')))
        a.js("open_('chat')");a.wait(600);a.p.locator('.cmp textarea').fill('شوفوا إطاري');a.js("document.querySelector('.snd').click()");a.wait(600);ok(fb.db['u']['me1']['f']=='ice','الناس يشوفون الإطار',fb.db['u'].get('me1',{}).get('f'))
        z=phone(fb,port,st={'gmail':'lami@x.com'});z.js("open_('auth')");z.btn('المتابعة عبر Google');z.wait(900);ok(z.js("has('ice')") and z.js('ME.f')=='ice' and z.js('coins()')>=25,'يرجع بجوال ثاني',z.js('[ME.f,coins(),ECO]'));z.js("open_('shop')");z.wait(150);z.js("[...document.querySelectorAll('.it')].find(e=>e.textContent.includes('جليد')).querySelector('.btn').click()");z.wait(400);ok(z.js('ME.f')=='' and fb.db['u']['me1']['f'] in('',None),'خلع الإطار',fb.db['u']['me1'].get('f'))
    part(shop)
    def misc():
        fb,port=world();a=phone(fb,port,ls={'acct':ACCT('me1')},st={'crash':'java.lang.NullPointerException\n at com.mykb.Kb','upd':{'v':'9.9','n':{'ar':'إصلاحات'}}});a.wait(700);ok('نزلت نسخة 9.9' in a.text() and 'إصلاحات' in a.text(),'تنبيه التحديث');ok('تعلّق أو طلع' in a.text(),'تقرير الانهيار');a.tap('التطبيق تعلّق أو طلع');a.btn('أرسله للمطوّر');a.wait(400);ok('NullPointer' in list(fb.db['m']['me1'].values())[0]['x'] and not a.js("__app.crash"),'وصل التقرير')
        a.js("go('kbd')");a.p.locator('.srch input').fill('هزاز');a.wait(150);ok('الصوت والهزاز' in a.text() and 'عبارات جاهزة' not in a.text(),'بحث الإعدادات');a.tap('الصوت والهزاز');ok(a.js('now().name')=='press','يفتح الصفحة');a.tap('ميكانيكي');ok(a.js("S.get('sndt')")=='mech','تغيير الصوت');ok(a.js('goBack()')==1 and a.js('now().name')=='kbd','رجوع');ok(a.js('goBack()')==1 and a.js('now().name')=='home','رجوع للرئيسية');ok(a.js('goBack()')==0,'خروج')
        a.js("open_('langs')");a.wait(100);a.p.locator('.srch input').fill('فرنس');a.wait(100);a.btn('إضافة');ok('fr' in a.js("S.json('langs')"),'إضافة لغة',a.js("S.json('langs')"));a.js("document.querySelector('[aria-label=\"إزالة العربية\"]').click()");ok(a.js("S.get('ar')")=='0','إزالة العربي');a.js("goBack()")
        a.js("open_('games')");a.wait(300);a.tap('PUBG MOBILE');ok(a.js("S.json('apps')['com.a']")==0,'إيقاف لعبة');a.tap('PUBG MOBILE');ok(a.js("S.json('apps')['com.a']") is None,'رجوع للأصل');a.js("goBack()")
        a.js("open_('shots')");a.wait(100);a.tap('احفظ السكرينات بالحافظة');a.wait(200);ok(a.js("S.get('shotsOn')")=='1' and a.js("document.querySelector('main:not([hidden]) .list .row').classList.contains('on')"),'تفعيل السكرين');a.js('goBack()')
        a.js("wearTheme(TH[12][1]);S.set('fx','wave')");code=a.js('lookCode()');a.js("wearTheme(TH[0][1]);S.set('fx','')");ok(a.js("c=>{const l=readLook('شوفوا '+c+' حلوة');return l&&JSON.stringify(l.theme)===JSON.stringify(TH[12][1])&&l.fx==='wave'}",code),'رمز السمة',code);ok(a.js("readLook('ST1.'+btoa(JSON.stringify([['red;}','url(x)','1','2','3']])))") is None,'رمز خبيث مرفوض');a.js("c=>tryLook(readLook(c))",code);a.wait(300);a.btn('البسها');ok(a.js("S.get('fx')")=='wave','لبس السمة')
        a.js("open_('backup')");a.btn('نسخ رمز الإعدادات');bk=a.js("__calls.filter(c=>c[0]==='copy').pop()[1]");z=phone(fb,port);z.js("open_('backup')");z.p.locator('textarea.in').last.fill(bk);z.btn('رجّع إعداداتي');z.wait(1500);ok(z.js("S.get('fx')")=='wave' and 'fr' in z.js("S.json('langs')"),'استرجاع النسخة',z.js("S.get('fx')"));ok(not z.js('!!ME'),'النسخة بدون حساب')
        a.js("goBack();open_('speed')");a.wait(200);ws=a.js("[...document.querySelectorAll('.spd span')].slice(0,6).map(e=>e.textContent)");a.p.locator('main:not([hidden]) input.in').fill(' '.join(ws)+' ');a.wait(150);ok(a.js("document.querySelectorAll('.spd .ok').length")==6,'كلمات صح',a.js("document.querySelectorAll('.spd .ok').length"));a.wait(30500);ok('كلمة بالدقيقة' in a.text() and a.js("S.json('spd').last")>5,'نتيجة السرعة',a.js("S.json('spd')"));a.btn('سجّلني مع المتصدرين');a.wait(900);ok('me1' in fb.db['s'] and a.js('now().name')=='top','المتصدرين',a.js('now().name'))
        a.js("while(ST_.length>1)pop();open_('settings')");a.wait(300);a.js("open_('notes')");a.wait(300);a.tap('تشغيل الإشعارات',True);a.wait(300);j=a.js("__calls.filter(c=>c[0]==='note'&&c[1]).pop()");ok(j and json.loads(j[1])['uid']=='me1','الإشعارات',j);a.js('goBack()');a.wait(300);fb.db.setdefault('g',{}).update({'zz1':{'u':'me1','n':'K','x':'رسالتي','t':1},'zz2':{'u':'me1','n':'K','x':'📷','k':'i','t':2},'zz3':{'u':'other','n':'O','x':'غيري','t':3}});fb.db.setdefault('gm',{})['zz2']='data:image/jpeg;base64,AA';a.tap('حذف حسابي');a.btn('احذفه نهائياً');a.wait(1500);ok(set(fb.db.get('g',{}))&{'zz1','zz2','zz3'}=={'zz3'} and 'zz2' not in fb.db.get('gm',{}),'الحذف يمسح رسائله وصوره',list(fb.db.get('g',{})));ok('me1' not in fb.users and 'me1' not in fb.db['p'] and 'me1' not in fb.db.get('u',{}) and 'karrar_l' not in fb.db['n'],'حذف الحساب',(list(fb.users),list(fb.db['p'])))
        a.js("openPage('shots')");ok(a.js('now().name')=='shots','فتح من الكيبورد');a.js("openPage('kbd')");ok(a.js('now().name')=='kbd','تبويب من الكيبورد')
    part(misc)
    def upgrade():
        fb,port=world();old={'ui':'ar','ob':None,'skip':'1','seenV':None,'acct':{'uid':'me1','r':'ref:me1','e':'lami@x.com','u':'karrar_l','n':'Karrar','a':'','ok':1,'o':0},'phr':['هلا'],'fresh':{'x':'قديم','t':1},'theme':['hsl(350 50% 7%)','hsl(350 38% 28%)','hsl(350 42% 16%)','#fff','hsl(350 80% 50%)'],'delay':'250','langs':['tr','en']}
        a=phone(fb,port,ls=old);a.wait(900);ok('وش الجديد' in a.text(),'وش الجديد للمحدّثين');a.btn('حلو');ok(a.js('now().name')=='home','يدخل على طول');a.load();a.wait(900);ok('وش الجديد' not in a.text(),'مرة وحدة بس');ok(a.js("ME.pv.join()")=='google.com','يعرف طريقة الدخول',a.js('ME'))
    part(upgrade)
    er=[e for a in ALL for e in a.errs if '404' not in e and '401' not in e and '400' not in e];ok(not er,'أخطاء بالصفحة',er[:4])
    print('فحوصات',n,'فشل',len(bad))
