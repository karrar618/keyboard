# مراسلة المطوّر: سحب للرد، حذف رسالة، ورسائل صوتية
import os,subprocess,base64,time
from apt import *
from seed import *
R_=[]
def ok(n,c,x=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+n+('' if c else '  '+str(x)[:500]))
F=R+'/try/v.m4a';subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','sine=440:d=2','-c:a','aac','-ar','16000',F],check=True)
AU='data:audio/mp4;base64,'+base64.b64encode(open(F,'rb').read()).decode()
REC="d=>{App.recStart=()=>{__calls.push(['recStart']);setTimeout(()=>onRec('on'),20)};App.recStop=k=>{__calls.push(['recStop',k]);if(k)setTimeout(()=>onRec('ok',d,4),20)}}"
errs=lambda a:[e for e in a.errs if not any(c in e for c in('404','401','400'))]
def swipe(a,sel,dx=110):
    r=a.js("s=>{const e=document.querySelector(s);e.scrollIntoView({block:'center'});const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+Math.min(20,r.height/2)]}",sel);a.wait(100)
    c=a.c.new_cdp_session(a.p)
    for i in range(12):c.send('Input.dispatchTouchEvent',{'type':'touchMove' if i else 'touchStart','touchPoints':[{'x':r[0]+i*dx/11,'y':r[1]}]});a.wait(14)
    c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});a.wait(350)
def hold(a,sel):
    r=a.js("s=>{const e=document.querySelector(s);e.scrollIntoView({block:'center'});const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+Math.min(18,r.height/2)]}",sel);a.p.mouse.move(*r);a.p.mouse.down();a.wait(520);a.p.mouse.up();a.wait(250)
