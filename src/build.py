# يجمع المصدر في ملفين: keyboard.html و home.html، ويولّد ملفات الترجمة
import re,base64,os,sys,json,glob
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));S=R+'/src/'
rd=lambda p:open(S+p,encoding='utf-8').read()
num=lambda s:re.sub(r'(?<=\d\.\d)00(?=\D)','',s)          # 2.500 ← 2.5
b64=lambda p,m:f'data:{m};base64,'+base64.b64encode(open(S+p,'rb').read()).decode()
HEAD='''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,minimum-scale=1,viewport-fit=cover">
<title>SwiftType</title>
<style>
%s</style>
<script>try{var u=localStorage.getItem('ui');if(u&&u!=='ar'&&/^[a-z]{2,3}$/.test(u))document.write('<script src="l/'+u+'.js"><\\/script>')}catch(e){}</script>
</head>
<body>
'''
V=json.load(open(R+'/version.json',encoding='utf-8'))['v'];LV=re.search(r"const LOG=\[\s*\['([\d.]+)'",rd('app/9-me.js'))[1]
assert V==LV==re.search(r"const VER='([\d.]+)'",rd('shared.js'))[1]==re.search(r"versionName '([\d.]+)'",open(R+'/android/app/build.gradle').read())[1],('رقم النسخة مختلف، أو قائمة «وش الجديد» ناقصة',V,LV)
shared=num(rd('shared.js'));decor=rd('decor.js')
kbhtml='<div id="kb"><div id="fx" hidden></div><div id="in"><div id="bar"></div><div id="res" hidden></div><div id="trb" hidden></div><div id="body"><div id="k"></div><div id="panel" hidden></div></div></div><div id="side" hidden></div><div id="rz" hidden></div><div id="tip"></div><div id="toast" role="status"></div></div>\n'
kb=HEAD%rd('kb/kb.css')+kbhtml+'<script>\n'+rd('kb/words.js')+'\n'+shared+decor+num(rd('kb/kb.js')).replace('/*EMOJI*/',rd('kb/emoji.js')).replace('/*TOOLS*/',rd('kb/tools.js'))+'</script>\n</body>\n</html>\n'
open(R+'/keyboard.html','w',encoding='utf-8').write(kb)
if os.path.exists(S+'app/app.html'):
    js=''.join(num(open(f,encoding='utf-8').read()) for f in sorted(glob.glob(S+'app/*.js')))
    js=js.replace('/*FR*/{}',json.dumps(json.load(open(S+'art/fr.json')),separators=(',',':')).replace('null','""'))
    js=js.replace('/*SKIN*/',b64('app/skin.png','image/png')).replace('/*PFP*/',b64('app/pfp.webp','image/webp'))
    # دليل التطبيق مشترك مع سيرفر الذكاء الاصطناعي (مجلد ai)
    ai=lambda n:open(R+'/ai/'+n,encoding='utf-8').read()
    js=js.replace('/*HELPJS*/',re.sub(r'(?m)^export ','',ai('help.js')+ai('talk.js'))+'return {HELP,rank,plain,named,forBot}')
    url=ai('url.txt').strip() if os.path.exists(R+'/ai/url.txt') else ''
    js=js.replace('/*AIURL*/',url).replace('/*BOTPIC*/',re.search(r"FACE = '([^']+)'",ai('face.js'))[1])
    w=rd('app/8-w-mod.js');one=lambda n,a,b:re.search(re.escape(a)+r'([\s\S]*?)'+re.escape(b),w)[1]
    open(R+'/ai/bad.js','w',encoding='utf-8').write('// ينولد من قائمة الشات (src/app/8-w-mod.js)\nexport const BADW = '+json.dumps(one('BADW',"new Set('","'.split").split(),ensure_ascii=False)+';\nexport const BADP = '+one('BADP','BADP=','.map(norm)')+';\n')
    if '/*RULES*/' in js:js=js.replace("'/*RULES*/'",json.dumps(open(R+'/firebase-rules.json',encoding='utf-8').read(),ensure_ascii=False))
    home=HEAD%(rd('app/app.css').replace('/*PFP*/',b64('app/pfp.webp','image/webp')).replace('/*SKIN*/',b64('app/skin.png','image/png')))+rd('app/app.html')+'<script>\n'+shared+decor+js+'</script>\n</body>\n</html>\n'
    open(R+'/home.html','w',encoding='utf-8').write(home)
    print('home.html',len(home.encode()))
