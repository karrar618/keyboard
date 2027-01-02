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
t('ينتحل شخص',False,'PATCH','/',say('m5',V,'ver_1'),qt);t('اسم غير اسمه',False,'PATCH','/',say('m6',Q,'خيال'),qt);t('رابط بالشات صار مسموح',True,'PATCH','/',say('m7',Q,'quick_1','شوف www.test.net'),qt);time.sleep(1.7);t('طويلة',False,'PATCH','/',say('m8',Q,'quick_1','ا'*501),qt);t('سريع يتكلم',True,'PATCH','/',say('m9',Q,'quick_1','بدون إيميل'),qt);t('يعدل رسالته',False,'PATCH','/g/m9',{'x':'غيرت'},qt)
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
db('PUT','/mc/'+V,{'d':day,'n':40,'t':1,'id':'z'});t('حد اليوم',False,'PATCH','/',MD(V,'p6',41),vt)
db('PUT','/mc/'+V,{'d':day-1,'n':40,'t':1,'id':'z'});t('يوم جديد',True,'PATCH','/',MD(V,'p6',1),vt)
t('ما يمسح صور غيره',False,'DELETE',f'/mm/{V}',tok=qt);t('يمسح صوره',True,'DELETE',f'/mm/{V}',tok=vt);t('المطوّر يمسح صور غيره',True,'DELETE',f'/mm/{Q}',tok=ot)
# 3.2: رد على رسالة، وصوت، وحذف رسالة بالمراسلة
t('ميزات 3.2 تنقرا',True,'GET','/rv',tok=qt);t('ومحد يكتبها',False,'PUT','/rv',1,ot)
AD='data:audio/mp4;base64,'+'A'*3000
def RP(u,k,f='u',**e):
    b=I(u,k,f);b[f'm/{u}/{k}'].update({'q':'k1','qf':'u','qx':'عندي مشكلة',**e});return b
def AV(u,k,n,f='u',data=AD,d=7):
    b=MD(u,k,n,f,'a',data);b[f'm/{u}/{k}']={'f':f,'x':'🎤','t':TS,'k':'a','d':d};return b
t('الشخص يرد على رسالة',True,'PATCH','/',RP(V,'r1'),vt);t('المطوّر يرد على رسالة',True,'PATCH','/',RP(V,'r2','o'),ot);t('اقتباس طويل',False,'PATCH','/',RP(V,'r3',qx='ا'*81),vt);t('اقتباس من شخص ثالث',False,'PATCH','/',RP(V,'r3',qf='z'),vt)
db('PUT','/mc/'+V,{'d':day-1,'n':1,'t':1,'id':'z'})
t('صوت للمطوّر',True,'PATCH','/',AV(V,'a1',1),vt);t('صوت المطوّر',True,'PATCH','/',AV(V,'a2',0,'o'),ot);t('صوت بدون عداد',False,'PATCH','/',AV(V,'a3',1),vt);t('صوت كبير',False,'PATCH','/',AV(V,'a3',2,data=AD+'A'*420000),vt);t('مدة غلط',False,'PATCH','/',AV(V,'a3',2,d=900),vt);t('ملف غريب كصوت',False,'PATCH','/',AV(V,'a3',2,data='data:text/html;base64,AAAA'),vt)
t('يسمع صوت المطوّر',True,'GET',f'/mm/{V}/a2',tok=vt);t('غيره ما يسمعه',False,'GET',f'/mm/{V}/a2',tok=qt)
t('الشخص ما يحذف رسالة المطوّر',False,'DELETE',f'/m/{V}/r2',tok=vt);t('غيره ما يحذف',False,'DELETE',f'/m/{V}/r1',tok=qt)
t('المطوّر يحذف رسالة وصوتها',True,'PATCH','/',{f'm/{V}/a1':None,f'mm/{V}/a1':None,f'i/{V}/l':'x',f'i/{V}/lf':'o',f'i/{V}/t':1700000000000},ot)
if db('GET',f'/mm/{V}/a1',tok=ot)[1] is not None:bad.append('الصوت ما انحذف')
# ملصقات وصور وصوت بالشات العام
AU='data:audio/mp4;base64,'+'A'*3000
def PM(u,nm,k,n=1,kind='i',data=IMG,d=day,gc=None,media=True):
    b={f'g/{k}':M(u,nm,'📷',k=kind,d=1.5),f'gl/{u}':TS}
    if media:b[f'gm/{k}']=data
    if gc is not False:b[f'gc/{u}']={'d':d,'n':n,'t':TS,'id':gc or k}
    return b
