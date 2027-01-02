# السلاسة وزر الإيموجي: نفس النتائج بشغل أقل
from kbt import *
import json
R_=[]
def ok(n,c,x=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+n+('' if c else '  '+str(x)[:400]))
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for W,H in ((390,330),(340,330),(800,260)):
        p=page(b,W,H);J=p.evaluate;L=W==800;big={'w':W,'h':390} if L else {}
        row=lambda:J("[...document.querySelectorAll('#k .row:last-child .key')].map(k=>k.getAttribute('aria-label')||k.textContent).join('|')")
        def hold(l,ms=700):
            q=J('l=>KEYPOS(l)',l);p.mouse.move(*q);p.mouse.down();p.wait_for_timeout(ms);p.mouse.up();p.wait_for_timeout(80)
        open_kb(p,{'ob':'x','ui':'ar'},**big);ok(f'{W} الأصل: بدون زر إيموجي تحت','الإيموجي' not in row(),row());hold('globe');ok(f'{W} الأصل: المطوّل قائمة الكيبوردات',['picker'] in J('IME.calls') and J('panel')=='')
        open_kb(p,{'ob':'x','ui':'ar','emk':'1'},**big);r=row().split('|');ok(f'{W} الزر جنب زر اللغة',r[r.index('تغيير اللغة')+1]=='الإيموجي',r);fit(p);p.screenshot(path=f'{R}/try/emk{W}.png')
        w=J("[...document.querySelectorAll('#k .row:last-child .key')].map(k=>k.getBoundingClientRect().width)");ok(f'{W} ما يضيق زر ولا يطلع برا',min(w)>=22 and J("document.querySelector('#k .row:last-child').scrollWidth<=document.querySelector('#k').clientWidth+1"),w)
        tap(p,'emoji');p.wait_for_timeout(60);ok(f'{W} يفتح الإيموجي',J('panel')=='emoji');J("open_('')");hold('globe');ok(f'{W} وبس واحد منهم شغال: المطوّل يبقى قديم',J('panel')=='')
        open_kb(p,{'ob':'x','ui':'ar','emg':'1'},**big);hold('globe');ok(f'{W} المطوّل على اللغة يفتح الإيموجي',J('panel')=='emoji' and ['picker'] not in J('IME.calls'));J("open_('')");was=J('page');tap(p,'globe');ok(f'{W} والضغطة العادية تغير اللغة',J('page')!=was);fit(p);p.screenshot(path=f'{R}/try/emg{W}.png')
        ok(f'{W} بدون أخطاء',not [e for e in p.errs if '404' not in e],p.errs[:2]);p.context.close()
    p=page(b);J=p.evaluate
    open_kb(p,{'ob':'x','ui':'ar'});J("S.set('emk','1');dispatchEvent(new StorageEvent('storage',{key:'emk'}))");p.wait_for_timeout(250);ok('يطلع أول ما يتفعل من الإعدادات',J("!!KEYPOS('emoji')"))
    # إعدادات التطبيق الثانية ما تعيد الرسم
    J("window.__n=0;{const f=redraw;redraw=function(){__n++;f()}}") if False else None
    J("keys[0].el._m=1;for(const k of ['upd','cnt','acct','q_','pubst','pinx'])dispatchEvent(new StorageEvent('storage',{key:k}))");p.wait_for_timeout(250);ok('أشياء الشات ما تلمس الكيبورد',J("keys[0].el._m===1&&!cfgDirty"))
    J("onHide()");J("OPEN({pkg:'com.b'})");p.wait_for_timeout(80);ok('فتحة ثانية: نفس الأزرار بدون بناء',J("keys[0].el._m===1"));J("OPEN({pkg:'com.b',kind:'num'})");ok('خانة أرقام تنبني',J("page")=='np' and J("keys.length")<25);J("OPEN({pkg:'com.b'})");ok('وترجع حروف',J("keys.length")>30)
    # الاقتراحات: نفس الأزرار تتحدث
    open_kb(p,{'ob':'x','ui':'ar'});write(p,'ال');p.wait_for_timeout(60);J("document.querySelectorAll('#bar .sg')[1]._m=1");write(p,'سل');p.wait_for_timeout(80);ok('الاقتراح يتحدث على نفس الزر',J("document.querySelectorAll('#bar .sg')[1]._m===1") and 'السلام' in J("$('bar').textContent"),J("$('bar').textContent"))
    q=J("(()=>{const e=[...document.querySelectorAll('#bar .sg')].find(x=>x.textContent==='السلام').getBoundingClientRect();return [e.left+e.width/2,e.top+20]})()");p.mouse.click(*q);p.wait_for_timeout(80);ok('والضغط عليه يكتبه',J('IME.t')=='السلام ',J('IME.t'))
    write(p,'حبيبي');p.wait_for_timeout(80);ok('إيموجي الكلمة يطلع',J("!!document.querySelector('#bar .em')"));tap(p,' ');p.wait_for_timeout(60);ok('ويروح بعدها',not J("!!document.querySelector('#bar .em')"))
    # كلمة غلط: الاقتراح يجي بعد لحظة
    open_kb(p,{'ob':'x','ui':'ar'});write(p,'شكررا');p.wait_for_timeout(350);ok('تصحيح الكلمة الغلط بعد ما يوقف','شكرا' in J("[...document.querySelectorAll('#bar .sg')].map(x=>x.textContent)"),J("$('bar').textContent"))
    # نفس الاقتراحات لو حسبها حرف حرف أو مرة وحدة
    same=J("""()=>{const bad=[];for(const w of ['السلام','كيف','مرحبا','والله','تمام','بالبيت','يلا']){buf='';let a;for(const c of w){buf+=c;a=suggest(false)}PX={g:'',n:'',a:[],z:-1};const z=suggest(false);if(a.list.join()!==z.list.join())bad.push([w,a.list,z.list])}buf='';return bad}""");ok('نفس النتيجة بالطريقة السريعة',not same,same)
    # الحفظ: ما يضيع شي
    open_kb(p,{'ob':'x','ui':'ar'});write(p,'زنجبيل ');ok('ما يحفظ وهو يكتب','زنجبيل' not in (J("S.get('user','')") or ''));J("onHide()");ok('يحفظ أول ما يتسكر','زنجبيل' in J("S.get('user','')"));J("OPEN({})");p.wait_for_timeout(60);ok('ويتذكرها',J("own(U.ar,'زنجبيل')")==1)
    write(p,'قرنفل ');p.wait_for_timeout(6200);ok('أو لما يوقف شوي','قرنفل' in J("S.get('user','')"))
    J("S.put('user',{ar:{'مستعاد':9}});onHide();OPEN({})");ok('استرجاع نسخة من التطبيق ينقرا',J("own(U.ar,'مستعاد')")==9,J('JSON.stringify(U).slice(0,200)'))
    # الزر يبان مضغوط قبل أي شي
    q=J("KEYPOS('س')");p.mouse.move(*q);a=J("getComputedStyle(keys.find(k=>k.label==='س').el).backgroundColor");p.mouse.down();ok('الزر يتلون بالضغط',J("getComputedStyle(keys.find(k=>k.label==='س').el).backgroundColor")!=a and J("$('tip').style.opacity")=='1' and J("$('tip').textContent")=='س');p.mouse.up();ok('والحرف الكبير يختفي',J("$('tip').style.opacity")=='0')
    ok('بدون أخطاء',not [e for e in p.errs if '404' not in e],p.errs[:3])
print(sum(R_),'/',len(R_))
