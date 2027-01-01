# أداة القراءة لسه تنزل: الكيبورد يعيد المحاولة لحاله
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from kbt import *
R_=[]
def ok(n,c,x=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+n+('' if c else '  '+str(x)[:300]))
with sync_playwright() as pw:
    b=pw.chromium.launch();p=page(b,390,420);J=lambda e:p.evaluate(e)
    p.clock.install()
    open_kb(p,{'ob':'x','ui':'ar'})
    J("IME.ocrErr='wait';IME.n=0;const o=Android.ocr;Android.ocr=(i,s)=>{IME.n++;if(IME.n>=3)IME.ocrErr='';o(i,s)}")
    J("rxShot('x1')");p.clock.run_for(100)
    t=J("$('panel').textContent");ok('يقول تنزل ويستنى','خلّ النت شغال وانتظر' in t and J("!document.querySelector('#panel .lk')"),t)
    p.clock.run_for(5100);p.clock.run_for(5100);p.clock.run_for(200)
    ok('أعاد لحاله ونجح',J('IME.n')==3 and J("document.querySelectorAll('.pair').length")==2,(J('IME.n'),J("$('panel').textContent")))
    J("IME.ocrErr='wait';IME.n=-100;rxShot('x2')")
    for _ in range(30):p.clock.run_for(5100)
    t=J("$('panel').textContent");ok('بعد دقيقتين يوقف ويعطي زر',J('IME.n')==-75 and 'ما قدرت أنزّل أداة القراءة' in t and J("!!document.querySelector('#panel .lk')"),(J('IME.n'),t))
    J("IME.ocrErr='wait';IME.n=-100;rxShot('x3');open_('')");n0=J('IME.n');p.clock.run_for(5100)
    J("rx=null");n1=J('IME.n');p.clock.run_for(20000);ok('لو انلغى يوقف',J('IME.n')==n1,(n0,n1,J('IME.n')))
    ok('بدون أخطاء',not [e for e in p.errs if '404' not in e],p.errs)
    b.close()
print(sum(R_),'/',len(R_))
