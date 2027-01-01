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
        open_kb(p,{'ob':'x','ui':'ar','clips':['نص %d'%i for i in range(9)],'pins':['مثبت']})
        lab=labels(p);ok(f'{W} ما فيه زر ترجمة صورة',J('toolsLayout().b.join()')=='tr,mic,clip,phr,emoji,set' and not any('صورة' in (x or '') for x in lab),lab)
        ov=J("(()=>{const b=$('bar');return [b.scrollWidth,b.clientWidth]})()");ok(f'{W} الشريط ما يطلع برا',ov[0]<=ov[1]+1,ov)
        click(p,'#bar button[aria-label="ترجمة"]',200);ok(f'{W} ولا بشريط الترجمة','ترجمة صورة' not in labels(p),labels(p));J("trClose()")
        J("open_('clip')");ok(f'{W} بدون سكرينات: ما فيه صفحتين',J("!document.querySelector('.ctabs')&&document.querySelectorAll('.clip').length===10"));
        J("IME.shots=[...Array(12)].map((_,i)=>({id:'s'+i,t:Date.now()-i*1000,th:%s}));onShot()"%json.dumps(PNG));p.wait_for_timeout(150)
        top=J("document.querySelector('.clip').getBoundingClientRect().top-$('panel').getBoundingClientRect().top")
        ok(f'{W} النصوص تطلع أول وفوق',J("document.querySelectorAll('.clip').length")==10 and top<90,top)
        click(p,'.ctabs button:last-child');ok(f'{W} صفحة السكرينات',J("document.querySelectorAll('#panel .sh .im').length")==12 and not J("!!document.querySelector('.clip')"))
        fit(p);r=J("(()=>{const r=document.querySelector('.sh .im').getBoundingClientRect();return [r.left+30,r.top+50]})()")
        c=p.context.new_cdp_session(p)
        for i in range(12):c.send('Input.dispatchTouchEvent',{'type':'touchMove' if i else 'touchStart','touchPoints':[{'x':r[0],'y':r[1]-i*7}]});p.wait_for_timeout(16)
        c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});p.wait_for_timeout(300)
        ok(f'{W} السحب والأصبع على الصورة يحرّك الشاشة',J("$('panel').scrollTop")>30,J("$('panel').scrollTop"));ok(f'{W} والسحب ما يلصق',not calls(p,'shot'),calls(p,'shot'))
        y=J("$('panel').scrollTop");J("document.querySelectorAll('.sh .op.d')[6].click()")
        ok(f'{W} الحذف يبقى بنفس الصفحة والمكان',J("document.querySelectorAll('.sh .im').length")==11 and abs(J("$('panel').scrollTop")-y)<3,J("$('panel').scrollTop"))
        J("$('panel').scrollTop=0;document.querySelector('.sh .im').click()");ok(f'{W} ضغطة تلصق',calls(p,'shot'))
        J("clips=[];pins=[];open_('clip')");ok(f'{W} بس سكرينات: تفتح عليها',J("!!document.querySelector('.sh')"))
        ok(f'{W} بدون أخطاء',not errs(p),errs(p));p.context.close()
    p=page(b,390,380);J=p.evaluate
    open_kb(p,{'ob':'x','ui':'ar','tools':{'b':['tr','shot','mic','clip','emoji','set'],'m':['theme']}})
    ok('شريط قديم فيه زر الصورة: يروح بدون مشاكل',J('toolsLayout().b.join()')=='tr,mic,clip,emoji,set' and J("toolsLayout().m.includes('phr')"),J('toolsLayout()'))
    # ===== وجوه ورموز الألعاب =====
    ok('كل أشكال الألعاب من العلامات العادية',J("[...GFACES.map(x=>x[1]),...GSYMS.slice(0,-1).map(x=>x[1]),...decoSafe('Khayal')].every(x=>/^[\\x20-\\x7e]+$/.test(x))"))
    ok('زخرفة الاسم تبقى كاملة',J("decoSafe('خيال').every(x=>x.replace(/ـ/g,'').includes('خيال'))") and J("decoSafe('خيال').includes('xX خيال Xx')"),J("decoSafe('خيال')"))
    for game in (1,0):
        open_kb(p,{'ob':'x','ui':'ar'},game=game,pkg='com.g' if game else 'com.w')
        for t in ('face','sym'):
            J(f"emoAll=false;emoTab='{t}';open_('emoji')");n=J("document.querySelectorAll('.eg button').length");fan=J("/[♥★◕]/.test(document.querySelector('.eg').textContent)")
            ok(f'{t} لعبة={game}',fan==(not game) and n>30,(n,fan))
            if game:J("document.querySelector('.oth').click()");ok(f'{t} الزر يطلع الباقي',J("/[♥★◕]/.test(document.querySelector('.eg').textContent)&&!document.querySelector('.oth')"))
    open_kb(p,{'ob':'x','ui':'ar'},game=1,pkg='com.g');J("emoTab='face';open_('emoji');[...document.querySelectorAll('.eg button')].find(x=>x.textContent==='<3').click()")
    ok('ينكتب مثل ما هو',J('IME.t').endswith('<3'),J('IME.t'))
    ok('وسط كلام مقلوب يبقى مثل ما هو',J("cfg.fix=cfg.rev=true,['هلا :)','هلا <3'].map(x=>convert(x).slice(0,2)).join()")==':),<3',J("convert('هلا :)')"))
    p.context.close()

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
