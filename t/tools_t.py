# فحص الأزرار المرتبة والترجمة والمايك ووضع الجوال الضعيف على صفحة الكيبورد
import sys,os,json
sys.path.insert(0,os.path.dirname(__file__))
from kbt import *
R_=[];
def ok(name,c,extra=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+name+('' if c else '  '+str(extra)[:300]))
OUT=os.environ.get('SHOTS','/tmp/tl')
os.makedirs(OUT,exist_ok=True)
def errs(p):return [e for e in p.errs if '404' not in e]
def J(p,e):return p.evaluate(e)
def calls(p,n):return [c for c in J(p,'IME.calls') if c[0]==n]
def bar_ids(p):return J(p,"[...document.querySelectorAll('#bar [data-id],#bar button')].map(b=>b.dataset.id||b.getAttribute('aria-label'))")
def center(p,sel):
    r=J(p,f"(()=>{{const e=document.querySelector({json.dumps(sel)});if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}})()")
    assert r,sel;return r
def click(p,sel,wait=60):
    x,y=center(p,sel);p.mouse.move(x,y);p.mouse.down();p.mouse.up();p.wait_for_timeout(wait)
def drag(p,a,b,wait=80):
    x,y=center(p,a);tx,ty=b if isinstance(b,list) else center(p,b);p.mouse.move(x,y);p.mouse.down()
    for i in range(1,9):p.mouse.move(x+(tx-x)*i/8,y+(ty-y)*i/8);p.wait_for_timeout(12)
    p.mouse.up();p.wait_for_timeout(wait)