print('keyboard.html',len(kb.encode()))
# الترجمات: src/tr/<lang>.txt كل سطر: عربي ثم Tab ثم الترجمة
keys=set()
for f in ['shared.js','decor.js','kb/kb.js','kb/emoji.js','kb/tools.js']+['app/'+os.path.basename(x) for x in glob.glob(S+'app/*.js')]:
    if os.path.exists(S+f):
        t=rd(f)
        for m in re.finditer(r"\bT\(",t):                    # أول معامل كامل، حتى لو كان شرط: T(a?'…':'…')
            i=m.end();d=0;q=None;arg=''
            while i<len(t):
                c=t[i]
                if q:
                    if c=='\\':arg+=t[i:i+2];i+=2;continue
                    if c==q:q=None
                elif c in "'`\"":q=c
                elif c in '([{':d+=1
                elif c in ')]}':
                    if not d:break
                    d-=1
                elif c==',' and not d:break
                arg+=c;i+=1
            for x in re.findall(r"'((?:[^'\\]|\\.)*)'",arg):
                if re.search('[\u0600-\u06ff]',x):keys.add(x.replace("\\'","'"))
extra=S+'tr/keys.txt'                                     # نصوص تنترجم من جداول (أسماء السمات والأقسام)
if os.path.exists(extra):keys|={l for l in open(extra,encoding='utf-8').read().split('\n') if l.strip() and not l.startswith('#')}
# نصوص داخل جداول (مثل سجل التحديثات): أي نص عربي بالكود وله ترجمة يدخل، حتى لو ما ينادى T عليه مباشرة
have={ln.split('\t',1)[0].strip() for f in glob.glob(S+'tr/*.tr') for ln in open(f,encoding='utf-8') if '\t' in ln and not ln.startswith('#')}
for f in [S+'shared.js']+glob.glob(S+'app/*.js')+glob.glob(S+'kb/*.js'):
    t=re.sub(r'/\*[\s\S]*?\*/','',open(f,encoding='utf-8').read())
    keys|={x for x in re.findall(r"'((?:[^'\\\n]|\\.)*)'",t) if x in have and re.search('[\u0600-\u06ff]',x)}
os.makedirs(R+'/assets/l',exist_ok=True)
for f in sorted(glob.glob(S+'tr/*.tr')):
    l=os.path.basename(f)[:-3];d={}
    for ln in open(f,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if '\t' in ln and not ln.startswith('#'):a,b=ln.split('\t',1);d[a.strip().replace('\\n','\n')]=b.strip().replace('\\n','\n')
    miss=sorted(k for k in keys if k not in d);old=[k for k in d if k not in keys]
    bad=[k for k in d if k in keys and sorted(re.findall(r'\{\w+\}',k))!=sorted(re.findall(r'\{\w+\}',d[k]))]
    open(f'{R}/assets/l/{l}.js','w',encoding='utf-8').write('window.TR='+json.dumps({k:v for k,v in d.items() if k in keys},ensure_ascii=False,separators=(',',':'))+';\n')
    print(l,len(d),'ناقص',len(miss),'زايد',len(old),'خلل',bad[:5])
    if '-v' in sys.argv:print('\n'.join(miss))
open(S+'tr/all_keys.txt','w',encoding='utf-8').write('\n'.join(sorted(keys)))
print('keys',len(keys))
