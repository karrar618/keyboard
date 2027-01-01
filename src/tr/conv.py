#!/usr/bin/env python3
# يحوّل ملفات tN.txt (كل سطر: en|tr|ckb|fa|fr|de|es|ru|id بترتيب order.txt) إلى <lang>.tr
import re,glob,os
D=os.path.dirname(os.path.abspath(__file__));G='en tr ckb fa fr de es ru id'.split()
order=[l.rstrip('\n') for l in open(D+'/order.txt',encoding='utf-8') if l.strip()];idx={k:i for i,k in enumerate(order)}
assert len(idx)==len(order)
out={g:{} for g in G};bad=0;prev=-1
for n in range(1,20):
    f=f'{D}/t{n}.txt'
    if not os.path.exists(f):continue
    i=prev+1
    for ln,l in enumerate(open(f,encoding='utf-8'),1):
        l=l.rstrip('\n')
        if not l.strip():continue
        if l[0]=='@':
            k=l[1:]
            if k not in idx:print('مرساة غير موجودة',f,ln,k);bad+=1;continue
            if idx[k]!=i:print('مرساة منزاحة',f,ln,k,'متوقع',order[i] if i<len(order) else None,'فرق',idx[k]-i);bad+=1
            i=idx[k];continue
        c=l.split('|');k=order[i] if i<len(order) else None
        if k is None:print('أسطر زيادة',f,ln,l);bad+=1;break
        if len(c)!=9:print('أعمدة',len(c),f,ln,k,'=>',l[:80]);bad+=1
        else:
            ph=sorted(re.findall(r'\{\w\}',k))
            for g,v in zip(G,c):
                v=v.strip()
                if not v:print('فاضي',g,k);bad+=1
                if sorted(re.findall(r'\{\w\}',v))!=ph:print('متغيرات',g,k,'=>',v);bad+=1
                out[g][k]=v
        prev=i;i+=1
# إضافات خارج الترتيب: extra.txt بنفس الشكل لكن أول عمود هو المفتاح العربي
f=D+'/extra.txt'
if os.path.exists(f):
    for ln,l in enumerate(open(f,encoding='utf-8'),1):
        l=l.rstrip('\n')
        if not l.strip() or l[0]=='#':continue
        c=l.split('|')
        if len(c)!=10:print('extra أعمدة',len(c),ln,l[:70]);bad+=1;continue
        for g,v in zip(G,c[1:]):
            if sorted(re.findall(r'\{\w\}',v))!=sorted(re.findall(r'\{\w\}',c[0])):print('متغيرات',g,c[0],'=>',v);bad+=1
            out[g][c[0]]=v.strip()
miss=[k for k in order if k not in out['en']];print('مفاتيح',len(order),'مترجم',len(out['en']),'ناقص',len(miss),miss[:5],'أخطاء',bad)
for g in G:
    with open(f'{D}/{g}.tr','w',encoding='utf-8') as w:
        for k,v in out[g].items():w.write(k+'\t'+v+'\n')
