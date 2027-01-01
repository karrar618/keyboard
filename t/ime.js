/* محرر وهمي يتصرف مثل خانة أندرويد: نص، مؤشر، ومنطقة كتابة مؤقتة */
window.IME={t:'',c:0,a:-1,b:-1,calls:[],h:0,mode:'app',shots:[],clip:'',clips:[],
  before(){return this.t.slice(0,this.c)},
  sel(){if(window.onMoved&&this.a>=0&&this.c!==this.b)onMoved()}};
window.Android={
  height(d){IME.h=d;document.documentElement.dataset.h=d},tint(c,l){IME.tint=c},
  compose(s){const I=IME;I.calls.push(['compose',s]);let x=I.a>=0?I.a:I.c,y=I.a>=0?I.b:I.c;I.t=I.t.slice(0,x)+s+I.t.slice(y);I.a=x;I.b=x+s.length;I.c=I.b;if(!s)I.a=I.b=-1},
  commit(s){const I=IME;I.calls.push(['commit',s]);let x=I.a>=0?I.a:I.c,y=I.a>=0?I.b:I.c;I.t=I.t.slice(0,x)+s+I.t.slice(y);I.c=x+s.length;I.a=I.b=-1},
  finish(){IME.calls.push(['finish']);IME.a=IME.b=-1},
  recompose(n,s){const I=IME;I.calls.push(['recompose',n,s]);const e=I.a>=0?I.a:I.c;I.t=I.t.slice(0,e-n)+I.t.slice(e);I.c-=n;if(I.a>=0){I.a-=n;I.b-=n}const cs=I.calls.length;Android.compose(s);I.calls.length=cs},
  del(){const I=IME;I.calls.push(['del']);if(I.a>=0&&I.b>I.a){const g=[...I.t.slice(0,I.c)];g.pop();const r=g.join('');I.t=r+I.t.slice(I.c);I.c=r.length;I.b=I.c;return}const g=[...I.t.slice(0,I.c)];g.pop();const r=g.join('');I.t=r+I.t.slice(I.c);I.c=r.length},
  send(){const I=IME;I.calls.push(['send']);I.sent=I.t;I.t='';I.c=0;I.a=I.b=-1},
  cursor(x,y){IME.calls.push(['cursor',x,y]);IME.c=Math.max(0,Math.min(IME.t.length,IME.c+x))},
  edit(k){IME.calls.push(['edit',k])},picker(){IME.calls.push(['picker'])},openApp(p){IME.calls.push(['openApp',p])},
  clips(){const r=JSON.stringify(IME.clips);IME.clips=[];return r},clip(){return IME.clip},
  shots(m,s){return JSON.stringify(IME.shots.filter(x=>x.t>=s).slice(0,m))},shotPin(i,o){IME.shots.forEach(x=>{if(x.id===i)x.p=o?1:0})},shotDel(i){IME.shots=IME.shots.filter(x=>i?x.id!==i:x.p)},
  shotPaste(i){IME.calls.push(['shot',i]);setTimeout(()=>onPasted(IME.img===false?'copied':'ok'),10)},painted(){},
  shotsState(){return IME.shotsSt||'on'},shotScan(){IME.calls.push(['shotScan'])},pickImage(){IME.calls.push(['pickImage'])},pickedShot(){const p=IME.picked||'';IME.picked='';return p},
  weak(){return !!IME.weak},
  translate(id,from,to,text){IME.calls.push(['translate',from,to,text]);setTimeout(()=>{const n=[from,to].filter(x=>(IME.need||[]).includes(x));if(n.length)return onJob(id,'','need:'+n.join(','));onJob(id,IME.fail?'':'<'+to+'>'+text,IME.fail||'')},IME.delay||25)},
  trGet(id,l){IME.calls.push(['trGet',l]);setTimeout(()=>{IME.need=(IME.need||[]).filter(x=>x!==l);IME.models=[...(IME.models||[]),l];onJob(id,'','')},80)},
  trModels(id){setTimeout(()=>onJob(id,JSON.stringify(IME.models||['ar']),''),10)},
  trEnd(){IME.calls.push(['trEnd'])},
  identify(id,t){setTimeout(()=>onJob(id,IME.lang||'en',''),10)},
  ocr(id,shot){setTimeout(()=>onJob(id,JSON.stringify(IME.lines||['Hello there','How are you?']),IME.ocrErr||''),20)},
  copy(s){IME.calls.push(['copy',s]);IME.clip=s},gt(){IME.calls.push(['gt'])},
  micStart(t){IME.calls.push(['micStart',t]);setTimeout(()=>onMic('ready',''),10)},micDone(){IME.calls.push(['micDone'])},micStop(){IME.calls.push(['micStop'])},micAllow(){IME.calls.push(['micAllow'])}
};
window.OPEN=(o={})=>{const I=IME;I.a=I.b=-1;onOpen({w:innerWidth,h:window.SH||800,act:4,priv:0,kind:'',raw:0,img:0,keep:0,game:0,pkg:'com.app',name:'تطبيق',soft:0,re:0,...o})};
/* اضغط زر بالحرف اللي عليه */
window.KEYPOS=l=>{const k=keys.find(k=>k.label===l||k.icon===l||k.out===l);if(!k)return null;const r=k.el.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]};
