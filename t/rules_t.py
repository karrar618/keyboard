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
# حذف الحساب
for p in ('/m/','/i/','/u/','/e/','/s/','/o/','/gl/'):t('حذف '+p,p!='/gl/' or True,'DELETE',p+Q,tok=qt) if p!='/gl/' else None
t('حذف الاسم',True,'DELETE','/n/quick_1',tok=qt);t('حذف الملف',True,'DELETE','/p/'+Q,tok=qt)
print('قواعد:',n,'فشل',len(bad))
sys.exit(1 if bad else 0)
