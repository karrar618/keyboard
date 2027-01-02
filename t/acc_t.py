# صفحة «الحسابات المسجلة» للمالك
import time
from apt import *
from seed import *
R_=[]
def ok(n,c,x=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+n+('' if c else '  '+str(x)[:600]))
errs=lambda a:[e for e in a.errs if not any(c in e for c in('404','401','400','403','409'))]
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for W in (390,340):
        fb=FB();port=fbserve(fb);seed(fb)
        now=int(time.time()*1000)
        for i in range(1,56):fb.db.setdefault('p',{})[f'x{i:02}']={'u':f'player{i:02}','n':f'لاعب {i}','a':''}
        fb.db.setdefault('o',{})['x07']=now; fb.db['o']['x09']=now-86400000*2
        o=Phone(b,fb,port,w=W,ls={'acct':ACCT('own1',1,n='خيال',u='khayal'),'own':'own1','noteNo':'1'});o.wait(700)
        o.js("open_('crowd')");o.wait(1200)
        o.js("[...document.querySelectorAll('.row')].find(r=>r.textContent.includes('الحسابات المسجلة')).click()");o.wait(1200)
        rows=lambda:o.js("[...document.querySelectorAll('.lb.acc')].map(x=>x.innerText)")
        r=rows();total=o.js("now().m.querySelector('p.note').textContent")
        ok(f'{W} ينفتح ويعرض أول 40',o.js("now().name")=='accounts' and len(r)==40,(o.js("now().name"),len(r),o.text()[-300:]))
        ok(f'{W} العدد الكلي',str(len(fb.db['p'])) in total,(total,len(fb.db['p'])))
        ok(f'{W} المتصل أول واحد',any('player07' in x and 'متصل هسة' in x for x in r[:5]),r[:5])
        ok(f'{W} آخر ظهور',any('player09' in x and 'آخر ظهور' in x for x in r[:8]),r[:8]);o.shot(f'acc_{W}')
        o.btn('عرض المزيد');o.wait(400);ok(f'{W} عرض المزيد',len(rows())==len(fb.db['p']),len(rows()))
        o.p.locator('input[type=search]').fill('@player33');o.wait(400);r=rows();ok(f'{W} البحث',len(r)==1 and 'player33' in r[0],r)
        o.p.locator('input[type=search]').fill('ماكو كذا');o.wait(300);ok(f'{W} ما لقى',rows()==[] and 'ما لقيت أحد' in o.text())
        o.p.locator('input[type=search]').fill('');o.wait(300)
        ok(f'{W} بدون عرض زايد',o.js("document.documentElement.scrollWidth<=innerWidth+1"));ok(f'{W} بدون أخطاء',not errs(o),errs(o)[:3])
        a=Phone(b,fb,port,w=W,ls={'acct':ACCT('me1'),'noteNo':'1','hi_me1':'1'});a.wait(700);a.js("open_('accounts')");a.wait(1000)
        ok(f'{W} غير المالك ما يشوف شي',a.js("document.querySelectorAll('.lb.acc').length")==0,a.text()[-300:]);a.c.close();o.c.close()
    b.close()
print(sum(R_),'/',len(R_))
