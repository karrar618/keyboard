// سيرفر الذكاء الاصطناعي لتطبيق SwiftType. يشتغل على Cloudflare Workers المجاني.
// ما فيه أي سر بالكود: حساب البوت ينشئه السيرفر بنفسه أول ما يشغّله المالك من التطبيق، ويبقى بذاكرته.
import { DurableObject } from 'cloudflare:workers';
import { chatMessages, helpMessages, tidy, rude, opens } from './brain.js';
import { forBot } from './talk.js';
import { FACE } from './face.js';

const FACE_V = 2, V = 4, TS = { '.sv': 'timestamp' };
// الحد المجاني 10000 وحدة باليوم. نوقف قبله، ولكل قسم نصيبه حتى ما ياكل واحد حصة الثاني
const CAP = { chat: 5600, ask: 3900 }, PER = { chat: 60, ask: 40 };
// الموديلات بالترتيب: لو واحد تعطل نجرّب اللي بعده. الأرقام سعر المليون كلمة داخل وخارج بالوحدات
const G4 = { id: '@cf/google/gemma-4-26b-a4b-it', i: 9091, o: 27273, oai: true }, L4 = { id: '@cf/meta/llama-4-scout-17b-16e-instruct', i: 24545, o: 77273 };
const TEXT = [G4, { id: '@cf/qwen/qwen3-30b-a3b-fp8', i: 4625, o: 30475, no: true }, L4], SEE = [G4, L4, { id: '@cf/mistralai/mistral-small-3.1-24b-instruct', i: 31876, o: 50488 }];

const H = env => ({ db: env.DB || 'https://swifttype-bd50e-default-rtdb.europe-west1.firebasedatabase.app', idt: env.IDT || 'https://identitytoolkit.googleapis.com/v1/accounts:', stk: env.STK || 'https://securetoken.googleapis.com/v1/token', ns: env.NS ? '&ns=' + env.NS : '' });
const fail = (code, st = 400) => Object.assign(new Error(code), { code, st });
async function call(m, u, b) {
  const r = await fetch(u, { method: m, headers: b === undefined ? {} : { 'content-type': 'application/json' }, body: b === undefined ? undefined : JSON.stringify(b) });
  const j = await r.json().catch(() => null);
  if (!r.ok) { const e = j && j.error; throw fail(String(e && e.message || e || r.status).slice(0, 80), r.status) }
  return j;
}
const db = (env, tok) => (m, p, b, q = '') => { const c = H(env); return call(m, c.db + p + '.json?auth=' + encodeURIComponent(tok) + c.ns + q, b) };
// منو صاحب التوكن؟ نقرأ فيه شي من قاعدة البيانات: لو مزور أو منتهي ترفضه Firebase نفسها، فبعدها اسمه مضمون
const who = t => { try { const p = JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(t.split('.')[1].replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0)))); return String(p.user_id || p.sub || '') } catch (e) { return '' } };
async function ownerOnly(env, t) {
  const u = who(String(t || '')); if (!u) throw fail('login', 401);
  const o = await db(env, t)('GET', '/owner').catch(() => { throw fail('login', 401) });
  if (!o || o !== u) throw fail('owner', 403); return u;
}
const sleep = ms => new Promise(r => setTimeout(r, ms));
const bot = env => env.BOT.get(env.BOT.idFromName('bot'));
// عنوان الجوال ما نحفظه مثل ما هو، بس بصمة تتغير كل يوم حتى نحسب الحد
const mark = async ip => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(Math.floor(Date.now() / 864e5) + '|' + ip)))].slice(0, 6).map(x => x.toString(16).padStart(2, '0')).join('');
const newKey = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 7);

async function think(AI, messages, { see, max, temp }) {
  let last;
  for (const m of see ? SEE : TEXT) try {
    const o = { messages, temperature: temp, ...(m.oai ? { max_completion_tokens: max + 300, chat_template_kwargs: { enable_thinking: false } } : { max_tokens: max }) };
    if (m.no) o.messages = messages.map((x, i) => i ? x : { ...x, content: x.content + '\n/no_think' });
    const r = await Promise.race([AI.run(m.id, o), sleep(28000).then(() => { throw new Error('slow') })]);
    const text = String(r && (r.response ?? r.choices?.[0]?.message?.content) || ''), u = r && r.usage || {};
    const cost = ((u.prompt_tokens || 1800) * m.i + (u.completion_tokens || 150) * m.o) / 1e6;
    if (tidy(text)) return { text, cost, model: m.id };
    last = new Error('empty');
  } catch (e) { last = e; if (/4006|daily free allocation|neurons/i.test(String(e && e.message))) throw fail('day', 429) }
  throw last || new Error('ai');
}

