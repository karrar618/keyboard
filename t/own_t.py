# علامة المالك، خانات الميزات تحت جواب سويفت، متابعة الصورة، وصورته الجديدة
import time,re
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
FACE=re.search(r"FACE = '([^']+)'",open('/home/claude/w/ai/face.js',encoding='utf-8').read())[1]
SAY='هذي الصفحة فيها:\n1. [[الترجمة]]: تكتب بلغتك.\n2. المايك: تتكلم ويصير كتابة.\n3. [[لغات الترجمة والمايك]]: تنزّل اللغات.\n4. تعلّم كلماتي: يحفظها بجوالك.\n5. [[سمات]]: شكل الكيبورد.\nاضغط الخانة تحت.'
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for W in (390,340):
        fb=FB();port=fbserve(fb);seed(fb);ai=AI(port)
        o=Phone(b,fb,port,w=W,ls={'acct':ACCT('own1',1,n='خيال',u='khayal'),'own':'own1','noteNo':'1'},ai=ai);o.wait(600);o.js("open_('bot')");o.wait(500)
        o.p.locator('input.in').last.fill(URL+'/');o.btn('تشغيل');until(o,'!!BOT');BU=fb.db['bot']['u']
        ok(f'{W} صورته الجديدة بحسابه',fb.db['u'][BU]['a']==FACE);o.wait(500);o.shot(f'own_prof_{W}')
        # الحساب القديم صورته قديمة: السيرفر يبدلها مرة وحدة، واللي يختاره المالك بعدها يبقى
        fb.db['u'][BU]['a']='data:image/jpeg;base64,QUJD';s=ai.ctl()['mem']['set'];s.pop('face',None);ai.mem(set=s);ai.p and None
        obj=ai.cron();ok(f'{W} يبدل القديمة لحاله',ai.ctl()['mem']['set'].get('face')==2,ai.ctl()['mem']['set'])
        a=Phone(b,fb,port,w=W,ls={'acct':ACCT('me1'),'noteNo':'1','hi_me1':'1'},ai=ai);a.wait(700)
        ok(f'{W} خانة اسأل بالرئيسية بصورته',a.js("!![...document.querySelectorAll('.row')].find(r=>r.textContent.includes('اسأل سويفت'))?.querySelector('.av.aiv img')"));a.shot(f'own_home_{W}')
        a.js("open_('ask')");a.wait(500);ok(f'{W} وبصفحة اسأل',a.js("!!document.querySelector('.botbig .av.aiv img')"));a.shot(f'own_ask0_{W}')
        ai.ctl(say=SAY);send(a,'اشرح لي');until(a,"[...document.querySelectorAll('.askr')].length>0");a.wait(300)
        rows=a.js("[...[...document.querySelectorAll('.askr')].pop().children].map(r=>r.querySelector('b')?.textContent||r.textContent)")
        ok(f'{W} خانة لكل ميزة ذكرها وبالترتيب',[x for x in rows]==['الترجمة','المايك','لغات الترجمة والمايك','تعلّم كلماتي','سمات'],rows);a.shot(f'own_rows_{W}')
        a.js("[...document.querySelectorAll('.askr')].pop().querySelector('[role=switch]').click()");a.wait(200);ok(f'{W} المفتاح يشتغل من مكانه',a.js("S.get('trOn','')")!='' ,a.js("S.get('trOn','')"))
        a.js("[...[...document.querySelectorAll('.askr')].pop().children].find(r=>r.textContent.includes('سمات')).click()");a.wait(700)
        ok(f'{W} المظهر ينفتح فوق المحادثة وفيه زر رجوع',a.js("now().name")=='lookin' and a.js("!!now().m.querySelector('.hd button[aria-label=\"رجوع\"]')"),a.js("now().name"));a.shot(f'own_look_{W}')
        a.js("now().m.querySelector('.hd button[aria-label=\"رجوع\"]').click()");a.wait(500);ok(f'{W} ويرجع للمحادثة',a.js("now().name")=='ask' and a.js("document.querySelectorAll('.askr').length")>0)
        a.js("open_('search')");a.wait(200);a.js("goBack()");a.wait(200)
        # صورة ثم سؤال قصير: نفس الصورة تنرسل معه
        a.js("()=>{const d='data:image/jpeg;base64,'+BOTPIC.split(',')[1];ASK.l.push({q:'صورة',a:'تمام',img:d,o:[],t:Date.now()});ASK.draw&&ASK.draw()}");ai.ctl();send(a,'بس هذول؟');a.wait(700);L=ai.ctl()['log'];ok(f'{W} السؤال القصير بعد صورة يرسلها معه',any(isinstance(m['content'],list) for x in L for m in x['o']['messages']),[x['o']['messages'][-1]['content'] for x in L][-1:])
        ai.ctl(say='')
        # علامة المالك
        o.js("goBack();open_('chat')");o.wait(900);send(o,'هلا بالجميع');o.wait(900)
        a.js("go('home')");a.wait(200);a.js("open_('chat')");a.wait(1200)
        ok(f'{W} الناس يشوفون «المالك» جنب اسمه',a.js("[...document.querySelectorAll('.m.ow .nm .ownr')].pop()?.textContent")=='المالك',a.text()[-300:]);a.shot(f'own_chat_{W}')
        ok(f'{W} وهو يشوفها على رسالته',o.js("[...document.querySelectorAll('.m.ow.me .nm .ownr')].length")>0);o.shot(f'own_chatme_{W}')
        ok(f'{W} وما تطلع لغيره',a.js("[...document.querySelectorAll('.m:not(.ow) .ownr')].length")==0)
        ok(f'{W} ما فيه عرض زايد',all(p.js("document.documentElement.scrollWidth<=innerWidth+1") for p in(a,o)));ok(f'{W} بدون أخطاء',not errs(a)+errs(o),(errs(a)+errs(o))[:3]);a.c.close();o.c.close();ai.p.kill()
    b.close()
print(sum(R_),'/',len(R_))
