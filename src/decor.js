/* ===== الزخرفة: في الكيبورد وفي التطبيق ===== */
const _map=(U,l,d)=>s=>[...s].map(c=>{const n=c.charCodeAt(0);return n>64&&n<91?String.fromCodePoint(U+n-65):n>96&&n<123?String.fromCodePoint(l+n-97):n>47&&n<58&&d?String.fromCodePoint(d+n-48):c}).join('');
const LAT=[_map(0x1D400,0x1D41A,0x1D7CE),_map(0x1D4D0,0x1D4EA),_map(0x1D56C,0x1D586),_map(0x1D5D4,0x1D5EE,0x1D7EC),_map(0x1D468,0x1D482),_map(0x1D670,0x1D68A,0x1D7F6),_map(0x24B6,0x24D0),_map(0xFF21,0xFF41,0xFF10),
  s=>[...s.toLowerCase()].map(c=>{const i='abcdefghijklmnopqrstuvwxyz'.indexOf(c);return i<0?c:[...'ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘqʀꜱᴛᴜᴠᴡxʏᴢ'][i]}).join(''),
  s=>[...s].map(c=>/[a-z]/i.test(c)?String.fromCodePoint(0x1F130+c.toUpperCase().charCodeAt(0)-65):c).join('')];
const kash=n=>s=>s.replace(/([بتثجحخسشصضطظعغفقكلمنهيئ])(?=[ابتثجحخدذرزسشصضطظعغفقكلمنهويةىأإآؤئ])/g,(m,c,i,a)=>c==='ل'&&/[اأإآ]/.test(a[i+1])?c:c+'ـ'.repeat(n));
const tash=s=>s.replace(/[بتثجحخدذرزسشصضطظعغفقكلمنهوي]/g,(c,i)=>c+['\u064E','\u0650','\u064F'][i%3]);
const FRM=['꧁ X ꧂','★彡 X 彡★','『 X 』','༺ X ༻','⚔ X ⚔','亗 X 亗','♛ X ♛','◤ X ◢','×͜× X ×͜×','•°• X •°•','⟪ X ⟫','ϟ X ϟ'];
function decorate(s){s=s.trim();if(!s)return [];const ar=/[\u0600-\u06ff]/.test(s),b=ar?[kash(1)(s),kash(2)(s),tash(s)]:LAT.map(f=>f(s));return [...new Set([...b,...FRM.map((f,i)=>f.replace('X',()=>ar?s:i%2?s:LAT[1](s)))])].filter(x=>x!==s)}
/* زخرفة من علامات عادية: تشتغل بكل الألعاب */
const GFRM=['xX % Xx','-= % =-','<< % >>','*** % ***','~ % ~','[ % ]','| % |','>> % <<','-- % --','_ % _','#%','@%'];
function decoSafe(s){s=s.trim();if(!s)return [];const ar=/[\u0600-\u06ff]/.test(s),b=ar?[kash(1)(s),kash(2)(s)]:[s.toUpperCase(),[...s].map((c,i)=>i%2?c.toLowerCase():c.toUpperCase()).join(''),[...s].join(' '),[...s].join('.')];return [...new Set([...b,...GFRM.map(f=>f.replace('%',()=>s))])].filter(x=>x!==s)}