/* ===== السيرفر كله هنا: حساب البوت، الإعدادات، العدادات، والردود =====
   السيرفر المجاني يعطي الطلب العادي 10 أجزاء من الألف من الثانية بس، والصور والبحث بالدليل ياخذون أكثر.
   هذا الكائن وقته 30 ثانية، فالطلب يوصل له مثل ما هو وهو يسوي كل شي */
export class Bot extends DurableObject {
  constructor(ctx, env) { super(ctx, env); this.S = ctx.storage; this.tk = null; this.next = 0; this.hits = new Map() }
  async info() { const w = await this.S.get('who'), c = await this.S.get('set') || {}; return { uid: w ? w.uid : '', name: c.n || 'سويفت', persona: c.p || '', on: c.on !== false, v: c.v || 0 } }
  async day() { const d = Math.floor(Date.now() / 864e5); if (!this.D) this.D = await this.S.get('day') || { d: 0 }; if (this.D.d !== d) this.D = { d, chat: 0, ask: 0, nc: 0, na: 0, u: {} }; return this.D }
  async token() {
    if (this.tk && this.tk.e > Date.now()) return this.tk.t; if (this.tkp) return this.tkp;
    return this.tkp = (async () => {
      const w = await this.S.get('who'); if (!w) throw fail('setup', 409); const c = H(this.env);
      let r; try { r = await call('POST', c.stk + '?key=' + w.key, { grant_type: 'refresh_token', refresh_token: w.rt }) }
      catch (e) { const l = await call('POST', c.idt + 'signInWithPassword?key=' + w.key, { email: w.em, password: w.pw, returnSecureToken: true }); r = { id_token: l.idToken, refresh_token: l.refreshToken } }
      if (r.refresh_token && r.refresh_token !== w.rt) await this.S.put('who', { ...w, rt: r.refresh_token });
      this.tk = { t: r.id_token, e: Date.now() + 50 * 6e4 }; return r.id_token;
    })().finally(() => { this.tkp = null });
  }
  // أول تشغيل: ينشئ حسابه وصفحته بالشات مثل أي عضو
  async setup(key) {
    let w = await this.S.get('who'); const c = H(this.env);
    // لو المالك مسح الحسابات من Firebase، نسوي له حساب جديد بدل ما يعلق
    if (w) { this.tk = null; try { await this.token() } catch (e) { if (!/NOT_FOUND|INVALID_LOGIN|INVALID_PASSWORD|DISABLED/i.test(String(e.code))) throw e; w = null } }
    if (!w) {
      const rnd = [...crypto.getRandomValues(new Uint8Array(24))].map(x => (x % 36).toString(36)).join('');
      const em = 'bot-' + rnd.slice(0, 10) + '@swifttype-bd50e.firebaseapp.com', pw = rnd + 'Aa1';
      const r = await call('POST', c.idt + 'signUp?key=' + key, { email: em, password: pw, returnSecureToken: true });
      w = { em, pw, uid: r.localId, rt: r.refreshToken, key }; await this.S.put('who', w); this.tk = { t: r.idToken, e: Date.now() + 50 * 6e4 };
    } else if (key && key !== w.key) await this.S.put('who', w = { ...w, key });
    const d = db(this.env, await this.token()), i = await this.info();
    const me = await d('GET', '/u/' + w.uid);
    if (!me) {
      let u = ''; for (const x of ['swift_ai', 'swift_bot', 'swift_' + w.uid.slice(0, 6).toLowerCase().replace(/[^a-z0-9]/g, '0')]) { const h = await d('GET', '/n/' + x); if (h && h !== w.uid) continue; try { if (!h) await d('PUT', '/n/' + x, w.uid); u = x; break } catch (e) { } }
      if (!u) throw fail('name', 409);
      await d('PUT', '/p/' + w.uid, { u, n: i.name, a: '' });
      await d('PATCH', '/u/' + w.uid, { u, n: i.name, a: FACE, b: 'ذكاء اصطناعي. نادني باسمي أو رد على رسالتي وأسولف معك', c: '', f: '', nc: '', v: TS, j: TS, k: false });
      await this.S.put('set', { ...(await this.S.get('set') || {}), n: i.name, v: Date.now(), face: FACE_V });
    }
    return this.info();
  }
  // لو تغيّرت صورة «سويفت» الأصلية بالكود، نبدلها بحسابه مرة وحدة. اللي يختاره المالك بعدها من التطبيق يبقى
  async face() {
    const w = await this.S.get('who'); if (!w || this.faced) return; const c = await this.S.get('set') || {};
    if (c.face !== FACE_V) {
      const d = db(this.env, await this.token()); await d('PATCH', '/u/' + w.uid, { a: FACE, v: TS });
      await this.S.put('set', { ...c, face: FACE_V, v: Date.now() });
    }
    this.faced = true;
  }
  async conf(o) {
    const w = await this.S.get('who'); if (!w) throw fail('setup', 409); const c = await this.S.get('set') || {}, up = {};
    if (typeof o.n === 'string') { const n = o.n.replace(/[<>\s]+/g, ' ').trim().slice(0, 20); if (!n) throw fail('name'); c.n = up.n = n }
    if (typeof o.b === 'string') up.b = o.b.replace(/\s+/g, ' ').trim().slice(0, 120);
    if (typeof o.a === 'string') { if (o.a && !/^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/.test(o.a) || o.a.length > 16000) throw fail('pic'); up.a = o.a || FACE }
    if (typeof o.p === 'string') c.p = o.p.trim().slice(0, 300);
    if (typeof o.on === 'boolean') c.on = o.on;
    if (Object.keys(up).length) { const d = db(this.env, await this.token()); await d('PATCH', '/u/' + w.uid, { ...up, v: TS }); c.v = Date.now() }
    await this.S.put('set', c); return this.info();
  }
  // كل رسالة ينرد عليها مرة وحدة، وبحد لكل شخص ولليوم كله
  async claim(k, u) {
    const i = await this.info(); if (!i.uid) return { no: 'setup' }; if (!i.on) return { no: 'off' }; if (u === i.uid) return { no: 'self' };
    const seen = this.seen || (this.seen = await this.S.get('seen') || []); if (seen.includes(k)) return { no: 'seen' };
    const D = await this.day(); if (D.nc >= CAP.chat) return { no: 'day' }; if ((D.u[u] || 0) >= PER.chat) return { no: 'user' };
    if (!this.calm('c' + u, 8)) return { no: 'slow' };
    seen.push(k); if (seen.length > 150) seen.splice(0, 50); D.chat++; D.u[u] = (D.u[u] || 0) + 1; await this.S.put('seen', seen); await this.S.put('day', D); return { ok: true, ...i };
  }
  async take(ip) {
    const D = await this.day(), key = 'ip:' + ip; if (D.na >= CAP.ask || Object.keys(D.u).length > 4000) return { no: 'day' }; if ((D.u[key] || 0) >= PER.ask) return { no: 'user' };
    if (!this.calm(key, 8)) return { no: 'slow' };
    D.ask++; D.u[key] = (D.u[key] || 0) + 1; await this.S.put('day', D); return { ok: true, ...(await this.info()) };
  }
  // كم مرة بالدقيقة
  calm(key, max) { const t = Date.now(), h = (this.hits.get(key) || []).filter(x => t - x < 6e4); if (h.length >= max) return false; h.push(t); if (this.hits.size > 2000) this.hits.clear(); this.hits.set(key, h); return true }
  // ما ضبط الرد: نسمح للفحص الدوري يجرّب مرة ثانية وحدة
  async again(k) { const r = this.re || (this.re = new Set()); if (r.has(k)) return; r.add(k); if (r.size > 200) r.clear(); this.seen = (this.seen || []).filter(x => x !== k); await this.S.put('seen', this.seen) }
  async spend(kind, n) { const D = await this.day(); D[kind] = (D[kind] || 0) + n; await this.S.put('day', D) }
  // القواعد تمنع رسالتين بأقل من ثانية ونص، فنصفّها ورا بعض
  slot() { const t = Date.now(), at = Math.max(t, this.next); this.next = at + 1800; return at - t }
  async fetch(req) { return serve(this, req) }
  async sweep() { return sweep(this) }
  async stat() { const D = await this.day(); return { chat: D.chat, ask: D.ask, used: Math.round((D.nc || 0) + (D.na || 0)), cap: CAP.chat + CAP.ask, people: Object.keys(D.u || {}).filter(x => !x.startsWith('ip:')).length } }
}

