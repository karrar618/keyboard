# ميزات 3.2 الجديدة: الحافظة على قد الكلام، الأرقام على الحروف، والكيبورد الأبيض الخاص ورموزه
import time
from apt import *
from seed import *
R_=[]
def ok(n,c,x=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+n+('' if c else '  '+str(x)[:500]))
CL=['❤️','السلام عليكم ورحمة الله وبركاته يا جماعة الخير','GG','https://www.instagram.com/reel/DaYtbN3u0G0/?igsh=MWFybnt3cWdlZUhlYQ==','طويل '*60,'هلا','سطر أول\nسطر ثاني\nسطر ثالث','12345']
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for W,H in ((390,330),(340,330),(844,260)):
        L=W==844;big={'w':W,'h':390} if L else {};p=page(b,W,H);J=p.evaluate
        def hold(l,ms=450):
            q=J('l=>KEYPOS(l)',l);p.mouse.move(*q);p.mouse.down();p.wait_for_timeout(ms)
        # الحافظة
        open_kb(p,{'ob':'x','ui':'ar','clips':CL,'pins':['مثبت']},**big);fit(p);J("open_('clip')");p.wait_for_timeout(80)
        h=J("[...document.querySelectorAll('.clip')].map(c=>[c.textContent,c.offsetHeight])");d={x[0]:x[1] for x in h};lo=next(v for k,v in d.items() if k.startswith('طويل'))
        ok(f'{W} القصير صغير والطويل طويل',d['GG']<=46 and d['هلا']<=46 and lo>120 and d['GG']<d['السلام عليكم ورحمة الله وبركاته يا جماعة الخير']<lo,d)
        ok(f'{W} كلها موجودة وبعواميد متساوية',len(h)==9 and J("[...document.querySelectorAll('.clips')].every(g=>{const w=[...g.children].map(c=>c.offsetWidth);return Math.max(...w)-Math.min(...w)<2&&g.children.length>="+('4' if L else '2')+"})"),len(h))
        ok(f'{W} ما فيه شي برا أو مقصوص',J("[...document.querySelectorAll('.clip')].every(c=>c.scrollWidth<=c.clientWidth+1&&c.getBoundingClientRect().right<=innerWidth+1)") and J("$('panel').scrollWidth<=$('panel').clientWidth"))
        J("[...document.querySelectorAll('.clip')].find(c=>c.textContent==='GG').querySelector('button').click()");ok(f'{W} الضغط يلصق',J('IME.t').strip()=='GG' and J('panel')=='',J('IME.t'))
        J("open_('clip')");J("[...document.querySelectorAll('.clip')].find(c=>c.textContent==='هلا').querySelector('[aria-label=\"تثبيت\"]').click()");ok(f'{W} التثبيت',J("pins[0]")=='هلا');J("[...document.querySelectorAll('.clip')].find(c=>c.textContent==='هلا').querySelector('[aria-label=\"حذف\"]').click()");ok(f'{W} الحذف',J("!pins.includes('هلا')&&!clips.includes('هلا')"))
        # الأرقام على الحروف
        open_kb(p,{'ob':'x','ui':'ar','nk':'1','num':'0'},**big);ok(f'{W} عشر أرقام على الصف الأول',J("[...document.querySelectorAll('#k .row')][0].querySelectorAll('.dg').length")==10 and J("[...document.querySelectorAll('#k .row .dg')].map(k=>k.dataset.h).join('')")=='1234567890')
        hold('ض');p.mouse.up();p.wait_for_timeout(40);hold('ح');p.mouse.up();p.wait_for_timeout(40);tap(p,'ض');ok(f'{W} المطوّل رقم والعادي حرف',J('IME.t')=='10ض',J('IME.t'))
        hold('ف');ok(f'{W} والأشكال القديمة باقية بعد الرقم',J("opts.map(o=>o._v).join('')")=='5٥ڤ',J("opts.map(o=>o._v).join('')"));p.mouse.up();J("go('en')");p.wait_for_timeout(30);ok(f'{W} وبالإنجليزي',J("keys.find(k=>/^q$/i.test(k.label)).hint")=='1');open_kb(p,{'ob':'x','ui':'ar','nk':'1','num':'0','dig':'1'},**big);hold('ص');p.mouse.up();ok(f'{W} ومع ١٢٣ يكتب عربي',J('IME.t')=='٢',J('IME.t'))
        open_kb(p,{'ob':'x','ui':'ar'},**big);ok(f'{W} الأصل ما تغيّر',J("document.querySelectorAll('.dg').length")==0 and J("document.querySelectorAll('#k .row').length")==5)
        # الكيبورد الأبيض
        open_kb(p,{'ob':'x','ui':'ar','skin':'white'},**big);ok(f'{W} بدون رمز ما يطلع',not J("root.classList.contains('wk')"))
        open_kb(p,{'ob':'x','ui':'ar','skin':'white','vip':'u','sign':time.strftime('%Y-%m-%d'),'theme':['#000','#111','#222','#fff','#f00']},**big);fit(p)
        ok(f'{W} الشكل والترتيب',J("root.classList.contains('wk')&&cfg.theme[4]==='#0775ca'") and J("[...document.querySelectorAll('#k .row')].map(r=>[...r.children].map(k=>k.textContent||'#').join('')).slice(0,3).join('|')")=='ضصثقفغعهخحج|شسيبلاتنمكط|ذءؤرىةوزظد#',J("[...document.querySelectorAll('#k .row')].map(r=>[...r.children].map(k=>k.textContent||'#').join('')).join('|')"))
        ok(f'{W} الشريط كامل',J("[...document.querySelectorAll('#bar button')].map(b=>b.getAttribute('aria-label')).join()")=='إخفاء الكيبورد,إعدادات سريعة,عبارات جاهزة,الإيموجي,زخرفة,ترجمة,الحافظة,تغيير اللغة,English,العربية',J("[...document.querySelectorAll('#bar button')].map(b=>b.getAttribute('aria-label')).join()"))
        w=J("[...document.querySelectorAll('#k .key,#bar button')].map(k=>k.getBoundingClientRect().width)");ok(f'{W} ولا زر ضيق أو برا',min(w)>=24 and J("[...document.querySelectorAll('#k .key')].every(k=>{const r=k.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth+.5})"),min(w))
        hold('ض');p.mouse.up();hold('ج');p.mouse.up();p.wait_for_timeout(40);ok(f'{W} المطوّل: ١ و @',J('IME.t')=='١@',J('IME.t'));tap(p,'@؟!');ok(f'{W} الرموز',J('page')=='s1');J("go('ar')");tap(p,'123');ok(f'{W} الأرقام',J('page')=='np');J("go('ar')");hold('123',650);p.mouse.up();ok(f'{W} المطوّل على 123 إيموجي',J('panel')=='emoji');J("open_('')")
        hold('space',10) if False else None;q=J("(()=>{const r=keys.find(k=>k.cls==='space').el.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()");p.mouse.move(*q);p.mouse.down();p.wait_for_timeout(450);p.mouse.up();ok(f'{W} المطوّل على المسافة مايك',J('panel')=='mic');J("open_('')");p.mouse.move(*q);p.mouse.down();p.wait_for_timeout(20);p.mouse.up();ok(f'{W} والعادي مسافة',J('IME.t').endswith(' '))
        p.mouse.move(*q);p.mouse.down();p.mouse.move(q[0]+80,q[1],steps=4);p.mouse.up();p.wait_for_timeout(40);ok(f'{W} السحب يبدّل اللغة',J('lastLetters')!='ar')
        J("go('ar')");J("[...document.querySelectorAll('#bar .lt')][0].dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))");r=J("(()=>{const r=document.querySelectorAll('#bar .lt')[0].getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()");p.mouse.click(*r);p.wait_for_timeout(60);ok(f'{W} زر En',J('page')=='en' and J("document.querySelectorAll('#bar .lt')[0].classList.contains('on')"),J('page'));r=J("(()=>{const r=document.querySelector('#bar button').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()");p.mouse.click(*r);p.wait_for_timeout(40);ok(f'{W} زر الإخفاء',['hide'] in J('IME.calls'),J('IME.calls')[-3:])
        J("S.set('skin','');dispatchEvent(new StorageEvent('storage',{key:'skin'}))");p.wait_for_timeout(260);ok(f'{W} يطفيه ويرجع شكله',not J("root.classList.contains('wk')") and J("cfg.theme[0]")=='#000')
        ok(f'{W} بدون أخطاء',not [e for e in p.errs if '404' not in e],p.errs[:2]);p.context.close()
    # الرموز داخل التطبيق
    for W in (390,340):
        fb=FB();port=fbserve(fb);seed(fb);V=lambda a:a.js("document.querySelector('.pg:not([hidden])').innerText")
        o=Phone(b,fb,port,w=W,ls={'acct':ACCT('own1',1,n='خيال',u='khayal'),'own':'own1','noteNo':'1'});o.wait(500);o.js("open_('vip')");o.wait(700);o.shot(f'vip_own_{W}',True);o.btn('سوّي رمز جديد');o.wait(500);o.shot(f'vip_code_{W}');c=list(fb.db['vc'])[0];ok(f'{W} المالك يسوي رمز',len(c)==8 and c[:4]+'-'+c[4:] in o.text(),fb.db.get('vc'));o.btn('أرسله');ok(f'{W} يرسله',c[:4]+'-'+c[4:] in str([x for x in o.js('__calls') if x[0]=='share']));o.js('shut()')
        g=Phone(b,fb,port,w=W,ls={'noteNo':'1'});g.wait(300);g.js("go('look')");g.wait(500);ok(f'{W} الزائر: سطر صغير بس','عندك رمز خاص؟' in V(g) and 'الكيبورد الأبيض' not in V(g));g.btn('عندك رمز خاص؟');g.wait(300);g.p.locator('input.in').last.fill(c);g.btn('افتحه');g.wait(300);ok(f'{W} بدون حساب: يطلب الدخول','حسابك في SwiftType' in g.text())
        a=Phone(b,fb,port,w=W,ls={'acct':ACCT('a1',n='سارة',u='sara_x'),'noteNo':'1'});a.wait(500);a.js("open_('vip')");a.wait(300);a.shot(f'vip_lock_{W}');f=a.p.locator('input.in').last;f.fill('AAAA-BBBB')
        a.js("()=>{const o=App.http;App.http=(i,m,u,b)=>{if(window.__bad&&b&&b.includes('vip/')){return setTimeout(()=>onHttp(i,401,'{\"error\":\"Permission denied\"}'),20)}o(i,m,u,b)};window.__bad=1}");a.btn('افتحه');a.wait(300);ok(f'{W} رمز غلط','الرمز غلط' in a.text() and not a.js("S.get('vip','')"));a.js("window.__bad=0");f.fill((c[:4]+'-'+c[4:]).lower());a.btn('افتحه');a.wait(700);ok(f'{W} ينفتح حتى لو كتبه صغير',a.js("vipUse()") and fb.db['vip']['a1']==c and fb.db['vc'][c]['u']=='a1',fb.db.get('vc'));a.shot(f'vip_open_{W}',True)
        ok(f'{W} والمعاينة هي الكيبورد الأبيض نفسه',a.js("document.querySelector('.pvb iframe').contentWindow.eval('cfg.wk')"));a.js("go('look')");a.wait(700);ok(f'{W} والمظهر يقول إنه شغال','الكيبورد الأبيض شغّال' in V(a));a.shot(f'vip_look_{W}')
        o.js("goBack();open_('vip')");o.wait(600);ok(f'{W} المالك يشوف منو فتحه','انفتح عند سارة' in V(o),V(o)[-200:])
        # جوال جديد بنفس الحساب: يرجع له. والمالك يسحبه: يروح
        n=Phone(b,fb,port,w=W,ls={'acct':ACCT('a1',n='سارة',u='sara_x'),'noteNo':'1'});n.wait(1500);ok(f'{W} جوال جديد: يرجع له لحاله',n.js("S.get('vip','')")=='a1' and not n.js('vipUse()'));o.js("[...document.querySelectorAll('.pg:not([hidden]) .act')].pop().click()");o.wait(200);o.btn('احذفه');o.wait(500);ok(f'{W} المالك سحبه',not fb.db.get('vip') and not fb.db.get('vc'),fb.db.get('vc'));a.load();a.wait(1500);ok(f'{W} وينشال من عنده',not a.js("S.get('vip','')") and not a.js("S.get('skin','')"))
        E_=[e for p in(o,g,a,n) for e in p.errs if not any(x in e for x in('404','401'))];ok(f'{W} بدون أخطاء',not E_,E_[:2]);ok(f'{W} ما فيه عرض زايد',all(p.js("document.documentElement.scrollWidth<=innerWidth+1") for p in(o,g,a,n)));[p.c.close() for p in(o,g,a,n)]
    b.close()
print(sum(R_),'/',len(R_))
