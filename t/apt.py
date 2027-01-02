# أدوات فحص صفحة التطبيق محلياً مع خادم وهمي
import json,sys,os
from kbt import *
from fakefb import FB,serve as fbserve
SRC=open(R+'/home.html',encoding='utf-8').read().replace("const FB={key:'',url:'',g:''}","const FB={key:'kTestKeyTestKeyTestKey0',url:'https://fake-default-rtdb.europe-west1.firebasedatabase.app',g:'g'}")
assert "key:'kTest" in SRC
open(R+'/try/home_t.html','w',encoding='utf-8').write(SRC)
class Phone:
    def __init__(s,b,fb,port,w=390,h=844,scale=2,ls=None,st=None,reduced=True,ai=None):
        s.c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=scale,has_touch=True,is_mobile=True,reduced_motion='reduce' if reduced else 'no-preference');s.p=s.c.new_page();s.errs=[]
        s.p.on('pageerror',lambda e:s.errs.append(str(e)+'\n'+(e.stack or '')[:700]));s.p.on('console',lambda m:m.type in('error','warning') and s.errs.append(m.text))
        s.p.add_init_script(f'window.FBPORT={port};window.AIPORT={ai.port if ai else 0};');s.p.add_init_script(path=R+'/t/app.js')
        if st:s.p.add_init_script('Object.assign(window.__app,'+json.dumps(st)+')')
        s.p.goto(f'http://127.0.0.1:{PORT}/icon.png')
        base={'ui':'ar','ob':'x','skip':'1','seenV':json.load(open(R+'/version.json'))['v']};base.update(ls or {})
        s.p.evaluate('o=>{for(const k in o)if(o[k]!==null)localStorage.setItem(k,typeof o[k]==="string"?o[k]:JSON.stringify(o[k]))}',base)
        s.load()
    def load(s):
        s.p.goto(f'http://127.0.0.1:{PORT}/home_t.html');s.p.wait_for_timeout(350)
    def js(s,c,*a):return s.p.evaluate(c,*a)
    def shot(s,n,full=False):
        s.p.wait_for_timeout(120);f=f'{R}/try/{n}.png';s.p.screenshot(path=f,full_page=full);return f
    def tap(s,t,exact=False):
        l=s.p.get_by_text(t,exact=exact).locator('visible=true').last;l.click(timeout=4000);s.p.wait_for_timeout(130)
    def btn(s,t):
        s.p.get_by_role('button',name=t).locator('visible=true').last.click(timeout=4000);s.p.wait_for_timeout(130)
    def wait(s,ms=200):s.p.wait_for_timeout(ms)
    def text(s):return s.js('document.body.innerText')
def sheet(files,out,cols=4,scale=.5,bg='#445'):
    from PIL import Image
    ims=[Image.open(f).convert('RGB') for f in files];W=max(i.width for i in ims);rows=(len(ims)+cols-1)//cols;hs=[max(i.height for i in ims[r*cols:(r+1)*cols]) for r in range(rows)]
    S=Image.new('RGB',(W*cols+20*(cols-1),sum(hs)+20*(rows-1)),bg);y=0
    for r in range(rows):
        for c,i in enumerate(ims[r*cols:(r+1)*cols]):S.paste(i,(c*(W+20),y))
        y+=hs[r]+20
    S=S.resize((int(S.width*scale),int(S.height*scale)));S.save(out);print(out,S.size)
