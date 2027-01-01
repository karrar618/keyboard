# عدّ المستخدمين: المالك يشوف، والمستخدم والزائر ينعدّون بدون ما يحسون
from apt import *
from seed import *
R_=[]
def ok(name,c,extra=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+name+('' if c else '  '+str(extra)[:600]))
def errs(a):return [e for e in a.errs if '404' not in e]
NOW=lambda:int(time.time()*1000)
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for W in (390,340):
        fb=FB();port=fbserve(fb);seed(fb);t=NOW()
        fb.db['d']={'devA':{'c':t-9*86400000,'s':t-1000,'v':'3.1'},'devB':{'c':t-86400000*2,'s':t-2000,'v':'3.1'},'devC':{'c':t-86400000*3,'s':t-5*86400000,'v':'3.1'},'devD':{'c':t-86400000,'s':t-86400000*1.5,'v':'3.1'}}
        # ===== زائر =====
        g=Phone(b,fb,port,w=W,ls={'noteNo':'1','seenV':'3.1.1'});g.wait(4000)
        anon=g.js("(S.json('dv',null)||{})")
        d=fb.db['d'].get(anon.get('uid',''),{})
        ok(f'{W} الزائر انعدّ بهوية مجهولة',anon.get('made')==1 and set(d)=={'c','s','v'} and d['v']=='3.1.1',(anon,d))
        ok(f'{W} الزائر ما يشوف شي للمالك','المستخدمين' not in g.text() and 'o' in fb.db and not any(k.startswith('anon') for k in fb.db['o']))
        n0=len([x for x in fb.log if x[0] in('PUT','PATCH') and x[1].startswith('/db/d/')])
        g.js("beat()");g.wait(300)
        ok(f'{W} ما يكرر قبل دقيقة',len([x for x in fb.log if x[0] in('PUT','PATCH') and x[1].startswith('/db/d/')])==n0)
        c0=fb.db['d'][anon['uid']]['c'];g.wait(50);g.js("beatT=0;beat()");g.wait(500)
        d=fb.db['d'][anon['uid']]
        ok(f'{W} التجديد يحدّث الوقت ويخلي أول مرة',d['c']==c0 and d['s']>c0 and len([k for k in fb.users if k.startswith('anon')])==1,d)
        ok(f'{W} بدون أخطاء (زائر)',not errs(g),errs(g))
        # ===== مستخدم عادي =====
        fb.db['u']['me1']={'u':'karrar_l','n':'Karrar','a':'','b':'','v':1,'j':1}
        a=Phone(b,fb,port,w=W,ls={'acct':ACCT('me1'),'noteNo':'1','seenV':'3.1.1'});a.wait(4000)
        ok(f'{W} المستخدم: يطلع متصل وينعدّ','me1' in fb.db['o'] and fb.db['d'].get(a.js("S.json('dv').uid")) is not None)
        ok(f'{W} ما عنده بطاقة المالك',not a.js("!!document.querySelector('.ban.crowd')"))
        a.js("go('me')");a.wait(300);a.js("open_('settings')");a.wait(400)
        t=a.text();ok(f'{W} مفتاح «أبين إني متصل» بالإعدادات','أبين إني متصل' in t,t[-700:])
        a.shot(f'set_live{W}',True)
        s0=fb.db['d'][a.js("S.json('dv').uid")]['s']
        a.tap('أبين إني متصل');a.wait(400)
        ok(f'{W} طفّاه: ينشال من المتصلين','me1' not in fb.db.get('o',{}) and a.js("S.get('live')")=='0')
        a.js("beatT=0;seenT=0;beat()");a.wait(600)
        ok(f'{W} وما يجدد بعدها',fb.db['d'][a.js("S.json('dv').uid")]['s']==s0 and 'me1' not in fb.db.get('o',{}))
        a.tap('أبين إني متصل');a.wait(800)
        ok(f'{W} شغّله: يرجع','me1' in fb.db.get('o',{}))
        a.js("open_('privacy')");a.wait(300);t=a.text();ok(f'{W} الخصوصية تشرح العدّ','عدّ المستخدمين' in t,t)
        ok(f'{W} بدون أخطاء (مستخدم)',not errs(a),errs(a))
        # ===== المالك =====
        o=Phone(b,fb,port,w=W,ls={'acct':ACCT('own1',1,u='khayal',n='خيال',e='own@x.com',pv=['password']),'own':'own1','noteNo':'1','seenV':'3.1.1'});o.wait(4500)
        t=o.text();ok(f'{W} بطاقة المستخدمين بالرئيسية',o.js("!!document.querySelector('.ban.crowd')") and 'متصل هسة' in t,t[:500]);ok(f'{W} البطاقة تعرض الأرقام',o.js("document.querySelector('.ban.crowd small').textContent")=='7 مستخدم، و6 متصل هسة',o.js("document.querySelector('.ban.crowd small').textContent"));o.shot(f'own_home{W}')
        o.js("document.querySelector('.ban.crowd').click()");o.wait(1500)
        t=o.text();n=o.js("[...document.querySelectorAll('.sts b')].map(x=>x.textContent)")
        # الأجهزة: 4 قديمة + زائر + مستخدم + المالك = 7. المتصلين: a1 a2 a3 a5 me1 own1 = 6 (أكثر من الأجهزة المتصلة 5)
        ok(f'{W} الأرقام صح',n==['6','6','7'],(n,t))
        ok(f'{W} أسماء المتصلين',all(x in t for x in ['سارة','Mehmet','أبو علي','Shadow','Karrar','خيال']),t)
        ok(f'{W} الحسابات والتحميلات','الحسابات المسجلة' in t and 'مرات تحميل التطبيق' in t and '50' in t,t)
        o.shot(f'crowd{W}',True)
        o.js("document.querySelector('.list .lb').click()");o.wait(900);ok(f'{W} الضغط على اسم يفتح صفحته',o.js("now().name")=='user');o.js('goBack()');o.wait(500)
        o.js("go('social')");o.wait(600);ok(f'{W} سطر المستخدمين بقسم المجتمع','كم واحد، ومين متصل هسة' in o.text(),o.text())
        # قواعد قديمة
        fb.deny.add('d');o.js("open_('crowd')");o.wait(900);t=o.text()
        ok(f'{W} قواعد قديمة: يطلب تحديثها','حدّث القواعد' in t,t);o.shot(f'crowd_old{W}')
        o.tap('حدّث القواعد');o.wait(300);ok(f'{W} ويفتح خطوات القواعد','نسخ القواعد' in o.text());closed=o.js('shut()');fb.deny.discard('d')
        ok(f'{W} بدون أخطاء (مالك)',not [e for e in errs(o) if '401' not in e],errs(o))
        # الدخول المجهول طافي
        fb.no_anon=True
        h2=Phone(b,fb,port,w=W,ls={'acct':ACCT('own1',1,u='khayal',n='خيال',e='own@x.com',pv=['password']),'own':'own1','noteNo':'1','seenV':'3.1.1'});h2.wait(4000)
        ok(f'{W} مجهول طافي: يتذكر وما يعلق',h2.js("!!S.get('dvOff',null)&&!S.json('dv',null)"))
        h2.js("open_('crowd')");h2.wait(1200);t=h2.text()
        ok(f'{W} يشرح للمالك كيف يشغّله','الدخول المجهول' in t and 'Anonymous' in t,t);h2.shot(f'crowd_anon{W}',True)
        fb.no_anon=False;h2.tap('خلصت، افحصها');h2.wait(1500)
        ok(f'{W} بعد تشغيله ينعدّ ويختفي الشرح',h2.js("!!(S.json('dv',null)||{}).made") and 'Anonymous' not in h2.text(),h2.text())
        ok(f'{W} بدون أخطاء (مجهول)',not [e for e in errs(h2) if '400' not in e and '401' not in e],errs(h2))
    b.close()
print(sum(R_),'/',len(R_))
