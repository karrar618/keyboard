/* ===== الإطارات والأغلفة: صور جاهزة داخل fr، والمتحرك منها طبقات فوق بعض (المصدر src/art) ===== */
const FR=/*FR*/{};
function frameEls(id,still){const p=own(FR,id);if(!p)return [];const mk=(f,c,o)=>{const i=document.createElement('u');i.className='fr'+(c?' '+c:'');i.style.cssText=`background-image:url(fr/${f}.webp)`+(o?';transform-origin:'+o:'')+(p.b!==66?`;left:${50-p.b*1.25}%;top:${50-p.b*1.25}%;width:${p.b*2.5}%;height:${p.b*2.5}%`:'');return i};return still||calm?[mk(id,'','')]:p.l.map((x,i)=>mk(id+i,x[0],x[1]))}
/* ===== الصورة الشخصية ===== */
const okPic=a=>/^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/.test(a||'');
function avatar(p,size=48,o={}){ /* p: {n,u,a,f} أو 'owner' */
  const a=document.createElement('span'),i=document.createElement('i');a.className='av';a.style.setProperty('--s',size+'px');a.append(i);
  if(p==='owner'){a.classList.add('own');p={f:'owner'}}
  else if(p&&okPic(p.a)){const m=document.createElement('img');m.alt='';m.src=p.a;i.append(m)}
  else{const n=(p&&(p.n||p.u))||'؟';i.textContent=[...n][0].toUpperCase();let h=0;for(const c of n)h=(h*31+c.charCodeAt(0))%360;i.style.background=`linear-gradient(140deg,hsl(${h},55%,48%),hsl(${(h+45)%360},60%,28%))`}
  const f='f' in o?o.f:p&&p.f;if(f&&own(FR,f))a.append(...frameEls(f,o.still??size<64));return a}
const coverOf=c=>`#1b1220 url(fr/c_${FR.covers.includes(c)?c:'night'}.webp) center/cover`;
