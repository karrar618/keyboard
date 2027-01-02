# خادم Firebase وهمي للفحص المحلي: حسابات + قاعدة بيانات + قناة مباشرة. القواعد الحقيقية تنفحص في Actions
import base64,http.server,threading,json,time,re,urllib.parse,copy,queue
class FB:
    def __init__(s):
        s.db={};s.users={};s.subs=[];s.oob=[];s.lock=threading.RLock();s.n=0;s.old=False;s.deny=set();s.log=[];s.delay=0;s.down=False;s.last=0
    def now(s):
        t=max(int(time.time()*1000),s.last+1);s.last=t;return t
    def get(s,p):
        o=s.db
        for k in p:
            if not isinstance(o,dict) or k not in o:return None
            o=o[k]
        return o
    def ts(s,v,t):
        if isinstance(v,dict):
            if v=={'.sv':'timestamp'}:return t
            r={k:s.ts(x,t) for k,x in v.items()};return {k:x for k,x in r.items() if x is not None} or None
        return v
    def put(s,p,v):
        if not p:s.db=v or {};return
        o=s.db;chain=[]
        for k in p[:-1]:
            if not isinstance(o.get(k),dict):
                if v is None:return
                o[k]={}
            chain.append((o,k));o=o[k]
        if v is None:
            o.pop(p[-1],None)
            for q,k in reversed(chain):
                if q[k]=={}:q.pop(k)
        else:o[p[-1]]=v
    def view(s,p,q):
        v=s.get(p)
        if not q.get('orderBy') or not isinstance(v,dict):return copy.deepcopy(v)
        by=json.loads(q['orderBy']);
        val=(lambda k,x:k) if by=='$key' else (lambda k,x:x) if by=='$value' else (lambda k,x:x.get(by) if isinstance(x,dict) else None)
        L=sorted(v.items(),key=lambda a:((val(*a) is not None),val(*a) if isinstance(val(*a),(int,float,str)) else 0,a[0]))
        if 'startAt' in q:L=[a for a in L if val(*a) is not None and val(*a)>=json.loads(q['startAt'])]
        if 'endAt' in q:L=[a for a in L if val(*a) is not None and val(*a)<=json.loads(q['endAt'])]
        if 'limitToLast' in q:L=L[-int(q['limitToLast']):]
        return copy.deepcopy(dict(L)) or None
    def fire(s,before):
        for b in list(s.subs):
            n=s.view(b['p'],b['q'])
            if n==b['v']:continue
            o=b['v'];b['v']=n
            if isinstance(o,dict) and isinstance(n,dict):
                for k in list(o):
                    if k not in n:b['out'].put(('put',{'path':'/'+k,'data':None}))
                for k in n:
                    if o.get(k)!=n[k]:b['out'].put(('put',{'path':'/'+k,'data':n[k]}))
            else:b['out'].put(('put',{'path':'/','data':n}))
