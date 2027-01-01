# يبني ملف الإيموجي: الترتيب الرسمي + كلمات بحث عربي وإنجليزي وتركي (Unicode CLDR)
import json,re,unicodedata,collections
D='/home/claude/data/'
TONES={0x1F3FB+i for i in range(5)}
grp=None;E=[];ver={};toned=set();G=collections.OrderedDict()
for l in open(D+'emoji-test.txt',encoding='utf-8'):
    if l.startswith('# group:'):grp=l[8:].strip();continue
    if l.startswith('#') or ';' not in l or grp=='Component':continue
    m=re.match(r'([0-9A-F ]+);\s*(\S+)\s*# \S+ E([\d.]+) (.*)',l)
    if not m or m[2]!='fully-qualified':continue
    c=[int(x,16) for x in m[1].split()];s=''.join(map(chr,c));v=float(m[3]);n=m[4]
    t=[x for x in c if x in TONES]
    if t:
        if len(t)==1 and len(c)>1 and c[1]in TONES:toned.add(''.join(chr(x) for x in c if x not in TONES))
        continue
    if '\u200d\u27a1' in s:continue   # نسخ «متجه لليمين»
    G.setdefault(grp,[]).append((s,v,n))
bare=lambda s:s.replace('\ufe0f','')
tb={bare(x) for x in toned}
# النسخ (رجل/امرأة) تنجمع تحت الأصل وتطلع بالضغط المطوّل
base={};var=collections.OrderedDict()
allp=[s for s,_,_ in G['People & Body']]
S=set(allp)
def root(s):
    for x in ('\u200d\u2642\ufe0f','\u200d\u2640\ufe0f'):
        if s.endswith(x):
            r=s[:-len(x)]
            for q in (r,bare(r),bare(r)+'\ufe0f'):
                if q in S:return q
    if s[0] in '\U0001F468\U0001F469' and '\u200d' in s and s[1]=='\u200d':
        q='\U0001F9D1'+s[1:]
        if q in S:return q
    return None
FAM='\U0001F46A'
CP={'\U0001F48F':[], '\U0001F491':[]}
for s in allp:
    r=root(s)
    if r is None and s!=FAM and '\u200d' in s and re.match('^[\U0001F468\U0001F469](\u200d[\U0001F468\U0001F469])?(\u200d[\U0001F466\U0001F467])+$',s):r=FAM
    if r is None and '\u200d\U0001F48B\u200d' in s:r='\U0001F48F'
    if r is None and '\u2764\ufe0f\u200d' in s and '\U0001F48B' not in s:r='\U0001F491'
    if r and r!=s:var.setdefault(r,[]).append(s);base[s]=r
kw={g:{} for g in('ar','en','tr')}
def norm(s):
    s=unicodedata.normalize('NFD',s.lower());s=re.sub('[\u064b-\u0655\u0300-\u036f\u0640]','',s)
    for a,b in (('أإآٱ','ا'),('ة','ه'),('ىی','ي'),('ؤ','و'),('ئ','ي'),('ک','ك'),('ı','i')):
        for x in a:s=s.replace(x,b)
    return s
for g in kw:
    a=json.load(open(D+f'a_{g}.json'))['annotations']['annotations'];d=json.load(open(D+f'd_{g}.json'))['annotationsDerived']['annotations']
    for t in (d,a):
        for k,v in t.items():kw[g][bare(k)]=(v.get('tts') or [])+(v.get('default') or [])
STOP={'ar':set('وجه على مع من في الى عن او رمز علامه ذو ذات لون بلون زر'.split()),'en':set('with of the a and in on for sign symbol button'.split()),'tr':set('ve ile bir olan isareti simgesi dugmesi'.split())}
order=['Smileys & Emotion','People & Body','Animals & Nature','Food & Drink','Activities','Travel & Places','Objects','Symbols','Flags']
AF='IQ SA PS SY YE KW QA BH AE OM JO LB EG LY TN DZ MA MR SD SO DJ KM TR'.split()
flag=lambda c:''.join(chr(0x1F1A5+ord(x)) for x in c)
out=[];K={g:[] for g in kw};newer={}
for g in order:
    L=[s for s,_,_ in G[g] if s not in base]
    if g=='Flags':
        f=[flag(c) for c in AF];sp=[s for s in L if not (0x1F1E6<=ord(s[0])<=0x1F1FF)];L=f+sp+[s for s in L if s not in f and s not in sp]
    for s,v,_ in G[g]:
        if v>=12:newer.setdefault(('%g'%v),[]).append(s)
    out.append(L)
    for s in L:
        for q in kw:
            w=[];seen=set()
            fam=[s]+(var.get(s,[]) if g=='People & Body' and s!=FAM else [])
            for e in fam:
                for p in kw[q].get(bare(e),[]):
                    for x in re.split(r'[\s\-_/:,،.()’\'"“”!]+',norm(p)):
                        if len(x)>1 and x not in seen and x not in STOP[q]:seen.add(x);w.append(x)
            K[q].append(' '.join(w[:16]))
tone=[s for L in out for s in L if bare(s) in tb]+[s for s in base if bare(s) in tb]
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
js='window.EMO='+J({'g':[' '.join(L) for L in out],'t':' '.join(tone),'x':{k:' '.join(v) for k,v in var.items()},'v':{k:' '.join(v) for k,v in newer.items()}})+';\n'
open('/home/claude/w/assets/e/emoji.js','w',encoding='utf-8').write(js)
js2='window.EMK='+J({q:'|'.join(K[q]) for q in K})+';\n'
open('/home/claude/w/assets/e/words.js','w',encoding='utf-8').write(js2)
print([len(L) for L in out],sum(map(len,out)),'tone',len(tone),'var',sum(map(len,var.values())),{k:len(v) for k,v in newer.items()},len(js.encode()),len(js2.encode()))
i=0
for L in out[:3]:
    for s in L[:4]:print(s,K['ar'][i],'|',K['en'][i],'|',K['tr'][i]);i+=1
    i+=len(L)-4
