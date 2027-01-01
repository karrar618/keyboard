# فحص قواعد قاعدة البيانات الحقيقية: وش المسموح ووش الممنوع
import sys;sys.path.insert(0,'t')
from fbx import *
assert ready(),'emulator'
TS={'.sv':'timestamp'};bad=[];n=0
def t(name,yes,m,p,b=None,tok=None,q=''):
    global n;n+=1;s,r=db(m,p,b,tok,q);ok=s==200
    if ok!=yes:bad.append(name);print('✗',name,s,str(r)[:160])
    return r
O,ot=up('own@x.com',ok=True);V,vt=up('ver@x.com',ok=True);Q,qt=up('quick@swifttype-bd50e.firebaseapp.com');B,bt=up('bad@x.com',ok=True)
db('PUT','/owner',O)
t('زائر ما يقرأ',False,'GET','/g',None,'x');t('يقرأ رقم المالك',True,'GET','/owner',tok=vt);t('ما يغير المالك',False,'PUT','/owner',V,vt)
# الأسماء
t('حجز اسم',True,'PUT','/n/ver_1',V,vt);t('اسم مأخوذ',False,'PUT','/n/ver_1',Q,qt);t('اسم محجوز',False,'PUT','/n/khayal2',Q,qt);t('المالك يحجزه',True,'PUT','/n/khayal',O,ot);t('اسم غلط',False,'PUT','/n/Ab',Q,qt);t('حجز سريع',True,'PUT','/n/quick_1',Q,qt);t('حجز المحظور',True,'PUT','/n/bad_1',B,bt)
t('الاسم متاح؟',True,'GET','/n/nobody',tok=qt)
for u,k,x in ((V,vt,'ver_1'),(Q,qt,'quick_1'),(B,bt,'bad_1'),(O,ot,'khayal')):t('الملف '+x,True,'PUT','/p/'+u,{'u':x,'n':x,'a':''},k)
t('ما يشوف ملف غيره',False,'GET','/p/'+V,tok=qt);t('المالك يشوف الملفات',True,'GET','/p/'+V,tok=ot);t('ما يكتب ملف غيره',False,'PUT','/p/'+V,{'u':'ver_1','n':'x','a':''},qt);t('حذف القديم',True,'DELETE','/n/quick_1',tok=qt);t('حجز ثاني',True,'PUT','/n/quick_1',Q,qt)
t('إعدادات',True,'GET','/cfg',tok=qt);t('ما يغير الإعدادات',False,'PUT','/cfg/lock',True,vt)
# الصفحة العامة
U=lambda x,**k:{'u':x,'n':x,'a':'','b':'','c':'','f':'','nc':'','v':TS,'j':TS,'k':False,**k}
t('كلام قبل الصفحة',False,'PATCH','/',{'g/m0':{'u':V,'n':'ver_1','x':'هلا','t':TS,'v':1},'gl/'+V:TS},vt)
t('الصفحة العامة',True,'PATCH','/u/'+V,U('ver_1',k=True),vt);t('سريع يدّعي التأكيد',False,'PATCH','/u/'+Q,U('quick_1',k=True),qt);t('صفحة سريعة',True,'PATCH','/u/'+Q,U('quick_1'),qt);t('ينتحل اسم',False,'PATCH','/u/'+Q,{'u':'ver_1','v':TS},qt);t('ينتحل خيال',False,'PATCH','/u/'+Q,{'n':'خيال','v':TS},qt);t('ينتحل المالك',False,'PATCH','/u/'+Q,{'n':'المالك الرسمي','v':TS},qt);t('اسم فيه خيال عادي',True,'PATCH','/u/'+Q,{'n':'خيالي','v':TS},qt);t('يرجع اسمه',True,'PATCH','/u/'+Q,{'n':'quick_1','v':TS},qt)
t('وقت مزور',False,'PATCH','/u/'+Q,{'b':'x','v':5},qt);t('نبذة برابط',False,'PATCH','/u/'+Q,{'b':'ادخل https://x.y','v':TS},qt);t('نبذة',True,'PATCH','/u/'+Q,{'b':'ألعب ببجي','v':TS},qt);t('إطار بدون شراء',False,'PATCH','/u/'+Q,{'f':'galaxy','v':TS},qt);t('إطار المؤسس',False,'PATCH','/u/'+Q,{'f':'owner','v':TS},qt);t('صفحة المالك بإطاره',True,'PATCH','/u/'+O,U('khayal',n='خيال',f='owner',k=True),ot);t('الكل يشوف الصفحة',True,'GET','/u/'+V,tok=qt);t('ما تنسحب كل الصفحات',False,'GET','/u',tok=qt);t('تغيير تاريخ الدخول',False,'PATCH','/u/'+V,{'j':TS,'v':TS},vt);t('صورة كبيرة',False,'PATCH','/u/'+V,{'a':'data:image/jpeg;base64,'+'A'*17000,'v':TS},vt);t('صورة',True,'PATCH','/u/'+V,{'a':'data:image/jpeg;base64,'+'A'*9000,'v':TS},vt)
# الشات العام
M=lambda u,nm,x='هلا بالكل',**k:{'u':u,'n':nm,'x':x,'t':TS,'v':1700000000000,**k}
say=lambda k,u,nm,x='هلا بالكل',**e:{'g/'+k:M(u,nm,x,**e),'gl/'+u:TS}
t('رسالة',True,'PATCH','/',say('m1',V,'ver_1'),vt);t('سريعة جداً',False,'PATCH','/',say('m2',V,'ver_1'),vt);t('بدون عداد',False,'PUT','/g/m3',M(V,'ver_1'),vt);time.sleep(1.7);t('بعد ثانيتين',True,'PATCH','/',say('m4',V,'ver_1',r='m1',rn='ver_1',rx='هلا'),vt)
t('ينتحل شخص',False,'PATCH','/',say('m5',V,'ver_1'),qt);t('اسم غير اسمه',False,'PATCH','/',say('m6',Q,'خيال'),qt);t('رابط',False,'PATCH','/',say('m7',Q,'quick_1','شوف www.scam.com'),qt);t('طويلة',False,'PATCH','/',say('m8',Q,'quick_1','ا'*501),qt);t('سريع يتكلم',True,'PATCH','/',say('m9',Q,'quick_1','بدون إيميل'),qt);t('يعدل رسالته',False,'PATCH','/g/m9',{'x':'غيرت'},qt)
t('قراءة مرتبة',True,'GET','/g',tok=qt,q='&orderBy=%22t%22&limitToLast=60');t('أقدم',True,'GET','/g',tok=qt,q='&orderBy=%22t%22&endAt=99999999999999&limitToLast=40')
t('تفاعل',True,'PUT','/g/m1/h/'+Q,'❤️',qt);t('تفاعل غيره',False,'PUT','/g/m1/h/'+V,'❤️',qt);t('تفاعل كلام',False,'PUT','/g/m1/h/'+Q,'سب',qt);t('تفاعل على ممسوحة',False,'PUT','/g/zz/h/'+Q,'😂',qt);t('شيل التفاعل',True,'DELETE','/g/m1/h/'+Q,tok=qt)
t('يحذف رسالة غيره',False,'DELETE','/g/m1',tok=qt);t('يحذف رسالته',True,'DELETE','/g/m9',tok=qt);t('المالك يحذف',True,'DELETE','/g/m4',tok=ot)
t('المالك يتكلم بدون قيود',True,'PATCH','/',say('o1',O,'خيال','https://karrar618.github.io'),ot)
# حظر وقفل
t('حظر',True,'PUT','/b/'+B,'bad_1',ot);t('المحظور يعرف',True,'GET','/b/'+B,tok=bt);t('غيره ما يعرف',False,'GET','/b/'+B,tok=qt);t('صفحة المحظور',False,'PATCH','/u/'+B,U('bad_1'),bt);t('فك',True,'DELETE','/b/'+B,tok=ot);t('صفحته بعد الفك',True,'PATCH','/u/'+B,U('bad_1'),bt);t('حظر ثاني',True,'PUT','/b/'+B,True,ot);t('المحظور ما يتكلم',False,'PATCH','/',say('b1',B,'bad_1'),bt);t('المحظور ما يراسل',False,'PATCH','/',{'m/'+B+'/k1':{'f':'u','x':'x','t':TS},'i/'+B+'/l':'x','i/'+B+'/lf':'u','i/'+B+'/t':TS},bt);t('المحظور ما يتفاعل',False,'PUT','/g/m1/h/'+B,'🔥',bt)
time.sleep(1.7);t('قفل',True,'PUT','/cfg/lock',True,ot);t('الشات مقفول',False,'PATCH','/',say('l1',Q,'quick_1'),qt);t('المالك يتكلم والشات مقفول',True,'PATCH','/',say('l2',O,'خيال'),ot);t('فتح',True,'DELETE','/cfg/lock',tok=ot);t('المؤكدين بس',True,'PUT','/cfg/strict',True,ot);t('السريع ممنوع',False,'PATCH','/',say('s1',Q,'quick_1'),qt);t('المؤكد مسموح',True,'PATCH','/',say('s2',V,'ver_1'),vt)
I=lambda u,k='k1',f='u':{f'm/{u}/{k}':{'f':f,'x':'عندي مشكلة','t':TS},f'i/{u}/l':'عندي مشكلة',f'i/{u}/lf':f,f'i/{u}/t':TS,f'i/{u}/s{f}':TS,**({f'i/{u}/v':'SwiftType 3.0',f'i/{u}/s':0} if f=='u' else {})}
t('السريع ما يراسل بالصارم',False,'PATCH','/',I(Q),qt);t('شيل الصارم',True,'DELETE','/cfg/strict',tok=ot);t('السريع يراسل المطوّر',True,'PATCH','/',I(Q),qt);t('المؤكد يراسل',True,'PATCH','/',I(V),vt);t('ينتحل رد المالك',False,'PATCH','/',I(V,'k2','o'),vt);t('المالك يرد',True,'PATCH','/',I(V,'k3','o'),ot);t('يقرأ محادثته',True,'GET','/m/'+V,tok=vt,q='&orderBy=%22%24key%22&limitToLast=150');t('ما يقرأ غيرها',False,'GET','/m/'+V,tok=qt);t('شافها',True,'PATCH','/i/'+V,{'su':TS},vt);t('قلب على رد المالك',True,'PUT','/m/'+V+'/k3/h',1,vt);t('صندوق المالك',True,'GET','/i',tok=ot,q='&orderBy=%22t%22&limitToLast=200');t('ما يقرأ الصندوق',False,'GET','/i',tok=vt);t('المالك يعلّم محلولة',True,'PATCH','/i/'+V,{'s':1},ot);t('حذف المحادثة',True,'PATCH','/',{'m/'+V:None,'i/'+V:None},ot)
# صور وفيديو المراسلة
IMG='data:image/jpeg;base64,'+'A'*3000;VID='data:video/mp4;base64,'+'A'*3000;day=int(time.time()//86400)
def MD(u,k,n=1,f='u',kind='i',data=IMG,d=day,mc=None):
    b={f'm/{u}/{k}':{'f':f,'x':'📷','t':TS,'k':kind,'r':1.5,'s':1200},f'mm/{u}/{k}':data,f'i/{u}/l':'📷',f'i/{u}/lf':f,f'i/{u}/t':TS,f'i/{u}/s{f}':TS}
    if f=='u':
        b.update({f'i/{u}/v':'SwiftType 3.1',f'i/{u}/s':0})
        if mc is not False:b[f'mc/{u}']={'d':d,'n':n,'t':TS,'id':mc or k}
    return b
t('صورة للمطوّر',True,'PATCH','/',MD(V,'p1'),vt);t('صورة ثانية',True,'PATCH','/',MD(V,'p2',2),vt)
s,_=db('PATCH','/',MD(V,'p3',3),vt,'&print=silent');n+=1
if s!=204:bad.append('صورة بدون رد');print('✗ صورة بدون رد',s)
t('العداد ما يوقف',False,'PATCH','/',MD(V,'p4',3),vt);t('العداد ما يرجع',False,'PATCH','/',MD(V,'p4',1),vt);t('ما يرجع يوم',False,'PATCH','/',MD(V,'p4',1,d=day-1),vt);t('ما يقفز لبكرة',False,'PATCH','/',MD(V,'p4',1,d=day+2),vt)
t('بدون عداد',False,'PATCH','/',MD(V,'p4',4,mc=False),vt);t('عداد لملف ثاني',False,'PATCH','/',MD(V,'p4',4,mc='p5'),vt)
t('المستخدم ما يرسل فيديو',False,'PATCH','/',MD(V,'p4',4,kind='v',data=VID),vt);t('ولا يخبيه كصورة',False,'PATCH','/',MD(V,'p4',4,data=VID),vt)
t('صورة كبيرة',False,'PATCH','/',MD(V,'p4',4,data=IMG+'A'*400000),vt);t('ما يغير صورة موجودة',False,'PUT','/mm/'+V+'/p1',IMG,vt);t('ملف بدون عداد',False,'PUT','/mm/'+V+'/p8',IMG,vt)
t('ما يكتب لغيره',False,'PATCH','/',MD(V,'p4',4),qt);t('المحظور ما يرسل',False,'PATCH','/',MD(B,'p1'),bt);t('السريع يرسل',True,'PATCH','/',MD(Q,'q1'),qt)
t('صاحبها يشوفها',True,'GET',f'/mm/{V}/p1',tok=vt);t('المطوّر يشوفها',True,'GET',f'/mm/{V}/p1',tok=ot);t('غيره ما يشوفها',False,'GET',f'/mm/{V}/p1',tok=qt);t('ولا القائمة',False,'GET','/mm',tok=vt);t('المطوّر يفحص القواعد',True,'GET',f'/mm/{O}',tok=ot,q='&shallow=true')
t('فيديو المطوّر',True,'PATCH','/',MD(V,'o1',f='o',kind='v',data=VID),ot);t('صورة المطوّر',True,'PATCH','/',MD(V,'o2',f='o'),ot);t('فيديو كبير',False,'PATCH','/',MD(V,'o3',f='o',kind='v',data=VID+'A'*7500000),ot)
t('ينتحل رد بفيديو',False,'PATCH','/',MD(V,'o4',f='o',kind='v',data=VID),vt);t('يقرأ فيديو المطوّر',True,'GET',f'/mm/{V}/o1',tok=vt)
t('ما يمسح العداد',False,'DELETE',f'/mc/{V}',tok=vt);t('ولا يصفره',False,'PUT',f'/mc/{V}',{'d':day,'n':1,'t':TS,'id':'z'},vt)
db('PUT','/mc/'+V,{'d':day,'n':20,'t':1,'id':'z'});t('حد اليوم',False,'PATCH','/',MD(V,'p6',21),vt)
db('PUT','/mc/'+V,{'d':day-1,'n':20,'t':1,'id':'z'});t('يوم جديد',True,'PATCH','/',MD(V,'p6',1),vt)
t('ما يمسح صور غيره',False,'DELETE',f'/mm/{V}',tok=qt);t('يمسح صوره',True,'DELETE',f'/mm/{V}',tok=vt);t('المطوّر يمسح صور غيره',True,'DELETE',f'/mm/{Q}',tok=ot)
# النسخة القديمة 2.9 تبقى تشتغل
t('إرسال النسخة القديمة',True,'PATCH','/',{f'm/{V}/old1':{'f':'u','x':'من 2.9','t':int(time.time()*1000)},f'i/{V}/l':'من 2.9',f'i/{V}/lf':'u',f'i/{V}/t':int(time.time()*1000),f'i/{V}/su':int(time.time()*1000),f'i/{V}/v':'SwiftType 2.9',f'i/{V}/s':0},vt)
# بلاغات وتثبيت وحضور
R={'u':V,'n':'ver_1','x':'كلام','t':TS};t('بلاغ',True,'PUT',f'/r/m1/{Q}',R,qt);t('بلاغ باسم غيره',False,'PUT',f'/r/m1/{V}',R,qt);t('ما يقرأ البلاغات',False,'GET','/r',tok=qt);t('المالك يقرأها',True,'GET','/r',tok=ot);t('المالك يعدّها',True,'GET','/r',tok=ot,q='&shallow=true');t('حذف مع البلاغ',True,'PATCH','/',{'g/m1':None,'r/m1':None},ot)
t('تثبيت',True,'PUT','/gp',{'x':'أهلاً','n':'خيال','t':TS},ot);t('غيره ما يثبت',False,'PUT','/gp',{'x':'x'},vt);t('حضور',True,'PUT','/o/'+Q,TS,qt);t('حضور مزور',False,'PUT','/o/'+Q,5,qt);r=t('الموجودين',True,'GET','/o',tok=qt,q='&orderBy=%22%24value%22&startAt=1000');assert Q in (r or {}),r
# المتصدرين
t('سرعة',True,'PUT','/s/'+Q,{'w':61,'t':TS},qt);t('سرعة خيالية',False,'PUT','/s/'+Q,{'w':900,'t':TS},qt);t('سرعة غيره',False,'PUT','/s/'+V,{'w':50,'t':TS},qt);t('الترتيب',True,'GET','/s',tok=qt,q='&orderBy=%22w%22&limitToLast=30')
# النقاط والمتجر
J=int(time.time()//86400);E=lambda **k:{'t':{},'o':{},'p':0,'j':J,**k}
t('نقاط',True,'PUT','/e/'+Q,E(t={'on':True,'acc':True,'w1':True},p=60),qt);t('شراء',True,'PUT','/e/'+Q,E(t={'on':True,'acc':True,'w1':True},p=60,o={'neon':True}),qt);t('يلبسه',True,'PATCH','/u/'+Q,{'f':'neon','v':TS},qt);t('أكثر من رصيده',False,'PUT','/e/'+Q,E(t={'on':True,'acc':True,'w1':True},p=60,o={'neon':True,'ice':True}),qt);t('مهمة مخترعة',False,'PUT','/e/'+Q,E(t={'zzz':True},p=60),qt);t('نقاط خيالية',False,'PUT','/e/'+Q,E(p=99999),qt);t('غش باليوم',False,'PUT','/e/'+Q,E(p=100,j=J-400),qt);t('غش بيوم جديد',False,'PUT','/e/'+V,E(p=100,j=J-400),vt);t('نقاط غيره',False,'GET','/e/'+Q,tok=vt);t('يكتب نقاط غيره',False,'PUT','/e/'+Q,E(),vt);t('خلع',True,'PATCH','/u/'+Q,{'f':'','v':TS},qt);t('لون اسم بدون شراء',False,'PATCH','/u/'+Q,{'nc':'rgb','v':TS},qt);t('غلاف مجاني',True,'PATCH','/u/'+Q,{'c':'dawn','v':TS},qt);t('غلاف بدون شراء',False,'PATCH','/u/'+Q,{'c':'gold','v':TS},qt)
t('نقاط بدون مهام',True,'PUT','/e/'+B,{'p':10,'j':J},bt)
# أرقام صفحتي (3.1)
N=lambda **k:{'n':1234,'w':57,'t':TS,**k}
t('أرقامي',True,'PUT','/q/'+Q,N(),qt);t('أرقام غيري',False,'PUT','/q/'+V,N(),qt);t('سرعة خيالية بالأرقام',False,'PUT','/q/'+Q,N(w=900),qt);t('رقم سالب',False,'PUT','/q/'+Q,N(n=-1),qt);t('وقت مزور بالأرقام',False,'PUT','/q/'+Q,N(t=5),qt)
t('حقل زيادة',False,'PUT','/q/'+Q,N(x='كلام'),qt);X,xt=up('nopage@x.com',ok=True);t('بدون صفحة عامة',False,'PUT','/q/'+X,N(),xt);t('غيري يقرأها',True,'GET','/q/'+Q,tok=vt);t('زائر ما يقرأ الأرقام',False,'GET','/q/'+Q,None,'x')
# عدّ المستخدمين (3.1): الجوال المجهول ينعدّ بس، وما يقدر يسوي حساب ولا يكتب شي ثاني
s,r=req('POST',A+'accounts:signUp?key=x',{'returnSecureToken':True});assert s==200,(s,r);G,gt=r['localId'],r['idToken']
D_=lambda **k:{'c':TS,'s':TS,'v':'3.1',**k}
t('المجهول ينعدّ',True,'PUT','/d/'+G,D_(),gt);time.sleep(0.05);t('يجدد وجوده',True,'PATCH','/d/'+G,{'s':TS,'v':'3.1'},gt);t('يغير تاريخ أول مرة',False,'PATCH','/d/'+G,{'c':TS,'s':TS},gt);t('وقت وجود مزور',False,'PATCH','/d/'+G,{'s':5},gt);t('حقل زيادة بالعدّ',False,'PATCH','/d/'+G,{'s':TS,'x':'كلام'},gt);t('يكتب عدّ غيره',False,'PUT','/d/other1',D_(),gt)
t('المستخدم العادي ينعدّ',True,'PUT','/d/'+V,D_(),vt)
t('المجهول ما يقرأ العدد',False,'GET','/d',tok=gt,q='&shallow=true');t('المستخدم ما يقرأ العدد',False,'GET','/d',tok=vt,q='&shallow=true');t('المجهول ما يقرأ جهاز غيره',False,'GET','/d/'+V,tok=gt)
t('المالك يعدّهم',True,'GET','/d',tok=ot,q='&shallow=true');r=t('المالك يشوف المتصلين',True,'GET','/d',tok=ot,q='&orderBy=%22s%22&startAt=1000');assert G in (r or {}) and V in r,r
time.sleep(1.7)
t('المجهول ما يحجز اسم',False,'PUT','/n/anon_1',G,gt);t('المجهول ما يسوي صفحة',False,'PATCH','/u/'+G,U('anon_1'),gt);t('المجهول ما يسوي ملف',False,'PUT','/p/'+G,{'u':'anon_1','n':'x','a':''},gt);t('المجهول ما يتكلم',False,'PATCH','/',say('an1',G,'anon_1'),gt);t('المجهول ما يحط حضور',False,'PUT','/o/'+G,TS,gt);t('المجهول ما يراسل المطوّر',False,'PATCH','/',I(G),gt);t('المجهول ما ياخذ نقاط',False,'PUT','/e/'+G,E(),gt);t('المجهول ما يبلّغ',False,'PUT','/r/s2/'+G,R,gt)
t('حذف عدّي',True,'DELETE','/d/'+G,tok=gt)
# المتابعة
F=lambda a,b,v=TS:{f'fw/{a}/{b}':v,f'fr/{b}/{a}':v}
t('متابعة',True,'PATCH','/',F(V,Q),vt);t('متابعة المطوّر',True,'PATCH','/',F(V,O),vt);t('المطوّر يتابع',True,'PATCH','/',F(O,V),ot)
t('متابعة بدون المرآة',False,'PUT',f'/fw/{Q}/{V}',TS,qt);t('مرآة بدون المتابعة',False,'PUT',f'/fr/{V}/{Q}',TS,qt);t('متابعة باسم غيره',False,'PATCH','/',F(Q,V),vt);t('تتابع نفسك',False,'PATCH','/',F(V,V),vt)
t('تتابع حساب بدون صفحة',False,'PATCH','/',F(V,X),vt);t('بدون صفحة ما يتابع',False,'PATCH','/',F(X,V),xt);t('وقت مزور بالمتابعة',False,'PATCH','/',F(Q,V,5),qt);t('المحظور ما يتابع',False,'PATCH','/',F(B,V),bt);t('المجهول ما يتابع',False,'PATCH','/',F(G,V),gt)
r=t('يشوف متابعين غيره',True,'GET',f'/fr/{Q}',tok=vt,q='&shallow=true');assert V in (r or {}),r;r=t('يشوف منو يتابع غيره',True,'GET',f'/fw/{V}',tok=qt,q='&shallow=true');assert Q in (r or {}) and O in r,r
t('ما تنسحب كل المتابعات',False,'GET','/fr',tok=qt);t('يشيل طرف واحد بس',False,'DELETE',f'/fw/{V}/{Q}',tok=vt);t('غريب ما يشيلها',False,'PATCH','/',F(V,Q,None),xt)
t('المتابَع يشيل متابعه',True,'PATCH','/',F(V,Q,None),qt);t('إلغاء المتابعة',True,'PATCH','/',F(V,O,None),vt);t('إلغاء متابعة المطوّر',True,'PATCH','/',F(O,V,None),ot)
# حذف الحساب
t('حذف ملفاته',True,'DELETE','/mm/'+Q,tok=qt)
for p in ('/q/','/m/','/i/','/u/','/e/','/s/','/o/','/gl/'):t('حذف '+p,p!='/gl/' or True,'DELETE',p+Q,tok=qt) if p!='/gl/' else None
t('حذف الاسم',True,'DELETE','/n/quick_1',tok=qt);t('حذف الملف',True,'DELETE','/p/'+Q,tok=qt)
print('قواعد:',n,'فشل',len(bad))
sys.exit(1 if bad else 0)
