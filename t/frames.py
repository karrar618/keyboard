# صورة لكل الإطارات والأغلفة كما تطلع بالتطبيق
from apt import *
from seed import *
with sync_playwright() as pw:
    b=pw.chromium.launch();fb=FB();port=fbserve(fb);a=Phone(b,fb,port,w=1100,h=1000,scale=1.5,reduced=False,ls={});a.wait(300)
    a.js('''()=>{const im=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d'),g=x.createLinearGradient(0,0,128,128);g.addColorStop(0,'#ffcf9a');g.addColorStop(1,'#7a5bb0');x.fillStyle=g;x.fillRect(0,0,128,128);x.fillStyle='#3a2540';x.beginPath();x.arc(64,52,24,0,7);x.fill();x.beginPath();x.arc(64,130,46,0,7);x.fill();return c.toDataURL('image/jpeg',.8)})();
const d=h('div',{style:'position:fixed;inset:0;z-index:99;background:#0d0a10;overflow:hidden;direction:ltr'}),g=h('div',{style:'display:grid;grid-template-columns:repeat(4,1fr);gap:60px 10px;padding:60px 20px;justify-items:center'}),s=h('div',{style:'display:flex;gap:30px;padding:10px 40px 30px;align-items:center'}),c=h('div',{style:'display:grid;grid-template-columns:repeat(6,1fr);gap:14px;padding:20px'});d.append(g,s,c);document.body.append(d);
for(const f in FR){if(f==='covers')continue;g.append(avatar(f==='owner'?'owner':{n:'سارة',a:im,f},150));s.append(avatar({n:'محمد',f},36),avatar({n:'Ali',a:im,f},52))}
FR.covers.forEach(x=>{const e=h('div.cov');e.style.background=coverOf(x);e.style.height='70px';c.append(e)})}''')
    a.wait(900);a.shot('frames');print(a.errs)
