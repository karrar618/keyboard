import time,random,base64,io
from PIL import Image,ImageDraw
def pic(a,b,c):
    im=Image.new('RGB',(160,160),a);d=ImageDraw.Draw(im)
    for y in range(160):d.line([(0,y),(160,y)],fill=tuple(int(a[i]+(b[i]-a[i])*y/160) for i in range(3)))
    d.ellipse([52,30,108,90],fill=c);d.ellipse([24,96,136,220],fill=c)
    o=io.BytesIO();im.save(o,'JPEG',quality=80);return 'data:image/jpeg;base64,'+base64.b64encode(o.getvalue()).decode()
def seed(fb,owner='own1'):
    t=int(time.time()*1000);H=3600000
    U={'a1':('سارة','sara_x','sakura','rose','sea',(255,180,200),(120,60,160),(60,20,60)),'a2':('Mehmet','mehmet34','flame','','grid',(40,60,120),(230,120,80),(20,20,40)),'a3':('أبو علي','abu_ali','royal','gold','gold',(200,170,90),(60,40,20),(30,20,10)),'a4':('زينب','zainab','','','night',(120,200,180),(30,70,90),(10,30,40)),'a5':('Shadow','shadow99','shadow','rgb','space',(30,20,50),(140,60,220),(10,5,20)),'a6':('حمودي','hamoudi','galaxy','ice','space',(90,120,220),(20,20,60),(240,240,255)),'a7':('Lina','lina','ice','ice','sea',(190,230,255),(60,120,190),(20,50,90))}
    db=fb.db;db['owner']=owner
    for u,(n,un,f,nc,c,x,y,z) in U.items():
        fb.users[u]={'email':un+'@x.com','pw':'123456','ok':True,'pv':['password']};db.setdefault('n',{})[un]=u;p=pic(x,y,z)
        db.setdefault('p',{})[u]={'u':un,'n':n,'a':p};db.setdefault('u',{})[u]={'u':un,'n':n,'a':p if u!='a4' else '','b':{'a1':'ألعب ببجي وأحب القهوة ☕','a5':'Night player. 3 finger claw.'}.get(u,''),'c':c,'f':f,'nc':nc,'j':t-40*24*H,'v':t-24*H,'k':u!='a4'}
        db.setdefault('s',{})[u]={'w':random.Random(u).randint(28,96),'t':t-H}
    M=[('a3','السلام عليكم شباب، كيف الحال؟',-26*H),('a1','وعليكم السلام، تمام الحمد لله',-26*H+60000),('a5','anyone playing tonight?',-3*H),('a2','ben varım 🔥',-3*H+40000),('a2','saat 9 uygun mu?',-3*H+50000),('a6','وأنا معكم، الكيبورد صار يكتب عربي داخل اللعبة بدون ما ينقلب 😂',-2*H),('a1','إطاري الجديد وصل بـ 300 نقطة بس، سويت المهام أسبوع كامل',-40*60000),('a7','حلو الإطار! من وين؟',-38*60000)]
    for i,(u,x,d) in enumerate(M):
        m={'u':u,'n':U[u][0],'x':x,'t':t+d,'v':t-24*H}
        if i==7:m.update(r='m6',rn='سارة',rx=M[6][1][:80])
        if i==5:m['h']={'a1':'😂','a2':'😂','a3':'🔥'}
        db.setdefault('g',{})['m%d'%i]=m
    db['gp']={'x':'أهلاً بالكل في الشات العام! احترموا بعض واستمتعوا','n':'خيال','t':t-50*H}
    db['o']={u:t-5000 for u in ('a1','a2','a3','a5')}
    fb.users[owner]={'email':'own@x.com','pw':'123456','ok':True,'pv':['password']};db['n']['khayal']=owner;db['p'][owner]={'u':'khayal','n':'خيال','a':''};db['u'][owner]={'u':'khayal','n':'خيال','a':'','f':'owner','j':t-90*24*H,'v':t,'k':True}
    fb.users['me1']={'email':'lami@x.com','pw':'123456','ok':True,'pv':['google.com']};db['n']['karrar_l']='me1';db['p']['me1']={'u':'karrar_l','n':'Karrar','a':pic((80,30,40),(250,120,90),(30,10,20))}
    db['i']={'a1':{'l':'الكيبورد كبير شوي بالعرض','lf':'u','t':t-2*H,'v':'SwiftType 2.9'},'a2':{'l':'تمام، نزلتها بالنسخة الجديدة','lf':'o','t':t-9*H,'su':t-8*H,'v':'SwiftType 3.0'}}
    db['m']={'a1':{'k1':{'f':'u','x':'هلا خيال','t':t-2*H-60000},'k2':{'f':'u','x':'الكيبورد كبير شوي بالعرض','t':t-2*H}},'a2':{'k1':{'f':'u','x':'ممكن سمة خضراء؟','t':t-10*H},'k2':{'f':'o','x':'تمام، نزلتها بالنسخة الجديدة','t':t-9*H,'h':1}}}
ACCT=lambda uid,o=0,**k:{'uid':uid,'r':'ref:'+uid,'e':'lami@x.com','u':'karrar_l','n':'Karrar','a':'','ok':1,'o':o,'pv':['google.com'],**k}
import datetime
def stats():
    d={};n=datetime.date.today()
    for i,v in enumerate([212,140,320,90,260,410,185]):d[(n-datetime.timedelta(days=i)).isoformat()]=v
    return {'t':2480,'s':310,'d':d}
