from apt import *
with sync_playwright() as pw:
    b=pw.chromium.launch();fb=FB();port=fbserve(fb);F=[]
    a=Phone(b,fb,port);F.append(a.shot('a1'));print(a.errs)
    for t in ['kbd','look','social','me']:
        a.js(f"go('{t}')");a.wait(700);F.append(a.shot('a_'+t))
    print(a.errs[:6])
    n=Phone(b,fb,port,ls={'ui':None,'ob':None,'skip':None,'seenV':None},st={'state':0});F.append(n.shot('a_l'));print(n.errs[:5])
    n.btn('تأكيد');n.wait(300);F.append(n.shot('a_s'))
    n.js("__app.state=2;onBack()");n.wait(500);F.append(n.shot('a_a'));print(n.errs[:5])
    sheet(F,'/home/claude/w/try/A1.png',4,.6)
