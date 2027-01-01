import sys;sys.path.insert(0,'t')
from dev import *
from fbx import *
ok(ready(),'خادم');db('PUT','/owner','ownerX');boot()
sh('am start -n com.mykb/.Main');wait(lambda:H("typeof begin==='function'&&!!FULL"),60);H("S.set('ob','x');S.set('skip','1');S.set('seenV',VER);S.put('eco',{t:{on:1,w1:1,w2:1,w3:1},o:{shadow:1},p:3000,d:'',g:{},s:0,sd:''});S.set('ui','ar');location.reload()");time.sleep(4);ime();sh('am start -n com.mykb/.Main');time.sleep(2)
db('PUT','/u/a1',{'u':'sara','n':'سارة','a':'','f':'sakura','nc':'rgb','c':'sea','v':1,'j':1,'k':True});db('PUT','/n/sara','a1')
for i in range(8):db('PUT',f'/g/x{i}',{'u':'a1','n':'سارة','x':f'رسالة {i}','t':int(time.time()*1000)-60000+i,'v':1})
def m(n,js):
    if js:H(js)
    time.sleep(2.5);sh('dumpsys gfxinfo com.mykb reset');t=sh('top -b -n 2 -d 3 -m 9 | tail -9');g=sh('dumpsys gfxinfo com.mykb | grep -E "Total frames|Janky frames:|50th|95th|Number Slow UI|Number High"')
    c=[' '.join([l.split()[8],l.split()[-1][:26]]) for l in t.splitlines() if len(l.split())>10];print('##',n,'| معالج:',' ، '.join(c[:6]),'| إطارات:',' '.join(g.split())[:200],'| محمّل',H('Math.round(performance.now()/1000)'),flush=True)
print(H('calm'),'نواة',sh('nproc').strip())
A="S.put('acct',{...S.json('acct',{}),x:1});"
m('home',"go('home')");m('social',"go('social')");m('me',"go('me')");m('shop',"open_('shop')");m('user',"goBack();open_('user','a1')");m('look',"goBack();go('look')");m('maker',"open_('maker')");m('settings',"goBack();open_('settings')")
H("goBack();go('home')");time.sleep(1);tapjs("document.querySelector('main:not([hidden]) textarea')");time.sleep(3);m('كيبورد ساكت','');H("S.set('fx','wave')");m('كيبورد موجة','');H("S.set('fx','spin')");m('كيبورد دوران','');H("S.set('fx','')")
K("open_('emoji')");m('إيموجي','');print('إصلاحات',sh('logcat -d -s SwiftType | tail -8'));alive();finish()
