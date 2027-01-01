# أدوات فحص صفحة الكيبورد محلياً
import http.server,threading,functools,os,time
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def handle(s):
        try:super().handle()
        except (BrokenPipeError,ConnectionResetError):pass
    def log_message(s,*a):pass
    def translate_path(s,p):
        p=p.split('?')[0].split('#')[0].lstrip('/')
        a=os.path.join(R,p)
        for a in (a,os.path.join(R,'try',p) if p.endswith('_t.html') else a,os.path.join(R,'src',p) if p=='icon.png' else a,os.path.join(R,'assets',p)):
            if os.path.exists(a):return a
        return a
def serve():
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=s.serve_forever,daemon=True).start();return s.server_address[1]
PORT=serve()
def page(b,w=390,h=330,scale=2,**k):
    c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=scale,has_touch=True,is_mobile=True,**k)
    p=c.new_page();p.errs=[]
    p.on('pageerror',lambda e:p.errs.append(str(e)+'\n'+(e.stack or '')[:600]));p.on('console',lambda m:m.type=='error' and p.errs.append(m.text))
    p.add_init_script(path=R+'/t/ime.js')
    return p
def open_kb(p,ls=None,**o):
    import json
    p.goto(f'http://127.0.0.1:{PORT}/keyboard.html')
    if ls is not None:
        p.evaluate('o=>{localStorage.clear();for(const k in o)localStorage.setItem(k,typeof o[k]==="string"?o[k]:JSON.stringify(o[k]))}',ls);p.reload()
    p.evaluate('o=>OPEN(o)',o);p.wait_for_timeout(120)
def tap(p,l,hold=0):
    q=p.evaluate('l=>KEYPOS(l)',l);assert q,('no key',l,p.evaluate('page'))
    p.mouse.move(*q);p.mouse.down();p.wait_for_timeout(hold or 8);p.mouse.up();p.wait_for_timeout(12)
def write(p,s):
    for c in s:tap(p,c)
def fit(p):
    h=p.evaluate('IME.h');w=p.viewport_size['width'];p.set_viewport_size({'width':w,'height':h});p.wait_for_timeout(60)
