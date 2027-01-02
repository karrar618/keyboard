// يشغّل سيرفر الذكاء الاصطناعي (مجلد ai) على الجهاز للفحص: نفس الكود بالضبط، والموديل وهمي
import fs from 'node:fs';import os from 'node:os';import path from 'node:path';import http from 'node:http';import { pathToFileURL } from 'node:url';
const [, , src, port, DB, IDT, STK, NS] = process.argv;
const d = fs.mkdtempSync(path.join(os.tmpdir(), 'ai-'));fs.writeFileSync(d + '/package.json', '{"type":"module"}');
fs.writeFileSync(d + '/cf.js', 'export class DurableObject{constructor(ctx,env){this.ctx=ctx;this.env=env}}');
for (const f of fs.readdirSync(src)) if (f.endsWith('.js')) fs.writeFileSync(d + '/' + f, fs.readFileSync(src + '/' + f, 'utf8').replace("'cloudflare:workers'", "'./cf.js'"));
const M = await import(pathToFileURL(d + '/index.js'));
const mem = new Map(), copy = x => x === undefined ? x : structuredClone(x), log = [], C = { mode: 'ok', say: '', delay: 30 };
const storage = { get: async k => copy(mem.get(k)), put: async (k, v) => { mem.set(k, copy(v)) }, delete: async k => mem.delete(k) };
const AI = { run: async (m, o) => { log.push({ m, o }); await new Promise(r => setTimeout(r, C.delay)); if (C.mode === 'day') throw new Error('AiError: 4006: you have used up your daily free allocation of 10,000 neurons'); if (C.mode === 'fail' || C.mode === 'first' && m.includes('gemma')) throw new Error('AiError: 3040: Capacity temporarily exceeded');
  const u = o.messages[o.messages.length - 1].content, t = typeof u === 'string' ? u : u[0].text, x = C.say || (o.messages[0].content.includes('مساعد تطبيق') ? '1. افتح [[سمات]] واختار.\n2. اضغط الزر تحت.' : 'هلا بيك! ' + (t.match(/«([^»]*)»/) || [])[1]);
  return m.includes('gemma') ? { choices: [{ message: { content: x } }], usage: { prompt_tokens: 900, completion_tokens: 60 } } : { response: x, usage: { prompt_tokens: 900, completion_tokens: 60 } } } };
const env = { AI, DB, IDT, STK, NS: NS || '' };const obj = new M.Bot({ storage, waitUntil() { } }, env);
// مثل Cloudflare: كل النداءات توصل كنداء بعيد، والأخطاء يبقى منها كلامها بس
const stub = new Proxy({}, { get: (_, k) => k === 'then' ? undefined : k === 'fetch' ? r => obj.fetch(r) : async (...a) => { try { return copy(await obj[k](...a.map(copy))) } catch (e) { throw new Error(e.message) } } });
env.BOT = { idFromName: n => n, get: () => stub };
http.createServer((q, s) => { const b = []; q.on('data', x => b.push(x)); q.on('end', async () => {
  const H = { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*' }, body = Buffer.concat(b).toString(), J = o => { s.writeHead(200, { ...H, 'content-type': 'application/json' }); s.end(JSON.stringify(o)) };
  try {
    if (q.method === 'OPTIONS') { s.writeHead(204, H); return s.end() }
    if (q.url === '/__ctl') { Object.assign(C, JSON.parse(body || '{}')); return J({ log: log.splice(0), mem: Object.fromEntries(mem) }) }
    if (q.url === '/__mem') { for (const [k, v] of Object.entries(JSON.parse(body))) mem.set(k, v); obj.D = null; obj.seen = null; obj.hits.clear(); return J({}) }
    if (q.url === '/__cron') { let p; await M.default.scheduled({}, env, { waitUntil: x => { p = x } }); return J({ n: await p }) }
    const r = await M.default.fetch(new Request('http://x' + q.url, { method: q.method, headers: { 'cf-connecting-ip': q.headers['x-ip'] || '1.1.1.1', 'content-length': String(body.length) }, body: q.method === 'GET' ? undefined : body }), env, { waitUntil() { } });
    s.writeHead(r.status, { ...H, 'content-type': r.headers.get('content-type') }); s.end(await r.text());
  } catch (e) { s.writeHead(500, H); s.end(String(e && e.stack)) }
}) }).listen(+port, '127.0.0.1', () => console.log('ready'));
