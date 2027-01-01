# صور صفحة التحميل من التطبيق نفسه
from apt import *
from seed import *
from PIL import Image
import io,sys
H_=780
with sync_playwright() as pw:
    b=pw.chromium.launch();fb=FB();port=fbserve(fb);seed(fb);me=pic((70,30,60),(250,120,90),(28,10,24))
    db=fb.db;db['p']['me1']['a']=me;db['u']['me1']={'u':'karrar_l','n':'Karrar','a':me,'b':'ألعب ببجي وأحب القهوة ☕','c':'space','f':'royal','nc':'gold','j':db['u']['a1']['j'],'v':db['u']['a1']['v'],'k':True};db['s']['me1']={'w':74,'t':1}
    eco={'t':{k:1 for k in ('on','acc','mail','pic','bio','theme','phr','spd','wpm','msg','w1','w2')},'o':{'royal':1,'c_space':1,'n_gold':1},'p':1960,'d':'','g':{},'s':5,'sd':datetime.date.today().isoformat(),'u':'me1'}
    db['e']={'me1':{'t':{k:True for k in eco['t']},'o':{k:True for k in eco['o']},'p':1960,'j':20000}}
    for g in ('ar','en'):
        E=lambda h=H_:Phone(b,fb,port,h=h,ls={'ui':g,'acct':ACCT('me1',a=me,f='royal',nc='gold',c='space',b=db['u']['me1']['b'],pub=1),'stats':stats(),'spd':{'best':74},'eco':eco,'theme':TH_,'fx':'wave','ks':'cap'})
        TH_=json.loads(b.new_page().evaluate('0') and '0' or 'null')
        def kb(js,ls={}):
            p=page(b,390,330,2);open_kb(p,{'sign':'x','ui':g,'langs':['en','tr'],'fx':'wave','ks':'cap',**ls});p.evaluate('o=>OPEN(o)',{'act':1});p.wait_for_timeout(250);fit(p);p.evaluate(js);p.wait_for_timeout(700);fit(p);x=Image.open(io.BytesIO(p.screenshot())).convert('RGB');print('kb',g,p.errs[:1] if p.errs and '404' not in p.errs[0] else 'ok',x.size);p.context.close();return x
        def join(name,k,text):
            a=E(H_-k.height//2);a.js("S.del('theme');open_('chat')");a.wait(1100)
            a.js("t=>{const x=document.querySelector('.cmp textarea');x.value=t;x.oninput()}",text);a.wait(200);u=Image.open(io.BytesIO(a.p.screenshot())).convert('RGB');a.c.close()
            S=Image.new('RGB',(780,H_*2));S.paste(u,(0,0));S.paste(k,(0,H_*2-k.height));out(name,S)
        def out(name,i):
            i=i.resize((546,1092),Image.LANCZOS);i.save(f'{R}/site/{g}{name}.webp',quality=80,method=6);print(name,os.path.getsize(f'{R}/site/{g}{name}.webp'))
        t='السلام عليكم'
        join(1,kb("[...'السلام عليكم'].forEach(type)"),t)
        join(2,kb("openFind();setTimeout(()=>[...%s].forEach(type),300)"%json.dumps('ضحك' if g=='ar' else 'laugh'),{} if g=='ar' else {'ar':'0','lastLang':'en'}),'' if g=='ar' else '')
        a=E();a.js("wearTheme(TH.find(x=>x[0]==='نيون')[1]);go('look')");a.wait(1500);out(3,Image.open(io.BytesIO(a.p.screenshot())).convert('RGB'))
        a.js("go('me')");a.wait(900);out(4,Image.open(io.BytesIO(a.p.screenshot())).convert('RGB'))
        a.js("open_('shop')");a.wait(900);out(5,Image.open(io.BytesIO(a.p.screenshot())).convert('RGB'));print(a.errs[:3]);a.c.close()
    ims=[Image.open(f'{R}/site/{g}{i}.webp') for g in ('ar','en') for i in range(1,6)];S=Image.new('RGB',(5*566,2*1112),'#445')
    for i,m in enumerate(ims):S.paste(m,((i%5)*566,(i//5)*1112))
    S.resize((1698,1334)).save(R+'/try/site_s.png')
