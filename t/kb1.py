from kbt import *
import sys
bad=[];n=0
def ok(c,name,info=''):
    global n;n+=1
    if not c:bad.append(name);print('✗',name,info)
with sync_playwright() as pw:
    b=pw.chromium.launch();p=page(b)
    T=lambda:p.evaluate('IME.t');J=p.evaluate
    def new(ls=None,**o):
        base={'sign':'x','phr':['هلا شباب']};base.update(ls or {});open_kb(p,base,**o);J("S.set('sign',dayKey())")
    # ١ الكتابة العادية
    new();write(p,'السلام عليكم ');ok(T()=='السلام عليكم ','عادي',T());ok(J('buf')=='','عادي buf',J('buf'));write(p,'كيف');ok(T()=='السلام عليكم كيف','عادي 2',T())
    tap(p,'send');ok(J('IME.sent')=='السلام عليكم كيف','إرسال');ok(J('full()')=='' ,'فضي بعد الإرسال')
    ok(J('ST.t')>=3,'عداد الكلمات',J('ST'))
    # ٢ الألعاب
    new(game=1,pkg='com.game');write(p,'سلام');ok(T()==J("convert('سلام')") and T()!='سلام' and J('buf')=='سلام','لعبة',T());write(p,' هلا 12');ok(T()==J("convert('سلام هلا 12')"),'لعبة سطر',T());ok(T().startswith('12 '),'لعبة أرقام أول',T())
    tap(p,'send');J("OPEN({game:1,pkg:'com.game'})");p.wait_for_timeout(100);ok('كيف طلع' in J("$('bar').textContent"),'سؤال اللعبة')
    J("answer(false)");write(p,'سلام');ok(T()=='سلام','بعد معكوس',T())
    # ٣ إعادة تشغيل الخانة ونفس النص
    new(game=1,pkg='com.g2');write(p,'سلام');J("IME.a=IME.b=-1;onRestart(IME.t)");write(p,'ا');ok(T()==J("convert('سلاما')"),'stale',T());ok(J("IME.calls.some(c=>c[0]==='recompose')"),'recompose انادى')
    J("IME.t='';IME.c=0;IME.a=IME.b=-1;onRestart('')");ok(J('buf')=='','فضت',J('buf'));write(p,'هلا');ok(T()==J("convert('هلا')"),'بعد التفريغ',T())
    J("IME.t='';IME.c=0;IME.a=IME.b=-1;onCleared(5)");write(p,'هلا');ok(T()==J("convert('هلا')"),'onCleared',T())
    # ٤ خانة الإيميل ثم كلمة السر
    new(kind='email');ok(J('page')=='tr','إيميل لاتيني',J('page'));write(p,'user@');J("IME.first=IME.t;IME.t='';IME.c=0;OPEN({kind:'',priv:1,re:1})");p.wait_for_timeout(50);write(p,'abc');ok(T()=='abc' and J('IME.first')=='user@','خلط الخانات',(J('IME.first'),T()));ok(J('priv')==True,'priv')
    before=J('ST.t');write(p,' ');ok(J('ST.t')==before,'ما ينحسب بكلمة السر');ok(J("$('bar').querySelectorAll('.sg').length")==0,'بدون اقتراحات')
    ok(J("S.get('lastLang','-')")=='-','لغة الإيميل ما تنحفظ',J("S.get('lastLang','-')"))
    # ٥ المسح والتراجع
    new();write(p,'مرحبا بكم ');J("wiped=''");tap(p,'del',900);t=T();ok(len(t)<4,'مسح طويل',t);p.wait_for_timeout(60);ok('تراجع' in J("$('bar').textContent"),'زر تراجع',J("$('bar').textContent"));J('doUndo()');ok(T()=='مرحبا بكم ','رجع النص',T())
    new();write(p,'هلا');tap(p,'del');ok(T()=='هل','مسح حرف',T())
    # ٦ آخر نسخة
    new({'chipT':'2'});J("IME.clips=[['نص منسوخ',Date.now()]];OPEN()");p.wait_for_timeout(150);ok(J("!!document.querySelector('.pst')"),'الشريحة');p.wait_for_timeout(2300);ok(not J("!!document.querySelector('.pst')"),'تختفي لحالها')
    ok(J("clips[0]")=='نص منسوخ','تبقى بالحافظة')
    new();J("IME.clips=[['قديم',Date.now()-600000]];OPEN()");p.wait_for_timeout(100);ok(not J("!!document.querySelector('.pst')"),'القديم ما يطلع')
    new();J("IME.clips=[['انسخني',Date.now()]];OPEN()");p.wait_for_timeout(100);q=J("(()=>{const r=document.querySelector('.pst').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]})()");p.mouse.click(*q);p.wait_for_timeout(80);ok(T()=='انسخني','لصق',T());ok(not J("!!document.querySelector('.pst')"),'راحت بعد اللصق')
    new();J("IME.clip=JSON.stringify(['من النظام',Date.now()-1000]);OPEN()");p.wait_for_timeout(100);ok(J("!!document.querySelector('.pst')"),'clip()');J("setFresh(null);OPEN()");p.wait_for_timeout(100);ok(not J("!!document.querySelector('.pst')"),'ما يتكرر')
    # السكرين
    shot="IME.shots=[{id:'a1',t:Date.now()-500,w:10,h:20,th:'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'}]"
    new(img=1);J(shot+";onShot()");p.wait_for_timeout(120);ok('السكرين' in J("$('bar').textContent"),'شريحة السكرين');J("pasteShot('a1')");p.wait_for_timeout(60);ok(J("IME.calls.some(c=>c[0]==='shot')"),'لصق السكرين');J("OPEN({img:1})");p.wait_for_timeout(100);ok('السكرين' not in J("$('bar').textContent"),'ما يرجع')
    new(img=0);J(shot+";onShot()");p.wait_for_timeout(100);ok('السكرين' not in J("$('bar').textContent"),'خانة ما تقبل صور');J("open_('clip')");ok(J("document.querySelectorAll('.sh div').length")==1,'السكرين بالحافظة')
    J("IME.img=false;pasteShot('a1')");p.wait_for_timeout(60);ok('انتسخت' in J("$('toast').textContent"),'رسالة النسخ')
    # ٧ التخفي
    new({'inc':'1'});J("IME.clips=[['سري',Date.now()]];OPEN()");write(p,'كلمة ');ok(J('clips.length')==0 and not J("U.ar&&U.ar['كلمة']") and J('ST.t')==0,'التخفي',J('[clips,U,ST]'))
    # ٨ الحاسبة
    new();J("go('s1')");
    for q,a in [('25*4=','100'),('(2+3)*4=','20'),('10/4=','2.5'),('200*15%=','30'),('2^10=','1024'),('0.1+0.2=','0.3'),('٥+٣=','٨'),('5=',''),('abc=',''),('1/0=',''),('3(4)=','12'),('-5+2=','-3')]:ok(J('q=>calc(q)',q)==a,'حاسبة '+q,J('q=>calc(q)',q))
    J("type('25×4=')");p.wait_for_timeout(60);ok('= 100' in J("$('bar').textContent"),'شريحة الحاسبة')
    # ٩ أول حرف كبير
    new({'lastLang':'en','langs':['en']});ok(J('shift')==1,'كبير أول');write(p,'Hello ');ok(T()=='Hello ' and J('shift')==0,'بعدها صغير',(T(),J('shift')))
    J("type('. ')");p.wait_for_timeout(60);ok(J('shift')==1,'بعد النقطة');tap(p,'shift');p.wait_for_timeout(60);ok(J('shift')==0,'طفاه المستخدم',J('shift'))
    new({'lastLang':'en','langs':['en']},game=1,pkg='g');ok(J('shift')==0,'اللعبة بدون كبير')
    # ١٠ المؤشر بالمسافة
    new();write(p,'هلا ');q=J("KEYPOS(' ')");p.mouse.move(*q);p.mouse.down();p.wait_for_timeout(480);p.mouse.move(q[0]-45,q[1],steps=4);p.wait_for_timeout(30);p.mouse.up();ok(J("IME.calls.filter(c=>c[0]==='cursor').reduce((a,c)=>a+c[1],0)")==-4,'المؤشر',J("IME.calls.filter(c=>c[0]==='cursor')"));ok(T()=='هلا ','ما انكتبت مسافة',repr(T()))
    p.mouse.move(*q);p.mouse.down();p.mouse.move(q[0]+80,q[1],steps=4);p.mouse.up();p.wait_for_timeout(50);ok(J('page')=='tr','سحب يغير اللغة',J('page'));ok(J("S.get('lastLang')")=='tr','تنحفظ اللغة')
    # ١١ خام
    new({'lastLang':'en','langs':['en']},raw=1);write(p,'ls');ok(T()=='ls' and J("IME.calls.every(c=>c[0]==='commit')"),'خام',J('IME.calls'))
    # ١٢ الزخرفة
    new();write(p,'خيال');J("emoTab='deco';open_('emoji')");p.wait_for_timeout(60);J("document.querySelectorAll('.fc.dc button')[3].click()");ok('خيال' in T() and T()!='خيال','زخرفة',T())
    new();write(p,'ابو خيال');J("emoTab='deco';open_('emoji')");p.wait_for_timeout(60);J("document.querySelectorAll('.fc.dc button')[3].click()");ok('ابو خيال' in T() and T()!='ابو خيال' and T().count('خيال')==1,'زخرفة كلمتين',T())
    new(game=1,pkg='g3');write(p,'خيال');J("emoTab='deco';open_('emoji')");J("document.querySelectorAll('.fc.dc button')[3].click()");ok(T()==J('convert(buf)') and len(T())>5,'زخرفة لعبة',T())
    # ١٣ الاختصارات
    new({'abbr':{'سع':'السلام عليكم'}});write(p,'سع ');ok(T()=='السلام عليكم ','اختصار',T());tap(p,'send');write(p,'سع');tap(p,'send');ok(J('IME.sent')=='السلام عليكم','اختصار مع الإرسال',J('IME.sent'))
    new({'abbr':{'سع':'السلام عليكم'}},game=1,pkg='g4');write(p,'سع');tap(p,'send');ok(J('IME.sent')==J("convert('السلام عليكم')"),'اختصار لعبة',J('IME.sent'))
    # ١٤ الأرقام
    new(kind='num');ok(J('page')=='np','لوحة أرقام');write(p,'2027');ok(T()=='2027','أرقام',T());tap(p,'del');ok(T()=='202','مسح رقم');new(kind='phone');write(p,'+9');ok(T()=='+9','هاتف',T());J('go(lastLetters,1)');ok(J('page')=='ar','رجوع للحروف')
    new({'dig':'1'});write(p,'٥٠');ok(T()=='٥٠','أرقام عربية',T())
    # ١٥ الإيموجي
    new();write(p,'هلا');J("open_('emoji')");p.wait_for_timeout(500);q=J("(()=>{const r=document.querySelectorAll('.eg a')[2].getBoundingClientRect();return[r.x+20,r.y+20]})()");p.mouse.click(*q);p.wait_for_timeout(50);ok(T()=='هلا🔥','إيموجي',T());ok(J("S.json('rec')[0]")=='🔥','الأخيرة')
    q=J("(()=>{const r=[...document.querySelectorAll('.eg a')].find(a=>a.textContent==='👍').getBoundingClientRect();return[r.x+20,r.y+20]})()");p.mouse.move(*q);p.mouse.down();p.wait_for_timeout(420);p.mouse.up();ok(J("document.querySelectorAll('#pop button').length")==6,'ألوان البشرة',J("document.querySelectorAll('#pop button').length"));J("document.querySelectorAll('#pop button')[3].click()");ok(T().endswith('👍🏽'),'لون',T())
    J("open_('');open_('emoji')");p.wait_for_timeout(200);ok('👍🏽' in J("document.querySelector('.eg').textContent"),'يتذكر اللون')
    J("openFind()");p.wait_for_timeout(500);t0=T();write(p,'ضحك');p.wait_for_timeout(60);ok(J("$('res').children[0].textContent")=='😂','بحث',J("$('res').textContent.slice(0,20)"));ok(T()==t0,'البحث ما يكتب بالتطبيق');J("$('res').children[0].click()");ok(T()==t0+'😂','من البحث',T());h=J('IME.h');tap(p,'done');ok(J('find')==False and J('IME.h')==h-50,'سكر البحث')
    new({'langs':['en'],'lastLang':'en'});J("openFind()");p.wait_for_timeout(400);
    for w,e in [('fire','🔥'),('heart','❤️'),('cat','🐈'),('araba','🚗'),('سيارة','🚗'),('قطة','🐈'),('علم العراق','🇮🇶'),('كرة','⚽')]:
        r=J('w=>lookup(w).slice(0,12)',w);ok(e in r,'بحث '+w,r)
    # ١٦ اقتراح إيموجي
    new();write(p,'حبيبي');p.wait_for_timeout(60);ok('❤️' in J("$('bar').textContent"),'إيموجي مع الكلمة',J("$('bar').textContent"))
    J("document.querySelector('.sg.em').onpointerup({clientX:-99,clientY:-99})")
    new(game=1,pkg='x');write(p,'حبيبي');p.wait_for_timeout(60);ok('❤️' not in J("$('bar').textContent"),'اللعبة بدون إيموجي')
    # ١٧ الاقتراح والمسافة التلقائية
    new();write(p,'السل');p.wait_for_timeout(60);l=J('suggest().list');ok('السلام' in l,'اقتراح',l);J("choose('السلام')");ok(T()=='السلام ','اختيار',T());J("type('،')");ok(T()=='السلام، ','فاصلة لاصقة',repr(T()));write(p,'هلا ');ok(T()=='السلام، هلا ','يكمل',repr(T()))
    # ١٨ بدون عربي
    new({'ar':'0','langs':['tr','en']});ok(J('page')=='tr','بدون عربي',J('page'));J('nextLang(1)');ok(J('page')=='en','يلف');J('nextLang(1)');ok(J('page')=='tr','يلف 2')
    # ١٩ نفس الخانة تتغير خياراتها (واتساب): تبقى صفحة الرموز
    new(pkg='w');J("go('s1')");J("OPEN({pkg:'w',re:1})");ok(J('page')=='s1','تبقى الرموز',J('page'));J("OPEN({pkg:'w'})");ok(J('page')=='ar','فتح جديد')
    # ٢٠ كل الصفحات بكل اللغات
    for l in J('Object.keys(L)'):
        new({'langs':[l],'lastLang':l});ok(J('page')==l and J("keys.length")>30,'لغة '+l)
        w=J("k=>[...L[k][1].split(' ')[0]].slice(0,4).join('')",l);J("shift=0;capSkip='';draw()");p.wait_for_timeout(30)
        for c in w:tap(p,c)
        ok(T().lower()==w.lower() or l in('tr','az'),'كتابة '+l,(T(),w))
    e=[x for x in p.errs if '404' not in x];ok(not e,'أخطاء',e[:3])
    print('فحوصات',n,'فشل',len(bad))
