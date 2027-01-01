from kbt import *
from PIL import Image,ImageDraw
import base64,io
# صورة تجريبية للخلفية
im=Image.new('RGB',(720,540));d=ImageDraw.Draw(im)
for y in range(540):d.line([(0,y),(720,y)],fill=(30+y//6,60+y//8,120+y//5))
for i in range(9):d.ellipse([i*90-20,200+(i%3)*60,i*90+80,300+(i%3)*60],fill=(230,120+i*10,90))
bio=io.BytesIO();im.save(bio,'JPEG',quality=80);IMG='data:image/jpeg;base64,'+base64.b64encode(bio.getvalue()).decode()
with sync_playwright() as pw:
    b=pw.chromium.launch();out=[]
    p=page(b);p.goto(f'http://127.0.0.1:{PORT}/keyboard.html');TH=p.evaluate('TH');N={n:c for n,c in TH}
    import datetime
    def one(n,ls,js='',**o):
        base={'sign':p.evaluate('dayKey()')};base.update(ls);open_kb(p,base,**o)
        if js:p.evaluate(js)
        p.wait_for_timeout(250);fit(p);f=f'/home/claude/w/try/{n}.png';p.screenshot(path=f);out.append(f)
    one('m1',{'fx':'wave','theme':N['أسود']})
    one('m2',{'fx':'spin','ks':'cap','theme':N['ليل SwiftType'],'kf':'lal'})
    one('m3',{'fx':'breath','theme':N['سايبر'],'ks':'flat'})
    one('m4',{'ks':'cap','theme':N['فاتح'],'kf':'ui'})
    one('m5',{'ks':'line','theme':N['شفق'],'kf':'cha'})
    one('m6',{'ks':'bare','theme':N['ساكورا'],'kf':'ruq'})
    one('m7',{'bgimg':IMG,'theme':N['أسود']})
    one('m8',{'bgimg':IMG,'fx':'wave','theme':N['بنفسجي'],'kf':'kuf'})
    one('m9',{'lastLang':'tr','theme':N['ذهب أسود'],'ks':'cap'})
    one('m10',{},kind='num')
    one('m11',{},kind='email')
    one('m12',{'theme':N['نعناع']},"IME.clips=[['مرحبا هذا نص منسوخ من تطبيق ثاني',Date.now()-30000]];OPEN()")
    one('m13',{'dig':'1','theme':N['ورق']})
    one('m14',{'ui':'en','lastLang':'en','theme':N['لافندر']},"open_('emoji')")
    one('m15',{'szP':{'k':46,'l':22,'r':0},'theme':N['مجرة'],'ks':'cap'})
    one('m16',{'theme':N['لافا']},'startResize()')
    print(p.errs)
    ims=[Image.open(f).convert('RGB') for f in out];W=max(i.width for i in ims);cols=4;rows=(len(ims)+cols-1)//cols
    hs=[max(i.height for i in ims[r*cols:(r+1)*cols]) for r in range(rows)]
    S=Image.new('RGB',(W*cols+20*(cols-1),sum(hs)+20*rows),'#445');y=0
    for r in range(rows):
        for c,i in enumerate(ims[r*cols:(r+1)*cols]):S.paste(i,(c*(W+20),y))
        y+=hs[r]+20
    S=S.resize((S.width*3//4,S.height*3//4));S.save('/home/claude/w/try/M.png');print(S.size)