B=lambda k:f'.m[data-k="{k}"] .bb'
def send(a,t):a.p.locator('.cmp textarea').fill(t);a.p.locator('.cmp .snd:not(.recb)').click();a.wait(700)
def voice(a):a.p.locator('.cmp .recb').click();a.wait(250);a.p.locator('.rb .snd').click();a.wait(900)
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for W in (390,340):
        fb=FB();port=fbserve(fb);seed(fb);t=int(time.time()*1000);fb.db['m']['me1']={'k1':{'f':'u','x':'هلا خيال الكيبورد يعلق','t':t-60000},'k2':{'f':'u','x':'وعندي اقتراح ثاني','t':t-50000}};fb.db['i']['me1']={'l':'وعندي اقتراح ثاني','lf':'u','t':t-50000,'v':'SwiftType 3.2'}
        o=Phone(b,fb,port,w=W,ls={'acct':ACCT('own1',1,n='خيال',u='khayal'),'own':'own1','noteNo':'1'});a=Phone(b,fb,port,w=W,ls={'acct':ACCT('me1'),'noteNo':'1'})
        for p in(o,a):p.js(REC,AU);p.wait(600)
        o.js("open_('talk','me1')");a.js("open_('talk')");o.wait(1100);a.wait(300)
        M=lambda:fb.db['m'].get('me1',{})
        last=lambda:sorted(M().items(),key=lambda x:x[1]['t'])[-1]
        # رد
        swipe(o,B('k1'));ok(f'{W} السحب يفتح الرد على نفس الرسالة',not o.js("document.querySelector('.cmp .rep').hidden") and 'الكيبورد يعلق' in o.js("document.querySelector('.cmp .rep').textContent") and 'Karrar' in o.js("document.querySelector('.cmp .rep').textContent"),o.js("document.querySelector('.cmp .rep').textContent"));o.shot(f'dm{W}a')
        send(o,'صلحتها لك');k,x=last();ok(f'{W} الرد محفوظ مع رسالته',x['f']=='o' and x['x']=='صلحتها لك' and x.get('q')=='k1' and x.get('qf')=='u' and 'يعلق' in x.get('qx',''),x)
        a.wait(400);ok(f'{W} الشخص يشوف على شنو رد',a.js("k=>{const q=document.querySelector(`.m[data-k=\"${k}\"] .q`);return q&&q.textContent}",k)=='أنتهلا خيال الكيبورد يعلق',a.text()[-300:]);a.shot(f'dm{W}b')
        swipe(a,B(k),-110);send(a,'شكرا');k3,x=last();ok(f'{W} والشخص يقدر يرد بالسحب للجهتين',x.get('q')==k and x['qf']=='o',x)
        ok(f'{W} بعد الإرسال يروح الاقتباس',a.js("document.querySelector('.cmp .rep').hidden"));send(a,'رسالة عادية');ok(f'{W} والعادية بدون اقتباس','q' not in last()[1],last())
        # صوت
        swipe(o,B('k2'));voice(o);kv,x=last();ok(f'{W} صوت المطوّر',x['k']=='a' and x['d']==4 and x['f']=='o' and x.get('q')=='k2' and fb.db['mm']['me1'][kv]==AU and 'حدّث التطبيق' in x['x'],x);ok(f'{W} والصندوق يقول رسالة صوتية',fb.db['i']['me1']['l']=='🎤 رسالة صوتية',fb.db['i']['me1'])
        a.wait(400);n=sum(p.endswith(kv+'.json') for _,p,_ in fb.log);ok(f'{W} الصوت ما ينزل إلا لما تشغله',n==0 and a.js("k=>!!document.querySelector(`[data-au=\"${k}\"]`)",kv),n)
        ok(f'{W} ما يبان نص «حدّث التطبيق» بالنسخة الجديدة','حدّث التطبيق' not in a.js("document.querySelector('.msgs').textContent"))
        a.js("k=>document.querySelector(`[data-au=\"${k}\"] .vp`).click()",kv);a.wait(900);ok(f'{W} ويشتغل عند الشخص',a.js("!!AUD&&(!!AUD.a)") or any(p.endswith('mm/me1/'+kv+'.json') for _,p,_ in fb.log),(a.js("$('toast').textContent")))
        voice(a);ku,x=last();ok(f'{W} صوت الشخص والعداد',x['k']=='a' and x['f']=='u' and fb.db['mc']['me1']['n']==1 and fb.db['mc']['me1']['id']==ku,(x,fb.db.get('mc')));o.wait(400);o.js("document.querySelector('.msgs').scrollTop=1e8");o.shot(f'dm{W}c');a.shot(f'dm{W}d')
        # حذف
        hold(a,B(k3));ok(f'{W} الشخص ما عنده حذف','حذف الرسالة' not in a.text() and 'رد' in a.text());a.js('shut()')
        hold(o,B(ku));ok(f'{W} قائمة المطوّر','حذف الرسالة' in o.text());o.shot(f'dm{W}e');o.tap('حذف الرسالة',True);o.wait(300);o.btn('احذفها');o.wait(800)
        ok(f'{W} انحذفت الرسالة وصوتها',ku not in M() and ku not in fb.db['mm']['me1'] and kv in M(),list(M()));i=fb.db['i']['me1'];ok(f'{W} والصندوق رجع للي قبلها',i['l']=='🎤 رسالة صوتية' and i['lf']=='o' and i['t']==M()[kv]['t'],i)
        a.wait(400);ok(f'{W} وراحت من عند الشخص',not a.js("k=>!!document.querySelector(`.m[data-k=\"${k}\"]`)",ku))
        hold(o,B('k1'));o.tap('حذف الرسالة',True);o.wait(300);o.btn('احذفها');o.wait(700);ok(f'{W} حذف رسالة قديمة ما يغير الصندوق','k1' not in M() and fb.db['i']['me1']['l']=='🎤 رسالة صوتية',fb.db['i']['me1'])
        o.js("k=>document.querySelector(`.m[data-k=\"${k}\"] .q`).click()",k);o.wait(200);ok(f'{W} ضغطة على اقتباس رسالة محذوفة','الرسالة قديمة' in o.js("$('toast').textContent"))
        # خروج وقت التسجيل
        o.p.locator('.cmp .recb').click();o.wait(200);o.js('goBack()');o.wait(300);ok(f'{W} الخروج يوقف التسجيل',o.js("!RECS&&__calls.some(c=>c[0]==='recStop'&&c[1]===false)"))
        ok(f'{W} بدون أخطاء',not errs(o) and not errs(a),(errs(o),errs(a)));o.c.close();a.c.close()
    # قواعد قديمة: المطوّر يطلع له تحديث القواعد
    fb=FB();port=fbserve(fb);seed(fb);fb.deny.add('rv');o=Phone(b,fb,port,ls={'acct':ACCT('own1',1,n='خيال',u='khayal'),'own':'own1','noteNo':'1'});o.wait(2500);ok('قواعد قديمة: تنبيه بالرئيسية','قواعد Firebase تحتاج تحديث' in o.text(),o.text()[:200])
    fb=FB();port=fbserve(fb);seed(fb);fb.deny.add('vc');o=Phone(b,fb,port,ls={'acct':ACCT('own1',1,n='خيال',u='khayal'),'own':'own1','noteNo':'1'});o.wait(2500);ok('قواعد نص الطريق (بدون الذكاء والرموز): تنبيه بالرئيسية','قواعد Firebase تحتاج تحديث' in o.text(),o.text()[:200])
print(sum(R_),'/',len(R_))
