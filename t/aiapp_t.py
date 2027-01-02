# سويفت داخل التطبيق: التشغيل من المالك، الشات، صفحته، و«اسأل»
import time
from apt import *
from seed import *
from aikit import AI,URL
R_=[]
def ok(n,c,x=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+n+('' if c else '  '+str(x)[:700]))
errs=lambda a:[e for e in a.errs if not any(c in e for c in('404','401','400','403','409'))]
def until(a,js,t=9000):
    e=time.time()+t/1000
    while time.time()<e:
        v=a.js(js)
        if v:return v
        a.wait(120)
    return a.js(js)
def send(a,t):a.p.locator('.cmp textarea').last.fill(t);a.p.locator('.cmp .snd:not(.recb)').last.click();a.wait(300)
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for W in (390,340):
        fb=FB();port=fbserve(fb);seed(fb);ai=AI(port)
        # قبل التشغيل: «اسأل» يجاوب من الدليل، والشات عادي
        a=Phone(b,fb,port,w=W,ls={'acct':ACCT('me1'),'noteNo':'1','hi_me1':'1'},ai=ai);a.wait(500)
        ok(f'{W} مدخل «اسأل» بالرئيسية',a.js("!![...document.querySelectorAll('.row')].find(r=>r.textContent.includes('اسأل سويفت'))"));a.js("open_('ask')");a.wait(400);a.shot(f'ai_ask0_{W}')
        ok(f'{W} كل ميزة بالدليل لها زرها',a.js("HELP.flatMap(e=>[e.t,...(e.o||[])]).filter((t,i,l)=>l.indexOf(t)===i&&!featRow(t))")==['دخول أو حساب جديد','شكل الأرقام الصغيرة والتشكيل','التراجع عن المسح','أشياء مو موجودة'],a.js("HELP.flatMap(e=>[e.t,...(e.o||[])]).filter((t,i,l)=>l.indexOf(t)===i&&!featRow(t))"))
        send(a,'ابي ارقام بالضغط على الحرف');a.wait(500);ok(f'{W} جواب بدون سيرفر، ومعه المفتاح نفسه',a.js("document.querySelector('.askr .row').getAttribute('role')")=='switch' and 'الأرقام على الحروف' in a.js("document.querySelector('.askr').textContent"),a.text()[-400:])
        a.js("document.querySelector('.askr .row').click()");a.wait(150);ok(f'{W} ويشغّله من مكانه',a.js("S.get('nk','')")=='1' and a.js("S.get('num','')")=='0');a.js("document.querySelector('.askr .row').click()");a.wait(150);ok(f'{W} ولو طفاه يرجع صف الأرقام',a.js("S.get('nk','')")=='0' and a.js("S.on('num')"));a.shot(f'ai_ask1_{W}')
        send(a,'هلا والله');a.wait(300);ok(f'{W} يرد السلام','وش تبي تسوي' in a.js("[...document.querySelectorAll('.bub-ai')].pop().textContent"));send(a,'قققق ذذذذ');a.wait(300);ok(f'{W} ما فهم: يقولها بصراحة','ما عرفت قصدك' in a.js("[...document.querySelectorAll('.bub-ai')].pop().textContent"))
        # المالك يشغله
        o=Phone(b,fb,port,w=W,ls={'acct':ACCT('own1',1,n='خيال',u='khayal'),'own':'own1','noteNo':'1'},ai=ai);o.wait(600);o.js("open_('bot')");o.wait(500);o.shot(f'ai_own0_{W}')
        f=o.p.locator('input.in').last;f.fill('http://x.com');o.btn('تشغيل');o.wait(300);ok(f'{W} رابط غلط ينرفض',not fb.db.get('bot'));f.fill(URL+'/');o.btn('تشغيل');until(o,'!!BOT');BU=(fb.db.get('bot') or {}).get('u');ok(f'{W} المالك شغّله',BU and fb.db['bot']['url']==URL and fb.db['bot']['on'] is True,(fb.db.get('bot'),errs(o)));o.wait(700);o.shot(f'ai_own1_{W}',True)
        t=o.text();ok(f'{W} تحكم المالك يطلع',all(x in t for x in('غيّر صورته','شخصيته','شغّال بالشات','رد 0 بالشات')),t[-500:])
        # يغير الاسم والشخصية والصورة
        o.tap('اسمه',True);o.wait(200);o.p.locator('#sheet input').fill('نمر');o.btn('حفظ');until(o,"!SH");ok(f'{W} غيّر اسمه',fb.db['u'][BU]['n']=='نمر' and 'نمر' in o.js("document.querySelector('.pg:not([hidden]) h1.nc-ai').textContent"),fb.db['u'][BU]['n'])
        o.js("aiOwner('/set',{n:'سويفت'}).then(()=>{delete PRF[BOT.u];return profile(BOT.u)})");o.wait(400)
        o.tap('شخصيته');o.wait(200);o.p.locator('#sheet textarea').fill('كلامك عراقي');o.btn('حفظ');until(o,"!SH");ok(f'{W} الشخصية تنحفظ',ai.ctl()['mem']['set'].get('p')=='كلامك عراقي')
        o.js("()=>{const c=document.createElement('canvas');c.width=c.height=300;const x=c.getContext('2d');x.fillStyle='#e33';x.fillRect(0,0,300,300);open_('crop',{i:c,ok:a=>aiOwner('/set',{a}).then(()=>{delete PRF[BOT.u];return profile(BOT.u)})})}");o.wait(300);o.btn('استخدمها');o.wait(700);ok(f'{W} غيّر صورته',len(fb.db['u'][BU]['a'])<13500 and fb.db['u'][BU]['a']!=o.js('BOTPIC'));o.js("aiOwner('/set',{a:''}).then(()=>{delete PRF[BOT.u];return profile(BOT.u)})");o.wait(500)
        # الشات
        a=Phone(b,fb,port,w=W,ls={'acct':ACCT('me1'),'noteNo':'1','hi_me1':'1'},ai=ai);a.wait(700);a.js("open_('chat')");a.wait(900);ok(f'{W} زره فوق بالشات',a.js("!document.querySelector('.botb').hidden") and '@سويفت' in a.js("document.querySelector('.cmp textarea').placeholder"))
        ai.ctl(delay=1400);send(a,'@سويفت شلونك؟');ok(f'{W} يكتب...',until(a,"!!document.querySelector('.typ')",3000));a.shot(f'ai_typ_{W}');r=until(a,"!!document.querySelector('.m.bot:not(:has(.typ)) .bub-ai')");a.wait(300);ai.ctl(delay=30);a.shot(f'ai_chat_{W}')
        ok(f'{W} رد وطلع بفقاعته وعلامته',r and a.js("document.querySelector('.m.bot .nm .aib')?.textContent")=='AI' and not a.js("!!document.querySelector('.typ')"),a.text()[-300:]);ok(f'{W} الرد على رسالتي',a.js("document.querySelector('.m.bot .q').textContent").find('شلونك')>0)
        n=len([1 for m in fb.db['g'].values() if m['u']==BU]);send(a,'تمام وأنت شخبارك');a.wait(900)
        ok(f'{W} كمّل معه وراه على طول، رد مرة ثانية',until(a,f"[...document.querySelectorAll('.m.bot')].length>{n}",5000));n=len([1 for m in fb.db['g'].values() if m['u']==BU])
        fb.db['g']['zz1']={'u':'a1','n':'سارة','x':'هلا','t':int(time.time()*1000),'v':1};fb.fire(None);a.wait(300);send(a,'هلا سارة');a.wait(900);ok(f'{W} كلامي مع غيره ما يتدخل فيه',len([1 for m in fb.db['g'].values() if m['u']==BU])==n and not a.js("!!document.querySelector('.typ')"))
        a.js("open_('user',BOT.u)");a.wait(500);a.shot(f'ai_prof_{W}');t=a.text();ok(f'{W} صفحته لباقي الناس بدون تحكم','ذكاء اصطناعي' in t and 'سولف معه بالشات' in t and 'تحكم المالك' not in t and 'غيّر صورته' not in t,t[-300:])
        a.btn('سولف معه بالشات');a.wait(700);ok(f'{W} الزر يجهز مناداته',a.js("document.querySelector('.pg:not([hidden]) .cmp textarea').value")=='@سويفت ')
        x=Phone(b,fb,port,w=W,ls={'acct':ACCT('a1',n='سارة',u='sara_x')},ai=ai);x.wait(500);r=x.js("aiOwner('/set',{n:'هكر'}).then(()=>1,e=>e.st)");ok(f'{W} غير المالك ما يقدر يغيره من أي مكان',r==403 and fb.db['u'][BU]['n']=='سويفت',r)
        # «اسأل» مع السيرفر وصورة
        a.js("open_('ask')");a.wait(300);a.js("(()=>{const c=document.querySelector('main:not([hidden]) .cmp');c.querySelector('textarea').value='كيف احذف كلمة';c.querySelector('.snd').click()})()");ok(f'{W} الإرسال يشتغل مع قارئ الشاشة',until(a,"[...document.querySelectorAll('.askc .m.me .bb')].some(e=>e.textContent==='كيف احذف كلمة')"));until(a,"![...document.querySelectorAll('.typ')].length",6000)
        ai.ctl(delay=900);send(a,'سؤال طويل شوي');a.js('goBack()');a.wait(200);a.js("open_('ask')");a.wait(150);ok(f'{W} طلع ورجع: سؤاله باقي',a.js("[...document.querySelectorAll('.askc .m.me .bb')].pop().textContent")=='سؤال طويل شوي');ok(f'{W} والجواب يوصل',until(a,"![...document.querySelectorAll('.typ')].length&&JSON.parse(localStorage.getItem('askh')).pop().q==='سؤال طويل شوي'",6000));ai.ctl(delay=0)
        send(a,'كيف اغير الشكل');ok(f'{W} جواب السيرفر مع زره',until(a,"[...document.querySelectorAll('.askr')].pop()?.textContent.includes('سمات')&&[...document.querySelectorAll('.bub-ai b')].some(b=>b.textContent==='سمات')"));ai.ctl()
        a.js("()=>{window.__p=pickPhoto;const d='data:image/jpeg;base64,'+BOTPIC.split(',')[1];window.pickImg=cb=>{const i=new Image();i.onload=()=>{const c=document.createElement('canvas');c.width=c.height=176;c.getContext('2d').drawImage(i,0,0);cb(c)};i.src=d}}")
        a.js("()=>{const d='data:image/jpeg;base64,'+BOTPIC.split(',')[1];const o=document.createElement;const f=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type!=='file')return f.call(this);fetch(d).then(r=>r.blob()).then(b=>{const t=new DataTransfer();t.items.add(new File([b],'a.jpg',{type:'image/jpeg'}));this.files=t.files;this.onchange()})}}")
        a.p.locator('.cmp .att').last.click();ok(f'{W} الصورة تطلع قبل الإرسال',until(a,"!document.querySelector('.atc').hidden"));a.shot(f'ai_pic_{W}');send(a,'شنو هذا؟');until(a,"![...document.querySelectorAll('.typ')].length",6000);a.wait(200);L=ai.ctl()['log'];ok(f'{W} وصلت للموديل',L and L[-1]['o']['messages'][-1]['content'][1]['image_url']['url'].startswith('data:image/jpeg'),errs(a));a.shot(f'ai_ask2_{W}')
        ok(f'{W} الصورة ما تنحفظ بالجوال','data:image' not in (a.js("S.get('askh','')") or ''));ai.ctl(mode='fail');send(a,'كيف اترجم');a.wait(700);ok(f'{W} السيرفر تعطل: جواب من الدليل',until(a,"[...document.querySelectorAll('.askr')].pop().textContent.includes('الترجمة')"));ai.ctl(mode='ok')
        a.js("open_('search')");a.wait(300);a.p.locator('.srch input').last.fill('ذذذذ');a.wait(200);a.btn('اسأل سويفت');a.wait(900);ok(f'{W} من البحث: السؤال ينرسل لحاله',a.js("[...document.querySelectorAll('.askc .m.me .bb')].pop().textContent")=='ذذذذ')
        # المالك يطفيه
        o.js("goBack();open_('bot')");o.wait(500);o.js("[...document.querySelectorAll('.pg:not([hidden]) .row[role=switch]')][0].click()");until(o,'!BOT.on');o.wait(300);ok(f'{W} طفّاه',fb.db['bot']['on'] is False and ai.ctl()['mem']['set']['on'] is False);z=Phone(b,fb,port,w=W,ls={'acct':ACCT('me1'),'noteNo':'1','hi_me1':'1'},ai=ai);z.wait(700);z.js("open_('chat')");z.wait(900);n=len(fb.db['g']);send(z,'سويفت؟');z.wait(700);ok(f'{W} وما عاد يرد ولا يطلع زره',len(fb.db['g'])==n+1 and z.js("document.querySelector('.botb').hidden"))
        ok(f'{W} ما فيه عرض زايد',all(p.js("document.documentElement.scrollWidth<=innerWidth+1") for p in(a,o,z)));ok(f'{W} بدون أخطاء',not errs(a)+errs(o)+errs(z)+errs(x),(errs(a)+errs(o)+errs(z)+errs(x))[:3]);[p.c.close() for p in(a,o,x,z)];ai.p.kill()
    b.close()
print(sum(R_),'/',len(R_))