time.sleep(1.7)
t('ملصق',True,'PATCH','/',{'g/st1':M(V,'ver_1','هلا',k='s:hala'),'gl/'+V:TS},vt);time.sleep(1.7)
t('نوع غريب',False,'PATCH','/',{'g/st2':M(V,'ver_1','هلا',k='zz'),'gl/'+V:TS},vt)
t('صورة بدون ملف',False,'PATCH','/',PM(V,'ver_1','g0',media=False),vt)
t('صورة بدون عداد',False,'PATCH','/',PM(V,'ver_1','g0',gc=False),vt)
t('صورة بالشات',True,'PATCH','/',PM(V,'ver_1','g1'),vt);time.sleep(1.7)
t('صوت بالشات',True,'PATCH','/',PM(V,'ver_1','g2',2,'a',AU),vt);time.sleep(1.7)
t('العداد ما يوقف بالشات',False,'PATCH','/',PM(V,'ver_1','g3',2),vt)
t('فيديو ممنوع بالشات',False,'PATCH','/',PM(V,'ver_1','g3',3,data=VID),vt)
t('صورة شات كبيرة',False,'PATCH','/',PM(V,'ver_1','g3',3,data=IMG+'A'*240000),vt)
t('ملف بدون رسالة',False,'PUT','/gm/g9',IMG,vt);t('ما يغير صورة غيره',False,'PUT','/gm/g1',IMG,qt)
t('غير المؤكد ما يرسل صورة',False,'PATCH','/',PM(Q,'quick_1','g4'),qt)
t('غير المؤكد ما يرفع ملف مخفي',False,'PATCH','/',{'g/h1':M(Q,'quick_1'),'gl/'+Q:TS,'gm/h1':IMG,'gc/'+Q:{'d':day,'n':1,'t':TS,'id':'h1'}},qt)
t('المستخدم ما يفتحها للكل',False,'PUT','/cfg/mediaAll',True,vt);t('المالك يفتحها للكل',True,'PUT','/cfg/mediaAll',True,ot)
t('صارت مسموحة',True,'PATCH','/',PM(Q,'quick_1','g4'),qt);t('يسكرها',True,'DELETE','/cfg/mediaAll',tok=ot)
t('الكل يشوفها',True,'GET','/gm/g1',tok=qt);t('بدون دخول ما يشوفها',False,'GET','/gm/g1',None,'x');t('ما تنسحب كل الملفات',False,'GET','/gm',tok=qt)
db('PUT','/gc/'+V,{'d':day,'n':30,'t':1,'id':'z'});t('حد وسائط اليوم',False,'PATCH','/',PM(V,'ver_1','g5',31),vt)
t('ما يصفر العداد',False,'DELETE','/gc/'+V,tok=vt)
t('ما يمسح ملف غيره',False,'DELETE','/gm/g1',tok=qt);t('يمسح رسالته وملفها',True,'PATCH','/',{'g/g1':None,'gm/g1':None},vt);t('المالك يمسح رسالة وملفها',True,'PATCH','/',{'g/g2':None,'gm/g2':None},ot)
# الإسكات والترحيب
NOWms=lambda d=0:int(time.time()*1000)+d
MU=lambda why='sab',d=600000,**k:{'till':NOWms(d),'why':why,'t':TS,'x':'كلمة','n':'ver_1',**k}
t('غيرك ما يسكّتك',False,'PUT','/mu/'+V,MU(),qt);t('ما تسكّت نفسك أكثر من 10',False,'PUT','/mu/'+V,MU(d=3600000),vt);t('ولا تنتحل قرار المالك',False,'PUT','/mu/'+V,MU('owner'),vt)
t('التطبيق يسكّت صاحبه',True,'PUT','/mu/'+V,MU(),vt);t('يشوف إسكاته',True,'GET','/mu/'+V,tok=vt);t('غيره ما يشوفه',False,'GET','/mu/'+V,tok=qt);t('ما يفك نفسه',False,'DELETE','/mu/'+V,tok=vt);t('ولا يقصرها',False,'PUT','/mu/'+V,MU(d=1000),vt)
time.sleep(1.7);t('المسكّت ما يتكلم',False,'PATCH','/',say('mu1',V,'ver_1'),vt)
t('المالك يشوف القائمة',True,'GET','/mu',tok=ot);t('المالك يفك',True,'DELETE','/mu/'+V,tok=ot);t('يتكلم بعد الفك',True,'PATCH','/',say('mu2',V,'ver_1'),vt)
t('المالك يسكّت يوم',True,'PUT','/mu/'+V,MU('owner',86400000),ot);t('المالك يفك ثاني',True,'DELETE','/mu/'+V,tok=ot)
time.sleep(1.7)
HI=lambda k,mark=True:{**{'g/'+k:M(V,'ver_1','انضم',k='hi'),'gl/'+V:TS},**({'hi/'+V:k} if mark else {})}
t('ترحيب بدون علامة',False,'PATCH','/',HI('h0',False),vt);t('ترحيب',True,'PATCH','/',HI('h1'),vt);time.sleep(1.7);t('ترحيب ثاني ممنوع',False,'PATCH','/',HI('h2'),vt)
t('فقاعة بدون شراء',False,'PATCH','/u/'+V,{'bb':'royal','v':TS},vt);db('PUT','/e/'+V+'/o/b_royal',True);t('فقاعة مشتراة',True,'PATCH','/u/'+V,{'bb':'royal','v':TS},vt);t('شيل الفقاعة',True,'PATCH','/u/'+V,{'bb':'','v':TS},vt);db('DELETE','/e/'+V+'/o/b_royal')
t('مفتاح آخر رسالة لنفسه',True,'PUT','/gk/'+V,'abc',vt);t('مفتاح غيره',False,'PUT','/gk/someoneelse','abc',vt)
# التقييم
RT_=lambda s=5,**k:{'s':s,'x':'حلو','n':'ver_1','t':TS,**k}
t('يقيّم',True,'PUT','/rt/'+V,RT_(),vt);t('ست نجوم',False,'PUT','/rt/'+V,RT_(6),vt);t('يقيّم باسم غيره',False,'PUT','/rt/'+V,RT_(1),qt);t('حقل زيادة بالتقييم',False,'PUT','/rt/'+V,RT_(z=1),vt)
t('يشوف تقييمه',True,'GET','/rt/'+V,tok=vt);t('ما يشوف تقييمات الناس',False,'GET','/rt',tok=vt);t('المالك يشوفها',True,'GET','/rt',tok=ot);t('يمسح تقييمه',True,'DELETE','/rt/'+V,tok=vt)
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
# الكيبورد الخاص: رمز لشخص واحد
RD=lambda u,c,n='x':{f'vc/{c}/u':u,f'vc/{c}/n':n,f'vip/{u}':c};CD='ABCD2345'
t('المستخدم ما يسوي رمز',False,'PUT','/vc/'+CD,{'t':TS},vt);t('المالك يسوي رمز',True,'PUT','/vc/'+CD,{'t':TS},ot);t('رمز شكله غلط',False,'PUT','/vc/abc',{'t':TS},ot);t('المستخدم ما يشوف الرموز',False,'GET','/vc',tok=vt);t('ولا رمز واحد',False,'GET','/vc/'+CD,tok=vt)
t('رمز مو موجود',False,'PATCH','/',RD(V,'ZZZZ9999'),vt);t('يفتح باسم غيره',False,'PATCH','/',RD(Q,CD),vt);t('يعطي نفسه بدون الرمز',False,'PUT','/vip/'+V,CD,vt);t('ياخذ الرمز بدون ما ينفتح له',True,'PUT',f'/vc/{CD}/u',V,vt);t('يفتح بالرمز',True,'PATCH','/',RD(V,CD),vt);t('الثاني ما يقدر بنفس الرمز',False,'PATCH','/',RD(Q,CD),qt);t('نفس الشخص يعيدها',True,'PATCH','/',RD(V,CD),vt)
t('يشوف إنه مفتوح له',True,'GET','/vip/'+V,tok=vt);t('غيره ما يشوف',False,'GET','/vip/'+V,tok=qt);t('المستخدم ما يمسح رمز',False,'DELETE','/vc/'+CD,tok=vt);t('المجهول ما يفتح',False,'PATCH','/',RD(G,CD),gt);t('المالك يشوف منو فتحه',True,'GET','/vc',tok=ot)
t('المالك يسحبه',True,'PATCH','/',{'vc/'+CD:None,'vip/'+V:None},ot);t('وما يرجع له لحاله',False,'PUT','/vip/'+V,CD,vt)
# الذكاء الاصطناعي: المالك بس يحدد حسابه وخادمه، وحسابه يتكلم حتى لو «المؤكدين فقط»
BT,btk=up('bot-test1@swifttype-bd50e.firebaseapp.com');BJ=lambda **k:{'u':BT,'url':'https://keyboard.x.workers.dev','on':True,'t':TS,**k}
t('المستخدم ما يغير خادم البوت',False,'PUT','/bot',BJ(),vt);t('رابط بدون أمان',False,'PUT','/bot',BJ(url='http://x.com/aaaa'),ot);t('المالك يشغل البوت',True,'PUT','/bot',BJ(),ot);t('الكل يعرف البوت',True,'GET','/bot',tok=qt);t('الزائر ما يقرأه',False,'GET','/bot',None,'x');t('المالك يطفيه',True,'PUT','/bot/on',False,ot);t('المستخدم ما يشغله',False,'PUT','/bot/on',True,vt)
t('اسم البوت',True,'PUT','/n/swift_ai',BT,btk);t('ملف البوت',True,'PUT','/p/'+BT,{'u':'swift_ai','n':'سويفت','a':''},btk);t('صفحة البوت',True,'PATCH','/u/'+BT,U('swift_ai',n='سويفت'),btk);t('غيره ما يغير صفحته',False,'PATCH','/u/'+BT,{'n':'x','v':TS},vt)
t('المؤكدين فقط',True,'PUT','/cfg/strict',True,ot);t('البوت يتكلم',True,'PATCH','/',say('bt1',BT,'سويفت',r='m1',rn='x',rx='y'),btk);time.sleep(1.7);t('المالك يقدر يسكته',True,'PUT','/mu/'+BT,MU('owner',3600000),ot);t('والمسكّت ما يتكلم حتى لو بوت',False,'PATCH','/',say('bt2',BT,'سويفت'),btk);t('فك الإسكات',True,'DELETE','/mu/'+BT,tok=ot);t('شيل المؤكدين فقط',True,'DELETE','/cfg/strict',tok=ot);t('نطفي البوت',True,'DELETE','/bot',tok=ot)
# حذف الحساب
t('حذف ملفاته',True,'DELETE','/mm/'+Q,tok=qt)
for p in ('/q/','/m/','/i/','/u/','/e/','/s/','/o/','/gl/'):t('حذف '+p,p!='/gl/' or True,'DELETE',p+Q,tok=qt) if p!='/gl/' else None
t('حذف الاسم',True,'DELETE','/n/quick_1',tok=qt);t('حذف الملف',True,'DELETE','/p/'+Q,tok=qt)
print('قواعد:',n,'فشل',len(bad))
sys.exit(1 if bad else 0)