def shot(p,n):fit(p);p.screenshot(path=f'{OUT}/{n}.png')
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for W in (390,340):
        p=page(b,W,360)
        open_kb(p,{'ob':'x','ui':'ar'})
        lab=J(p,"[...document.querySelectorAll('#bar button')].map(b=>b.getAttribute('aria-label'))")
        ok(f'{W} شريط الأزرار',all(x in lab for x in ['ترجمة','ترجمة صورة','المايك','الحافظة','الإيموجي','إعدادات سريعة','المزيد']),lab)
        ov=J(p,"(()=>{const b=document.getElementById('bar');return [b.scrollWidth,b.clientWidth,[...b.querySelectorAll('button')].map(x=>x.getBoundingClientRect().width)]})()")
        ok(f'{W} الشريط ما يطلع برا',ov[0]<=ov[1]+1 and min(ov[2])>=30,ov)
        shot(p,f'bar{W}')
        click(p,'#bar button[aria-label="المزيد"]',120)
        ok(f'{W} لوحة الترتيب',J(p,"!document.getElementById('panel').hidden&&document.querySelectorAll('.mg .mc').length>=5"))
        shot(p,f'more{W}')
        # سحب «لون الكيبورد» من تحت إلى فوق (الشريط مليان فيتبادل)
        drag(p,'.mg [data-id="theme"]','#bar [data-id="clip"]',150)
        t=J(p,"JSON.parse(localStorage.getItem('tools')||'null')")
        ok(f'{W} السحب للشريط يبدّل',t and 'theme' in t['b'] and 'clip' in t['m'] and len(t['b'])==6,t)
        # ترتيب داخل الشريط
        before=t['b'][:]
        drag(p,f'#bar [data-id="{before[0]}"]',f'#bar [data-id="{before[-1]}"]',150)
        t=J(p,"JSON.parse(localStorage.getItem('tools'))")
        ok(f'{W} ترتيب داخل الشريط',t['b']!=before and sorted(t['b'])==sorted(before),(before,t['b']))
        # تنزيل زر من الشريط لتحت
        first=t['b'][0]
        g=J(p,"(()=>{const r=document.querySelector('.mg').getBoundingClientRect();return [r.left+r.width/2,r.bottom-8]})()")
        drag(p,f'#bar [data-id="{first}"]',g,150)
        t=J(p,"JSON.parse(localStorage.getItem('tools'))")
        ok(f'{W} تنزيل زر لتحت',first in t['m'] and first not in t['b'] and len(t['b'])==5,t)
        click(p,'#kb .lk',120)
        ok(f'{W} رجوع الترتيب الأصلي',J(p,"localStorage.getItem('tools')===null&&document.querySelectorAll('#bar [data-id]').length===6"))
        click(p,'#bar button[aria-label="تم"]',120)
        ok(f'{W} تم يرجع للأزرار',J(p,"document.getElementById('panel').hidden&&!document.getElementById('k').hidden"))
        ok(f'{W} بدون أخطاء (الترتيب)',not errs(p),errs(p))
        p.context.close()

    # ===== الترجمة =====
    p=page(b,390,420);open_kb(p,{'ob':'x','ui':'ar','langs':['en','tr']})
    click(p,'#bar button[aria-label="ترجمة"]',150)
    ok('وضع الترجمة يفتح',J(p,"!document.getElementById('trb').hidden&&!!document.querySelector('.trh')"))
    ok('من العربي للإنجليزي',J(p,"[...document.querySelectorAll('.trh .lg')].map(b=>b.textContent)")==['العربية','الإنجليزية'],J(p,"[...document.querySelectorAll('.trh .lg')].map(b=>b.textContent)"))
    write(p,['س','ل','ا','م']);p.wait_for_timeout(500)
    tr=calls(p,'translate')
    ok('يترجم اللي يكتبه',tr and tr[-1][1:]==['ar','en','سلام'],tr[-3:])
    ok('الترجمة تنكتب بالخانة',J(p,"IME.t")=='<en>سلام',J(p,"IME.t"))
    ok('شعار Google',J(p,"!!document.querySelector('#trb .gm')"))
    shot(p,'tr390')
    tap(p,'send');p.wait_for_timeout(200)
    ok('الإرسال يرسل الترجمة',J(p,"IME.sent")=='<en>سلام' and J(p,"IME.t")=='',J(p,"[IME.sent,IME.t]"))
    ok('بعد الإرسال يبقى بوضع الترجمة',J(p,"!!document.querySelector('.trh')&&document.querySelector('#trb .src').textContent.includes('تنترجم')"))
    # تبديل اللغتين
    click(p,'.trh button[aria-label="بدّل اللغتين"]',200)
    ok('تبديل',J(p,"[...document.querySelectorAll('.trh .lg')].map(b=>b.textContent)")==['الإنجليزية','العربية'])
    ok('الكيبورد صار إنجليزي',J(p,"page")=='en',J(p,"page"))
    write(p,'Hi');p.wait_for_timeout(500)
    ok('إنجليزي إلى عربي',J(p,"IME.t").lower()=='<ar>hi',J(p,"IME.t"))
    # قائمة اللغات
    J(p,"document.querySelectorAll('.trh .lg')[1].click()");p.wait_for_timeout(200)
    ok('قائمة اللغات',J(p,"document.querySelectorAll('#panel .li').length>40"),J(p,"document.querySelectorAll('#panel .li').length"))
    shot(p,'trl390')
    click(p,'#panel .card .li:nth-child(1)',200)
    # ما نزّلها
    J(p,"IME.need=['fr'];trSet('fr')");p.wait_for_timeout(500)
    ok('يطلب تنزيل اللغة',J(p,"!!document.querySelector('#trb .dl')&&document.querySelector('#trb .note').textContent.includes('Français')||document.querySelector('#trb .note').textContent.includes('الفرنسية')"),J(p,"document.getElementById('trb').textContent"))
    shot(p,'need390')
    click(p,'#trb .dl',600)
    ok('ينزّل وبعدها يترجم',calls(p,'trGet') and J(p,"IME.t").startswith('<fr>'),[J(p,"IME.t"),calls(p,'trGet')])
    click(p,'.trh button[aria-label="إغلاق الترجمة"]',200)
    ok('الإغلاق يبقي الترجمة بالخانة',J(p,"IME.t.startsWith('<fr>')&&document.getElementById('trb').hidden"))
    ok('الإغلاق يفرّغ المترجم',calls(p,'trEnd'))
    ok('بعد الإغلاق ترجع لوحة العربي',J(p,"page")=='ar' and J(p,"localStorage.getItem('lastLang')") in (None,'ar'),J(p,"[page,localStorage.getItem('lastLang')]"))
    # اللي يغيّر اللغة بنفسه أثناء الترجمة يبقى على اختياره
    click(p,'#bar button[aria-label="ترجمة"]',200);J(p,"nextLang(1)");p.wait_for_timeout(150);own=J(p,"page")
    click(p,'.trh button[aria-label="إغلاق الترجمة"]',200)
    ok('اختيارك اليدوي يبقى',own!='ar' and J(p,"page")==own,(own,J(p,"page")))
    ok('بدون أخطاء (ترجمة)',not errs(p),errs(p));p.context.close()

    # متصفح قديم: النقرة بعد اللمسة توصل للزر نفسه وعددها صفر، ولازم ما ينكتب الحرف مرتين
    p=page(b,390,420)
    p.add_init_script("Element.prototype.setPointerCapture=function(){};addEventListener('click',e=>{if(e.isTrusted)Object.defineProperty(e,'detail',{value:0})},true)")
    open_kb(p,{'ob':'x','ui':'ar'})
    for ch in ['ب','ا','م']:
        p.touchscreen.tap(*J(p,f"(()=>{{const r=keys.find(k=>k.label==='{ch}').el.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}})()"));p.wait_for_timeout(120)
    ok('متصفح قديم: كل حرف مرة وحدة',J(p,"IME.t")=='بام',J(p,"IME.t"))
    p.context.close()

    # داخل لعبة: اللي كتبه قبل ينترجم، والإرسال يقلب العربي
    p=page(b,390,420);open_kb(p,{'ob':'x','ui':'ar'},game=1,pkg='com.game')
    write(p,['م','ر'])
    click(p,'#bar button[aria-label="الأدوات"]',150)
    click(p,'#bar button[aria-label="ترجمة"]',400)
    ok('باللعبة السطر ينتقل للمربع',J(p,"document.querySelector('#trb .src').textContent")=='مر',J(p,"document.querySelector('#trb .src').textContent"))
    click(p,'.trh button[aria-label="بدّل اللغتين"]',200)
    J(p,"IME.calls=[]");p.wait_for_timeout(300)
    J(p,"document.querySelector('#trb .src')");
    ok('بعد التبديل يترجم إلى العربي',J(p,"IME.t!==''&&IME.t!=='<ar>مر'") ,J(p,"IME.t"))
    ok('بدون أخطاء (لعبة)',not errs(p),errs(p));p.context.close()

    # ===== ترجمة رسالة منسوخة =====
    p=page(b,390,420);open_kb(p,{'ob':'x','ui':'ar'})
    J(p,"IME.clip='Where are you from?';IME.clips=[['Where are you from?',Date.now()]]")
    p.evaluate("OPEN({})");p.wait_for_timeout(400)
    has=J(p,"[...document.querySelectorAll('#bar .pst')].map(b=>b.textContent)")
    ok('زر ترجم جنب اللصق',any('ترجم' in x for x in has),has)
    shot(p,'chip390')
    click(p,'#bar .pst.trc',500)
    ok('لوحة ترجمة الرسالة',J(p,"!!document.querySelector('.rxt')&&document.querySelector('.rxt').textContent.startsWith('<ar>')"),J(p,"document.getElementById('panel').textContent"))
    shot(p,'rx390')
    click(p,'.rxb button:not(.hi)',100)
    ok('نسخ الترجمة',calls(p,'copy') and calls(p,'copy')[-1][1]=='<ar>Where are you from?',calls(p,'copy'))
    click(p,'.rxb button.hi',400)
    ok('رد عليه يفتح الترجمة بلغته',J(p,"[...document.querySelectorAll('.trh .lg')].map(b=>b.textContent)")==['العربية','الإنجليزية'],J(p,"[...document.querySelectorAll('.trh .lg')].map(b=>b.textContent)"))
    ok('بدون أخطاء (رسالة)',not errs(p),errs(p));p.context.close()

    # ===== سكرين =====
    p=page(b,390,420);open_kb(p,{'ob':'x','ui':'ar'})
    J(p,"rxShot('s1')");p.wait_for_timeout(600)
    ok('ترجمة السكرين سطر سطر',J(p,"document.querySelectorAll('.pair').length")==2 and J(p,"document.querySelector('.pair b').textContent")=='<ar>Hello there',J(p,"document.getElementById('panel').textContent"))
    shot(p,'ocr390')
    ok('بدون أخطاء (سكرين)',not errs(p),errs(p));p.context.close()

    # ===== المايك =====
    p=page(b,390,420);open_kb(p,{'ob':'x','ui':'ar'})
    click(p,'#bar button[aria-label="المايك"]',200)
    ms=calls(p,'micStart')
    ok('المايك يبدأ بالعربي',ms and ms[-1][1].startswith('ar-'),ms)
    ok('أسمعك',J(p,"document.querySelector('.mst').textContent")=='أسمعك... تكلم',J(p,"document.querySelector('.mst').textContent"))
    shot(p,'mic390')
    J(p,"onMic('partial','مرحبا')");p.wait_for_timeout(100)
    ok('جزئي يطلع',J(p,"IME.t")!='' ,J(p,"IME.t"))
    J(p,"onMic('final','مرحبا كيف الحال')");p.wait_for_timeout(200)
    ok('الكلام ينكتب',J(p,"IME.t")=='مرحبا كيف الحال',J(p,"IME.t"))
    click(p,'.micb',200);J(p,"onMic('final','تمام')");p.wait_for_timeout(200)
    ok('الجملة الثانية تنضاف بمسافة',J(p,"IME.t")=='مرحبا كيف الحال تمام',J(p,"IME.t"))
    click(p,'.micb',200);J(p,"onMic('error','9')");p.wait_for_timeout(150)
    ok('بدون إذن يطلع زر اسمح',J(p,"[...document.querySelectorAll('.micp .dl')].map(b=>b.textContent)")==['اسمح'])
    click(p,'.micp .dl',100);ok('اسمح يطلب الإذن',calls(p,'micAllow'))
    click(p,'.micw .lg',200)
    ok('قائمة اللهجات',J(p,"document.querySelectorAll('#panel .li').length>=25"),J(p,"document.querySelectorAll('#panel .li').length"))
    shot(p,'micl390')
    click(p,'#panel .card .li:nth-child(1)',200)
    ok('اختيار العراقي',calls(p,'micStart')[-1][1]=='ar-IQ',calls(p,'micStart')[-1])
    click(p,'#bar button[aria-label="رجوع"]',150)
    ok('بدون أخطاء (مايك)',not errs(p),errs(p));p.context.close()

    # ===== وضع الجوال الضعيف =====
    p=page(b,390,420);open_kb(p,{'ob':'x','ui':'ar','fx':'wave','lite':'1'})
    ok('الضعيف يطفي الإضاءة',J(p,"root.classList.contains('lite')&&document.getElementById('fx').hidden"))
    click(p,'#bar button[aria-label="إعدادات سريعة"]',150)
    ok('الإعدادات السريعة: ٨ مربعات بشاشة وحدة',J(p,"document.querySelectorAll('#panel .qs .mc').length===8&&$('panel').scrollHeight<=$('panel').clientHeight+1"),J(p,"[document.querySelectorAll('#panel .qs .mc').length,$('panel').scrollHeight,$('panel').clientHeight]"))
    click(p,'#panel .qs .mc:nth-child(2)',120)
    ok('ضغطة على مربع الصوت تطفيه',J(p,"cfg.snd===false&&localStorage.getItem('snd')==='0'&&!document.querySelector('#panel .qs .mc:nth-child(2)').classList.contains('act')"),J(p,"cfg.snd"))
    click(p,'#panel .qs .mc:nth-child(5)',150)
    ok('المظهر: الألوان ومعها الإضاءة',J(p,"panel==='theme'&&$('panel').textContent.includes('الإضاءة')&&document.querySelectorAll('#panel .th').length>5"),J(p,"panel"))
    shot(p,'set390')
    p.context.close()
    p=page(b,390,420);p.add_init_script("window.addEventListener('DOMContentLoaded',()=>{})")
    p.add_init_script("IME.weak=true")
    open_kb(p,{'ob':'x','ui':'ar','fx':'wave'})
    ok('جوال ضعيف يتفعل لحاله',J(p,"lite()&&document.getElementById('fx').hidden"),J(p,"[WEAK,lite()]"))
    ok('بدون أخطاء (ضعيف)',not errs(p),errs(p))
    p.context.close()
    # لمسة حقيقية على ⋯: النقرة اللي يرسلها المتصفح بعدها كانت توقع على «تم» وتسكّر اللوحة
    p=page(b,390,420);open_kb(p,{'ob':'x','ui':'ar'})
    lbl=lambda t:'#bar [aria-label="'+J(p,"T(%r)"%t)+'"]'
    def touch(sel):
        r=p.evaluate("s=>{const r=document.querySelector(s).getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}",sel);p.touchscreen.tap(*r);p.wait_for_timeout(700)
    if not J(p,"!!document.querySelector(%r)"%lbl('المزيد')):touch(lbl('الأدوات'))
    touch(lbl('المزيد'));ok('لمسة ⋯ تخلي اللوحة مفتوحة',J(p,"panel")=='more',J(p,"panel"))
    touch(lbl('تم'));ok('ولمسة «تم» تسكّرها',J(p,"panel")=='',J(p,"panel"))
    b.close()
print(sum(R_),'/',len(R_))
