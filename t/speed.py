# سرعة الكتابة على جهاز أندرويد: من الضغطة لين تبان على الشاشة
import sys;sys.path.insert(0,'t')
from dev import *
import collections,websocket,urllib.request
class Cdp:
    def __init__(s):
        u=[x for x in pages() if 'keyboard.html' in x.get('url','')][0]['webSocketDebuggerUrl'];s.w=websocket.create_connection(u,suppress_origin=True,timeout=40);s.n=0;s.events=None
    def cmd(s,m,p=None):
        s.n+=1;s.w.send(json.dumps({'id':s.n,'method':m,'params':p or {}}))
        while True:
            r=json.loads(s.w.recv())
            if r.get('id')==s.n:return r
            if s.events is not None:s.events.append(r)
    def drain(s,t):
        s.w.settimeout(t)
        try:
            while True:
                r=json.loads(s.w.recv());s.events.append(r)
                if r.get('method')=='Tracing.tracingComplete':break
        except Exception as x:print('drain',x)
boot();sh('am start -n com.mykb/.Main');wait(lambda:H("typeof begin==='function'"),60);ime();sh('am start -n com.mykb/.Main');time.sleep(3)
H("S.set('ui','ar');S.set('ob','x');S.set('seenV',VER);S.set('snd','1');location.reload()");time.sleep(5)
H("(()=>{document.body.innerHTML='<textarea style=\"position:fixed;top:40px;left:10px;width:90%;height:90px\"></textarea>';return 1})()");time.sleep(1)
for k in range(5):
    sh('input tap 300 200');time.sleep(3)
    if 'mInputShown=true' in sh('dumpsys input_method | grep mInputShown'):break
time.sleep(9)
K("window.__ev=[];new PerformanceObserver(l=>{for(const e of l.getEntries())if(e.name==='pointerdown'||e.name==='pointerup')__ev.push([e.name,e.duration,e.processingStart-e.startTime,e.processingEnd-e.processingStart])}).observe({type:'event',durationThreshold:16,buffered:false});window.__lt=[];new PerformanceObserver(l=>{for(const e of l.getEntries())__lt.push(Math.round(e.duration))}).observe({type:'longtask'});1")
import dev
h=int(re.search(r'(\d+)x(\d+)',sh('wm size')).group(2)) if False else 0
pos=json.loads(K("JSON.stringify([...'السلام عليكم كيف حالك يا صديقي انا بخير والحمدلله'].map(c=>{const k=keys.find(k=>k.out===c).el.getBoundingClientRect();return [k.left+k.width/2,k.top+k.height/2]}))"))
ih=float(K('innerHeight'));W=1520
# مكان الكيبورد من تحت
top=None
for nav in (0,24*dev.D,48*dev.D,16*dev.D):
    K("window.__y=-1;addEventListener('pointerdown',e=>__y=e.clientY,{capture:true,once:true});1");x,y=pos[1];sh(f'input tap {int(x*dev.D)} {int(W-nav-ih*dev.D+y*dev.D)}');time.sleep(.5);v=float(K('__y'))
    if v>=0:top=W-nav-ih*dev.D+(y-v)*dev.D;break
print('top',top);K('clearLine();__ev.length=0;__lt.length=0;1')
PROF=Cdp();PROF.cmd('Profiler.enable');PROF.cmd('Profiler.setSamplingInterval',{'interval':500});PROF.cmd('Profiler.start');TR=PROF.cmd('Tracing.start',{'categories':'devtools.timeline,toplevel,cc,viz,gpu,disabled-by-default-devtools.timeline','transferMode':'ReportEvents'});print('trace',str(TR)[:200])
for r in range(3):
    sh(' && '.join(f'input tap {int(x*dev.D)} {int(top+y*dev.D)}' for x,y in pos),180)
time.sleep(2);r=PROF.cmd('Profiler.stop')['result']['profile'];by={n['id']:n for n in r['nodes']};self_=collections.Counter()
for s,d in zip(r['samples'],r['timeDeltas']):
    f=by[s]['callFrame'];self_[f['functionName']+':'+str(f['lineNumber'])+':'+str(f['columnNumber'])]+=d/1000
print('النتيجة دوال',[(k,round(v)) for k,v in self_.most_common(22)])
ev_=[];PROF.events=ev_;PROF.cmd('Tracing.end');PROF.drain(8)
T=[x for m in ev_ if m.get('method')=='Tracing.dataCollected' for x in m['params']['value']]
nm={(x['pid'],x['tid']):x['args'].get('name') for x in T if x.get('name')=='thread_name'}
tot=collections.Counter();cnt=collections.Counter()
for x in T:
    if x.get('ph')=='X':k=(nm.get((x['pid'],x['tid']),'?'),x['name']);tot[k]+=x.get('dur',0)/1000;cnt[k]+=1
print('النتيجة تتبع',len(T))
for k,v in tot.most_common(60):print('النتيجة ت',k,round(v),cnt[k])
e=json.loads(K('JSON.stringify(__ev)'));lt=K('JSON.stringify(__lt)')
def q(v,p):v=sorted(v);return v[min(len(v)-1,int(len(v)*p))] if v else 0
for n in('pointerdown','pointerup'):
    a=[x for x in e if x[0]==n];print('النتيجة سرعة',n,'عدد',len(a),'وسط',q([x[1] for x in a],.5),'أبطأ 5%',q([x[1] for x in a],.95),'انتظار',round(q([x[2] for x in a],.5)),'شغل',round(q([x[3] for x in a],.5),1))
print('النتيجة مهام طويلة',lt);print('نص',H("document.querySelector('textarea').value")[:120])
