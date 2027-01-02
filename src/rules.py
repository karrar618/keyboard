# يولّد قواعد Firebase من نفس جداول المتجر والمهام، حتى ما تختلف الأسعار بين التطبيق والخادم
import re,json
R='/home/claude/w/';s=open(R+'src/app/4-econ.js',encoding='utf-8').read()
items=re.findall(r"\['(\w+)','([fncb])',(\d+),'",s);tasks=re.findall(r"^\['(\w+)',(\d+),'",s[s.index('const TASKS'):s.index('const DAILY')],re.M)
assert len(items)==22 and len(tasks)==14,(len(items),len(tasks))
OW="(auth != null && auth.uid === root.child('owner').val())"
REAL="auth.provider !== 'anonymous'"   # الهوية المجهولة لعدّ المستخدمين بس، ما تسوي حساب ولا تكتب بالشات
CAN=f"({REAL} && !root.child('b/' + auth.uid).exists() && (auth.token.email_verified === true || root.child('cfg/strict').val() !== true || root.child('bot/u').val() === auth.uid))"
ME=f"auth != null && {REAL} && auth.uid === $u"
LK="/(https?:|www\\.|\\.com|\\.net|\\.org|\\.me|\\.gg|\\.io)/i"
# المتابعة: fw/<أ>/<ب> يعني أ يتابع ب، و fr/<ب>/<أ> مرآتها. لازم ينكتبون وينمسحون مع بعض
def fol(a,b,mirror):
    root_='newData.parent().parent().parent()'
    page=lambda v:f"(root.child('u/' + {v}).exists() || {v} === root.child('owner').val())"
    add=f"newData.exists() && auth.uid === {a} && {a} !== {b} && !root.child('b/' + auth.uid).exists() && {page(a)} && {page(b)} && {root_}.child({mirror}).val() === newData.val()"
    rem=f"!newData.exists() && (auth.uid === {a} || auth.uid === {b} || {OW}) && !{root_}.child({mirror}).exists()"
    return f"auth != null && {REAL} && (({add}) || ({rem}))"
