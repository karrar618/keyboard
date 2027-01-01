# ترتيب أسطر الألعاب: كل سطر ينقلب لحاله، ويقرأ من فوق لتحت
import sys,os,unicodedata,json,re
sys.path.insert(0,os.path.dirname(__file__))
from kbt import *
R_=[]
def ok(name,c,extra=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+name+('' if c else '  '+str(extra)[:600]))
def J(p,e):return p.evaluate(e)
S='يصير ينقرا من فوق لا تحت يا ريت تعدلها وتخلي الكلام اذا صار اكثر من سطر يصير ينقرا من فوق لا تحت وحياتي تطبيقك اسطوري اقلك خيال انت عمري'
LAT=re.compile(r"[A-Za-z0-9]+(?:[ .,:/_@'-][A-Za-z0-9]+)*")
def back(line):  # يرجع السطر المقلوب لأصله: عكس الحروف ثم NFKC
    out=[];
    for ch in line:
        if unicodedata.combining(ch) and out:out[-1]+=ch
        else:out.append(ch)
    return LAT.sub(lambda m:m.group(0)[::-1],unicodedata.normalize('NFKC',''.join(reversed(out))))
vlen=lambda s:len([c for c in s if not unicodedata.category(c).startswith('M')])
GAME='''([s,W,keep])=>{const o=[];for(const p of keep?s.split(/[\\n\\u2028]/):[s.replace(/[\\n\\u2028]/g,'')]){let c='';for(const t of p.match(/^\\s+|\\S+\\s*/g)||['']){if(c&&wid((c+t).trimEnd())>W){o.push(c);c=t}else c+=t}o.push(c)}return o}'''
def read(lines):return ' '.join(x for x in (back(l.strip()).strip() for l in lines) if x)
TEXTS=['هلو شلونك اخبارك احبك هواي انت اعز صديق عندي يا خيال واحبك موت موت موت',
 'خيال بدي اقلك شي انك انسان حلو وجميل والصراحه ترا احبك موت 1+1=2 يعني Blox frut',
 'اقلك خيال انت عمري وحياتي وتطبيقك اسطوري وجبار بس الشي تلي مو حلو بيه انو الكلام اذا صار اكثر من سطر يصير ينقرا من تحت',
 'يصير ينقرا من فوق لا تحت يا ريت تعدلها وتخلي الكلام اذا صار اكثر من سطر يصير ينقرا من فوق لا تحت',
 'صباح الخير يا جماعة مستشفيات واستثمارات ومشتقاتها بالتأكيد سيستمر شششششش صصصص ضضض']
def game(p,text,n,keep):
    J(p,f"buf={json.dumps(text)};show()");sent=J(p,'IME.t');u=J(p,'unit().u');bad=[]
    for extra in (0,1,2,3,4,5,6):
        L=p.evaluate(GAME,[sent,(n+extra)*u+.01,keep]);got=read(L)
        if got!=' '.join(text.split()) or (keep and any(not back(x.strip()).strip() for x in L)):bad.append((extra,got,L));break
    return bad
