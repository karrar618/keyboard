# فحص جديد 3.1 بصفحة التطبيق
from apt import *
from seed import *
R_=[]
def ok(name,c,extra=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+name+('' if c else '  '+str(extra)[:500]))
def errs(a):return [e for e in a.errs if '404' not in e]
def closesheet(a):a.js('shut()');a.wait(200)
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for W in (390,340):
        fb=FB();port=fbserve(fb);seed(fb)
        fb.db['u']['me1']={'u':'karrar_l','n':'Karrar','a':'','b':'','v':1,'j':1}
        a=Phone(b,fb,port,w=W,ls={'acct':ACCT('me1'),'noteNo':'1','stats':{'t':1234,'s':0,'d':{}},'spd':{'best':57},'seenV':'3.0'});a.wait(900)
        t=a.text()
        ok(f'{W} شاشة الجديد تطلع',all(x in t for x in ['وش الجديد','زر الترجمة','المايك','أسطر الألعاب','رتّب أزرارك','وضع الجوال الضعيف']),t[-600:])
        a.shot(f'new{W}');closesheet(a)
        a.js("open_('search');go('home')");a.wait(200);ok(f'{W} الرجوع لنفس القسم ما يطلع شاشة فاضية',a.js("!!document.querySelector('main:not([hidden])')&&!$('nav').hidden"))
        a.js("go('kbd')");a.wait(300);t=a.text()
        ok(f'{W} أقسام الإعدادات الجديدة',all(x in t for x in ['الأداء','الترجمة والمايك','رتّب الأسطر الطويلة','طول السطر','22 حرف','طريقة فصل الأسطر']),t[:800])
        a.shot(f'kbd{W}',True)
        a.tap('طول السطر',True);a.wait(200);a.tap('26 حرف',True);a.wait(200)
        ok(f'{W} اختيار طول السطر',a.js("S.get('wrapN')")=='26' and '26 حرف' in a.text(),a.js("S.get('wrapN')"))
        a.tap('طريقة فصل الأسطر');a.wait(200);a.tap('طريقة 2',True);a.wait(200)
        ok(f'{W} اختيار طريقة الفصل',a.js("S.get('brk')")=='u')
        a.tap('وضع الجوال الضعيف');a.wait(200)
        ok(f'{W} الجوال الضعيف يطبّق على التطبيق',a.js("root.classList.contains('lite')&&S.get('lite')==='1'"))
        a.tap('وضع الجوال الضعيف');a.wait(200)
        ok(f'{W} وينطفي',a.js("!root.classList.contains('lite')&&S.get('lite')==='0'"))
        a.js("open_('tr')");a.wait(600);t=a.text()
        ok(f'{W} صفحة الترجمة والمايك',all(x in t for x in ['زر الترجمة','زر المايك','ترجم الرسائل إلى','لهجتك بالمايك','اللغات المنزّلة','نزّل لغة','powered by Google Translate']),t)
        a.shot(f'tr{W}',True)
        n=a.js("document.querySelectorAll('main:not([hidden]) .btn').length")
        a.p.get_by_role('button',name='نزّلها').locator('visible=true').first.click();a.wait(500)
        ok(f'{W} تنزيل لغة',any(c[0]=='trGet' for c in a.js('__calls')),a.js("__calls.filter(c=>c[0].startsWith('tr'))"))
        got=[c for c in a.js('__calls') if c[0]=='trGet'][0][1]
        ok(f'{W} تطلع بالمنزّلة',a.js(f"!![...document.querySelectorAll('main:not([hidden]) h2')].find(h=>h.textContent==='اللغات المنزّلة')") and a.js(f"document.querySelector('main:not([hidden])').innerText.includes(trName('{got}'))"))
        a.p.get_by_role('button',name='احذف').locator('visible=true').first.click();a.wait(200);a.p.get_by_role('button',name='احذف').locator('visible=true').last.click();a.wait(500)
        ok(f'{W} حذف لغة',any(c[0]=='trDelete' for c in a.js('__calls')),a.js('__calls.slice(-6)'))
        a.js("go('me')");a.wait(300);a.js("open_('settings')");a.wait(400);t=a.text()
        ok(f'{W} مفاتيح الإعدادات',all(x in t for x in ['وضع الجوال الضعيف','أرقامي بصفحتي']),t[-900:])
        a.shot(f'set{W}',True)
        a.js("open_('user','a1')");a.wait(900);t=a.text()
        ok(f'{W} صفحة شخص: ثلاث أرقام',all(x in t for x in ['كلمة كتبها','كلمة بالدقيقة','الإطار']),t)
        a.shot(f'user{W}')
        a.js("open_('user',ME.uid)");a.wait(1200);t=a.text()
        ok(f'{W} صفحتي: أرقامي انرفعت',fb.db.get('q',{}).get('me1',{}).get('n')==1234 and '1234' in t.replace(',','').replace('٬',''),[fb.db.get('q'),t[:400]])
        a.shot(f'own{W}')
        a.js("open_('user','a1')");a.wait(900)
        a.js("go('home')");a.wait(300)
        ok(f'{W} بدون أخطاء',not errs(a),errs(a))
        a.c.close()
    # صفحة شخص ثاني تبين أرقامه المرفوعة
    fb=FB();port=fbserve(fb);seed(fb);fb.db.setdefault('q',{})['a1']={'n':45210,'w':88,'t':1}
    a=Phone(b,fb,port,ls={'acct':ACCT('me1'),'noteNo':'1','seenV':'3.1.1'});a.js("open_('user','a1')");a.wait(900);t=a.text().replace(',','').replace('٬','')
    ok('أرقام الشخص الثاني',('45210' in t) and ('88' in t),t);a.shot('other');ok('بدون أخطاء (شخص)',not errs(a),errs(a));a.c.close()
    # المالك والقواعد قديمة: تنبيه التحديث
    fb=FB();port=fbserve(fb);seed(fb);fb.deny.add('q')
    o=Phone(b,fb,port,ls={'acct':ACCT('own1',1,n='خيال',u='khayal'),'own':'own1','noteNo':'1','seenV':'3.1.1','stats':{'t':5,'s':0,'d':{}}});o.wait(1500);t=o.text()
    ok('المالك: تنبيه تحديث القواعد','قواعد Firebase تحتاج تحديث' in t,t[:600]);o.shot('owner')
    o.tap('قواعد Firebase تحتاج تحديث');o.wait(300);ok('خطوات التحديث',('انسخ' in o.text() or 'Firebase' in o.text()),o.text()[-600:]);o.shot('rules')
    ok('بدون أخطاء (المالك)',not [e for e in errs(o) if '401' not in e],errs(o))
    b.close()
print(sum(R_),'/',len(R_))
