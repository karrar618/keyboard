# لوحات الكيبورد بكل لغات التطبيق: كلام مقصوص أو طالع
from kbt import *
from PIL import Image
import sys
LG=(sys.argv[1] if len(sys.argv)>1 and sys.argv[1] else 'en,tr,ckb,fa,fr,de,es,ru,id,ar').split(',');show=(sys.argv[2] if len(sys.argv)>2 else '').split(',')
CHK='''()=>{const o=[];document.querySelectorAll('#kb *').forEach(e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e),t=(e.textContent||'').trim().slice(0,50);if(!t||!r.width||!r.height||e.closest('svg')||e.closest('.eg')&&!e.closest('.dc'))return;
 if(e.scrollWidth>e.clientWidth+2&&c.display!=='inline'&&c.overflowX!=='auto'&&c.overflowX!=='scroll'&&!/^(kb|in|body|k|panel|bar|res)$/.test(e.id))o.push(e.tagName+'.'+e.className+' '+t);if(r.right>innerWidth+1||r.left<-1){if(!e.closest('.cats')&&c.position!=='absolute')o.push('برا الشاشة '+e.className+' '+t)}});return [...new Set(o)]}'''
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for g in LG:
        p=page(b,w=360);open_kb(p,{'sign':'x','ui':g,'clips':['نص منسوخ','hello world',{'x':'مثبت'}] and ['نص منسوخ','hello world'],'langs':['en','tr','ru'] if g!='ru' else ['ru','en']});p.reload();p.evaluate('o=>OPEN(o)',{});p.wait_for_timeout(200);fit(p);F=[];n=0
        def step(name,js):
            global n
            p.evaluate(js);p.wait_for_timeout(350);fit(p);r=p.evaluate(CHK)
            for x in r:print(g,name,'|',x)
            n+=len(r)
            if g in show:f=f'{R}/try/kl_{g}_{name}.png';p.screenshot(path=f);F.append(f)
        for nm,js in [('main','1'),('set',"open_('set')"),('theme',"open_('theme')"),('phr',"open_('phr')"),('clip',"open_('clip')"),('emo',"emoTab='emo';open_('emoji')"),('face',"emoTab='face';drawPanel();drawBar()"),('sym',"emoTab='sym';drawPanel();drawBar()"),('deco',"emoTab='deco';drawPanel();drawBar()")]:step(nm,js)
        p.evaluate("panel='set';open_('');0");p.evaluate("open_('set')");p.evaluate("$('panel').scrollTop=9999");step('set2','1')
        print('==',g,n,p.errs[:2])
        if F:
            ims=[Image.open(f).convert('RGB') for f in F];W=max(i.width for i in ims);H_=max(i.height for i in ims);cols=5;rows=(len(ims)+cols-1)//cols;S=Image.new('RGB',(W*cols+20*(cols-1),H_*rows+20*(rows-1)),'#445')
            for k,i in enumerate(ims):S.paste(i,((k%cols)*(W+20),(k//cols)*(H_+20)))
            S=S.resize((int(S.width*.52),int(S.height*.52)));S.save(f'{R}/try/KL_{g}.png');print(S.size)
