# يجمع كل النصوص اللي تحتاج ترجمة: من الجداول ومن التجول في كل الصفحات
from apt import *
from seed import *
import re
AR=re.compile('[\u0621-\u064a]')
with sync_playwright() as pw:
    b=pw.chromium.launch();fb=FB();port=fbserve(fb);seed(fb);K=set()
    a=Phone(b,fb,port,ls={'acct':ACCT('own1',1,n='خيال',u='khayal'),'own':'own1','stats':stats(),'bgimg':'data:,'});a.wait(500)
    K|=set(a.js("""()=>{const o=[];const p=x=>typeof x==='string'&&o.push(x);TABS.forEach(x=>p(x[2]));for(const k in PAGE)p(PAGE[k].t);Object.values(MSG).forEach(p);TH.forEach(x=>p(x[0]));FX.forEach(x=>p(x[1]));KS.forEach(x=>p(x[1]));FONTS.forEach(x=>p(x[1]));for(const k in SND)p(SND[k][0]);Object.values(LN).forEach(p);ITEMS.forEach(x=>p(x.n));TASKS.concat(DAILY).forEach(x=>{p(x.t);p(x.s)});TIPS.forEach(p);GROUPS().forEach(([t,l])=>{p(t);l.forEach(x=>{p(x[1]);p(x[2])})});DEEP.forEach(x=>p(x[0]));TTL.forEach(x=>p(x[1]));for(const k in SZ)SZ[k].pre.forEach(x=>p(x[0]));TOPIC.forEach(x=>p(x[0]));return o}"""))
    a.js("window.KS_=new Set();{const o=T;T=function(s,x){KS_.add(s);return o(s,x)}}")
    for g in ['home','kbd','look','social','me']:a.js(f"go('{g}')");a.wait(150)
    for t in ['fx','key','font','bg','col']:a.js(f"lookTab='{t}';go('look')");a.wait(60)
    for p in a.js("Object.keys(PAGE).filter(p=>PAGE[p].sub&&!['bg','crop'].includes(p))"):
        a.js("p=>{while(ST_.length>1)pop();if(SH)shut();open_(p,p==='user'?'a1':p==='talk'?'a1':undefined)}",p);a.wait(200)
    a.js("while(ST_.length>1)pop();whatsNew();shareLook();ACT.ttl();crashSheet('x',()=>{});problem();rulesSheet();chatRules()")
    K|=set(a.js("[...KS_]"))
    p=page(b);open_kb(p,{});K|=set(p.evaluate("()=>{const o=[...CNAME,...FACES.map(x=>x[0]),...SYMS.map(x=>x[0]),...Object.values(TITLES)];for(const k in PRE)PRE[k].forEach(x=>o.push(x[0]));return o}"))
    p.evaluate("window.KS_=new Set();{const o=T;T=function(s,x){KS_.add(s);return o(s,x)}}")
    for q in ['clip','phr','set','theme','emoji']:p.evaluate(f"open_('{q}')");p.wait_for_timeout(120)
    for q in ['face','sym','deco']:p.evaluate(f"emoTab='{q}';drawPanel();drawBar()")
    p.evaluate("open_('');startResize()");K|=set(p.evaluate("[...KS_]"))
    st=set(open(R+'/src/tr/all_keys.txt',encoding='utf-8').read().split('\n'))
    dyn=sorted(k for k in K if k and AR.search(k) and k not in st);open(R+'/src/tr/keys.txt','w',encoding='utf-8').write('# نصوص من الجداول (يولدها t/keys.py)\n'+'\n'.join(dyn)+'\n')
    print(len(K),'ديناميكي',len(dyn))
