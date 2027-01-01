from apt import *
from seed import *
with sync_playwright() as pw:
    b=pw.chromium.launch();fb=FB();port=fbserve(fb);seed(fb);F=[]
    a=Phone(b,fb,port,ls={'acct':ACCT('me1'),'stats':stats(),'eco':{'t':{'on':1,'acc':1,'mail':1,'theme':1,'w1':1,'w2':1,'phr':1,'spd':1},'o':{'neon':1},'p':420,'s':3,'sd':'2026-12-31'},'spd':{'best':41},'user':{'ar':{'السلام':40,'خيال':22,'كيبورد':15,'لعبة':9},'en':{'gg':12}}});a.wait(700)
    def pg(n,js,w=350):
        a.js("while(ST_.length>1)pop();if(SH)shut()");a.js(js);a.wait(w);F.append(a.shot(n))
    pg('c1',"open_('settings')");pg('c2',"open_('langs')");pg('c3',"open_('phr')");pg('c4',"open_('games')",500);pg('c5',"open_('shots')");pg('c6',"open_('size')");pg('c7',"open_('press')");pg('c8',"open_('decor')")
    pg('c9',"open_('backup')");pg('c10',"open_('stats')");pg('c11',"open_('speed')");pg('c12',"open_('lang')")
    pg('c13',"go('look');lookTab='fx';S.set('fx','wave');go('look')",900);pg('c14',"lookTab='key';go('look')",500);pg('c15',"lookTab='font';go('look')",500);pg('c16',"lookTab='col';go('look')",500)
    pg('c17',"shareLook()");pg('c18',"open_('privacy')");pg('c19',"open_('about')");pg('c20',"whatsNew()")
    print(a.errs[:6]);sheet(F,'/home/claude/w/try/C.png',5,.55)
