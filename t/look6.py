from apt import *
from seed import *
with sync_playwright() as pw:
    b=pw.chromium.launch();fb=FB();port=fbserve(fb);seed(fb);F=[]
    a=Phone(b,fb,port,ls={});a.wait(300)
    def pg(a,n,js,w=350):
        a.js("while(ST_.length>1)pop();if(SH)shut()");a.js(js);a.wait(w);F.append(a.shot(n))
    pg(a,'d1',"open_('auth',{mode:'quick'})");pg(a,'d2',"open_('auth',{mode:'up'})");pg(a,'d3',"open_('auth',{mode:'in'})")
    o=Phone(b,fb,port,ls={'acct':ACCT('own1',1,n='خيال',u='khayal'),'own':'own1'});o.wait(600)
    pg(o,'d4',"go('social')",900);pg(o,'d5',"open_('inbox')",700);pg(o,'d6',"open_('talk','a1')",800);pg(o,'d7',"open_('modset')",500);pg(o,'d8',"go('me')",400);pg(o,'d9',"open_('chat')",900)
    v=Phone(b,fb,port,ls={'acct':ACCT('me1',ok=0,u='',n='')});v.wait(500);pg(v,'d10',"open_('name')",900);pg(v,'d11',"open_('verify')",400)
    m=Phone(b,fb,port,ls={'acct':ACCT('me1')});m.wait(500);m.js("open_('chat')");m.wait(700)
    m.js("(()=>{const e=[...document.querySelectorAll('.bb')].pop(),r=e.getBoundingClientRect();window.__q=[r.x+30,r.y+12]})()");q=m.js('__q');m.p.mouse.move(*q);m.p.mouse.down();m.wait(500);m.p.mouse.up();m.wait(300);F.append(m.shot('d12'))
    m.js("shut();document.querySelector('.cmp textarea').value='هلا بالكل، أنا جديد هنا';document.querySelector('.snd').click()");m.wait(700);F.append(m.shot('d13'))
    m.js("goBack();tryLook(readLook(lookCode()))");m.wait(700);F.append(m.shot('d14'))
    m.js("shut();open_('shop')");m.wait(200);m.js("document.querySelectorAll('.it .gd')[0].click()");m.wait(300);F.append(m.shot('d15'))
    for x in (a,o,v,m):print(x.errs[:5])
    sheet(F,'/home/claude/w/try/D.png',5,.55)
