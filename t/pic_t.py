# زر ترجمة الصورة الثابت، ولوحته، وإصلاح تعليق الكيبورد
import sys,os,json
sys.path.insert(0,os.path.dirname(__file__))
from kbt import *
R_=[]
def ok(n,c,x=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+n+('' if c else '  '+str(x)[:300]))
OUT=os.environ.get('SHOTS','/tmp/pic');os.makedirs(OUT,exist_ok=True)
PNG='data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkqPhfDwAChwGA60e6kgAAAABJRU5ErkJggg=='
def errs(p):return [e for e in p.errs if '404' not in e]
def calls(p,n):return [c for c in p.evaluate('IME.calls') if c[0]==n]
def labels(p):return p.evaluate("[...document.querySelectorAll('#bar button')].map(b=>b.getAttribute('aria-label'))")
def click(p,sel,wait=120):
    fit(p)
    r=p.evaluate("s=>{const e=document.querySelector(s);if(!e)return null;if(e.closest('#panel'))e.scrollIntoView({block:'nearest'});const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}",sel)
    assert r,sel;p.mouse.move(*r);p.mouse.down();p.mouse.up();p.wait_for_timeout(wait)
def shot(p,n):fit(p);p.screenshot(path=f'{OUT}/{n}.png')
def title(p):return p.evaluate("(document.querySelector('#bar .ti')||{}).textContent||''")
def panel(p):return p.evaluate("$('panel').textContent")
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for W in (390,340):
        p=page(b,W,380);J=p.evaluate
        open_kb(p,{'ob':'x','ui':'ar'})
        lab=labels(p)
        ok(f'{W} الشريط فيه زر ترجمة الصورة',J('toolsLayout().b.join()')=='tr,shot,mic,clip,emoji,set' and 'ترجمة صورة' in lab,(J('toolsLayout().b'),lab))
        ov=J("(()=>{const b=$('bar');return [b.scrollWidth,b.clientWidth]})()");ok(f'{W} الشريط ما يطلع برا',ov[0]<=ov[1]+1,ov);shot(p,f'bar{W}')
        click(p,'#bar button[aria-label="ترجمة صورة"]')
        ok(f'{W} تنفتح اللوحة وتدوّر على السكرينات',J("panel==='pic'") and title(p)=='ترجمة صورة' and calls(p,'shotScan'),(J('panel'),title(p)))
        ok(f'{W} بدون سكرين: تقول خذ سكرين',('خذ سكرين شوت' in panel(p)) and 'اختار صورة من المعرض' in panel(p) and 'ما يقرأ العربي' in panel(p),panel(p));shot(p,f'empty{W}')
        J("IME.shots=[{id:'s1',t:Date.now()-5000,th:%s},{id:'s2',t:Date.now()-90000,th:%s}];onShot()"%(json.dumps(PNG),json.dumps(PNG)));p.wait_for_timeout(150)
        ok(f'{W} سكرين جديد يطلع واللوحة مفتوحة',J("document.querySelectorAll('#panel .sh .im').length")==2,J("$('panel').innerHTML.slice(0,300)"));shot(p,f'list{W}')
        click(p,'#panel .sh .im',250)
        ok(f'{W} ضغطة على الصورة تترجمها',J("panel==='rx'") and J("document.querySelectorAll('.pair').length")==2,(J('panel'),panel(p)));shot(p,f'rx{W}')
        click(p,'#bar button[aria-label="رجوع"]')
        ok(f'{W} رجوع يرجع لقائمة الصور',J("panel==='pic'"),J('panel'))
        click(p,'#bar button[aria-label="رجوع"]')
        ok(f'{W} رجوع ثاني يرجع للكيبورد',J("panel===''&&!$('k').hidden"),J('panel'))
        click(p,'#bar button[aria-label="ترجمة صورة"]')
        click(p,'#panel .pick')
        ok(f'{W} زر المعرض',calls(p,'pickImage'),J('IME.calls.slice(-3)'))
        for st,word in (('off','فعّلها مرة وحدة'),('part','صور محددة')):
            J("IME.shotsSt=%r;open_('');open_('pic')"%st);p.wait_for_timeout(100)
            ok(f'{W} حالة {st}',word in panel(p),panel(p));shot(p,f'{st}{W}')
        click(p,'#panel .card .dl')
        ok(f'{W} زر التفعيل يفتح صفحة السكرين',['openApp','shots'] in calls(p,'openApp'),calls(p,'openApp'))
        J("IME.shotsSt='on';open_('')")
        # رجع من المعرض ومعه صورة
        J("IME.picked='g7';OPEN({})");p.wait_for_timeout(250)
        ok(f'{W} بعد المعرض تنترجم على طول',J("panel==='rx'&&rx&&rx.shot==='g7'"),(J('panel'),J('rx&&rx.shot')))
        J("open_('');IME.picked='g8';onPicked()");p.wait_for_timeout(250)
        ok(f'{W} والكيبورد مفتوح بعد',J("panel==='rx'&&rx.shot==='g8'"),J('panel'))
        J("open_('')")
        ok(f'{W} بدون أخطاء',not errs(p),errs(p));p.context.close()

    # ===== اللي مرتب شريطه من قبل =====
    p=page(b,390,380);J=p.evaluate
    open_kb(p,{'ob':'x','ui':'ar','tools':{'b':['tr','mic','clip','phr','emoji','set'],'m':['theme']}})
    ok('الترتيب القديم: يضاف الزر وتنزل العبارات',J('toolsLayout().b.join()')=='tr,shot,mic,clip,emoji,set' and J("toolsLayout().m.includes('phr')"),J('toolsLayout()'))
    J("localStorage.setItem('tools',JSON.stringify({b:['emoji','tr','set'],m:['phr']}));drawBar()")
    ok('ترتيب قصير: يضاف جنب الترجمة',J('toolsLayout().b.join()')=='emoji,tr,shot,set',J('toolsLayout().b'))
    J("localStorage.setItem('tools',JSON.stringify({b:['tr','mic','clip','emoji','theme','set'],m:['shot','phr']}));drawBar()")
    ok('لو نزّله لتحت بنفسه ما يرجع يطلع',J('toolsLayout().b.join()')=='tr,mic,clip,emoji,theme,set',J('toolsLayout().b'))
    J("localStorage.setItem('tools',JSON.stringify({b:['tr','mic','clip','emoji','theme','set'],m:['phr']}));drawBar()")
    ok('شريط مليان بدون عبارات: الإعدادات تبقى',J('toolsLayout().b.join()')=='tr,shot,mic,clip,emoji,set' and J("toolsLayout().m.includes('theme')"),J('toolsLayout()'))
    J("localStorage.removeItem('tools');drawBar()")
    p.context.close()

    # ===== الترجمة مطفية أو خانة سرية: ما يطلع الزر =====
    p=page(b,390,380);J=p.evaluate
    open_kb(p,{'ob':'x','ui':'ar','trOn':'0'});ok('الترجمة مطفية: بدون زر',J("!usable('shot')") and 'ترجمة صورة' not in labels(p),labels(p))
    open_kb(p,{'ob':'x','ui':'ar'},priv=1);ok('خانة سرية: بدون زر',J("!usable('shot')"),labels(p))
    # ===== شريط السكرين بخانة لعبة =====
    J("localStorage.clear();localStorage.setItem('ob','x')");open_kb(p,{'ob':'x','ui':'ar'},raw=1,game=1,img=0)
    J("IME.shots=[{id:'z1',t:Date.now(),th:%s}];onShot()"%json.dumps(PNG));p.wait_for_timeout(150)
    ok('خانة لعبة: يطلع «ترجم السكرين»',J("[...document.querySelectorAll('#bar .pst')].map(b=>b.textContent).join()")=='ترجم السكرين',J("$('bar').textContent"));shot(p,'rawchip')
    # ===== من شريط الترجمة =====
    open_kb(p,{'ob':'x','ui':'ar'})
    click(p,'#bar button[aria-label="ترجمة"]',200)
    click(p,'#bar button[aria-label="ترجمة صورة"]',200)
    ok('من شريط الترجمة تنفتح لوحة الصور',J("panel==='pic'&&!tm"),(J('panel'),J('!!tm')))
    ok('بدون أخطاء',not errs(p),errs(p));p.context.close()

    # ===== إعادة تشغيل نفس الخانة: بدون إعادة رسم =====
    p=page(b,390,380);J=p.evaluate
    open_kb(p,{'ob':'x','ui':'ar'})
    J("window.K0=document.querySelector('#k button');K0.dataset.mark='1';OPEN({re:1})");p.wait_for_timeout(120)
    ok('نفس الخانة: الأزرار ما تنرسم من جديد',J("K0.isConnected&&K0.dataset.mark==='1'"),J("K0.isConnected"))
    tap(p,'م');tap(p,'ر');ok('ويكتب عادي بعدها',J('IME.t')=='مر',J('IME.t'))
    # ضغطة نازلة وقت إعادة التشغيل ما تضيع
    q=J("KEYPOS('ح')");p.mouse.move(*q);p.mouse.down();J("OPEN({re:1})");p.wait_for_timeout(30);p.mouse.up();p.wait_for_timeout(80)
    ok('الضغطة وقت إعادة التشغيل توصل',J('IME.t').endswith('ح'),J('IME.t'))
    J("window.K0=document.querySelector('#k button');OPEN({re:1,kind:'email'})");p.wait_for_timeout(200)
    ok('خانة ثانية: ترسم من جديد',J("!K0.isConnected||page!=='ar'"),J('page'))
    # ===== صورة الأزرار مرة وحدة لكل شكل =====
    open_kb(p,{'ob':'x','ui':'ar'})
    J("Android.snap=t=>{IME.calls.push(['snap']);setTimeout(()=>onSnap(),5)};0")
    J("draw()");p.wait_for_timeout(900);n1=len(calls(p,'snap'))
    J("draw()");p.wait_for_timeout(900);J("draw()");p.wait_for_timeout(900);n2=len(calls(p,'snap'))
    ok('نفس الشكل: تصوير مرة وحدة',n1==1 and n2==1,(n1,n2))
    J("S.set('rad',15);loadCfg();layout();draw()");p.wait_for_timeout(900);n3=len(calls(p,'snap'))
    ok('تغيّر الشكل: يصوّر من جديد',n3==2,n3)
    J("Android.snap=t=>{IME.calls.push(['snap'])};0");J("S.set('rad',6);loadCfg();layout();draw()");p.wait_for_timeout(900);J("draw()");p.wait_for_timeout(900)
    ok('لو ما انحفظت الصورة يعيد المحاولة',len(calls(p,'snap'))==4,len(calls(p,'snap')))
    ok('بدون أخطاء',not errs(p),errs(p))
    b.close()
print(sum(R_),'/',len(R_))
