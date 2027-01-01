# البحث عن أي ميزة: من الرئيسية ومن صفحة الكيبورد
from apt import *
from seed import *
R_=[]
def ok(name,c,extra=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+name+('' if c else '  '+str(extra)[:600]))
def errs(a):return [e for e in a.errs if '404' not in e and '401' not in e]
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for W in (390,340):
        fb=FB();port=fbserve(fb);seed(fb)
        fb.db['u']['me1']={'u':'karrar_l','n':'Karrar','a':'','b':'','v':1,'j':1}
        a=Phone(b,fb,port,w=W,ls={'acct':ACCT('me1',pub=1),'noteNo':'1','seenV':'3.1'});a.wait(2500)
        ok(f'{W} زر البحث بالرئيسية',a.js("!!document.querySelector('main:not([hidden]) .find')"));a.shot(f'find_home{W}')
        a.js("document.querySelector('main:not([hidden]) .find').click()");a.wait(600)
        ok(f'{W} تنفتح صفحة البحث',a.js("now().name")=='search')
        TOP="document.querySelector('main:not([hidden])')"
        titles=lambda:a.js("[..."+TOP+".querySelectorAll('.list .tx b')].map(x=>x.textContent)")
        def q(s):a.js(TOP+".querySelector('input').value=%s;"%json.dumps(s)+TOP+".querySelector('input').dispatchEvent(new Event('input'))");a.wait(250);return titles()
        for s,want in [('مايك','المايك'),('الترجمة','الترجمة'),('لون','لون الكيبورد'),('صوت','مستوى الصوت'),('اهتزاز','الهزاز'),('خلفية','صورة الخلفية'),('ثقيل','وضع الجوال الضعيف'),
                       ('الحافظة','آخر نسخة فوق الأزرار'),('مقلوب','تصحيح العربي للألعاب'),('متابعين','المتابعين'),('كلمة سر','كلمة السر'),('تحديث','التحديثات'),
                       ('اشعارات','الإشعارات'),('ايموجي','إيموجي مع الكلمة'),('حظر','المكتومين'),('رابط','أرسل التطبيق لربعك'),('حذف الحساب','حذف حسابي')]:
            r=q(s);ok(f'{W} «{s}» يلقى «{want}»',want in r[:4],r[:6])
        ok(f'{W} كلمة ما لها وجود',q('زرافة')==[] and 'ما لقيت' in a.js(TOP+".innerText"))
        q('مايك');a.shot(f'find_q{W}')
        def go_(s,want):
            r=q(s);a.js("[..."+TOP+".querySelectorAll('.list .row')].find(x=>x.querySelector('b').textContent===%s).click()"%json.dumps(want));a.wait(900)
        def back():a.js("goBack()");a.wait(500)
        go_('صوت','مستوى الصوت');ok(f'{W} يوديك لمكان الصوت ويأشر عليه',a.js("now().name")=='press' and a.js("!!"+TOP+".querySelector('.spot')"),(a.js("now().name"),a.text()[:200]));a.shot(f'find_spot{W}');back()
        go_('متابعين','المتابعين');ok(f'{W} المتابعين',a.js("now().name")=='fol',a.js("now().name"));back()
        go_('تحديث','التحديثات');ok(f'{W} التحديثات تأشر بالإعدادات',a.js("now().name")=='settings' and a.js("!!"+TOP+".querySelector('.spot')"),a.js("now().name"));back()
        go_('ترتيب الأزرار','ترتيب أزرار الشريط');ok(f'{W} ترتيب الأزرار',a.js("now().name")=='tr' and a.js("!!"+TOP+".querySelector('.spot')"),a.js("now().name"));back()
        ok(f'{W} البحث يبقى مكتوب بعد الرجوع',a.js(TOP+".querySelector('input').value")=='ترتيب الأزرار')
        go_('خلفية','صورة الخلفية');ok(f'{W} الخلفية تفتح قسم الصورة',a.js("tab")=='look' and 'صورة' in a.text() and a.js("lookTab")=='bg',(a.js("tab"),a.js("lookTab")))
        a.js("go('kbd')");a.wait(400);a.js("const i="+TOP+".querySelector('input');i.value='مايك';i.dispatchEvent(new Event('input'))");a.wait(300)
        ok(f'{W} بحث صفحة الكيبورد يشمل كل شي',a.js("[..."+TOP+".querySelectorAll('.list .tx b')].map(x=>x.textContent)")[:1]==['المايك'],a.js("[..."+TOP+".querySelectorAll('.list .tx b')].map(x=>x.textContent)"))
        ok(f'{W} بدون أخطاء',not errs(a),errs(a)[:3])
print('النتيجة',sum(R_),'/',len(R_));sys.exit(0 if all(R_) else 1)
