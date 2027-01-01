# يربط صفحة التطبيق بمشروع Firebase من أسرار GitHub، ويوقف البناء لو فيها غلط
import json, os, re, sys
p = sys.argv[1]
k, u, g = (os.environ.get(n, '').strip() for n in ('FB_KEY', 'FB_URL', 'FB_GOOGLE'))
u = u.rstrip('/')
if not k and not u:
    print('::warning::المجتمع والتواصل غير مربوطين. أضف FB_KEY و FB_URL')
    sys.exit()
if not re.fullmatch(r'[A-Za-z0-9_-]{20,}', k): sys.exit('::error::FB_KEY غير صحيح. انسخ Web API Key من إعدادات مشروع Firebase')
if not re.fullmatch(r'https://[a-z0-9.-]+\.(firebaseio\.com|firebasedatabase\.app)', u): sys.exit('::error::FB_URL غير صحيح. انسخ رابط Realtime Database كامل')
if g and not re.fullmatch(r'[0-9]+-[a-z0-9]+\.apps\.googleusercontent\.com', g): sys.exit('::error::FB_GOOGLE غير صحيح. انسخ Web client ID من صفحة Google في Firebase')
if not g: print('::warning::الدخول عبر Google غير مربوط. أضف FB_GOOGLE')
c = {'key': k, 'url': u, 'g': g}
if os.environ.get('FB_EMU'): c['emu'] = os.environ['FB_EMU']   # للفحص الآلي فقط
s, old = open(p, encoding='utf-8').read(), "const FB={key:'',url:'',g:''}"
if s.count(old) != 1: sys.exit('::error::home.html قديم، ارفع آخر نسخة')
open(p, 'w', encoding='utf-8').write(s.replace(old, 'const FB=' + json.dumps(c)))
print('Firebase OK')
