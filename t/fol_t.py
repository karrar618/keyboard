# المتابعة: زر بصفحة أي شخص والمطوّر، وعدد المتابعين وقوائمهم
from apt import *
from seed import *
R_=[]
def ok(name,c,extra=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+name+('' if c else '  '+str(extra)[:600]))
def errs(a):return [e for e in a.errs if '404' not in e and '401' not in e]
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for W in (390,340):
        fb=FB();port=fbserve(fb);seed(fb);t=int(time.time()*1000)
        fb.db['u']['me1']={'u':'karrar_l','n':'Karrar','a':'','b':'','v':1,'j':1}
        fb.db['fw']={'a1':{'own1':t},'a2':{'own1':t},'a3':{'a1':t}};fb.db['fr']={'own1':{'a1':t,'a2':t},'a1':{'a3':t}}
        a=Phone(b,fb,port,w=W,ls={'acct':ACCT('me1',pub=1),'noteNo':'1','seenV':'3.1.1'});a.wait(3500)
        TOP="([...document.querySelectorAll('.fol')].at(-1)||document.createElement('div'))" # آخر صفحة مفتوحة
        nums=lambda p:p.js("[..."+TOP+".querySelectorAll('.n b')].map(x=>x.textContent)")
        btn_=lambda p:p.js("("+TOP+".querySelector('.btn')||{}).textContent||''")
        a.js("open_('user','a1')");a.wait(1200)
        ok(f'{W} صفحة شخص: العدد والزر',nums(a)==['1','1'] and btn_(a)=='متابعة',(nums(a),btn_(a)))
        a.js(TOP+".querySelector('.btn').click()");a.wait(1200)
        ok(f'{W} تابعه: ينكتب بالطرفين',fb.db['fw'].get('me1',{}).get('a1') and fb.db['fr']['a1'].get('me1')==fb.db['fw']['me1']['a1'],(fb.db['fw'],fb.db['fr']))
        ok(f'{W} العدد والزر يتغيرون',nums(a)==['2','1'] and btn_(a)=='تتابعه',(nums(a),btn_(a)));a.shot(f'fol_user{W}')
        a.js(TOP+".querySelector('.n').click()");a.wait(1200);t_=a.text()
        ok(f'{W} قائمة المتابعين بالأسماء','أبو علي' in t_ and 'Karrar' in t_,t_);a.shot(f'fol_list{W}')
        a.tap('يتابع');a.wait(500);t_=a.text();ok(f'{W} تبويب «يتابع»',a.js("document.querySelectorAll('.list .lb').length")==1 and 'خيال' in t_,t_)
        a.js("document.querySelector('.list .lb').click()");a.wait(900);ok(f'{W} الاسم يفتح صفحته',a.js("now().name")=='user' and a.js("now().arg")=='own1',a.js("[now().name,now().arg]"))
        a.js("goBack()");a.wait(300);a.js("goBack()");a.wait(600)
        a.js(TOP+".querySelector('.btn').click()");a.wait(1200)
        ok(f'{W} إلغاء المتابعة',nums(a)==['1','1'] and 'me1' not in fb.db['fw'] and 'me1' not in fb.db['fr']['a1'],(nums(a),fb.db['fw']))
        a.js("goBack()");a.js("open_('maker')");a.wait(1500)
        ok(f'{W} صفحة المطوّر: متابعة',nums(a)==['2','0'] and btn_(a)=='متابعة',(nums(a),btn_(a)))
        a.js(TOP+".querySelector('.btn').click()");a.wait(1200);ok(f'{W} تابع المطوّر',fb.db['fr']['own1'].get('me1') and nums(a)==['3','0'],(nums(a),fb.db['fr']));a.shot(f'fol_maker{W}')
        a.js("goBack()");a.js("go('me')");a.wait(1500)
        ok(f'{W} صفحتي: العدد بدون زر',nums(a)==['0','1'] and btn_(a)=='',(nums(a),btn_(a)));a.shot(f'fol_me{W}')
        a.js("open_('user','me1')");a.wait(1200);ok(f'{W} صفحتي العامة بدون زر متابعة',btn_(a)=='' and nums(a)==['0','1'],(nums(a),btn_(a)));a.js("goBack()")
        a.js("open_('privacy')");a.wait(300);ok(f'{W} الخصوصية تذكر المتابعة','يشوفهم باقي المستخدمين' in a.text());a.js("goBack()")
        ok(f'{W} بدون أخطاء',not errs(a),errs(a))
        # حذف الحساب يشيل المتابعات من الطرفين
        fb.db['fw'].setdefault('a2',{})['me1']=t;fb.db['fr']['me1']={'a2':t}
        a.js("A.remove().then(()=>window.__done=1)");a.wait(2500)
        left=json.dumps({'fw':fb.db.get('fw'),'fr':fb.db.get('fr')})
        ok(f'{W} حذف الحساب يشيل متابعاته',a.js("window.__done")==1 and 'me1' not in left and fb.db['fr']['own1'].get('a2'),left)
        # المالك يشوف متابعينه
        o=Phone(b,fb,port,w=W,ls={'acct':ACCT('own1',1,u='khayal',n='خيال',e='own@x.com',pv=['password']),'own':'own1','noteNo':'1','seenV':'3.1.1'});o.wait(3500)
        o.js("open_('maker')");o.wait(1500);ok(f'{W} المطوّر يشوف متابعينه بدون زر متابعة',nums(o)[0]=='2' and btn_(o)=='',(nums(o),btn_(o)))
        # قواعد قديمة: ما يطلع شي ولا خطأ
        fb.deny.update({'fw','fr'});g=Phone(b,fb,port,w=W,ls={'acct':ACCT('a5'),'noteNo':'1','seenV':'3.1.1'});g.wait(3000);g.js("open_('user','a1')");g.wait(1200)
        ok(f'{W} قواعد قديمة: السطر مخفي',g.js("!"+TOP+".children.length") and 'سارة' in g.text(),g.text()[:300])
        ok(f'{W} بدون أخطاء (قديمة)',not errs(g),errs(g))
        fb.deny.clear()
        # بدون حساب: زر المتابعة يفتح الدخول
        n=Phone(b,fb,port,w=W,ls={'noteNo':'1','seenV':'3.1.1'});n.wait(2500);n.js("open_('maker')");n.wait(800)
        n.js("document.querySelector('.fol .btn').click()");n.wait(600);ok(f'{W} بدون حساب: يفتح الدخول',n.js("now().name")=='auth',n.js("now().name"))
    b.close()
print(sum(R_),'/',len(R_))
