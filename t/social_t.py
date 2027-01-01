# تطبيقات الدردشة ما ينقلب فيها الكلام حتى لو المفتاح القديم مشغّل
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from kbt import *
R_=[]
def ok(n,c,x=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+n+('' if c else '  '+str(x)[:300]))
with sync_playwright() as pw:
    b=pw.chromium.launch();J=lambda e:p.evaluate(e)
    p=page(b,390,420)
    open_kb(p,{'ob':'x','ui':'ar','apps':{'com.instagram.android':1,'com.game':1,'com.whatsapp':1}},game=1,pkg='com.instagram.android',name='Instagram')
    write(p,['س','ل','ا','م']);p.wait_for_timeout(100)
    ok('انستا: الكلام عادي حتى لو المفتاح مشغّل',J('IME.t')=='سلام' and J('cfg.fix')==False,J('[IME.t,cfg.fix]'))
    J("[...document.querySelectorAll('#bar button')].find(b=>b.getAttribute('aria-label')==='الأدوات')?.click()");p.wait_for_timeout(100)
    J("open_('set')");p.wait_for_timeout(100)
    J("document.querySelector('#panel .qs .dim').click()");p.wait_for_timeout(80)
    t=J("document.body.textContent")
    ok('مربع وضع الألعاب باهت وما يشتغل، مع ملاحظة',('يعرض العربي صح' in t) and J('cfg.fix')==False and J("S.json('apps',{})['com.instagram.android']")==1,(t[-600:],J("localStorage.getItem('apps')")))
    for pk in ['com.whatsapp','com.instagram.lite','org.telegram.messenger','com.facebook.orca','com.zhiliaoapp.musically','com.snapchat.android','com.discord']:
        J(f"OPEN({{pkg:'{pk}',game:1}})");ok('عادي بـ '+pk,J('cfg.fix')==False)
    for pk in ['com.game','com.instagramx.game','com.activision.callofduty.shooter']:
        J(f"OPEN({{pkg:'{pk}',game:1}})");ok('اللعبة تبقى '+pk,J('cfg.fix')==True,J('cfg.fix'))
    ok('بدون أخطاء',not [e for e in p.errs if '404' not in e],p.errs)
    b.close()
print(sum(R_),'/',len(R_))
