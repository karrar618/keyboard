# لقطات لكل الشاشات، للمراجعة البصرية
import sys
from apt import *
from seed import *
OUT=sys.argv[1]
P=['home','kbd','look','social','me','settings','tasks','shop','chat','inbox','stats','speed','top','search','size','bg','edit','decor','phr','short','dict','games','shots','tr','lang','langs','notes','privacy','about','maker','backup','fol','user','verify','password','email','name','auth','press','crowd','muted','silenced','reports','ratings','modset','licenses']
with sync_playwright() as pw:
    br=pw.chromium.launch();fb=FB();port=fbserve(fb);seed(fb,'me1')
    a=Phone(br,fb,port,w=390,h=844,scale=1,ls={'acct':ACCT('me1'),'noteNo':'1'});a.wait(1200)
    for n in P:
        try:
            a.load();a.wait(200)
            if n!='home':a.js(f"open_('{n}'{chr(44)+chr(39)+'a1'+chr(39) if n in('user','fol','talk') else ''});0");a.wait(700)
            a.shot(f'ui/{OUT}_{n}',full=n not in('chat','inbox'))
        except Exception as e:print(n,str(e)[:150])
    print(len(a.errs),a.errs[:3])
    br.close()
