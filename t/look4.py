from apt import *
from seed import *
with sync_playwright() as pw:
    b=pw.chromium.launch();fb=FB();port=fbserve(fb);seed(fb);F=[]
    a=Phone(b,fb,port,ls={'acct':ACCT('me1'),'stats':stats(),'eco':{'t':{'on':1,'acc':1,'mail':1,'theme':1,'w1':1,'w2':1,'phr':1,'spd':1},'o':{'neon':1},'p':420,'s':3,'sd':'2026-12-31'},'spd':{'best':41}});a.wait(900);F.append(a.shot('b1'))
    a.js("open_('chat')");a.wait(900);F.append(a.shot('b2'));print(a.errs[:4]);a.errs.clear()
    a.js("goBack();go('social')");a.wait(700);F.append(a.shot('b3'))
    a.js("go('me')");a.wait(400);F.append(a.shot('b4'))
    a.js("open_('shop')");a.wait(400);F.append(a.shot('b5'))
    a.js("goBack();open_('tasks')");a.wait(300);F.append(a.shot('b6'))
    a.js("goBack();open_('user','a5')");a.wait(500);F.append(a.shot('b7'))
    a.js("goBack();open_('top')");a.wait(700);F.append(a.shot('b8'))
    a.js("goBack();open_('settings')");a.wait(400);F.append(a.shot('b9'))
    a.js("goBack();open_('edit')");a.wait(400);F.append(a.shot('b10'))
    a.js("goBack();open_('talk')");a.wait(600);F.append(a.shot('b11'))
    a.js("goBack();open_('maker')");a.wait(400);F.append(a.shot('b12'))
    print(a.errs[:6]);sheet(F,'/home/claude/w/try/B.png',4,.6)
