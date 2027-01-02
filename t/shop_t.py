from apt import *
from seed import *
R_=[]
def ok(name,c,extra=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+name+('' if c else '  '+str(extra)[:400]))
import time as tm
with sync_playwright() as pw:
    br=pw.chromium.launch();fb=FB();port=fbserve(fb);seed(fb)
    NOW=int(tm.time()*1000);fb.db['u']['me1']={'u':'me1_x','n':'سمير','a':'','j':NOW-10*864e5,'v':NOW,'k':True}
    for W in (390,340):
        a=Phone(br,fb,port,w=W,ls={'acct':{**ACCT('me1'),'pub':1},'noteNo':'1'});a.wait(1200)
        a.js("ECO={...ECO,p:20000,o:{},u:'me1',j:Math.floor(Date.now()/864e5)-100};S.put('eco',ECO);0");a.js("open_('tasks')");a.wait(700);a.shot(f'tasks{W}')
        ok(f'{W} مهام الأسبوع',all(x in a.text() for x in ['هالأسبوع','احضر 5 أيام هالأسبوع','+160']),a.text()[:600])
        L=a.js("[1,2,3,4,5,6,9].map(loginPts)");ok(f'{W} الحضور يتضاعف',L==[10,20,40,80,160,160,160],L)
        r=a.js("(()=>{ECO.s=2;const y=new Date();y.setDate(y.getDate()-1);ECO.sd=dayKey(y);ECO.g={};ECO.d=dayKey();return [claim(DAILY[0]),claim(DAILY[0]),weekLogins()]})()")
        ok(f'{W} ثالث يوم 40 ومرة وحدة',r==[40,0,1] if W==390 else r[0] in (40,0),r)
        a.js("open_('shop','b')");a.wait(700);a.shot(f'shop{W}')
        ok(f'{W} خمس فقاعات',a.p.locator('main:not([hidden]) .shopg .bubdemo').count()==5)
        if W==390:a.p.locator('main:not([hidden]) .shopg .btn').nth(4).click();a.wait(400);a.shot(f'buy{W}');a.p.locator('#sheet .btn.gd').click();a.wait(1200)  # بعرض 340 الفقاعة ملبوسة من قبل، والضغط ينزعها
        ok(f'{W} شراء ولبس',W==340 or a.js("!!ECO.o.b_royal && mine().bb==='royal'") and fb.db['u']['me1'].get('bb')=='royal' and fb.db['e']['me1']['o'].get('b_royal'),(a.js("mine().bb"),fb.db['u']['me1'],fb.db.get('e')))
        a.js("open_('chat')");a.wait(1200);a.p.locator('.cmp textarea').fill('شوفوا فقاعتي الجديدة');a.wait(1700 if W==340 else 100);a.p.locator('.cmp .snd:not(.recb)').click();a.wait(800);a.shot(f'bub{W}')
        ok(f'{W} الفقاعة بالشات',a.p.locator('.msgs .bb.bub-royal').count()>=1)
        E=[e for e in a.errs if '404' not in e];ok(f'{W} بدون أخطاء',not E,E)
    br.close()
print(sum(R_),'/',len(R_))
