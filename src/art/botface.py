# يرسم صورة «سويفت» من سكن خيال: نفس السكن بلبس أخضر وعيون مضيئة وسماعة، حتى يتميز عنه
import base64, colorsys, io, os, re
from PIL import Image
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

skin = Image.open(R + '/src/app/skin.png').convert('RGBA')
px = skin.load()
for y in range(64):
    for x in range(64):
        r, g, b, a = px[x, y]
        if not a: continue
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        d = h * 360
        red = (d >= 325 or d <= 4) if y < 16 else (d >= 320 or d <= 12)
        if red and s > .3 and v > .13:          # الأحمر الغامق يصير أخضر سويفت
            r, g, b = colorsys.hsv_to_rgb(168 / 360, min(1, s * 1.05), min(1, v * 1.08 + .04))
        elif y >= 16 and (d >= 300 or d <= 15) and .04 < s <= .3 and v > .6:   # الأبيض المايل للوردي
            r, g, b = colorsys.hsv_to_rgb(165 / 360, s * .8, v)
        else: continue
        px[x, y] = (round(r * 255), round(g * 255), round(b * 255), a)
for x in (10, 13):                                     # العيون
    px[x, 13] = (14, 92, 78, 255); px[x, 14] = (62, 255, 200, 255)
buf = io.BytesIO(); skin.save(buf, 'PNG')
SKIN = 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()

PAGE = '''<!doctype html><meta charset=utf-8><style>html,body{margin:0;width:576px;height:576px;overflow:hidden}
#g{width:576px;height:576px;display:grid;place-items:center;perspective:2600px}
body.bg #g{background:radial-gradient(70%% 62%% at 50%% 44%%,#2ee6b6 0 28%%,#178a78 52%%,transparent 100%%),linear-gradient(160deg,#123a45,#0d1226)}
#sk,#sk div{position:relative;width:0;height:0;transform-style:preserve-3d}#sk div{position:absolute}
#sk i{position:absolute;display:block;image-rendering:pixelated;background-repeat:no-repeat}</style>
<div id=g><div id=sk></div></div><script>
const Z=30,sk=document.getElementById('sk'),SKIN='%s';
const h=(p)=>{const e=document.createElement('div');p.append(e);return e};
const face=(p,W,H,t,css)=>{const e=document.createElement('i');e.style.cssText=`width:${W*Z+.8}px;height:${H*Z+.8}px;left:${-W*Z/2-.4}px;top:${-H*Z/2-.4}px;transform:${t};${css}`;p.append(e);return e};
const box=(p,w,hh,d,u,v,g)=>{const s=1+g/Math.max(4,Math.min(w,hh,d)),R=(r,z)=>`${r}translateZ(${(z+g)*Z}px)${g?` scale(${s})`:''}`,
 f=(W,H,x,y,t,br)=>face(p,W,H,t,`background-image:url(${SKIN});background-size:${64*Z}px ${64*Z}px;background-position:${-x*Z}px ${-y*Z}px;filter:brightness(${br||1})`);
 f(w,hh,u+d,v+d,R('',d/2));f(w,hh,u+2*d+w,v+d,R('rotateY(180deg) ',d/2));f(d,hh,u,v+d,R('rotateY(-90deg) ',w/2),.74);f(d,hh,u+d+w,v+d,R('rotateY(90deg) ',w/2),.74);f(w,d,u+d,v,R('rotateX(90deg) ',hh/2),1.06);f(w,d,u+d+w,v,R('rotateX(-90deg) ',hh/2),.55)};
const part=(x,y,w,hh,d,a,b,g,py,rx=0,rz=0)=>{const c=document.createElement('div'),j=h(sk);j.append(c);j.style.transform=`translate3d(${x*Z}px,${(y-py)*Z}px,0) rotateX(${rx}deg) rotateZ(${rz}deg)`;c.style.transform=`translateY(${py*Z}px)`;box(c,w,hh,d,a[0],a[1],0);box(c,w,hh,d,b[0],b[1],g)};
const cube=(x,y,z,w,hh,d,col)=>{const c=h(sk);c.style.transform=`translate3d(${x*Z}px,${y*Z}px,${z*Z}px)`;const f=(W,H,t,br)=>face(c,W,H,t,`background:${col};filter:brightness(${br})`);
 f(w,hh,`translateZ(${d*Z/2}px)`,1);f(w,hh,`rotateY(180deg) translateZ(${d*Z/2}px)`,.8);f(d,hh,`rotateY(-90deg) translateZ(${w*Z/2}px)`,.78);f(d,hh,`rotateY(90deg) translateZ(${w*Z/2}px)`,.78);f(w,d,`rotateX(90deg) translateZ(${hh*Z/2}px)`,1.18);f(w,d,`rotateX(-90deg) translateZ(${hh*Z/2}px)`,.55)};
part(0,-10,8,8,8,[0,0],[32,0],.5,-4,2);part(0,0,8,12,4,[16,16],[16,32],.25,0);part(-5.5,0,3,12,4,[40,16],[40,32],.25,5,0,3);part(5.5,0,3,12,4,[32,48],[48,48],.25,5,0,-3);
/* السماعة */
cube(0,-14.75,-.6,9.7,.55,1.2,'#2b3145');for(const s of[-1,1]){cube(4.7*s,-13,-.6,.5,3.6,1.1,'#2b3145');cube(4.95*s,-9.8,-.4,1.2,3.2,3,'#2b3145');cube(5.65*s,-9.8,-.4,.3,1.9,1.9,'#2ee6b6')}
cube(-4.95,-7.4,2.1,.4,.4,3.6,'#2b3145');cube(-4.3,-7.2,4.3,1.2,.8,.8,'#2ee6b6');
sk.style.transform=`translateY(${7.6*Z}px) rotateX(-7deg) rotateY(-22deg)`;
</script>''' % SKIN

def shot(b, bg):
    p = b.new_page(viewport={'width': 576, 'height': 576}); p.set_content(PAGE)
    if bg: p.evaluate("document.body.className='bg'")
    p.wait_for_timeout(500); data = p.screenshot(omit_background=not bg); p.close()
    return Image.open(io.BytesIO(data)).convert('RGBA')

with sync_playwright() as pw:
    b = pw.chromium.launch(); full, cut = shot(b, True), shot(b, False); b.close()
full.convert('RGB').save('/tmp/botface.png'); cut.save('/tmp/botcut.png')
cut.resize((288, 288), Image.LANCZOS).save(R + '/assets/k/bot.webp', 'WEBP', quality=90, method=6)
for q in (86, 82, 76, 70):
    o = io.BytesIO(); full.convert('RGB').resize((176, 176), Image.LANCZOS).save(o, 'JPEG', quality=q, optimize=True)
    uri = 'data:image/jpeg;base64,' + base64.b64encode(o.getvalue()).decode()
    if len(uri) <= 14000: break
f = R + '/ai/face.js'; s = open(f, encoding='utf-8').read()
open(f, 'w', encoding='utf-8').write(re.sub(r"FACE = '[^']+'", "FACE = '%s'" % uri, s))
print('face', len(uri), 'q', q)
