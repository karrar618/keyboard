from apt import *
from seed import *
R_=[]
def ok(name,c,extra=''):
    R_.append(bool(c));print(('✓ ' if c else '✗ ')+name+('' if c else '  '+str(extra)[:400]))
import json
with sync_playwright() as pw:
    br=pw.chromium.launch();fb=FB();port=fbserve(fb);seed(fb)
    for who,n in (('me1',4),('own1',4)):
        a=Phone(br,fb,port,ls={'acct':ACCT(who),'noteNo':'1'});a.wait(900)
        a.js("App.canNote=()=>true;App.askNote=()=>setTimeout(()=>onNotes(true),10);App.note=j=>{window.__note=j};0");a.js("open_('notes')");a.wait(500)
        a.tap('تشغيل الإشعارات',True);a.wait(500)
        ok(who+' التشغيل',a.js("S.get('noteOn','')")=='1' and a.p.locator('main:not([hidden]) [role=switch]').count()==n+1,a.text()[-300:])
        a.tap('متابعين جدد',True);a.wait(200);j=json.loads(a.js('__note'));ok(who+' إطفاء نوع',j['k'].get('f') is False and j['ver']=='3.1.1',j.get('k'))
        a.shot('notes_'+who);E=[e for e in a.errs if '404' not in e];ok(who+' بدون أخطاء',not E,E)
    br.close()
print(sum(R_),'/',len(R_))
