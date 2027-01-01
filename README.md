<p align="center"><img src="icon.png" width="110" alt=""></p>
<h1 align="center">SwiftType</h1>
<p align="center">كيبورد أندرويد يكتب العربي مشبّك وصحيح داخل الألعاب اللي ما تدعمه.<br>An Android keyboard that types proper Arabic inside games that don't support it.</p>
<p align="center"><b><a href="https://karrar618.github.io/keyboard/">صفحة التحميل · Download page</a></b></p>
<p align="center"><img src="site/ar1.webp" width="200" alt="الكيبورد والشات العام"> <img src="site/ar3.webp" width="200" alt="المظهر"> <img src="site/ar4.webp" width="200" alt="البروفايل"> <img src="site/ar5.webp" width="200" alt="متجر الإطارات"></p>

<div dir="rtl">

## وش فيه

- يعرف الألعاب لحاله: يشبّك العربي داخل اللعبة، ويكتب عادي في باقي التطبيقات.
- 16 لغة للكتابة مع العربي، واقتراحات تتعلم كلماتك وتبقى بجوالك.
- لوحة إيموجي فيها بحث وألوان ووجوه ورموز وزخرفة أسماء.
- الحافظة والسكرين شوت تنلصق بضغطة.
- تحديث تلقائي: ينزل ويتركّب لحاله والشاشة مطفية.
- ترجمة لـ59 لغة وأنت تكتب، وترجمة رسالة غيرك، داخل الجوال بمكتبة ML Kit (powered by Google Translate).
- المايك: تتكلم ويصير كلامك كتابة.
- أزرار الشريط ترتبها على كيفك، والكلام الطويل بالألعاب ينقرا من فوق لتحت.
- وضع للجوالات الضعيفة.
- سمات وإضاءة وخطوط، وصورتك خلفية للكيبورد.
- شات عام، صفحات شخصية، متابعة الأشخاص، نقاط ومهام، ومتجر إطارات.
- التطبيق بعشر لغات.

## كيف ينبني

المصدر داخل `src`، والصفحات الجاهزة `keyboard.html` و `home.html` تنبني منه:

</div>

```
python3 src/rules.py     # firebase-rules.json
python3 src/tr/conv.py   # الترجمات
python3 src/build.py     # keyboard.html + home.html + assets/l
python3 src/site.py      # index.html
```

<div dir="rtl">

كل تعديل على `main` يبني ملف APK من تبويب Actions. النشر للناس من نفس المكان: build ثم Run workflow مع تفعيل النشر.

الفحوصات داخل `t`: قواعد قاعدة البيانات على محاكي Firebase، والتطبيق كامل على أجهزة أندرويد وهمية.

## الرخص

الخطوط برخصة OFL، وبيانات الإيموجي من Unicode CLDR. النصوص داخل `licenses`.

من صنع خيال.

</div>