/* ===== الرد بالشات العام ===== */
async function answer(B, k, m, all) {
  const back = async no => { await B.again(k); return { no } };
  const c = await B.claim(k, m.u); if (!c.ok) return c;
  const d = db(B.env, await B.token());
  const L = Object.entries(all).filter(([q, x]) => x && x.x && x.t <= m.t && q !== k && x.k !== 'hi').sort((a, b) => a[1].t - b[1].t).slice(-12);
  const list = L.map(([, x]) => ({ me: x.u === c.uid, n: x.n, x: x.k === 'i' ? '(صورة) ' + (x.x === '📷' ? '' : x.x) : x.k === 'a' ? '(رسالة صوتية)' : x.x }));
  let img = null, text = '';
  if (m.k === 'a') text = 'ما أسمع الصوتيات للحين، اكتبها لي وأرد عليك 🎧';
  else {
    if (m.k === 'i') img = await d('GET', '/gm/' + k).catch(() => null);
    if (typeof img !== 'string' || !img.startsWith('data:image/jpeg;base64,')) img = null;
    const q = m.r && all[m.r], msg = { ...m, x: m.x === '📷' ? 'شوف هذي الصورة' : m.x, toMe: !!q && q.u === c.uid || m.rn === c.name };
    try { const r = await think(B.env.AI, chatMessages({ name: c.name, persona: c.persona, list, m: msg, img }), { see: !!img, max: 260, temp: .8 }); await B.spend('nc', r.cost); text = tidy(r.text, { name: c.name }) }
    catch (e) { return e.code === 'day' ? { no: 'day' } : back('ai') }
    if (!text) return back('ai'); if (rude(text)) text = 'خلينا نغيّر السالفة 😄 وش أخبارك؟';
  }
  const key = newKey(), cut = (s, n) => String(s).slice(0, n).replace(/[\ud800-\udbff]$/, '');
  const up = { ['g/' + key]: { u: c.uid, n: c.name, x: text, v: c.v, t: TS, r: k, rn: cut(m.n, 24), rx: cut(m.k === 'a' ? '🎤' : m.x, 80) }, ['gl/' + c.uid]: TS, ['gk/' + c.uid]: key };
  for (let n = 0; ; n++) {
    await sleep(await B.slot());
    try { await d('PATCH', '/', up); return { ok: true, key } } catch (e) { if (n > 1) return back('post'); await sleep(700) }
  }
}
// التطبيق يرسل رقم الرسالة بس. السيرفر يقرأها بنفسه من الشات ويتأكد إنها جديدة وموجهة له
async function chat(B, b, ip) {
  const k = String(b.k || ''); if (!/^[\w-]{4,40}$/.test(k)) throw fail('msg');
  if (!B.calm('r' + ip, 20)) return { no: 'slow' };
  const i = await B.info(); if (!i.uid) return { no: 'setup' }; if (!i.on) return { no: 'off' };
  const all = await db(B.env, await B.token())('GET', '/g', undefined, '&orderBy=%22t%22&limitToLast=24') || {}, m = all[k];
  if (!m || !m.x || Math.abs(Date.now() - m.t) > 3e5 || !forBot(m, all, i.uid, i.name)) return { no: 'msg' };
  return answer(B, k, m, all);
}
// كل دقيقة: لو أحد ناداه ورسالته ما وصلت للسيرفر (نت ضعيف أو نسخة قديمة) يرد عليه
async function sweep(B) {
  await B.face().catch(() => { });
  const i = await B.info(); if (!i.uid || !i.on) return 0;
  const all = await db(B.env, await B.token())('GET', '/g', undefined, '&orderBy=%22t%22&limitToLast=40') || {}; let n = 0;
  for (const [k, m] of Object.entries(all).sort((a, b) => a[1].t - b[1].t)) {
    const old = Date.now() - m.t; if (n > 1 || old > 15e4 || old < 12e3 || !m.x || !forBot(m, all, i.uid, i.name)) continue;
    if ((await answer(B, k, m, all)).ok) n++;
  }
  return n;
}

