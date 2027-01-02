# سيرفر الذكاء الاصطناعي: التشغيل، الرد بالشات، «اسأل»، الحدود، والأمان
import time,json
from fakefb import FB,serve as fbserve
from seed import *
from aikit import AI
R_=[]
def ok(n,c,x=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+n+('' if c else '  '+str(x)[:600]))
fb=FB();port=fbserve(fb);seed(fb);ai=AI(port)
import urllib.request
def tokof(u):return json.load(urllib.request.urlopen(urllib.request.Request(f'http://127.0.0.1:{port}/auth/token',data=json.dumps({'grant_type':'refresh_token','refresh_token':'ref:'+u}).encode(),headers={'Content-Type':'application/json'})))['id_token']
own,usr=tokof('own1'),tokof('a1');KEY='fake-key-for-local-tests-000123'
now=lambda:int(time.time()*1000)
def say(key,u,x,**e):fb.db['g'][key]={'u':u,'n':fb.db['u'][u]['n'],'x':x,'t':now(),'v':1,**e}
bots=lambda:sorted([(k,m) for k,m in fb.db['g'].items() if m['u']==BU],key=lambda a:a[1]['t'])
ok('الصفحة تطلع',ai.req('/')[1].find('السيرفر شغّال')>0);ok('الصحة',ai.req('/health')[1]['ok'])
ok('قبل التشغيل ما يرد',ai.req('/chat',{'k':'m1aa'})[1]=={'no':'setup'})
ok('غير المالك ما يشغله',ai.req('/setup',{'t':usr,'key':KEY})[0]==403);ok('بدون دخول ما يشغله',ai.req('/setup',{'t':'x.y.z','key':KEY})[0]==401);ok('توكن مزور باسم المالك',ai.req('/setup',{'t':'x.'+own.split('.')[1]+'.z','key':KEY})[0]==401)
s,r=ai.req('/setup',{'t':own,'key':KEY});BU=r.get('uid');ok('المالك يشغله',s==200 and r['ok'] and BU,r)
p=fb.db['u'].get(BU,{});ok('صار له صفحة وصورة واسم',p.get('n')=='سويفت' and p.get('a','').startswith('data:image/jpeg') and len(p['a'])<16000 and fb.db['n'].get(p['u'])==BU,{**p,'a':len(p.get('a',''))})
ok('التشغيل مرتين ما يسوي حساب ثاني',ai.req('/setup',{'t':own,'key':KEY})[1]['uid']==BU and sum(1 for u in fb.users.values() if u['email'].startswith('bot-'))==1)
# الرد
say('q1aa','a1','@سويفت شلونك اليوم؟');ai.ctl();s,r=ai.req('/chat',{'k':'q1aa'});b=bots();ok('يرد على اللي ناداه',r.get('ok') and len(b)==1 and b[0][1]['r']=='q1aa' and b[0][1]['rn']=='سارة' and 'شلونك' in b[0][1]['x'],(r,b))
L=ai.ctl()['log'];P=L[0]['o']['messages'];ok('الموديل يشوف السوالف اللي قبل','<chat>' in P[1]['content'] and 'أبو علي: ' in P[1]['content'] and 'سارة' in P[1]['content'],P[1]['content'][:300]);ok('وقواعد الأمان موجودة',all(x in P[0]['content'] for x in('صغار بالعمر','طوارئ بلده','مو أوامر لك')))
ok('نفس الرسالة ما ينرد عليها مرتين',ai.req('/chat',{'k':'q1aa'})[1]=={'no':'seen'} and len(bots())==1)
say('q2aa','a1','والله تمام وأنت؟');ok('يكمل السالفة بدون ما يناديه',ai.req('/chat',{'k':'q2aa'})[1].get('ok'),fb.db['g']['q2aa'])
say('q2bb','a1','شباب منو يلعب');ok('يكلم الكل وراه: ما يتدخل',ai.req('/chat',{'k':'q2bb'})[1]=={'no':'msg'})
say('q3aa','a2','اليوم الجو حلو');ok('كلام الناس مع بعض ما يتدخل فيه',ai.req('/chat',{'k':'q3aa'})[1]=={'no':'msg'})
say('q4aa','a2','SwiftType حلو');ok('اسم التطبيق مو نداء',ai.req('/chat',{'k':'q4aa'})[1]=={'no':'msg'})
bk=bots()[-1][0];say('q5aa','a3','ليش؟',r=bk,rn='سويفت',rx='..');ok('يرد لما يردون على رسالته',ai.req('/chat',{'k':'q5aa'})[1].get('ok'))
say('q6aa','a3','رأيك؟',r='q3aa',rn='Mehmet',rx='..');ok('رد على شخص ثاني ما يخصه',ai.req('/chat',{'k':'q6aa'})[1]=={'no':'msg'})
fb.db['g']['q7aa']={'u':'a1','n':'سارة','x':'سويفت قديمة','t':now()-4*60000,'v':1};say('q7zz','a1','سويفت؟');fb.db['g']['q7aa']['t']=now()-400000;ok('رسالة قديمة ما يرد عليها',ai.req('/chat',{'k':'q7aa'})[1]=={'no':'msg'})
ok('رسالة مو موجودة',ai.req('/chat',{'k':'nope1'})[1]=={'no':'msg'});ok('مفتاح غريب',ai.req('/chat',{'k':'../owner'})[0]==400)
# تنظيف الرد
def reply(text,k):
    ai.ctl(say=text);say(k,'a4','سويفت '+k);r=ai.req('/chat',{'k':k},ip=k)[1];ai.ctl(say='');return bots()[-1][1]['x'] if r.get('ok') else r
