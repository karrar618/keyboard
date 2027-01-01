# أدمن الشات: ترحيب، سب، تكرار، إسكات المالك
from apt import *
from seed import *
R_=[]
def ok(name,c,extra=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+name+('' if c else '  '+str(extra)[:400]))
import time as tm
with sync_playwright() as pw:
    br=pw.chromium.launch();fb=FB();port=fbserve(fb);seed(fb)
    NOW=int(tm.time()*1000);fb.db['u']['me1']={'u':'me1_x','n':'سمير','a':'','j':NOW,'v':NOW,'k':True}
    a=Phone(br,fb,port,ls={'acct':{**ACCT('me1'),'j':int(tm.time()*1000),'pub':1},'noteNo':'1'});a.wait(900);a.js("open_('chat')");a.wait(1500)
    msgs=lambda:[v for k,v in sorted(fb.db['g'].items()) if v.get('u')=='me1']
    ok('رسالة ترحيب',msgs() and msgs()[0].get('k')=='hi' and a.p.locator('.msgs .sys').count()==1,(msgs(),a.js("[ME.j,ME.pub]")))
    def send(t,w=1700):
        a.wait(w);a.p.locator('.cmp textarea').fill(t);a.p.locator('.cmp .snd:not(.recb)').click();a.wait(500)
    for t in ['هلا والله','كلبي تعبان','الزبده بالثلاجه','عرصة البيت']:
        ok('كلام عادي ما ينحظر: '+t,not a.js('badWord(%r)'%t))
    for t in ['يا كلب','كُسَّ امك','شرموووووط','يا منيوك','FUCK you']:
        ok('سب ينكشف: '+t,a.js('badWord(%r)'%t))
    send('السلام عليكم');ok('رسالة عادية',msgs()[-1]['x']=='السلام عليكم',msgs()[-1])
    n=len(msgs());send('يا حمار');m=fb.db.get('mu',{}).get('me1')
    ok('السب ما ينرسل وينكتم',len(msgs())==n and m and m['why']=='sab' and 500<(m['till']/1000-tm.time())<=601,(m,len(msgs()),n))
    ok('يشوف كم باقي',a.p.locator('.mbar').is_visible() and ('10:00' in a.text() or '9:5' in a.text()),a.text()[-300:]);a.shot('muted')
    inbox=list(fb.db.get('m',{}).get('me1',{}).values())
    ok('توصل رسالة للمالك',any('أدمن الشات' in x['x'] and 'يا حمار' in x['x'] for x in inbox),inbox)
    ok('زر مراسلة المطوّر',a.p.locator('.mbar .btn').count()==1)
    o=Phone(br,fb,port,ls={'acct':ACCT('own1'),'noteNo':'1'});o.wait(900);assert o.js('!!ME&&isOwner()')
    o.js("open_('silenced')");o.wait(900);o.shot('silenced')
    ok('المالك يشوف المكتوم',o.p.locator('main:not([hidden]) .card').count()==1 and 'يا حمار' in o.text(),o.text()[-300:])
    o.tap('فك الإسكات',True);o.wait(700);ok('يفك الإسكات','me1' not in fb.db.get('mu',{}),fb.db.get('mu'))
    a.js("open_('chat')") if a.js("now().name!=='chat'") else None
    a.wait(300);a.js("now().el&&0");a.js("goBack()");a.wait(500);a.js("open_('chat')");a.wait(1200)
    ok('رجعت الخانة',a.p.locator('.cmp textarea').is_visible() and not a.p.locator('.mbar').count())
    a.js("HIST=[]")
    ok('أربع تسجيلات مختلفة مو تكرار',not a.js("[1,2,3,4].map(i=>spamHit('AAAA'+'b'.repeat(i)+'cd'+i)).some(Boolean)"));a.js("HIST=[]")
    for i in range(4):send('نفس الكلام')
    m=fb.db.get('mu',{}).get('me1');ok('التكرار ينكتم',m and m['why']=='spam',m)
    ok('ثلاث انرسلت والرابعة لا',[x['x'] for x in msgs()].count('نفس الكلام')==3,[x['x'] for x in msgs()])
    fb.db['mu'].pop('me1')
    o.js("open_('chat')");o.wait(1200);o.js("silence('me1','سمير')");o.wait(400);o.shot('silence');o.tap('ساعة',True);o.wait(700)
    m=fb.db.get('mu',{}).get('me1');ok('المالك يسكّت ساعة',m and m['why']=='owner' and 3500<(m['till']/1000-tm.time())<=3601,m)
    ok('الترحيب مرة وحدة',sum(1 for x in msgs() if x.get('k')=='hi')==1)
    E=[e for e in a.errs+o.errs if '404' not in e];ok('بدون أخطاء',not E,E)
    br.close()
print(sum(R_),'/',len(R_))
