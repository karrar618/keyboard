// سيرفر الذكاء الاصطناعي لتطبيق SwiftType. يشتغل على Cloudflare Workers.
const page = url => `<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SwiftType AI</title>
<style>body{margin:0;min-height:100vh;display:grid;place-content:center;gap:16px;padding:24px;background:#17161f;color:#fff;font:18px/1.7 system-ui,sans-serif;text-align:center}h1{margin:0;font-size:28px}p{margin:0;color:#b9b6c9}code{direction:ltr;display:block;padding:16px;border-radius:12px;background:#2a2838;color:#fff;word-break:break-all;user-select:all}</style>
<h1>السيرفر شغّال</h1><p>انسخ هذا الرابط وأرسله لـ Claude، وخلصت.</p><code>${url}</code></html>`;

export default {
  async fetch(req) {
    const u = new URL(req.url);
    if (u.pathname === '/health') return Response.json({ ok: true, v: 1 });
    return new Response(page(u.origin), { headers: { 'content-type': 'text/html; charset=utf-8' } });
  },
};
