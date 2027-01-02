# سيرفر الذكاء الاصطناعي للفحص المحلي
import subprocess,json,urllib.request,socket,os,atexit
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL='https://keyboard.test.workers.dev'
class AI:
    def __init__(s,fbport=None,DB=None,IDT=None,STK=None,NS=''):
        k=socket.socket();k.bind(('127.0.0.1',0));s.port=k.getsockname()[1];k.close();b=f'http://127.0.0.1:{fbport}'
        s.p=subprocess.Popen(['node',R+'/t/ai_srv.mjs',R+'/ai',str(s.port),DB or b+'/db',IDT or b+'/auth/',STK or b+'/auth/token',NS],stdout=subprocess.PIPE,text=True);assert s.p.stdout.readline().strip()=='ready';atexit.register(s.p.kill)
    def req(s,path,b=None,ip='1.1.1.1',raw=None):
        r=urllib.request.Request(f'http://127.0.0.1:{s.port}{path}',data=raw.encode() if raw is not None else json.dumps(b).encode() if b is not None else None,headers={'x-ip':ip})
        try:
            with urllib.request.urlopen(r,timeout=60) as x:t=x.read().decode();st=x.status
        except urllib.error.HTTPError as e:t=e.read().decode();st=e.code
        try:return st,json.loads(t)
        except Exception:return st,t
    def ctl(s,**k):return s.req('/__ctl',k)[1]
    def mem(s,**k):return s.req('/__mem',k)
    def cron(s):return s.req('/__cron')[1]['n']
