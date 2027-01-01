# الشكل الجديد والأصوات
from apt import *
from seed import *
R_=[]
def ok(n,c,x=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+n+('' if c else '  '+str(x)[:400]))
def errs(a):return [e for e in a.errs if '404' not in e]
AU="""window.__osc=0;{const A=window.AudioContext,f=A.prototype.createOscillator;A.prototype.createOscillator=function(){window.__osc++;return f.call(this)}}"""
with sync_playwright() as pw:
    b=pw.chromium.launch();fb=FB();port=fbserve(fb);seed(fb)
    a=Phone(b,fb,port,ls={'acct':ACCT('me1'),'noteNo':'1','stats':stats()});a.wait(900);a.js(AU+";0")
    n=lambda:a.js('__osc')
    def did(name,f,want=True):
        a.wait(150);x=n();f();a.wait(350);ok(name,(n()>x)==want,(x,n()))
    a.p.mouse.click(195,2);a.wait(150)
    for t in ('الكيبورد','المظهر','المجتمع','حسابي','الرئيسية'):did('صوت '+t,lambda:a.p.locator('#nav button',has_text=t).click())
    c=a.js('coins()');did('استلام المهام',lambda:a.p.locator('.day1 .gd').click());ok('النقاط انزادت صح',a.js('coins()')==c+35,(c,a.js('coins()')))
    ok('زر كل المهام بعد الاستلام',a.p.locator('.day1',has_text='كل المهام').count()==1)
    a.p.locator('.spb').click();a.wait(200);ok('زر المسافة يفتح الكتابة',a.js("document.activeElement.tagName")=='TEXTAREA');a.p.keyboard.type('هلا');ok('ويكتب',a.js("document.querySelector('.try textarea').value")=='هلا')
    did('دخول قسم',lambda:a.p.locator('.tile').first.click());ok('لون الشات أزرق',a.js('root.dataset.c')=='blue')
    a.wait(500);did('إرسال رسالة',lambda:(a.p.locator('.cmp textarea').fill('سلام عليكم'),a.p.locator('.cmp .snd').click()))
    did('رسالة جديدة',lambda:(fb.put(['g','zz1'],{'u':'a1','n':'سارة','x':'هلا بيك','t':fb.now(),'v':1}),fb.fire(None),a.wait(500)))
    st=lambda c,b:a.js("([c,b])=>{const m=document.querySelector('.msgs'),e=document.createElement('div');e.className='m '+c;e.innerHTML='<div class=\"bb '+b+'\">x</div>';m.append(e);const s=getComputedStyle(e.firstChild),r=s.backgroundImage.slice(0,6)+'|'+s.boxShadow;e.remove();return r}",[c,b])
    ok('فقاعات المتجر والمالك تبقى برسائلي',all('gradie' in st('me',x) or 'linear' in st('me',x) or 'radial' in st('me',x) for x in ('bub bub-gold','bub bub-fire','bub bub-galaxy','bub bub-royal')) and 'linear' in st('me ow',''),[st('me','bub bub-gold'),st('me ow','')])
    ok('الملصق بدون حافة','none' in st('me','stk').split('|')[1],st('me','stk'))
    did('رجوع',lambda:a.js('goBack()'));ok('اللون رجع',a.js('root.dataset.c')=='red')
    a.js('App.quiet=()=>true');did('الجوال صامت: بدون صوت',lambda:a.p.locator('#nav button').nth(1).click(),False);a.js('App.quiet=()=>false')
    a.js("go('me');open_('settings')");a.wait(400);a.p.locator('.row',has_text='أصوات التطبيق').click();a.wait(300)
    ok('انطفت',a.js("S.get('appSnd')")=='0' and a.p.locator('.rng',has_text='مستوى أصوات').count()==0);did('مطفية: بدون صوت',lambda:a.js('goBack()'),False)
    ok('بدون أخطاء',not errs(a),errs(a));a.c.close()
    for L in ['ar','en','tr','ckb','fa','fr','de','es','ru','id']:
        for W in (390,340):
            a=Phone(b,fb,port,w=W,scale=1,ls={'ui':L,'acct':ACCT('me1'),'noteNo':'1','stats':stats()});a.wait(500)
            bad=a.js("""()=>{const o=[];document.querySelectorAll('.tile').forEach(t=>{const k=t.querySelector('.cp').getBoundingClientRect(),q={left:k.left+12,right:k.right-12,top:k.top+12,bottom:k.bottom};for(const e of t.querySelectorAll('b,small')){const g=document.createRange();g.selectNodeContents(e);for(const r of g.getClientRects())if(r.right>q.left&&r.left<q.right&&r.bottom-3>q.top&&r.top<q.bottom)o.push(e.textContent);if(e.getBoundingClientRect().bottom>t.getBoundingClientRect().bottom)o.push('طالع '+e.textContent)}});if(document.documentElement.scrollWidth>innerWidth)o.push('عرض');return o}""")
            ok(f'{L} {W} المربعات',not bad,bad)
            if W==340:a.shot('sk_'+L)
            a.c.close()
    b.close()
print('النتيجة',len(R_),'فشل',R_.count(False))
