# يرسم الإطارات والأغلفة من src/art/frames.js ويحفظها صور webp داخل assets/fr. يحتاج playwright و pillow
import json,base64,io,os,re,glob
from PIL import Image
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));O=R+'/assets/fr/'
num=lambda s:re.sub(r'(?<=\d\.\d)00(?=\D)','',s)
js=num(open(R+'/src/art/frames.js',encoding='utf-8').read())
DRAW='''async([u,w,h])=>{const i=new Image();i.src=u.replace(/^url\\("|"\\)$/g,'');await i.decode();const c=document.createElement('canvas');c.width=w;c.height=h;c.getContext('2d').drawImage(i,0,0,w,h);return c.toDataURL('image/png').split(',')[1]}'''
os.makedirs(O,exist_ok=True)
for f in glob.glob(O+'*.webp'):os.remove(f)
tot=0
def save(n,b,q):
    global tot
    i=Image.open(io.BytesIO(base64.b64decode(b)));i.save(O+n+'.webp',quality=q,alpha_quality=92,method=6);tot+=os.path.getsize(O+n+'.webp')
with sync_playwright() as pw:
    b=pw.chromium.launch();p=b.new_page(viewport={'width':1000,'height':375},device_scale_factor=1);p.set_content('<body style="margin:0"></body>')
    p.add_script_tag(content="const own=(o,k)=>o&&Object.prototype.hasOwnProperty.call(o,k)?o[k]:undefined;"+js+"\nwindow.FRAMES=FRAMES;window.COVERS=COVERS;window.frameParts=frameParts;")
    F={}
    for id in p.evaluate('Object.keys(FRAMES)'):
        x=p.evaluate('i=>frameParts(i)',id);n=round(x['b']*2*3.9);m=round(x['b']*2*2.9)
        save(id,p.evaluate(DRAW,[x['all'],m,m]),90)
        for k,l in enumerate(x['l']):save(id+str(k),p.evaluate(DRAW,[l['u'],n,n]),88)
        F[id]={'b':x['b'],'l':[[l['c'],l['o']] for l in x['l']]}
    F['covers']=p.evaluate('Object.keys(COVERS)')
    for c in F['covers']:
        p.evaluate("c=>{document.body.innerHTML='<div style=\"width:1000px;height:375px\"></div>';document.body.firstChild.style.background=COVERS[c]()}",c);p.wait_for_timeout(120)
        i=Image.open(io.BytesIO(p.screenshot())).convert('RGB');i.save(O+'c_'+c+'.webp',quality=84,method=6);tot+=os.path.getsize(O+'c_'+c+'.webp')
json.dump(F,open(R+'/src/art/fr.json','w'),separators=(',',':'));print(len(os.listdir(O)),'صورة',tot,'بايت');print(json.dumps(F)[:600])
