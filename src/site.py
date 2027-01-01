# يبني صفحة التحميل index.html من site.html بأيقونات التطبيق نفسها
import re,os,json
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
num=lambda s:re.sub(r'(?<=\d\.\d)00(?=\D)','',s)
ic=open(R+'/src/shared.js',encoding='utf-8').read();g=lambda n:re.search(r"\b"+n+r":'([^']*<[^']*)'",ic)[1]
s=open(R+'/src/site.html',encoding='utf-8').read()
s=s.replace('/*IC*/',','.join(f"{k}:'{g(v)}'" for k,v in dict(game='game',clip='shot',short='short',talk='talk',calc='num',globe='globe',tr='tr',load='load').items()))
open(R+'/index.html','w',encoding='utf-8').write(num(s));print('index.html',len(s))
