"""قياس سرعة الكتابة: معالج مبطّأ مثل جوال ضعيف + القاموس الكبير الحقيقي + قاموس متعلَّم كبير"""
import os,sys,json,random,collections
sys.path.insert(0,os.path.dirname(__file__))
from kbt import *
WDIR=os.environ.get('WDIR','/home/claude/dl/words31/assets/w')
RATE=float(os.environ.get('RATE','6'))
TEXT='السلام عليكم كيف حالك يا صديقي انا بخير والحمدلله شلونك اخبارك اليوم تعال نلعب جولة ثانية بعد شوي لا تتاخر علينا'
random.seed(1)
AB='ابتثجحخدذرزسشصضطظعغفقكلمنهوي'
words=set()
while len(words)<1500:words.add('ا'+''.join(random.choice(AB) for _ in range(random.randint(1,6))))
U={'ar':{w:random.randint(1,40) for w in words}}
wl=list(words);B={'ar':{random.choice(wl):{random.choice(wl):random.randint(1,9) for _ in range(6)} for _ in range(700)}}
HOOK='''()=>{window.__t={};window.__long=[];
 try{new PerformanceObserver(l=>{for(const e of l.getEntries())__long.push(Math.round(e.duration))}).observe({type:'longtask'})}catch(e){}
 for(const n of ['type','suggest','drawBar','draw','convert','show','learn','dict','layout','paint','snapSoon','later']){const f=window[n];if(typeof f!=='function')continue;
  window[n]=function(){const a=performance.now();try{return f.apply(this,arguments)}finally{const d=performance.now()-a,s=__t[n]||(__t[n]={c:0,sum:0,max:0});s.c++;s.sum+=d;if(d>s.max)s.max=d}}}}'''
def prof(cdp):
    r=cdp.send('Profiler.stop')['profile']
    by={n['id']:n for n in r['nodes']};self=collections.Counter()
    for s,d in zip(r['samples'],r['timeDeltas']):
        f=by[s]['callFrame'];self[(f['functionName'] or '(anon)')+':'+str(f['lineNumber'])+':'+str(f['columnNumber'])]+=d
    return [(k,round(v/1000)) for k,v in self.most_common(14)]
def run(b,title,ls,text,**o):
    p=page(b,390,420)
    p.route('**/w/*.js',lambda r:r.fulfill(path=os.path.join(WDIR,r.request.url.split('/w/')[1]),content_type='text/javascript') if os.path.exists(os.path.join(WDIR,r.request.url.split('/w/')[1])) else r.fulfill(status=404,body=''))
    cdp=p.context.new_cdp_session(p)
    open_kb(p,ls,**o)
    p.evaluate(HOOK);cdp.send('Emulation.setCPUThrottlingRate',{'rate':RATE})
    p.wait_for_timeout(5000)
    n=p.evaluate("dict('ar').w.length")
    load=p.evaluate('__long.splice(0)')
    p.evaluate('for(const k in __t)delete __t[k]')
    cdp.send('Profiler.enable');cdp.send('Profiler.setSamplingInterval',{'interval':200});cdp.send('Profiler.start')
    for c in text:
        tap(p,c)
    p.wait_for_timeout(2500)
    top=prof(cdp);long_=p.evaluate('__long');t=p.evaluate('__t')
    print(f'\n===== {title}: كلمات القاموس {n}، حروف {len(text)}')
    print('مهام طويلة أثناء تحميل القاموس (ms):',load)
    print('مهام طويلة أثناء الكتابة (ms):',long_)
    for k,v in sorted(t.items(),key=lambda x:-x[1]['sum']):print(f"  {k:9} n={v['c']:4} متوسط={v['sum']/max(1,v['c']):7.1f} أقصى={v['max']:7.1f}")
    print('  أثقل الدوال (ms):',top)
    if p.errs:print('أخطاء',p.errs[:3])
    p.context.close()
with sync_playwright() as pw:
    b=pw.chromium.launch()
    big={'ob':'x','ui':'ar','user':U,'pairs':B}
    only=sys.argv[1:] or ['app','game','long']
    if 'app' in only:run(b,'تطبيق عادي، قاموس متعلّم كبير',big,TEXT[:60],pkg='com.instagram.android',name='Instagram')
    if 'new' in only:run(b,'تطبيق عادي، مستخدم جديد',{'ob':'x','ui':'ar'},TEXT[:60],pkg='com.instagram.android',name='Instagram')
    if 'game' in only:run(b,'لعبة، سطر طويل',big,TEXT[:60],game=1,pkg='com.game',name='لعبة')
    if 'long' in only:run(b,'لعبة، رسالة طويلة جداً',big,(TEXT+' ')*3,game=1,pkg='com.game',name='لعبة')
    b.close()
