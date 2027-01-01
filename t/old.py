# جوالات قديمة WebView حقها أقدم من المطلوب: لازم تطلع رسالة واضحة بدون انهيار
import sys;sys.path.insert(0,'t')
from dev import *
boot();sh('am start -n com.mykb/.Main');time.sleep(8);shot('old_app');alive('التطبيق ما ينهار على القديم')
ime();sh('am start -a android.intent.action.INSERT -t vnd.android.cursor.dir/contact');time.sleep(6);shot('old_form');sh('input tap 400 500');time.sleep(4);shot('old_kb1');sh('input tap 400 640');time.sleep(4);shot('old_kb2')
print(sh('dumpsys input_method | grep -E "mInputShown|mCurMethodId" | head -3'));alive('الكيبورد ما ينهار على القديم');finish()
