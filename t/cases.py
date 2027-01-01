import sys,os;sys.path.insert(0,'t')
from dev import *
from fbx import *
C=os.environ['CASE'];ready();db('PUT','/owner','ownerX');boot()
sh('am start -n com.mykb/.Main');wait(lambda:H("typeof begin==='function'&&!!FULL"),60);H("S.set('ob','x');S.set('skip','1');S.set('seenV',VER);S.set('ui','ar');location.reload()");time.sleep(5)
O="(()=>{const d=document.createElement('div');d.id='dbg';d.style.cssText='position:fixed;inset:0;z-index:99;background:#0d0a10;display:flex;flex-wrap:wrap;gap:70px;align-content:center;justify-content:center';document.body.append(d);window.dbg=d})();"
J={'home':"1",'social':"go('social');1",'social_nof':"window.frameEls=()=>[];FRAMES.owner=undefined;go('social');1",'own_still':O+"dbg.append(avatar('owner',108,{still:true}));1",'own_anim':O+"dbg.append(avatar('owner',108,{still:false}));1",
 'talk':"open_('talk');1",'shop':"open_('shop');1",'me':"go('me');1",'maker':"open_('maker');1",'look':"go('look');1"}
for f in ('neon','ice','sakura','flame','royal','shadow','galaxy'):J[f]=O+f"dbg.append(avatar({{n:'k'}},108,{{f:'{f}',still:false}}),avatar({{n:'k'}},60,{{f:'{f}',still:true}}));1"
print('CASE',C,'calm',H('calm'),flush=True);t=time.time();print(str(H(J[C]))[:200],flush=True);dead=0
for i in range(16):
    time.sleep(3);r=sh('echo hi',8).strip();ok_=r=='hi';print(round(time.time()-t),'حي' if ok_ else 'مات '+r[:80],flush=True)
    if not ok_:
        dead+=1
        if dead>2:break
    else:dead=0
print('RESULT',C,'DEAD' if dead else 'ALIVE',sh('logcat -d -b crash | tail -5',10)[-300:] if not dead else '')
if not dead:shot('c_'+C);emit()
sys.exit(1 if dead else 0)