/* ===== «اسأل»: يعلّم الشخص كيف يسوي اللي يبيه بالتطبيق ===== */
async function ask(B, b, ip) {
  const q = String(b.q || '').slice(0, 500).trim(), img = typeof b.img === 'string' && /^data:image\/jpeg;base64,[A-Za-z0-9+/=]+$/.test(b.img) && b.img.length < 420000 ? b.img : null;
  if (!q && !img) throw fail('empty');
  const h = (Array.isArray(b.h) ? b.h : []).slice(-3).filter(x => x && typeof x.q === 'string' && typeof x.a === 'string'), ui = /^[a-z]{2,3}$/.test(b.ui) ? b.ui : 'ar';
  const c = await B.take(ip); if (!c.ok) return c;
  const M = helpMessages({ name: c.name, q, img, h, ui });
  let r; try { r = await think(B.env.AI, M.messages, { see: !!img, max: img ? 900 : 520, temp: .3 }) } catch (e) { return { no: e.code === 'day' ? 'day' : 'ai' } }
  await B.spend('na', r.cost);
  const o = opens(tidy(r.text, { max: img ? 1800 : 900, name: c.name, lines: true }), M.sure);
  return rude(o.text) || !o.text ? { no: 'ai' } : { ok: true, a: o.text, open: o.open };
}