st=lambda n,m=0:f"newData.isString() && newData.val().length >= {m} && newData.val().length <= {n}"
no={".validate":False};num={".validate":"newData.isNumber()"}
bal=' + '.join(f"(newData.child('t/{t}').val() === true ? {p} : 0)" for t,p in tasks)+" + newData.child('p').val()"+''.join(f" - (newData.child('o/{i}').val() === true ? {p} : 0)" for i,k,p in items if int(p))+" >= 0"
HR=['❤️','😂','🔥','👍','😮','😢']
rules={"rules":{
 "owner":{".read":"auth != null"},
 "cfg":{".read":"auth != null",".write":OW,"strict":{".validate":"newData.isBoolean()"},"lock":{".validate":"newData.isBoolean()"},"mediaAll":{".validate":"newData.isBoolean()"},"$o":no},
 "n":{"$n":{".read":"auth != null",".write":f"auth != null && {REAL} && (data.val() === auth.uid || (!data.exists() && newData.val() === auth.uid))",".validate":f"$n.matches(/^[a-z0-9_]{{3,20}}$/) && newData.val() === auth.uid && ({OW} || !$n.matches(/^(admin|owner|khayal|swifttype|support)/))"}},
 "p":{".read":OW,"$u":{".read":ME,".write":ME,"u":{".validate":"root.child('n/' + newData.val()).val() === auth.uid"},"n":{".validate":st(24)},"a":{".validate":st(40000)},"$o":no}},
 "b":{".read":OW,".write":OW,"$u":{".read":ME}},
 "u":{"$u":{".read":"auth != null",".write":f"auth != null && {REAL} && ((auth.uid === $u && (!newData.exists() || !root.child('b/' + auth.uid).exists())) || ({OW} && !newData.exists()))",".validate":"newData.hasChildren(['u','n','v'])",
   "u":{".validate":"root.child('n/' + newData.val()).val() === $u"},"n":{".validate":st(24,1)+f" && ({OW} || (!newData.val().matches(/^ *(خيال|khayal) *$/i) && !newData.val().matches(/(المالك|المطور|المطوّر|swift *type|admin|owner)/i)))"},"a":{".validate":st(16000)+" && (newData.val() === '' || newData.val().beginsWith('data:image/'))"},"b":{".validate":st(120)+f" && ({OW} || !newData.val().matches({LK}))"},
   "c":{".validate":"newData.val() === '' || newData.val() === 'night' || newData.val() === 'dawn' || root.child('e/' + $u + '/o/c_' + newData.val()).val() === true"},"f":{".validate":f"newData.val() === '' || (newData.val() === 'owner' ? {OW} : root.child('e/' + $u + '/o/' + newData.val()).val() === true)"},"bb":{".validate":"newData.val() === '' || root.child('e/' + $u + '/o/b_' + newData.val()).val() === true"},"nc":{".validate":"newData.val() === '' || root.child('e/' + $u + '/o/n_' + newData.val()).val() === true"},
   "j":{".validate":"data.exists() ? newData.val() === data.val() : newData.val() === now"},"v":{".validate":"newData.val() === now"},"k":{".validate":f"newData.isBoolean() && (newData.val() === false || auth.token.email_verified === true || {OW})"},"$o":no}},
 "g":{".read":"auth != null",".indexOn":["t"],"$m":{
   ".write":f"auth != null && ((!data.exists() && newData.child('u').val() === auth.uid && {CAN} && (root.child('cfg/lock').val() !== true || {OW}) && root.child('u/' + auth.uid).exists() && newData.parent().parent().child('gl/' + auth.uid).val() === now && (!root.child('mu/' + auth.uid + '/till').exists() || root.child('mu/' + auth.uid + '/till').val() < now)) || (data.exists() && !newData.exists() && (data.child('u').val() === auth.uid || {OW})))",
   ".validate":"newData.hasChildren(['u','n','x','t'])","u":{".validate":"newData.val() === auth.uid"},"n":{".validate":st(24,1)+f" && ({OW} || newData.val() === root.child('u/' + auth.uid + '/n').val())"},"x":{".validate":st(500,1)},"k":{".validate":f"newData.val().matches(/^s:[a-z]{{2,12}}$/) || (newData.val() === 'hi' && !root.child('hi/' + auth.uid).exists() && newData.parent().parent().parent().child('hi/' + auth.uid).val() === $m) || ((newData.val() === 'i' || newData.val() === 'a') && newData.parent().parent().parent().child('gm/' + $m).exists() && (auth.token.email_verified === true || root.child('cfg/mediaAll').val() === true || {OW}))"},"d":{".validate":"newData.isNumber() && newData.val() > 0 && newData.val() <= 90"},"t":{".validate":"newData.val() === now"},"v":num,"r":{".validate":st(24)},"rn":{".validate":st(24)},"rx":{".validate":st(80)},
   "h":{"$u":{".write":f"auth != null && auth.uid === $u && (!newData.exists() || {CAN}) && root.child('g/' + $m).exists()",".validate":' || '.join(f"newData.val() === '{e}'" for e in HR)}},"$o":no}},
 "gl":{"$u":{".write":f"auth != null && {REAL} && auth.uid === $u && (!data.exists() || data.val() < now - 1500 || {OW})",".validate":"newData.val() === now"}},
 "gk":{"$u":{".write":ME,".validate":st(20,1)}},
 "gp":{".read":"auth != null",".write":OW},
 # الإسكات: المالك يكتب أي شي، والتطبيق يقدر يسكّت صاحبه بس (10 دقايق) وما يقدر يفك نفسه
 "mu":{".read":OW,".write":OW,"$u":{".read":ME,".write":ME+" && newData.exists() && (!data.exists() || data.child('till').val() < now)",".validate":"newData.hasChildren(['till','why','t'])",
   "till":{".validate":f"newData.isNumber() && ({OW} || (newData.val() > now && newData.val() <= now + 610000))"},"why":{".validate":f"newData.val() === 'sab' || newData.val() === 'spam' || ({OW} && newData.val() === 'owner')"},"t":{".validate":"newData.val() === now"},"x":{".validate":st(200)},"n":{".validate":st(24)},"$o":no}},
 "hi":{"$u":{".read":ME,".write":f"({ME} && !data.exists()) || (!newData.exists() && (auth != null && (auth.uid === $u || {OW})))",".validate":st(24,1)}},
 # صور وصوت الشات العام: تنكتب مع رسالتها بنفس اللحظة، وبحد يومي
 "gm":{".write":OW,"$m":{".read":"auth != null",".write":f"auth != null && {REAL} && ((!data.exists() && {CAN} && (auth.token.email_verified === true || root.child('cfg/mediaAll').val() === true || {OW}) && !root.child('g/' + $m).exists() && newData.parent().parent().child('g/' + $m + '/u').val() === auth.uid && newData.parent().parent().child('gc/' + auth.uid + '/id').val() === $m && newData.parent().parent().child('gc/' + auth.uid + '/t').val() === now) || (data.exists() && !newData.exists() && root.child('g/' + $m + '/u').val() === auth.uid))",
   ".validate":"newData.isString() && ((newData.val().beginsWith('data:image/jpeg;base64,') && newData.val().length <= 230000) || (newData.val().beginsWith('data:audio/mp4;base64,') && newData.val().length <= 420000))"}},
 "gc":{"$u":{".read":ME,".write":ME+f" && {CAN} && newData.exists()",".validate":"newData.hasChildren(['d','n','t','id'])",
   "d":{".validate":"newData.isNumber() && newData.val() % 1 === 0 && (!data.exists() || newData.val() >= data.val()) && newData.val() <= now / 86400000 + 0.01 && newData.val() > now / 86400000 - 1.01"},
   "n":{".validate":"newData.isNumber() && newData.val() === (data.parent().child('d').val() === newData.parent().child('d').val() ? data.val() + 1 : 1) && newData.val() <= 30"},"t":{".validate":"newData.val() === now"},"id":{".validate":st(20,1)},"$o":no}},
 # تقييم التطبيق: كل واحد يكتب تقييمه، والمالك يقرأ
 "rt":{".read":OW,".write":OW,"$u":{".read":ME,".write":ME,".validate":"newData.hasChildren(['s','t'])","s":{".validate":"newData.isNumber() && newData.val() % 1 === 0 && newData.val() >= 1 && newData.val() <= 5"},"x":{".validate":st(300)},"n":{".validate":st(24)},"t":{".validate":"newData.val() === now"},"$o":no}},
 "fw":{"$a":{".read":"auth != null","$b":{".write":fol('$a','$b',"'fr/' + $b + '/' + $a"),".validate":"newData.val() === now"}}},
 "fr":{"$b":{".read":"auth != null","$a":{".write":fol('$a','$b',"'fw/' + $a + '/' + $b"),".validate":"newData.val() === now"}}},
 "d":{".read":OW,".indexOn":["s"],"$u":{".write":"auth != null && auth.uid === $u",".validate":"newData.hasChildren(['c','s'])","c":{".validate":"data.exists() ? newData.val() === data.val() : newData.val() === now"},"s":{".validate":"newData.val() === now"},"v":{".validate":st(12)},"$o":no}},
 "o":{".read":"auth != null",".indexOn":[".value"],"$u":{".write":ME,".validate":"newData.val() === now"}},
 "r":{".read":OW,".write":OW,"$m":{"$u":{".write":ME+" && !data.exists()",".validate":"newData.hasChildren(['u','x','t'])","u":{".validate":st(128)},"n":{".validate":st(24)},"x":{".validate":st(200)},"t":{".validate":"newData.val() === now"},"$o":no}}},
 "q":{".read":"auth != null","$u":{".write":ME+" && (!newData.exists() || root.child('u/' + $u).exists())",".validate":"newData.hasChildren(['n','t'])","n":{".validate":"newData.isNumber() && newData.val() >= 0 && newData.val() <= 100000000"},"w":{".validate":"newData.isNumber() && newData.val() >= 0 && newData.val() <= 220"},"t":{".validate":"newData.val() === now"},"$o":no}},
 "s":{".read":"auth != null",".indexOn":["w"],"$u":{".write":ME+" && (!newData.exists() || root.child('u/' + $u).exists())",".validate":"newData.hasChildren(['w','t'])","w":{".validate":"newData.isNumber() && newData.val() > 0 && newData.val() <= 220"},"t":{".validate":"newData.val() === now"},"$o":no}},
 "e":{"$u":{".read":ME,".write":ME,".validate":bal,"t":{"$t":{".validate":"newData.val() === true && $t.matches(/^("+'|'.join(t for t,_ in tasks)+")$/)"}},"o":{"$i":{".validate":"newData.val() === true && $i.matches(/^("+'|'.join(i for i,_,p in items if int(p))+")$/)"}},
   "p":{".validate":"newData.isNumber() && newData.val() >= 0 && newData.val() <= 1000 + 500 * (now / 86400000 - newData.parent().child('j').val() + 1)"},"j":{".validate":"newData.isNumber() && (data.exists() ? newData.val() === data.val() : (newData.val() <= now / 86400000 && newData.val() > now / 86400000 - 2))"},"$o":no}},
 "i":{".read":OW,".write":OW,".indexOn":["t"],"$u":{".read":ME,".write":ME+f" && (!newData.exists() || {CAN})","l":{".validate":st(80)},"v":{".validate":st(60)},"lf":{".validate":f"newData.val() === 'u' || {OW}"},"t":num,"su":num,"so":num,"s":num,"$o":no}},
 "m":{".write":OW,"$u":{".read":f"auth != null && (auth.uid === $u || {OW})",".write":ME+" && !newData.exists()","$m":{".write":ME+f" && {CAN} && !data.exists() && newData.child('f').val() === 'u'","f":{".validate":"newData.val() === 'u' || newData.val() === 'o'"},"x":{".validate":st(1000,1)},"t":{".validate":"newData.isNumber() && newData.val() < now + 600000"},"h":{".write":ME+" && data.parent().child('f').val() === 'o'",".validate":"newData.isNumber()"},
   "k":{".validate":f"newData.val() === 'i' || newData.val() === 'a' || (newData.val() === 'v' && {OW})"},"d":{".validate":"newData.isNumber() && newData.val() > 0 && newData.val() <= 90"},"q":{".validate":st(24,1)},"qf":{".validate":"newData.val() === 'u' || newData.val() === 'o'"},"qx":{".validate":st(80)},"r":{".validate":"newData.isNumber() && newData.val() > 0 && newData.val() <= 20"},"s":{".validate":"newData.isNumber() && newData.val() >= 0 && newData.val() <= 8000000"},"$o":no}}},
 # فاضي دايماً: لو انقرا يعني القواعد فيها ميزات 3.2
 "rv":{".read":"auth != null"},
 # الكيبورد الخاص: المالك يسوي رموز، وأول واحد يكتب الرمز يصير له وحده
 "vc":{".read":OW,".write":OW,"$c":{".validate":"$c.matches(/^[A-Z0-9]{8}$/)","t":num,
   "u":{".write":f"auth != null && {REAL} && newData.val() === auth.uid && data.parent().child('t').exists() && (!data.exists() || data.val() === auth.uid)",".validate":st(128,1)},
   "n":{".write":f"auth != null && {REAL} && newData.parent().child('u').val() === auth.uid && data.parent().child('t').exists()",".validate":st(24)},"$o":no}},
 "vip":{".read":OW,".write":OW,"$u":{".read":ME,".write":ME+" && (!newData.exists() || (newData.isString() && newData.parent().parent().child('vc/' + newData.val() + '/u').val() === auth.uid))",".validate":"newData.isString() && newData.val().matches(/^[A-Z0-9]{8}$/)"}},
 # الذكاء الاصطناعي: منو حسابه ووين خادمه. المالك بس يكتبها
 "bot":{".read":"auth != null",".write":OW,"u":{".validate":st(128,1)},"url":{".validate":st(200,8)+" && newData.val().beginsWith('https://')"},"on":{".validate":"newData.isBoolean()"},"t":num,"$o":no},
 # صور وفيديو وصوت المراسلة: صاحب المحادثة والمالك بس يشوفونها. المستخدم يرسل صور وصوت، 40 باليوم بالكثير (العداد mc)
 "mm":{".write":OW,"$u":{".read":f"auth != null && (auth.uid === $u || {OW})",".write":ME+" && !newData.exists()","$m":{".write":ME+f" && {CAN} && !data.exists() && newData.parent().parent().parent().child('mc/' + $u + '/id').val() === $m && newData.parent().parent().parent().child('mc/' + $u + '/t').val() === now",
   ".validate":f"newData.isString() && ((newData.val().beginsWith('data:image/jpeg;base64,') && newData.val().length <= 400000) || (newData.val().beginsWith('data:audio/mp4;base64,') && newData.val().length <= 420000) || ({OW} && newData.val().beginsWith('data:video/') && newData.val().length <= 7500000))"}}},
 "mc":{"$u":{".read":ME,".write":ME+f" && {CAN} && newData.exists()",".validate":"newData.hasChildren(['d','n','t','id'])",
   "d":{".validate":"newData.isNumber() && newData.val() % 1 === 0 && (!data.exists() || newData.val() >= data.val()) && newData.val() <= now / 86400000 + 0.01 && newData.val() > now / 86400000 - 1.01"},
   "n":{".validate":"newData.isNumber() && newData.val() === (data.parent().child('d').val() === newData.parent().child('d').val() ? data.val() + 1 : 1) && newData.val() <= 40"},"t":{".validate":"newData.val() === now"},"id":{".validate":st(20,1)},"$o":no}}
}}
open(R+'firebase-rules.json','w',encoding='utf-8').write(json.dumps(rules,ensure_ascii=False,indent=1)+'\n')
print('rules',len(json.dumps(rules)),'كسب المهام',sum(int(p) for _,p in tasks))
