from kbt import *
from PIL import Image
import sys
with sync_playwright() as pw:
    b=pw.chromium.launch()
    p=page(b)
    open_kb(p,{'sign':'x'});fit(p)
    out=[]
    def shot(n):
        fit(p);f=f'/home/claude/w/try/{n}.png';p.screenshot(path=f);out.append(f)
    shot('k1')
    write(p,'السلام ');shot('k2');write(p,'ضحك');p.wait_for_timeout(300);shot('k3')
    p.evaluate("open_('emoji')");p.wait_for_timeout(600);shot('k4')
    p.evaluate("emoTab='face';drawPanel();drawBar()");p.wait_for_timeout(100);shot('k5')
    p.evaluate("emoTab='sym';drawPanel();drawBar()");p.wait_for_timeout(100);shot('k6')
    p.evaluate("emoTab='deco';drawPanel();drawBar()");p.wait_for_timeout(100);shot('k7')
    p.evaluate("emoTab='emo';openFind()");p.wait_for_timeout(500);write(p,'قلب');p.wait_for_timeout(200);shot('k8')
    p.evaluate("closeFind()");p.evaluate("open_('set')");p.wait_for_timeout(100);shot('k9')
    p.evaluate("open_('theme')");p.wait_for_timeout(100);shot('k10')
    p.evaluate("open_('phr')");p.wait_for_timeout(100);shot('k11')
    p.evaluate("open_('clip')");p.wait_for_timeout(100);shot('k12')
    print(p.errs)
    ims=[Image.open(f).convert('RGB') for f in out];W=max(i.width for i in ims);cols=4;rows=(len(ims)+cols-1)//cols
    hs=[max(i.height for i in ims[r*cols:(r+1)*cols]) for r in range(rows)]
    S=Image.new('RGB',(W*cols+20*(cols-1),sum(hs)+20*rows),'#445');y=0
    for r in range(rows):
        for c,i in enumerate(ims[r*cols:(r+1)*cols]):S.paste(i,(c*(W+20),y))
        y+=hs[r]+20
    S.save('/home/claude/w/try/K.png');print(S.size)