async function serve(B, req) {
  const J = (o, st = 200) => Response.json(o, { status: st, headers: { 'cache-control': 'no-store' } }), path = new URL(req.url).pathname;
  try {
    const s = await req.text(); if (s.length > 600000) throw fail('big', 413);
    let b; try { b = JSON.parse(s) } catch (e) { throw fail('json') } if (!b || typeof b !== 'object') throw fail('json');
    const ip = await mark(req.headers.get('x-ip') || 'x');
    if (path === '/ask') return J(await ask(B, b, ip));
    if (path === '/chat') { const p = chat(B, b, ip); B.ctx.waitUntil(p.catch(() => { })); return J(await p) }
    await ownerOnly(B.env, b.t);
    if (path === '/setup') { if (!/^[\w-]{20,60}$/.test(b.key || '')) throw fail('key'); return J({ ok: true, ...(await B.setup(b.key)) }) }
    if (path === '/set') return J({ ok: true, ...(await B.conf(b)) });
    return J({ ok: true, ...(await B.info()), ...(await B.stat()) });
  } catch (e) { const c = String(e && (e.code || e.message) || 'err').slice(0, 80); if (!e || !e.code) console.error(c); return J({ no: c }, e && e.st >= 400 && e.st < 600 ? e.st : 500) }
}

const page = url => `<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SwiftType AI</title>
<style>body{margin:0;min-height:100vh;display:grid;place-content:center;gap:16px;padding:24px;background:#17161f;color:#fff;font:18px/1.7 system-ui,sans-serif;text-align:center}h1{margin:0;font-size:28px}p{margin:0;color:#b9b6c9}code{direction:ltr;display:block;padding:16px;border-radius:12px;background:#2a2838;color:#fff;word-break:break-all;user-select:all}</style>
<h1>السيرفر شغّال</h1><p>انسخ هذا الرابط وأرسله لـ Claude، وخلصت.</p><code>${url}</code></html>`;

// الباب: يتأكد من الطلب ويوصله للكائن بدون ما يقرأه
const POST = new Set(['/ask', '/chat', '/setup', '/set', '/stat']);
export default {
  async fetch(req, env) {
    const u = new URL(req.url), no = (x, st) => Response.json({ no: x }, { status: st, headers: { 'cache-control': 'no-store' } });
    if (req.method === 'GET') return u.pathname === '/health' ? Response.json({ ok: true, v: V }, { headers: { 'cache-control': 'no-store' } }) : u.pathname === '/' ? new Response(page(u.origin), { headers: { 'content-type': 'text/html; charset=utf-8' } }) : no('path', 404);
    if (req.method !== 'POST') return no('method', 405);
    if (!POST.has(u.pathname)) return no('path', 404);
    const size = +(req.headers.get('content-length') || 0); if (!(size > 0 && size <= 600000)) return no('big', 413);
    const h = new Headers({ 'content-type': 'application/json', 'x-ip': req.headers.get('cf-connecting-ip') || 'x' });
    return bot(env).fetch(new Request(req.url, { method: 'POST', headers: h, body: req.body, duplex: 'half' }));
  },
  async scheduled(ev, env, ctx) { ctx.waitUntil(bot(env).sweep().catch(e => console.error(String(e && e.message)))) },
};
