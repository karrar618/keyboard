# كل صفحة بكل لغة: ما فيه كلام يطلع برا أو ينقص
from apt import *
from seed import *
import sys
LG=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1] else 'en tr ckb fa fr de es ru id ar'.split();SHOTS=set((sys.argv[2] if len(sys.argv)>2 else '').split(','))-{''}
CHK='''()=>{const o=[];if(document.documentElement.scrollWidth>innerWidth+1)o.push('عرض الصفحة '+document.documentElement.scrollWidth);
const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'};
document.querySelectorAll('body *').forEach(e=>{if(!vis(e)||e.closest('[hidden]')||e.closest('svg'))return;const c=getComputedStyle(e),t=(e.textContent||'').trim().slice(0,60);if(!t||e.closest('.ls')||e.matches('.av'))return;
 if(c.textOverflow==='ellipsis'&&e.scrollWidth>e.clientWidth+1&&!e.closest('.msgs')&&!e.closest('.ls')&&!e.closest('.cv'))o.push('مقصوص: '+e.className+' '+t);
 else if(/^(BUTTON|H1|H2|B|SMALL|SPAN)$/.test(e.tagName)&&c.overflowX!=='auto'&&c.overflowX!=='scroll'&&e.scrollWidth>e.clientWidth+2&&c.display!=='inline'&&!e.closest('.chips.sc'))o.push('طالع: '+e.tagName+'.'+e.className+' '+t);
 if(e.matches('.btn,.ch,.seg button')&&e.childElementCount<3){const r=e.getBoundingClientRect();if(r.height>84)o.push('زر طويل: '+t+' '+Math.round(r.height))}});
return [...new Set(o)]}'''
PG=[('home',"go('home')"),('kbd',"go('kbd')"),('look',"go('look')"),('social',"go('social')"),('me',"go('me')")]+[(p,f"open_('{p}')") for p in ('settings','shop','tasks','langs','phr','short','dict','games','shots','size','press','decor','backup','stats','speed','top','chat','talk','lang','password','email','privacy','about','licenses','maker','edit','ask','bot','vip','search')]+[('whats',"typeof whatsNew==='function'&&whatsNew()")]+[('auth',"open_('auth')"),('quick',"open_('auth',{mode:'quick'})"),('up',"open_('auth',{mode:'up'})"),('in',"open_('auth',{mode:'in'})"),('user',"open_('user','a1')"),('rules',"chatRules()"),('new',"whatsNew&&whatsNew()"),('reports',"open_('reports')"),('modset',"open_('modset')"),('muted',"open_('muted')"),('photo',"go('look');document.querySelectorAll('.chips.sc .ch')[4]&&document.querySelectorAll('.chips.sc .ch')[4].click()"),('fx',"go('look');document.querySelectorAll('.chips.sc .ch')[1].click()"),('keys',"go('look');document.querySelectorAll('.chips.sc .ch')[2].click()"),('font',"go('look');document.querySelectorAll('.chips.sc .ch')[3].click()")]
W_=int(os.environ.get('W','390'))
def run(b,g,w=W_,h=int(W_*2.1)):
    fb=FB();port=fbserve(fb);seed(fb);bad={};F={}
    fb.db['bot']={'u':'bot1','url':'https://keyboard.test.workers.dev','on':True,'t':1};fb.db['u']['bot1']={'u':'swift_ai','n':'سويفت','a':'','b':'','v':1,'j':1}
    a=Phone(b,fb,port,w=w,h=h,scale=1.5,ls={'ui':g,**({'own':'me1'} if os.environ.get('OWN') else {}),'askh':[{'q':'كيف أغير الشكل؟','a':'1. افتح [[سمات]] واختار.','o':['سمات','الأرقام على الحروف'],'ai':1,'t':1}],'acct':ACCT('me1',**({'n':'خيال','u':'khayal'} if os.environ.get('OWN') else {})),'stats':stats(),'cnt':'5210','streak':'4','pts':'260'});a.wait(500)
    for n,js in PG:
        try:
            a.js("while(ST_.length>1)pop();if(SH)shut()");a.js(js);a.wait(420);r=a.js(CHK)
            if r:bad[n]=r
            if n in SHOTS:F[n]=a.shot(f'lg_{g}_{n}')
        except Exception as e:bad[n]=['خطأ '+str(e)[:200]]
    if a.errs:bad['errs']=a.errs[:4]
    a.c.close();return bad,F
if __name__=='__main__':
    with sync_playwright() as pw:
        b=pw.chromium.launch()
        for g in LG:
            bad,F=run(b,g);print('=====',g,sum(len(v) for v in bad.values()))
            for n,l in bad.items():
                for x in l:print('  ',n,'|',x)
            if F:sheet(list(F.values()),f'{R}/try/LG_{g}.png',5,.62)
