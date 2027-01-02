// كلام مشترك بين السيرفر والتطبيق: هل الرسالة موجهة للذكاء الاصطناعي؟
const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
// ينادونه باسمه أو «يا بوت». اسم التطبيق نفسه (SwiftType، سويفت تايب) ما ينحسب
export function named(x, name) {
  const l = [...new Set([name, 'سويفت', 'swift'])].filter(Boolean).map(esc).join('|');
  return new RegExp('(^|[^\\p{L}\\p{N}])@?(' + l + ')(?! ?(type|تايب))(?![\\p{L}\\p{N}])|(^|\\s)يا بوت(?!\\p{L})', 'iu').test(String(x || ''));
}
// m الرسالة، all كل الرسائل {مفتاح: رسالة}، uid حسابه. تنحسب له لو نادوه، أو ردوا على رسالته، أو كمّل نفس الشخص كلامه وراه على طول
export function forBot(m, all, uid, name) {
  if (!m || !uid || m.u === uid || m.k === 'hi' || String(m.k || '').startsWith('s:')) return false;
  if (m.r) { const q = all[m.r]; return q ? q.u === uid || named(m.x, name) : m.rn === name || named(m.x, name); }
  if (named(m.x, name)) return true;
  let p = null; for (const k in all) { const y = all[k]; if (y && y.t < m.t && (!p || y.t > p.t)) p = y; }
  if (!p || p.u !== uid || m.t - p.t > 120000) return false;
  // يكلم الكل مو هو
  if (/(^|\s)@|(^|\s)(يا )?(شباب|جماعه|جماعة|ربع|عيال|ناس|حبايب|guys|everyone|all|millet|arkadaşlar)(\s|$|[؟?!،,.])/iu.test(m.x)) return false;
  const q = p.r && all[p.r]; return !!q && q.u === m.u;
}
