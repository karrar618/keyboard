# يستخرج الملفات من سجل الفحص: python3 get.py RUN OUTDIR [فلتر اسم الوظيفة]
import subprocess,sys,json,base64,os,re
run,out=sys.argv[1],sys.argv[2];flt=sys.argv[3] if len(sys.argv)>3 else ''
R='repos/karrar618/keyboard/actions'
jobs=json.loads(subprocess.run(['gh','api',f'{R}/runs/{run}/jobs?per_page=60'],capture_output=True,text=True).stdout)['jobs']
os.makedirs(out,exist_ok=True)
for j in jobs:
    print('##',j['name'],j['status'],j['conclusion'])
    if flt not in j['name']:continue
    t=subprocess.run(['gh','api',f"{R}/jobs/{j['id']}/logs"],capture_output=True).stdout.decode('utf-8','replace')
    t=re.sub(r'(?m)^\d{4}-\d\d-\d\dT[\d:.]+Z ?','',t);n=re.sub(r'[^\w.-]+','_',j['name']);rest=[];cur=None;buf=[]
    for l in t.split('\n'):
        l=l.rstrip('\r')
        if l.startswith('@@FILE '):cur=l[7:].strip();buf=[]
        elif l.startswith('@@END') and cur:
            try:
                b=base64.b64decode(''.join(buf));p=os.path.join(out,(n+'_' if not cur.endswith('.txz') else '')+cur);open(p,'wb').write(b);print('  file',p,len(b))
            except Exception as e:print('  bad',cur,e)
            cur=None
        elif cur:buf.append(l.strip())
        else:rest.append(l)
    open(os.path.join(out,n+'.log'),'w').write('\n'.join(rest))