with sync_playwright() as pw:
    b=pw.chromium.launch();p=page(b,390,420);open_kb(p,{'ob':'x','ui':'ar'},game=1,pkg='com.game')
    for i,x in enumerate(TEXTS):
        for n in (14,18,22,28,34):
            J(p,f"localStorage.setItem('wrapN','{n}');redraw()")
            a=game(p,x,n,False);b_=game(p,x,n,True)
            if a or b_:ok(f'لعبة تمسح الفاصل: نص {i} طول {n}',not a,a[:1]);ok(f'لعبة تحترم الفاصل: نص {i} طول {n}',not b_,b_[:1])
    ok('كل النصوص بكل الأطوال تنقرا مرتبة (بالفاصل وبدونه)',all(R_) if R_ else True)
    J(p,"localStorage.removeItem('wrapN');redraw()")
    J(p,f"buf={json.dumps(S)};show()");t=J(p,'IME.t');L=t.split('\n')
    ok('انقسم لأسطر',len(L)>=5,L)
    U=J(p,'unit().u');W=lambda x:J(p,f'wid({json.dumps(x.strip())})')
    ok('كل سطر بعرض أقل من 22 حرف',all(W(x)<=22*U+.5 for x in L),[W(x)/U for x in L])
    got=' '.join(back(x).strip() for x in L)
    ok('من فوق لتحت يطلع الكلام مرتب',got==S,got)
    ok('السطر الأول هو أول الكلام',back(L[0]).strip().startswith('يصير ينقرا'),back(L[0]))
    # طول السطر يتغير
    J(p,"localStorage.setItem('wrapN','30');redraw();show()");L2=J(p,'IME.t').split('\n')
    ok('طول 30 يعطي أسطر أقل',len(L2)<len(L) and all(W(x)<=30*U+.5 for x in L2),[W(x)/U for x in L2])
    J(p,"localStorage.setItem('wrapN','22');localStorage.setItem('brk','u');redraw();show()")
    t=J(p,'IME.t');ok('الطريقة الثانية تستعمل U+2028','\u2028' in t and '\n' not in t,repr(t[:60]))
    J(p,"localStorage.setItem('wrap','0');localStorage.setItem('brk','n');redraw();show()")
    t=J(p,'IME.t');ok('طافي = سطر واحد مثل قبل','\n' not in t and '\u2028' not in t and back(t).strip()==S,back(t))
    J(p,"localStorage.removeItem('wrap');redraw();show()")
    # ===== خانة السطر الجديد فيها يرسل الرسالة =====
    O=lambda sg='a',pkg='com.guest',x='':J(p,"IME.t='';IME.c=0;IME.a=IME.b=-1;OPEN({game:1,pkg:'%s',one:1,sg:'%s'%s})"%(pkg,sg,x))
    J(p,"localStorage.setItem('brk','n')");O();p.wait_for_timeout(80)
    for x in TEXTS:
        bad=game(p,x,22,True);s=J(p,'IME.t')
        if bad or '\n' in s or '\u2028' in s:ok('شات اللعبة',False,bad[:1] or repr(s))
        J(p,"setWide(true)")
        for n in (40,58,62):
            J(p,"localStorage.setItem('wn',JSON.stringify({'com.guest':%d}))"%n);bad=game(p,x,n,True);s=J(p,'IME.t')
            if bad or '\n' in s or '\u2028' in s:ok(f'خانة عريضة {n}',False,bad[:1] or repr(s))
        J(p,"localStorage.removeItem('wn');setWide(false)")
    ok('كل النصوص: الشات والخانة العريضة مرتبين وبدون سطر جديد',all(R_))
    J(p,"localStorage.removeItem('wide')")
    # من صور خيال: الشات يكفي 26 إلى 31 حرف، وصفحة اللاعب 61 إلى 63
    C='اص ولا ماسمع حسك لا تغلط على بنتي الصغيره لك';G='شهل تطبيق المعاق كيبورد كلب عطلان شنو سالفته يهو ليش هيج ولك شبيك'
    fits=lambda x,Ws:all(read(p.evaluate(GAME,[J(p,'IME.t'),w*J(p,'unit().u'),True]))==x for w in Ws)
    put=lambda x:(J(p,"buf=%s;show()"%json.dumps(x)),p.wait_for_timeout(60))
    seg=lambda:J(p,"[...document.querySelectorAll('#bar .seg2 button')].map(b=>b.textContent+(b.classList.contains('on')?'*':'')).join('|')")
    def tapb(n):
        fit(p);r=J(p,"(()=>{const r=document.querySelectorAll('#bar .seg2 button')[%d].getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()"%n);p.mouse.click(*r);p.wait_for_timeout(80)
    O();put('هلا');ok('كلام قصير: ما يطلع الزر',seg()=='',seg());put(C);ok('رسالة الشات من فوق لتحت',fits(C,(25.5,26,27,28)),J(p,'IME.t'));ok('والزر على «شات»',seg()=='شات*|خانة عريضة',seg());fit(p);p.screenshot(path=R+'/try/seg.png')
    M='ريماس بعدين بشوف اذا في طريقه للايفون يمكن اشوف اذا اقدر اسوي موقع للايفون ولا شي'
    O('m');put(M);ok('رسالة ريماس بعرض الشات الحقيقي',fits(M,(25.5,26,26.8)),J(p,'IME.t'))
    O();put(G);tapb(1);ok('ضغطة «خانة عريضة» ترتبها',fits(G,(61,62,63)) and seg()=='شات|خانة عريضة*',(J(p,'IME.t'),seg()))
    O();ok('يتذكرها لنفس الخانة',J(p,'wide')==True);O('b');ok('والشات ببصمة ثانية يبقى شات',J(p,'wide')==False);put(C);ok('ومرتب',fits(C,(26,28)))
    O('z','com.same');put(G);tapb(1);O('z','com.same');put(C);tapb(0);O('z','com.same');ok('نفس البصمة للاثنين: يبدأ دايماً بالشات',J(p,'wide')==False);put(G);tapb(1);ok('ويتحول بضغطة',fits(G,(61,63)));O('z','com.same');ok('ويرجع للشات لحاله',J(p,'wide')==False)
    O('z','com.same');put(G);tapb(1);J(p,"OPEN({game:1,pkg:'com.same',one:1,sg:'z',re:1})");ok('إعادة تشغيل الخانة وهو يكتب ما تغيّر اختياره',J(p,'wide')==True)
    O('q','com.q');put(G);J(p,"open_('lines')");ok('طول السطر بالشات 22',J(p,"document.querySelector('#panel input[type=range]').value")=='22');J(p,"open_('');setWide(true);open_('lines')");ok('وبالعريضة 58',J(p,"document.querySelector('#panel input[type=range]').value")=='58');J(p,"open_('');setWide(false)")
    OP="IME.t='';IME.c=0;IME.a=IME.b=-1;OPEN({game:1,pkg:'%s'});buf="+json.dumps(S)+";show()"
    J(p,OP%'com.multi');p.wait_for_timeout(60);ok('خانة أسطر: يبقى الفاصل بدون زر','\n' in J(p,'IME.t') and seg()=='')
    J(p,"onHide();"+OP%'com.multi');p.wait_for_timeout(60);ok('لعبة أرسلت مع السطر الجديد: يتعلمها','\n' not in J(p,'IME.t') and J(p,"S.json('nobr',{})['com.multi']")==1,repr(J(p,'IME.t')))
    J(p,OP%'com.slow');p.wait_for_timeout(1000);J(p,"onHide()");ok('تسكير عادي بعد وقت: ما يتعلم شي',not J(p,"S.json('nobr',{})['com.slow']"))
    J(p,"localStorage.setItem('brk','s');"+OP%'com.slow');ok('«بدون سطر جديد» باليد','\n' not in J(p,'IME.t'))
    J(p,"localStorage.setItem('brk','n');localStorage.removeItem('nobr');"+OP%'com.game');p.wait_for_timeout(60)
    # لعبة تشيل فاصل السطر: ما نخرب الكلام ولا نكرره
    J(p,"IME.t=IME.t.replace(/\\n/g,'');IME.c=IME.t.length;IME.a=IME.b=-1;onRestart(IME.t)")
    J(p,"IME.calls=[]");tap(p,'م');p.wait_for_timeout(80)
    rc=[c for c in J(p,'IME.calls') if c[0]=='recompose']
    t=J(p,'IME.t')
    ok('اللعبة تشيل الفاصل: نمسح القديم كله ونكتب من جديد',rc and ' '.join(back(x).strip() for x in t.split('\n'))==S+'م',[rc[:1],t[:80]])
    # الإرسال
    tap(p,'send');p.wait_for_timeout(100)
    ok('الإرسال يرسل الأسطر مرتبة',J(p,'IME.sent')==t,J(p,'IME.sent'))
    # عربي مع إنجليزي وأرقام وأقواس
    M='عندي level 45 واريد ادخل clan قوي (بس لازم) يكون active كل يوم'
    J(p,f"buf={json.dumps(M)};show()");L=J(p,'IME.t').split('\n')
    flat=' | '.join(L)
    ok('الإنجليزي والأرقام ما تنقلب',all(w in flat for w in ['level','45','clan','active']),flat)
    ok('بدون أسطر فاضية أو مسافة بأول السطر، والفراغ بالآخر بس',all(x.strip() and x.lstrip()==x for x in L) and L[-1].rstrip()==L[-1],L)
    # كلام قصير ما ينقسم
    J(p,"buf='مرحبا كيف الحال';show()");ok('القصير سطر واحد','\n' not in J(p,'IME.t'),J(p,'IME.t'))
    # مسافة بالآخر تبقى
    J(p,"buf='مرحبا ';show()");ok('المسافة بالآخر ما تضيع',J(p,'IME.t').startswith(' '),repr(J(p,'IME.t')))
    # برا اللعبة ما يتغير شي
    J(p,"OPEN({game:0,pkg:'com.app'})");J(p,f"buf={json.dumps(S)};show()")
    ok('بالتطبيقات العادية بدون تقسيم','\n' not in J(p,'IME.t')+''.join(c[1] for c in J(p,'IME.calls') if c[0]=='commit'))
    # الإعدادات السريعة
    J(p,"OPEN({game:1,pkg:'com.game'})");p.wait_for_timeout(100)
    J(p,"(()=>{const b=[...document.querySelectorAll('#bar button')].find(b=>b.getAttribute('aria-label')==='الأدوات');if(b)b.click()})()");p.wait_for_timeout(150)
    p.mouse.click(*J(p,"(()=>{const r=document.querySelector('#bar button[aria-label=\"إعدادات سريعة\"]').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()"));p.wait_for_timeout(200)
    J(p,"[...document.querySelectorAll('#panel .li')].find(b=>b.textContent.includes('ضبط أسطر اللعبة')).click()");p.wait_for_timeout(150)
    txt=J(p,"document.getElementById('panel').textContent")
    ok('خيارات ترتيب الأسطر من الإعدادات السريعة',J(p,"panel==='lines'") and all(x in txt for x in ['رتّب الأسطر الطويلة','طول السطر','طريقة 1','طريقة 2']),txt)
    fit(p);p.screenshot(path='/tmp/tl/wrapset.png')
    J(p,"[...document.querySelectorAll('#bar button')].find(b=>b.getAttribute('aria-label')==='رجوع').click()");p.wait_for_timeout(150)
    ok('رجوع يرجع للإعدادات السريعة',J(p,"panel==='set'"),J(p,'panel'))
    ok('بدون أخطاء',not [e for e in p.errs if '404' not in e],p.errs)
    b.close()
print(sum(R_),'/',len(R_))