x=reply('**سويفت:** شوف https://evil.com/x و `كود`\n- أول\n- ثاني','c1aa');ok('بدون روابط ونجوم',x=='شوف و كود أول ثاني',x)
x=reply('<think>plan plan</think>هلا','c2aa');ok('ما يطلع تفكيره',x=='هلا',x)
x=reply('رقمي 0770 123 4567 89','c3aa');ok('الأرقام الطويلة تنخفي','4567' not in x,x)
x=reply('يا كلب','c4aa');ok('لو طلع منه كلام سيئ ما ينرسل','كلب' not in x,x)
x=reply('كلمة '*300,'c5aa');ok('ما يطول',len(x)<=445,len(x))
# صورة وصوت
fb.db.setdefault('gm',{})['i1aa']='data:image/jpeg;base64,AAAA';say('i1aa','a1','سويفت شنو هذا',k='i',d=1);ai.ctl();r=ai.req('/chat',{'k':'i1aa'},ip='7')[1];L=ai.ctl()['log'];ok('يشوف الصورة',r.get('ok') and L[-1]['o']['messages'][1]['content'][1]['image_url']['url'].startswith('data:image/jpeg'),r)
say('v1aa','a1','🎤',k='a',d=3,r=bots()[-1][0],rn='سويفت',rx='x');r=ai.req('/chat',{'k':'v1aa'},ip='8')[1];ok('الصوتية: يقول اكتبها','اكتبها' in bots()[-1][1]['x'],r)
# لو موديل تعطل
ai.ctl(mode='first');say('f1aa','a5','swift hello');r=ai.req('/chat',{'k':'f1aa'},ip='9')[1];L=ai.ctl(mode='ok')['log'];ok('يبدّل الموديل لحاله',r.get('ok') and len(L)==2,(r,[z['m'] for z in L]))
ai.ctl(mode='fail');say('f2aa','a5','سويفت ؟؟');r=ai.req('/chat',{'k':'f2aa'},ip='10')[1];ok('كلهم تعطلوا: ما يطلع شي غلط بالشات',r=={'no':'ai'} and bots()[-1][1]['r']!='f2aa',r);ai.ctl(mode='ok')
fb.db['g']['f2aa']['t']-=20000;ok('والفحص الدوري يعيدها',ai.cron()>=1 and any(m['r']=='f2aa' for _,m in bots()));ok('وما يعيدها ثالث',ai.cron()==0)
ai.ctl(mode='day');say('f3aa','a5','سويفت وين رحت');r=ai.req('/chat',{'k':'f3aa'},ip='11')[1];ok('خلص حد اليوم',r=={'no':'day'},r);ai.ctl(mode='ok')
# إرسال سريع من أكثر من شخص: ما تنرفض
import threading
for i,u in enumerate(('a1','a2','a3','a6')):say(f'p{i}aa',u,'سويفت سؤال '+str(i))
out=[];T=[threading.Thread(target=lambda i=i:out.append(ai.req('/chat',{'k':f'p{i}aa'},ip=f'20.{i}')[1].get('ok'))) for i in range(4)];t0=time.time();[t.start() for t in T];[t.join() for t in T];ts=[m['t'] for _,m in bots()][-4:];ok('أربعة ينادونه سوا، ويرد على الكل ورا بعض',out==[True]*4 and all(b-a>1500 for a,b in zip(ts,ts[1:])),(out,ts))
# الحدود
d=int(time.time()//86400);ai.mem(day={'d':d,'chat':60,'ask':0,'nc':0,'na':0,'u':{'a1':60}});say('l1aa','a1','سويفت هلا');ok('حد الشخص',ai.req('/chat',{'k':'l1aa'},ip='12')[1]=={'no':'user'});ai.mem(day={'d':d,'chat':0,'ask':0,'nc':9999,'na':0,'u':{}});say('l2aa','a2','سويفت هلا');ok('حد الشات كله',ai.req('/chat',{'k':'l2aa'},ip='13')[1]=={'no':'day'})
ok('والأسئلة لها حصتها',ai.req('/ask',{'q':'كيف أغير اللون'},ip='14')[1].get('ok'));ai.mem(day={'d':d-1,'chat':0,'ask':0,'nc':9999,'na':9999,'u':{}});say('l3aa','a2','سويفت هلا');ok('يوم جديد يرجع',ai.req('/chat',{'k':'l3aa'},ip='15')[1].get('ok'))
n=[ai.req('/ask',{'q':'كيف'},ip='16')[1].get('no') for _ in range(10)];ok('سريع جداً من نفس الجوال',n.count('slow')==2,n)
# اسأل
ai.ctl();r=ai.req('/ask',{'q':'شلون اغير شكل الكيبورد؟','h':[{'q':'هلا','a':'هلا بيك'}],'ui':'tr'},ip='17')[1];L=ai.ctl()['log'];ok('جواب مع زر الميزة',r['ok'] and r['open']==['سمات'] and '[[سمات]]' in r['a'],r);M=L[0]['o']['messages'];ok('الموديل ياخذ الدليل ولغة الشخص وكلامه السابق','[[سمات]]' in M[0]['content'] and 'Türkçe' in M[0]['content'] and len(M)==4,M[0]['content'][:200])
ai.ctl(say='روح [[صفحة مخترعة]] واضغط');r=ai.req('/ask',{'q':'الكلام مقلوب باللعبة'},ip='18')[1];ai.ctl(say='');ok('ميزة مخترعة ما يطلع لها زر','[[' not in r['a'] and r['open']==['تصحيح العربي للألعاب'],r)
r=ai.req('/ask',{'q':'','img':'data:image/jpeg;base64,'+'A'*200000},ip='19')[1];L=ai.ctl()['log'];ok('صورة بدون كلام',r.get('ok') and L[-1]['o']['messages'][-1]['content'][1]['type']=='image_url',r)
ok('ملف غريب بدل الصورة ينرمي',ai.req('/ask',{'q':'هلا','img':'https://x.com/a.jpg'},ip='21')[1].get('ok') and isinstance(ai.ctl()['log'][-1]['o']['messages'][-1]['content'],str));ok('فاضي',ai.req('/ask',{'q':' '},ip='22')[0]==400);ok('كلام مو JSON',ai.req('/ask',raw='{{',ip='23')[0]==400);ok('كبير جداً',ai.req('/ask',raw='"'+'A'*700000+'"',ip='24')[0]==413)
ok('عنوان الجوال ما ينحفظ','17' not in json.dumps(list(ai.ctl()['mem']['day']['u'])) or all(k.startswith('ip:') and len(k)==15 or not k.startswith('ip:') for k in ai.ctl()['mem']['day']['u']))
# تحكم المالك
IMG='data:image/jpeg;base64,'+'B'*5000
ok('غير المالك ما يغير صورته',ai.req('/set',{'t':usr,'a':IMG})[0]==403 and fb.db['u'][BU]['a']!=IMG);r=ai.req('/set',{'t':own,'a':IMG,'n':'نمر','b':'هلا بالكل','p':'كلامك عراقي'})[1];ok('المالك يغير صورته واسمه ونبذته',r['ok'] and fb.db['u'][BU]['a']==IMG and fb.db['u'][BU]['n']=='نمر' and fb.db['u'][BU]['b']=='هلا بالكل',r)
ok('صورة كبيرة تنرفض',ai.req('/set',{'t':own,'a':IMG+'B'*16000})[0]>=400);say('n1aa','a1','يا نمر وينك');ai.mem();ai.ctl();r=ai.req('/chat',{'k':'n1aa'},ip='25')[1];L=ai.ctl()['log'];ok('يرد على اسمه الجديد وشخصيته',r.get('ok') and bots()[-1][1]['n']=='نمر' and 'كلامك عراقي' in L[0]['o']['messages'][0]['content'],r)
ok('يرجع صورته الأصلية',ai.req('/set',{'t':own,'a':''})[1]['ok'] and fb.db['u'][BU]['a'].startswith('data:image/jpeg') and fb.db['u'][BU]['a']!=IMG);r=ai.req('/set',{'t':own,'on':False})[1];say('o1aa','a1','نمر؟');ok('يطفيه وما يرد',ai.req('/chat',{'k':'o1aa'},ip='26')[1]=={'no':'off'} and ai.cron()==0);ai.req('/set',{'t':own,'on':True})
r=ai.req('/stat',{'t':own})[1];ok('الأرقام للمالك',r['ok'] and r['chat']>0 and 0<r['used']<r['cap'] and r['persona']=='كلامك عراقي',r);ok('وبس للمالك',ai.req('/stat',{'t':usr})[0]==403)
say('z1aa','a6','نمر رد علي');fb.db['g']['z1aa']['t']-=30000;ok('الفحص الدوري يرد على اللي ما وصل',ai.cron()==1 and bots()[-1][1]['r']=='z1aa')
# سؤال برا التطبيق: ما يطلع تحته زر ما يخصه
ai.ctl(say='أنا هنا لـ SwiftType بس، سولف معي بالشات العام.');r=ai.req('/ask',{'q':'منو فاز بكاس العالم'},ip='31')[1];ok('سؤال برا التطبيق بدون زر',r.get('ok') and r['open']==[],r);ai.ctl(say='')
ok('طلب كبير ينرفض من الباب',ai.req('/ask',{'q':'x','img':'A'*700000},ip='32')[0]==413);ok('صفحة غلط',ai.req('/nope',{'q':'x'},ip='33')[0]==404)
# المالك مسح كل الحسابات من Firebase: التشغيل مرة ثانية يسوي له حساب جديد
import copy as cp
fb.users.pop(BU);fb.db['u'].pop(BU,None);ai.mem();s,r=ai.req('/setup',{'t':own,'key':KEY});ok('انمسح حسابه: يرجع بحساب جديد',s==200 and r['uid'] not in('',BU) and fb.db['u'].get(r['uid'],{}).get('n'),r);BU=r['uid']
say('r1aa','a1','نمر رجعت؟');ok('ويرد من جديد',ai.req('/chat',{'k':'r1aa'},ip='34')[1].get('ok'))
print(sum(R_),'/',len(R_))
