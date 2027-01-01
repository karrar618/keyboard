# 3.0 مع القواعد القديمة (قبل ما ينسخ المالك القواعد الجديدة): كل شي كان شغال لازم يبقى شغال
import sys;sys.path.insert(0,'t')
from fbx import *
assert ready(),'emulator'
TS={'.sv':'timestamp'};bad=[];n=0
def t(name,yes,m,p,b=None,tok=None,q=''):
    global n;n+=1;s,r=db(m,p,b,tok,q)
    if (s==200)!=yes:bad.append(name);print('✗',name,s,str(r)[:200])
    return r
s,r=db('PUT','/.settings/rules',json.load(open('t/rules_29.json')));assert s==200,(s,r)
O,ot=up('own29@x.com',ok=True);V,vt=up('ver29@x.com',ok=True);Q,qt=up('no29@x.com')
db('PUT','/owner',O);db('DELETE','/m');db('DELETE','/i')
t('رقم المالك',True,'GET','/owner',tok=vt);t('فحص النسخة',False,'GET','/cfg',tok=vt)
t('اسم',True,'PUT','/n/ver_29',V,vt);t('ملف',True,'PUT','/p/'+V,{'u':'ver_29','n':'كرار','a':''},vt);t('صورة',True,'PUT','/p/'+V+'/a','data:image/jpeg;base64,AAAA',vt);t('قراءة ملفي',True,'GET','/p/'+V,tok=vt);t('اسم متاح',True,'GET','/n/zzz',tok=vt)
t('اسم غير مؤكد',True,'PUT','/n/no_29',Q,qt);t('ملف غير مؤكد',True,'PUT','/p/'+Q,{'u':'no_29','n':'no_29','a':''},qt)
S=lambda u,k,x,r='u':{f'm/{u}/{k}':{'f':r,'x':x,'t':TS},f'i/{u}/l':x.encode('utf-16-le')[:160].decode('utf-16-le','ignore'),f'i/{u}/lf':r,f'i/{u}/t':TS,f'i/{u}/s{r}':TS,**({f'i/{u}/v':'SwiftType 3.0 · Android 14',f'i/{u}/s':0} if r=='u' else {})}
t('رسالة للمالك',True,'PATCH','/',S(V,'k1','عندي مشكلة بالكيبورد 😅 '*6),vt);t('غير مؤكد ما يراسل',False,'PATCH','/',S(Q,'k1','هلا'),qt)
t('قراءة المحادثة',True,'GET','/m/'+V,tok=vt,q='&orderBy=%22%24key%22&limitToLast=150');t('قراءة الحالة',True,'GET','/i/'+V,tok=vt)
t('صندوق المالك',True,'GET','/i',tok=ot);t('ملفات المالك',True,'GET','/p/'+V,tok=ot);t('المحظورين',True,'GET','/b',tok=ot)
t('رد المالك',True,'PATCH','/',S(V,'k2','تم حلها','o'),ot);t('شافها',True,'PATCH','/i/'+V,{'su':TS},vt);t('المالك شافها',True,'PATCH','/i/'+V,{'so':TS},ot);t('قلب',True,'PUT',f'/m/{V}/k2/h',1,vt);t('خلصت المشكلة',True,'PATCH','/i/'+V,{'s':1},ot)
t('حظر',True,'PUT','/b/'+V,'كرار',ot);t('محظور ما يراسل',False,'PATCH','/',S(V,'k3','هلا'),vt);t('فك الحظر',True,'DELETE','/b/'+V,tok=ot)
t('المالك يحذف المحادثة',True,'PATCH','/',{'m/'+V:None,'i/'+V:None},ot);t('رسالة جديدة',True,'PATCH','/',S(V,'k4','هلا'),vt)
for p in ('/m/'+V,'/i/'+V,'/n/ver_29','/p/'+V):t('حذف حسابي '+p,True,'DELETE',p,tok=vt)
print('القواعد القديمة:',n,'فشل',len(bad),bad);sys.exit(1 if bad else 0)
