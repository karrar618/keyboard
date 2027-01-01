# التحديث التلقائي: صفحة التطبيق وسطر الكيبورد
from apt import *
from seed import *
R_=[]
def ok(n,c,x=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+n+('' if c else '  '+str(x)[:500]))
errs=lambda a:[e for e in a.errs if '404' not in e]
UP=lambda **k:{'auto':True,'wifi':True,'can':True,'quiet':True,'pct':-1,'ready':'',**k}
NEW={'v':'9.9','n':{'ar':'أشياء جديدة'}}
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for W in (390,340):
        fb=FB();port=fbserve(fb);seed(fb)
        a=Phone(b,fb,port,w=W,st={'up':UP(can=False),'upd':{'v':'3.0'}});a.wait(900);T=a.text
        ok(f'{W} الرئيسية تقترح التفعيل','فعّل التحديث التلقائي' in T(),T()[:300]);a.shot(f'u{W}home')
        a.tap('فعّل التحديث التلقائي');a.wait(300);ok(f'{W} صفحة التحديثات','عندك آخر نسخة' in T() and 'نسختك 3.1.1' in T(),T()[:300]);a.shot(f'u{W}off')
        a.tap('يتحدث لحاله');a.wait(200);ok(f'{W} يشرح خطوة أندرويد','السماح من هذا المصدر' in T());a.shot(f'u{W}ask')
        a.btn('افتح الإعدادات');ok(f'{W} يفتح إذن أندرويد',['upAllow'] in a.js('__calls'))
        a.js("__app.up.can=true;onBack()");a.wait(200);ok(f'{W} بعد الإذن يشتغل','شغال: يتحدث والشاشة مطفية' in T() and 'بالواي فاي بس' in T() and ['upSet',True,True] in a.js('__calls'),T()[:400]);a.shot(f'u{W}on')
        a.tap('بالواي فاي بس');ok(f'{W} إطفاء الواي فاي بس',['upSet',True,False] in a.js('__calls'))
        a.js("go('home')");a.wait(200);ok(f'{W} ما يقترح مرة ثانية','فعّل التحديث التلقائي' not in T())
        ok(f'{W} بدون أخطاء',not errs(a),errs(a));a.c.close()
        a=Phone(b,fb,port,w=W,st={'up':UP(),'upd':NEW},ls={'upd':{'t':0,'v':'','n':None}});a.wait(900);T=a.text
        ok(f'{W} نزلت نسخة','نزلت نسخة 9.9' in T());a.tap('نزلت نسخة 9.9');a.wait(200);a.shot(f'u{W}new')
        a.btn('حدّث هسة');ok(f'{W} يبدأ التحميل',['upNow'] in a.js('__calls') and 'ينزل… 0%' in T());a.js("onUp('load',46)");a.wait(100);ok(f'{W} التقدم','ينزل… 46%' in T());a.shot(f'u{W}load')
        a.js("onUp('install',-1)");a.wait(100);ok(f'{W} يركّب','يركّب النسخة الجديدة' in T());a.js("onUp('fail',-1)");a.wait(100);ok(f'{W} لو رفض الجوال','حمّله من الموقع' in T() and 'حدّث هسة' in T());a.shot(f'u{W}fail')
        a.js("onUp('net',-1)");ok(f'{W} بدون نت','تأكد من النت' in T());ok(f'{W} بدون أخطاء 2',not errs(a),errs(a));a.c.close()
        # فتح أول مرة بعد التحديث
        a=Phone(b,fb,port,w=W,ls={'seenV':'3.0'});a.wait(1000);ok(f'{W} بعد التحديث تطلع قائمة الجديد','وش الجديد في 3.1.1' in a.text() and 'التحديث التلقائي' in a.text());a.shot(f'u{W}list');a.js('shut()');a.load();a.wait(1000);ok(f'{W} وما تتكرر','وش الجديد في' not in a.text());a.c.close()
    p=page(b,390,330);J=p.evaluate;chip="[...document.querySelectorAll('#bar .pst')].map(b=>b.textContent).join()"
    open_kb(p,{'ob':'x','ui':'ar','seenV':'3.0'});ok('الكيبورد يقول تحدّث التطبيق','تحدّث التطبيق' in J(chip),J(chip));fit(p);p.screenshot(path=R+'/try/ukb.png')
    write(p,'هلا');ok('ويختفي وقت الكتابة','تحدّث' not in J("$('bar').textContent"))
    open_kb(p,{'ob':'x','ui':'ar','seenV':'3.0'});r=J("(()=>{const r=document.querySelector('#bar .pst').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()");p.mouse.click(*r);p.wait_for_timeout(100)
    ok('ضغطة تفتح قائمة الجديد',['openApp','new'] in J('IME.calls'),J('IME.calls.slice(-3)'));J("OPEN({})");p.wait_for_timeout(150);ok('وما يرجع يطلع','تحدّث' not in J("$('bar').textContent"))
    open_kb(p,{'ob':'x','ui':'ar','seenV':'3.1.1','newHide':''});ok('نفس النسخة: ما يطلع','تحدّث' not in J("$('bar').textContent"))
print(sum(R_),'/',len(R_))
