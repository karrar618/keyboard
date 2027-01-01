# أدوات خادم Firebase التجريبي (المحاكي الرسمي)
import json,urllib.request,urllib.error,urllib.parse,time
P='swifttype-bd50e';NS=P+'-default-rtdb';A='http://127.0.0.1:9099/identitytoolkit.googleapis.com/v1/';D='http://127.0.0.1:9000'
def req(m,u,b=None,h={}):
    r=urllib.request.Request(u,method=m,data=None if b is None else json.dumps(b).encode(),headers={'Content-Type':'application/json',**h})
    try:
        with urllib.request.urlopen(r,timeout=20) as x:return x.status,json.loads(x.read() or b'null')
    except urllib.error.HTTPError as e:
        t=e.read().decode()
        try:return e.code,json.loads(t)
        except Exception:return e.code,t
def db(m,p,b=None,tok=None,q=''):
    h={} if tok else {'Authorization':'Bearer owner'}
    return req(m,f"{D}{p}.json?ns={NS}{'&auth='+tok if tok else ''}{q}",b,h)
def up(email,pw='secret1',ok=False):
    s,r=req('POST',A+'accounts:signUp?key=x',{'email':email,'password':pw,'returnSecureToken':True});assert s==200,(s,r);u=r['localId']
    if ok:
        s,x=req('POST',A+f'projects/{P}/accounts:update',{'localId':u,'emailVerified':True},{'Authorization':'Bearer owner'});assert s==200,(s,x)
        s,r=req('POST',A+'accounts:signInWithPassword?key=x',{'email':email,'password':pw,'returnSecureToken':True});assert s==200,(s,r)
    return u,r['idToken']
def ready(n=60):
    for i in range(n):
        try:
            if db('GET','/')[0]==200 and req('GET','http://127.0.0.1:9099/')[0]==200:return True
        except Exception as e:pass
        time.sleep(2)
    return False
