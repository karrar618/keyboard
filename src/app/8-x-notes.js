/* ===== صفحة الإشعارات: كل نوع لحاله ===== */
PAGE.notes={sub:1,t:'الإشعارات',r(m){const box=h('div');m.append(box);const draw=()=>{if(!ME)return clear(box).append(empty('bell',T('سوّ حسابك حتى توصلك الإشعارات'),'',btn(T('دخول أو حساب جديد'),()=>open_('auth'))));
  const on=S.on('noteOn','0')&&App.canNote(),k=S.json('noteK',{})||{};
  const kind=(id,i,t,s)=>tog({i,t,s,on:k[id]!==false,set:v=>{k[id]=v;S.put('noteK',k);App.note(noteJson())}});
  clear(box).append(list(tog({i:'bell',t:T('تشغيل الإشعارات'),on,set:(v,f)=>{setNotes(v).then(r=>{f(r);draw();if(v&&!r)toast(T('الإشعارات مقفلة من إعدادات الجوال'))});return false}})),
    on?h('h2',T('شنو يوصلك')):null,
    on?list(...(isOwner()?[kind('m','talk',T('رسائل الناس'),T('ومنها اللي انكتموا تلقائياً')),kind('rp','flag',T('البلاغات')),kind('rt','star',T('تقييمات الناس')),kind('f','people',T('متابعين جدد'))]
      :[kind('m','talk',T('ردود خيال')),kind('a','pin',T('إعلانات خيال')),kind('f','people',T('متابعين جدد')),kind('v','load',T('نسخة جديدة من التطبيق'))])):null,
    h('p.note',T('التطبيق يشيك كل ربع ساعة تقريباً، فممكن الإشعار يتأخر شوي.')))};
  return {show:draw,wake:draw}}};