def serve(fb):
    class H(http.server.BaseHTTPRequestHandler):
        protocol_version='HTTP/1.1'
        def log_message(s,*a):pass
        def out(s,st,o):
            b=json.dumps(o).encode();s.send_response(st);s.send_header('Content-Type','application/json');s.send_header('Access-Control-Allow-Origin','*');s.send_header('Access-Control-Allow-Headers','*');s.send_header('Access-Control-Allow-Methods','*');s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
        def do_OPTIONS(s):s.out(200,{})
        def body(s):
            n=int(s.headers.get('Content-Length') or 0);r=s.rfile.read(n).decode();return json.loads(r) if r else None
        def uid(s,q):
            t=q.get('auth','');m=re.match(r'tok:(\w+):',t);return m[1] if m else None
        def go(s,meth):
            u=urllib.parse.urlparse(s.path);q=dict(urllib.parse.parse_qsl(u.query));p=u.path
            if fb.delay:time.sleep(fb.delay)
            fb.log.append((meth,p,q.get('orderBy','')))
            if p.startswith('/auth/'):return s.auth(p[6:],s.body())
            assert p.startswith('/db/') and p.endswith('.json'),p
            k=[urllib.parse.unquote(x) for x in p[4:-5].split('/') if x];me=s.uid(q)
            if meth!='STREAM':b=s.body()
            if not me or me not in fb.users:return s.out(401,{'error':'Permission denied'})
            root=k[0] if k else ''
            if fb.old and root in('g','u','e','s','o','gl','r','gp','cfg') or root in fb.deny:return s.out(401,{'error':'Permission denied'})
            if fb.old and q.get('orderBy') and q['orderBy']!='"$key"':return s.out(400,{'error':'Index not defined'})
            with fb.lock:
                t=fb.now()
                if meth=='GET':
                    v=fb.view(k,q)
                    if q.get('shallow') and isinstance(v,dict):v={a:True for a in v}
                    return s.out(200,v)
                if meth=='STREAM':
                    sub={'p':k,'q':q,'v':fb.view(k,q),'out':queue.Queue()};fb.subs.append(sub)
                else:
                    if meth=='PATCH':
                        for a,x in (b or {}).items():
                            ks=[z for z in a.split('/') if z]
                            if fb.old and ks and (k+ks)[0] in('g','u','e','s','o','gl','r'):return s.out(401,{'error':'Permission denied'})
                            if (k+ks)[0] in fb.deny:return s.out(401,{'error':'Permission denied'})
                        for a,x in (b or {}).items():fb.put(k+[z for z in a.split('/') if z],fb.ts(x,t))
                        r=b
                    elif meth=='PUT':
                        r=fb.ts(b,t)
                        if root=='n' and fb.get(k) not in(None,me):return s.out(401,{'error':'Permission denied'})
                        fb.put(k,r)
                    elif meth=='POST':
                        fb.n+=1;kk='-N%06d'%fb.n;fb.put(k+[kk],fb.ts(b,t));r={'name':kk}
                    else:fb.put(k,None);r=None
                    fb.fire(None);return s.out(200,r)
            s.send_response(200);s.send_header('Content-Type','text/event-stream');s.send_header('Access-Control-Allow-Origin','*');s.send_header('Connection','close');s.end_headers()
            try:
                def ev(a,d):s.wfile.write(f'event: {a}\ndata: {json.dumps(d)}\n\n'.encode());s.wfile.flush()
                ev('put',{'path':'/','data':sub['v']})
                while True:
                    try:x=sub['out'].get(timeout=15)
                    except queue.Empty:ev('keep-alive',None);continue
                    if x is None:break
                    ev(*x)
            except Exception:pass
            finally:
                if sub in fb.subs:fb.subs.remove(sub)
            s.close_connection=True
        def tokens(s,u,**x):
            fb.n+=1;return {'idToken':f'tok:{u}:{fb.n}.'+base64.urlsafe_b64encode(json.dumps({'user_id':u,'iat':int(time.time())}).encode()).decode().rstrip('=')+'.s','refreshToken':'ref:'+u,'localId':u,'email':fb.users[u]['email'],**x}
        def auth(s,a,b):
            E=lambda c,st=400:s.out(st,{'error':{'message':c}})
            by=lambda e:next((u for u,x in fb.users.items() if x['email'].lower()==e.lower()),None)
            tk=lambda t:(re.match(r'tok:(\w+):',t or '') or [0,None])[1]
            with fb.lock:
                if a=='token':
                    u=b['refresh_token'][4:]
                    if u not in fb.users:return E('TOKEN_EXPIRED')
                    r=s.tokens(u);return s.out(200,{'id_token':r['idToken'],'refresh_token':r['refreshToken'],'user_id':u})
                if a=='signUp':
                    if 'email' not in b: # هوية مجهولة
                        if getattr(fb,'no_anon',False):return E('ADMIN_ONLY_OPERATION')
                        fb.n+=1;u='anon%dx'%fb.n;fb.users[u]={'email':'','ok':False,'pv':[]};return s.out(200,s.tokens(u))
                    if by(b['email']):return E('EMAIL_EXISTS')
                    if len(b['password'])<6:return E('WEAK_PASSWORD : Password should be at least 6 characters')
                    fb.n+=1;u='u%dx'%fb.n;fb.users[u]={'email':b['email'],'pw':b['password'],'ok':False,'pv':['password']};return s.out(200,s.tokens(u))
                if a=='signInWithPassword':
                    u=by(b['email'])
                    if not u or fb.users[u].get('pw')!=b['password']:return E('INVALID_LOGIN_CREDENTIALS')
                    return s.out(200,s.tokens(u))
                if a=='signInWithIdp':
                    e=urllib.parse.parse_qs(b['postBody'])['id_token'][0].replace('g:','');u=tk(b.get('idToken'))
                    if u:fb.users[u]['pv'].append('google.com');return s.out(200,s.tokens(u))
                    u=by(e)
                    if not u:fb.n+=1;u='u%dx'%fb.n;fb.users[u]={'email':e,'ok':True,'pv':['google.com']}
                    return s.out(200,s.tokens(u,displayName='Karrar Test',emailVerified=True))
                if a=='lookup':
                    u=tk(b.get('idToken'))
                    if u not in fb.users:return E('USER_NOT_FOUND')
                    x=fb.users[u];return s.out(200,{'users':[{'localId':u,'email':x['email'],'emailVerified':x['ok'],'providerUserInfo':[{'providerId':p} for p in x['pv']]}]})
                if a=='sendOobCode':fb.oob.append(b);return s.out(200,{})
                if a=='update':
                    u=tk(b.get('idToken'));x=fb.users[u]
                    if x.get('stale'):return E('CREDENTIAL_TOO_OLD_LOGIN_AGAIN')
                    x['pw']=b['password'];x['pv']=list(set(x['pv']+['password']));return s.out(200,s.tokens(u))
                if a=='delete':fb.users.pop(tk(b['idToken']),None);return s.out(200,{})
            return E('?')
        def do_GET(s):s.go('STREAM' if 'event-stream' in (s.headers.get('Accept') or '') else 'GET')
        def do_POST(s):
            o=s.headers.get('X-HTTP-Method-Override');s.go(o or 'POST')
        def do_PATCH(s):s.go('PATCH')
        def do_PUT(s):s.go('PUT')
        def do_DELETE(s):s.go('DELETE')
    class S(http.server.ThreadingHTTPServer):
        daemon_threads=True
        def handle_error(s,*a):pass
    x=S(('127.0.0.1',0),H);threading.Thread(target=x.serve_forever,daemon=True).start();return x.server_address[1]
