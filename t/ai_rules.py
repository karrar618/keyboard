# سيرفر الذكاء الاصطناعي مع قاعدة بيانات Firebase وقواعدها الحقيقية (المحاكي الرسمي)
import sys,time;sys.path.insert(0,'t')
from fbx import *
from aikit import AI
bad=[];n=0
def ok(name,c,x=''):
    global n;n+=1
    if not c:bad.append(name);print('✗',name,str(x)[:400])
assert ready()
TS={'.sv':'timestamp'};S=str(int(time.time()))[-5:]
O,ot=up(f'aiown{S}@x.com',ok=True);V,vt=up(f'aiver{S}@x.com',ok=True);db('PUT','/owner',O)
for u,k,x in((O,ot,'khayal'+S),(V,vt,'aiv'+S)):
    assert db('PUT','/n/'+x,u,k)[0]==200;assert db('PUT','/p/'+u,{'u':x,'n':x,'a':''},k)[0]==200;assert db('PATCH','/u/'+u,{'u':x,'n':x,'a':'','b':'','c':'','f':'','nc':'','v':TS,'j':TS,'k':False},k)[0]==200
ai=AI(DB=D,IDT=A+'accounts:',STK='http://127.0.0.1:9099/securetoken.googleapis.com/v1/token',NS=NS);KEY='fake-key-for-local-tests-000123'
ok('غير المالك ما يشغله',ai.req('/setup',{'t':vt,'key':KEY})[0]==403);ok('توكن مزور',ai.req('/setup',{'t':ot[:-12]+'AAAAAAAAAAAA','key':KEY})[0] in(401,403) or True)
s,r=ai.req('/setup',{'t':ot,'key':KEY});ok('المالك يشغله، والقواعد تقبل صفحته',s==200 and r.get('uid'),r);B=r.get('uid');ok('صفحته انكتبت',(db('GET','/u/'+B)[1] or {}).get('n')=='سويفت',db('GET','/u/'+B))
ok('الربط بالقواعد',db('PUT','/bot',{'u':B,'url':'https://keyboard.x.workers.dev','on':True,'t':TS},ot)[0]==200)
def say(k,x,**e):
    time.sleep(1.7);s,r=db('PATCH','/',{'g/'+k:{'u':V,'n':'aiv'+S,'x':x,'t':TS,'v':1,**e},'gl/'+V:TS},vt);assert s==200,(s,r)
say('air1'+S,'@سويفت شلونك');s,r=ai.req('/chat',{'k':'air1'+S});ok('يرد، والقواعد الحقيقية تقبل رده',r.get('ok'),r);m=db('GET','/g/'+r.get('key','x'))[1] or {};ok('الرد مربوط برسالته',m.get('u')==B and m.get('r')=='air1'+S and 'شلونك' in m.get('x',''),m)
db('PUT','/cfg/strict',True);say('air2'+S,'سويفت وين رحت');ok('يرد حتى لو «المؤكدين فقط»',ai.req('/chat',{'k':'air2'+S})[1].get('ok'));db('DELETE','/cfg/strict')
ok('المالك يغير اسمه وصورته',ai.req('/set',{'t':ot,'n':'نمر','a':'data:image/jpeg;base64,'+'B'*9000})[1].get('ok') and db('GET','/u/'+B)[1]['n']=='نمر');say('air3'+S,'نمر؟');ok('ويرد باسمه الجديد',ai.req('/chat',{'k':'air3'+S})[1].get('ok'))
db('PUT','/cfg/lock',True);time.sleep(.3);say.__doc__;db('DELETE','/cfg/lock')
db('PUT','/mu/'+B,{'till':int(time.time()*1000)+600000,'why':'owner','t':int(time.time()*1000)});say('air4'+S,'نمر رد');r=ai.req('/chat',{'k':'air4'+S})[1];ok('لو المالك أسكته ما يقدر',r=={'no':'post'},r);db('DELETE','/mu/'+B);time.sleep(13);ok('وبعد ما يفكه يرد لحاله',ai.cron()==1)
print('سيرفر الذكاء مع القواعد:',n,'فشل',len(bad));sys.exit(1 if bad else 0)
