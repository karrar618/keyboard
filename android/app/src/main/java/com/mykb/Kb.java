package com.mykb;

import android.util.Log;
import android.content.ClipData;
import android.content.Context;
import android.content.ClipDescription;
import android.content.ClipboardManager;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.res.Configuration;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.Color;
import android.graphics.Rect;
import android.inputmethodservice.InputMethodService;
import android.net.Uri;
import android.os.Build;
import android.os.Handler;
import android.os.HandlerThread;
import android.os.Looper;
import android.os.PersistableBundle;
import android.os.SystemClock;
import android.text.InputType;
import android.view.Gravity;
import android.view.HapticFeedbackConstants;
import android.view.InputDevice;
import android.view.MotionEvent;
import android.view.KeyEvent;
import android.view.PixelCopy;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.view.inputmethod.EditorInfo;
import android.view.inputmethod.InputConnection;
import android.view.inputmethod.InputContentInfo;
import android.view.inputmethod.InputMethodManager;
import android.webkit.JavascriptInterface;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.WebMessage;
import android.webkit.WebMessagePort;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import android.widget.ImageView;
import android.widget.TextView;
import androidx.core.content.FileProvider;
import java.io.File;
import java.io.FileOutputStream;
import java.util.ArrayList;
import java.util.List;
import org.json.JSONArray;
import org.json.JSONException;
import org.json.JSONObject;

public class Kb extends InputMethodService {
  /** الخدمة الشغالة الحين، حتى تقدر صفحة الإعدادات تكلمها. */
  static Kb live;

  private final Handler main = new Handler(Looper.getMainLooper());
  /** أي سؤال للتطبيق الثاني (وش مكتوب عندك؟) يصير هنا، حتى ما يتجمد الكيبورد ولا التطبيق وهو ينتظر الجواب. */
  private HandlerThread io;
  private Handler bg;
  private Shots shots;
  private FrameLayout box;
  private WebView w;
  private TextView cover;
  private boolean loaded, opened, again;
  /** الصفحة انرسمت من بعد ما ظهرت النافذة: يعني اللي قدامه كيبورد شغال، وما يصير نغطيه */
  private boolean drawn;
  /** نتأكد من لون الشاشة نفسها بعد ما يظهر الكيبورد أو ينبني، مو كل ما تنعاد خانة الكتابة */
  private boolean needLook = true;
  /** صورة آخر كيبورد، تبان فوراً لين الصفحة تجهز */
  private ImageView still;
  private final Bitmap[] stills = new Bitmap[2];
  private final List<float[]> taps = new ArrayList<>();
  private int stillCut, back = Color.BLACK;
  private long died = -60_000;
  private int ping, tries;
  private final int[] lastDp = {310, 235};
  private String field = "";
  private final Mic mic = new Mic();

  private int px(int dp) { return Math.round(dp * getResources().getDisplayMetrics().density); }
  private Configuration conf() { return getResources().getConfiguration(); }
  private int side() { return conf().screenWidthDp > conf().screenHeightDp ? 1 : 0; }
  private SharedPreferences prefs() { return Boot.prefs(this); }
  private void js(String s) { if (w != null && loaded) w.evaluateJavascript(s, null); }

  @Override public void onCreate() {
    super.onCreate();
    live = this;
    io = new HandlerThread("kb-io");
    io.start();
    bg = new Handler(io.getLooper());
    ((ClipboardManager) getSystemService(CLIPBOARD_SERVICE)).addPrimaryClipChangedListener(onClip);
    shots = new Shots(this, bg, this::newShot);
    syncShots();
    // نبني صفحة الكيبورد من الحين، حتى تكون جاهزة قبل ما تنضغط أي خانة
    main.post(this::warm);
  }
  private void warm() { if (live == this && w == null && !Web.old()) make(); }

  @Override public void onStartInput(EditorInfo i, boolean restarting) {
    super.onStartInput(i, restarting);
    if (i != null && i.inputType != InputType.TYPE_NULL) warm();
  }

  @Override public void onDestroy() {
    live = null;
    mic.stop();
    Tr.end();
    main.removeCallbacksAndMessages(null);
    ((ClipboardManager) getSystemService(CLIPBOARD_SERVICE)).removePrimaryClipChangedListener(onClip);
    bg.post(shots::stop);
    io.quitSafely();
    box = null;
    cover = null;
    still = null;
    drop();
    super.onDestroy();
  }

  void syncShots() { bg.post(shots::sync); }
  private void newShot() { main.post(() -> js("window.onShot&&onShot()")); }
  // ===== شاشة الكيبورد: WebView واحد يبقى حي، ولو مات أو صار أسود ينبني من جديد =====
  @Override public View onCreateInputView() {
    box = new FrameLayout(this);
    box.setBackgroundColor(back);
    still = new ImageView(this);
    still.setScaleType(ImageView.ScaleType.FIT_XY);
    still.setVisibility(View.GONE);
    still.setOnTouchListener((v, e) -> {
      // الضغطات قبل ما تجهز الصفحة تنحفظ وتنكتب أول ما تجهز
      int a = e.getActionMasked();
      if ((a == MotionEvent.ACTION_UP || a == MotionEvent.ACTION_POINTER_UP) && taps.size() < 40) {
        int n = e.getActionIndex();
        if (e.getY(n) >= stillCut) { taps.add(new float[]{e.getX(n), v.getHeight() - e.getY(n)}); v.performHapticFeedback(HapticFeedbackConstants.KEYBOARD_TAP); }
      }
      return true;
    });
    cover = new TextView(this);
    cover.setBackgroundColor(Color.BLACK);
    cover.setTextColor(Color.WHITE);
    cover.setTextSize(17);
    cover.setGravity(Gravity.CENTER);
    cover.setPadding(px(24), 0, px(24), 0);
    cover.setOnClickListener(v -> { if (Web.old()) { Web.update(this); return; } tries = 0; rebuild(); });
    box.addView(still, new FrameLayout.LayoutParams(-1, px(lastDp[side()]), Gravity.BOTTOM));
    box.addView(cover, new FrameLayout.LayoutParams(-1, px(lastDp[side()])));
    cover(null);
    if (w == null) make(); else attach();
    return box;
  }
  private void attach() {
    if (w == null || box == null) return;
    ViewGroup p = (ViewGroup) w.getParent();
    if (p != null) p.removeView(w);
    box.addView(w, 0, new FrameLayout.LayoutParams(-1, px(lastDp[side()])));
  }
  /**
   * أندرويد يبلّغ الصفحة إنها انخفت لما ينزل الكيبورد، وأحياناً ما يبلّغها إنها رجعت (زر الرئيسية ثم رجوع، أو إخفاء وإظهار سريع).
   * فتبقى نايمة وما ترسم شي، والكيبورد يبان معلّق لثواني والضغطات ما تنكتب. نبلّغها بأنفسنا كل فتحة.
   */
  private void wake() {
    if (w == null) return;
    w.onResume();
    w.setVisibility(View.VISIBLE);
    w.dispatchWindowVisibilityChanged(View.VISIBLE);
  }
  /** لسه نايمة بعد التبليغ؟ نفصلها ونركّبها من جديد على طول، بدون ما ننتظر الفحص البطيء */
  private void nudge(int id) {
    WebView v = w;
    if (v == null || !loaded || drawn || id != ping || !opened) return;
    v.evaluateJavascript("document.visibilityState", r -> {
      if (id != ping || !opened || drawn || v != w || r == null || !r.contains("hidden")) return;
      Log.i("SwiftType", "asleep " + id);
      attach();
      wake();
      v.invalidate();
    });
  }
  private void cover(String text) {
    if (cover == null) return;
    if (text != null) { cover.setText(text); hideStill(false); }
    cover.setVisibility(text != null ? View.VISIBLE : View.GONE);
  }
  private String tapText() { return Web.text(this, "tap", "اضغط هنا لتشغيل الكيبورد"); }
  private String waitText() { return Web.text(this, "wait", "لحظة، الكيبورد يفتح"); }
  private void make() {
    loaded = false;
    if (Web.old()) { cover(Web.text(this, "old", "جوالك يحتاج تحديث Android System WebView حتى يشتغل الكيبورد. اضغط هنا للتحديث")); return; }
    try { w = new WebView(this); } catch (Throwable e) { w = null; cover(tapText()); return; }
    w.setBackgroundColor(Color.BLACK);
    if (soft()) w.setLayerType(View.LAYER_TYPE_SOFTWARE, null);
    w.setHapticFeedbackEnabled(false);
    w.setLongClickable(false);
    w.setOnLongClickListener(v -> true);
    w.setOverScrollMode(View.OVER_SCROLL_NEVER);
    w.setVerticalScrollBarEnabled(false);
    w.setHorizontalScrollBarEnabled(false);
    w.getSettings().setJavaScriptEnabled(true);
    w.getSettings().setDomStorageEnabled(true);
    w.getSettings().setTextZoom(100);
    w.getSettings().setMediaPlaybackRequiresUserGesture(false);
    // لا تسمح للنظام يقتل الكيبورد أول واحد لما اللعبة تاخذ الذاكرة
    w.setRendererPriorityPolicy(WebView.RENDERER_PRIORITY_IMPORTANT, false);
    w.addJavascriptInterface(this, "Android");
    w.setWebViewClient(new WebViewClient() {
      @Override public void onPageFinished(WebView v, String u) {
        if (v == w && !loaded) { loaded = true; pipe(); if (opened) open(false); }
      }
      @Override public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) {
        if (v == w) {
          drop();
          long now = SystemClock.uptimeMillis();
          if (opened) main.post(() -> rebuild());
          else if (now - died > 30_000) main.postDelayed(Kb.this::warm, 1500); // مات وهو مخفي: نبنيه من الحين
          died = now;
        }
        return true;
      }
    });
    drawn = false;
    needLook = true;
    attach();
    w.loadUrl("file:///android_asset/keyboard.html");
  }
  /** أوامر الكتابة توصل رسائل بالترتيب. الطريقة الثانية (JavascriptInterface) توقف الصفحة لين نرد، وهذا كان يثقل الكتابة */
  private WebMessagePort port;
  private void pipe() {
    try {
      WebMessagePort[] c = w.createWebMessageChannel();
      port = c[0];
      port.setWebMessageCallback(new WebMessagePort.WebMessageCallback() {
        @Override public void onMessage(WebMessagePort p, WebMessage m) { if (p == port && m != null) run(m.getData()); }
      }, main);
      w.postWebMessage(new WebMessage("port", new WebMessagePort[]{c[1]}), Uri.EMPTY);
    } catch (Throwable e) { port = null; }
  }
  private void run(String s) {
    try {
      JSONArray a = new JSONArray(s);
      switch (a.getString(0)) {
        case "compose": compose(a.getString(1)); break;
        case "commit": commit(a.getString(1)); break;
        case "finish": finish(); break;
        case "recompose": recompose(a.getInt(1), a.getString(2)); break;
        case "del": del(); break;
        case "send": send(); break;
        case "cursor": cursor(a.getInt(1), a.getInt(2)); break;
        case "edit": edit(a.getString(1)); break;
        case "picker": picker(); break;
        case "hide": hide(); break;
        case "openApp": openApp(a.getString(1)); break;
        case "shotPaste": shotPaste(a.getString(1)); break;
      }
    } catch (JSONException e) { }
  }
  /** لو إحنا أصلاً بالخيط الرئيسي ننفذ على طول */
  private void ui(Runnable r) { if (Looper.myLooper() == Looper.getMainLooper()) r.run(); else main.post(r); }
  private void drop() {
    if (port != null) { try { port.close(); } catch (Throwable e) { } port = null; }
    ping++;
    WebView v = w;
    w = null;
    loaded = false;
    if (v == null) return;
    ViewGroup p = (ViewGroup) v.getParent();
    if (p != null) p.removeView(v);
    v.destroy();
  }
  private void rebuild() {
    drop();
    if (!showStill()) cover(waitText());
    make();
    if (w != null) watch(++ping, 6000);
  }
  private boolean extra;
  /** الرسم بدون كرت الشاشة أثقل بكثير، فما يشتغل إلا لو شفنا سواد فعلي، وبعد يوم نجرّب الطبيعي من جديد */
  private boolean soft() { return prefs().getInt("softV", 0) == BuildConfig.VERSION_CODE && System.currentTimeMillis() - prefs().getLong("softT", 0) < 86_400_000L; }
  // الإصلاح بالتدريج: إنعاش، ثم بناء من جديد، ثم رسم بدون كرت الشاشة (الألعاب أحياناً تعطله). لو شفنا السواد بعيوننا نختصر الطريق
  private void recover(boolean black) {
    tries++;
    alive = 0;
    Log.i("SwiftType", "recover " + tries + (black ? " black" : " slow"));
    if (tries == 1 && w != null && loaded) {
      w.onPause();
      attach();
      wake();
      drawn = false;
      w.invalidate();
      open(true);
    } else if (tries <= 4) {
      if (black && tries >= 2) prefs().edit().putInt("softV", BuildConfig.VERSION_CODE).putLong("softT", System.currentTimeMillis()).apply();
      rebuild();
    } else { drop(); cover(tapText()); }
  }
  /** كم مرة ردت الصفحة وهي متأخرة بالرسم: يعني الجوال مشغول (لعبة ثقيلة)، مو خربانة */
  private int alive;
  private void check(int id) {
    WebView v = w;
    if (v == null || !loaded || alive >= 4) { recover(false); return; }
    boolean[] ok = {false};
    v.evaluateJavascript("document.visibilityState", r -> {
      if (ok[0] || id != ping || !opened) return;
      ok[0] = true;
      alive++;
      if (r != null && r.contains("hidden")) { attach(); wake(); }
      v.invalidate();
      watch(id, 3000);
    });
    main.postDelayed(() -> { if (!ok[0] && id == ping && opened) { ok[0] = true; recover(false); } }, 2500);
  }
  private void watch(int id, int ms) {
    long t = SystemClock.uptimeMillis();
    main.postDelayed(() -> {
      if (id != ping || !opened) return;
      // الجوال كله كان مشغول: نعطي الصفحة وقتها كامل قبل ما نحكم عليها
      if (SystemClock.uptimeMillis() - t > ms + 350) watch(id, ms);
      else if (tries == 1 && loaded && !extra) { extra = true; watch(id, 2500); } // بطيئة بس عايشة: فرصة ثانية قبل ما نبنيها
      else check(id);
    }, ms);
  }
  // الصفحة تنادي هذا بعد ما ترسم فعلاً، وبعدها نتأكد من لون الشاشة نفسها
  @JavascriptInterface public void painted(int id) {
    main.post(() -> {
      Log.i("SwiftType", "painted " + id + (id == ping && opened ? "" : " late, now " + ping));
      if (id != ping || !opened) return;
      int k = ++ping;
      alive = 0;
      drawn = true;
      cover(null);
      main.postDelayed(() -> { if (ping == k) hideStill(true); }, 60);
      // قراءة لون الشاشة توقف كرت الشاشة لحظة، فما نسويها وهو يكتب
      if (!needLook) return;
      main.postDelayed(() -> look(k, 0), 150);
      main.postDelayed(() -> look(k, 1), 1500);
    });
  }
  private void look(int id, int n) {
    if (id != ping || !opened || w == null || w.getWidth() == 0 || w.getHeight() == 0) return;
    try {
      int[] at = new int[2];
      w.getLocationInWindow(at);
      Bitmap b = Bitmap.createBitmap(60, 40, Bitmap.Config.ARGB_8888);
      PixelCopy.request(getWindow().getWindow(), new Rect(at[0], at[1], at[0] + w.getWidth(), at[1] + w.getHeight()), b, r -> {
        if (id != ping || !opened || r != PixelCopy.SUCCESS) return;
        int first = b.getPixel(0, 0), diff = 0;
        for (int x = 0; x < 60; x++) for (int q = 0; q < 40; q++) {
          int c = b.getPixel(x, q);
          // سمات غامقة بأزرار شفافة فرقها بسيط، وكانت تنحسب «سواد» فينبني الكيبورد من جديد وهو سليم
          if (Math.abs(Color.red(c) - Color.red(first)) + Math.abs(Color.green(c) - Color.green(first)) + Math.abs(Color.blue(c) - Color.blue(first)) > 9) diff++;
        }
        if (diff > 3) { tries = 0; needLook = false; }
        else if (n < 2) main.postDelayed(() -> look(id, 2), 250);
        else recover(true);
      }, main);
    } catch (Exception e) { }
  }

  // ===== الصورة الفورية: آخر شكل للكيبورد، تبان بدل «لحظة، الكيبورد يفتح» =====
  /** خانة كتابة عادية، يعني نفس صفحة الحروف اللي بالصورة (مو أرقام ولا إيميل ولا كلمة سر) */
  private static boolean plain(EditorInfo i) {
    if (i == null || (i.imeOptions & EditorInfo.IME_FLAG_NO_PERSONALIZED_LEARNING) != 0) return false;
    if (i.inputType == InputType.TYPE_NULL) return true;
    int v = i.inputType & InputType.TYPE_MASK_VARIATION;
    return (i.inputType & InputType.TYPE_MASK_CLASS) == InputType.TYPE_CLASS_TEXT
        && v != InputType.TYPE_TEXT_VARIATION_PASSWORD && v != InputType.TYPE_TEXT_VARIATION_VISIBLE_PASSWORD && v != InputType.TYPE_TEXT_VARIATION_WEB_PASSWORD
        && v != InputType.TYPE_TEXT_VARIATION_EMAIL_ADDRESS && v != InputType.TYPE_TEXT_VARIATION_WEB_EMAIL_ADDRESS && v != InputType.TYPE_TEXT_VARIATION_URI;
  }
  private File stillFile(int side) { return new File(getCacheDir(), "still" + side + ".jpg"); }
  private boolean showStill() {
    if (still == null) return false;
    if (still.getVisibility() == View.VISIBLE) return true;
    int side = side(), dp = prefs().getInt("stillH" + side, 0);
    if (dp == 0 || prefs().getInt("stillW" + side, 0) != conf().screenWidthDp || !plain(getCurrentInputEditorInfo())) return false;
    if (stills[side] == null) stills[side] = BitmapFactory.decodeFile(stillFile(side).getPath());
    if (stills[side] == null) return false;
    stillCut = prefs().getInt("stillT" + side, 0);
    lastDp[side] = dp;
    still.setImageBitmap(stills[side]);
    still.getLayoutParams().height = px(dp);
    if (w != null && w.getLayoutParams() != null) { w.getLayoutParams().height = px(dp); w.setLayoutParams(w.getLayoutParams()); }
    cover(null);
    still.setVisibility(View.VISIBLE);
    still.requestLayout();
    Log.i("SwiftType", "still shown");
    return true;
  }
  private void hideStill(boolean type) {
    if (still == null || still.getVisibility() != View.VISIBLE) return;
    still.setVisibility(View.GONE);
    Log.i("SwiftType", "still hidden");
    if (type) for (int n = 0; n < taps.size(); n++) { float[] t = taps.get(n); main.postDelayed(() -> poke(t[0], t[1]), 20 + n * 35L); }
    if (type && !taps.isEmpty()) Log.i("SwiftType", "still taps " + taps.size());
    taps.clear();
  }
  /** ضغطة محفوظة نعيدها على الصفحة بنفس مكانها (المسافة محسوبة من تحت) */
  private void poke(float x, float up) {
    if (w == null || !opened) return;
    long t = SystemClock.uptimeMillis();
    for (int a : new int[]{MotionEvent.ACTION_DOWN, MotionEvent.ACTION_UP}) {
      MotionEvent.PointerProperties p = new MotionEvent.PointerProperties();
      p.toolType = MotionEvent.TOOL_TYPE_FINGER;
      MotionEvent.PointerCoords c = new MotionEvent.PointerCoords();
      c.x = x; c.y = w.getHeight() - up; c.pressure = 1; c.size = 1;
      MotionEvent e = MotionEvent.obtain(t, a == MotionEvent.ACTION_DOWN ? t : t + 10, a, 1, new MotionEvent.PointerProperties[]{p}, new MotionEvent.PointerCoords[]{c},
          0, 0, 1, 1, 0, 0, InputDevice.SOURCE_TOUCHSCREEN, 0);
      w.dispatchTouchEvent(e);
      e.recycle();
    }
  }
  /** الصفحة تطلب صورة لما تكون الأزرار نظيفة. الشريط اللي فوقها ينمسح: فيه كلامك ونسخك. */
  @JavascriptInterface public void snap(float top) {
    main.post(() -> {
      if (!opened || w == null || w.getWidth() == 0 || w.getHeight() == 0 || (still != null && still.getVisibility() == View.VISIBLE) || !plain(getCurrentInputEditorInfo())) return;
      int side = side(), dp = lastDp[side], wide = conf().screenWidthDp, cut = Math.round(top * getResources().getDisplayMetrics().density);
      if (cut <= 0 || cut >= w.getHeight() || Math.abs(w.getHeight() - px(dp)) > 2) return;
      try {
        int[] at = new int[2];
        w.getLocationInWindow(at);
        Bitmap b = Bitmap.createBitmap(w.getWidth(), w.getHeight(), Bitmap.Config.ARGB_8888);
        PixelCopy.request(getWindow().getWindow(), new Rect(at[0], at[1], at[0] + w.getWidth(), at[1] + w.getHeight()), b, r -> {
          if (r == PixelCopy.SUCCESS && opened) bg.post(() -> keepStill(b, side, dp, wide, cut));
        }, main);
      } catch (Exception e) { }
    });
  }
  private void keepStill(Bitmap b, int side, int dp, int wide, int cut) {
    Paint p = new Paint();
    p.setColor(b.getPixel(1, 1));
    new Canvas(b).drawRect(0, 0, b.getWidth(), cut, p);
    // صورة سوداء أو لون واحد ما تنحفظ
    int first = b.getPixel(0, b.getHeight() - 1), diff = 0;
    for (int x = 0; x < b.getWidth(); x += Math.max(1, b.getWidth() / 60))
      for (int y = cut; y < b.getHeight(); y += Math.max(1, (b.getHeight() - cut) / 40)) {
        int c = b.getPixel(x, y);
        if (Math.abs(Color.red(c) - Color.red(first)) + Math.abs(Color.green(c) - Color.green(first)) + Math.abs(Color.blue(c) - Color.blue(first)) > 24) diff++;
      }
    if (diff <= 8) return;
    File f = stillFile(side), t = new File(f.getPath() + ".new");
    try (FileOutputStream o = new FileOutputStream(t)) { b.compress(Bitmap.CompressFormat.JPEG, 90, o); } catch (Exception e) { return; }
    if (!t.renameTo(f)) return;
    prefs().edit().putInt("stillH" + side, dp).putInt("stillW" + side, wide).putInt("stillT" + side, cut).apply();
    main.post(() -> { stills[side] = b; js("window.onSnap&&onSnap()"); });
  }

  // ===== فتح الكيبورد وتبديل الخانات =====
  /** بصمة الخانة. داخل المتصفحات كل الخانات عند أندرويد «نفس الخانة»، فلازم نفرّق بينها بأنفسنا. */
  private static String mark(EditorInfo i) {
    return i == null ? "" : i.packageName + "|" + i.fieldId + "|" + i.fieldName + "|" + i.inputType + "|" + i.imeOptions + "|" + i.hintText + "|" + i.label;
  }

  @Override public void onStartInputView(EditorInfo i, boolean restarting) {
    super.onStartInputView(i, restarting);
    tries = 0;
    extra = false;
    String m = mark(i);
    if (!restarting || !opened || w == null || !m.equals(field)) {
      again = restarting && opened;
      field = m;
      opened = true;
      open(false);
      again = false;
      return;
    }
    // نفس الخانة على ما يبدو: نتأكد من المكتوب فيها قبل ما نكمل على القديم
    around(400, (a, b) -> js("window.onRestart&&onRestart(" + JSONObject.quote(a) + ")"));
  }

  private void open(boolean keep) {
    if (w == null) { rebuild(); return; }
    int id = ++ping;
    Log.i("SwiftType", "open " + id + (loaded ? "" : " loading") + (drawn ? "" : " undrawn") + (keep ? " keep" : "") + (again ? " re" : ""));
    if (keep) needLook = true;
    if (!loaded) showStill();
    // الصورة والغطاء بس للصفحة اللي لسه ما انرسمت. لو غطينا كيبورد شغال، يضغط وما يبان شي وبعدين تنكتب كلها مرة وحدة
    main.postDelayed(() -> { if (id == ping && opened && !drawn && !showStill()) cover(waitText()); }, 600);
    if (!loaded) { watch(id, 6000); return; }
    wake();
    main.postDelayed(() -> nudge(id), 200);
    main.postDelayed(() -> nudge(id), 500);
    EditorInfo i = getCurrentInputEditorInfo();
    String pkg = i == null || i.packageName == null ? "" : i.packageName, kind = "";
    int act = 0;
    boolean priv = false, raw = false, img = false, one = false;
    if (i != null) {
      int c = i.inputType & InputType.TYPE_MASK_CLASS, v = i.inputType & InputType.TYPE_MASK_VARIATION;
      if ((i.imeOptions & EditorInfo.IME_FLAG_NO_ENTER_ACTION) == 0) act = i.imeOptions & EditorInfo.IME_MASK_ACTION;
      // خانة من سطر واحد: أي سطر جديد فيها يرسل الرسالة
      one = c == InputType.TYPE_CLASS_TEXT && (i.inputType & (InputType.TYPE_TEXT_FLAG_MULTI_LINE | InputType.TYPE_TEXT_FLAG_IME_MULTI_LINE)) == 0;
      if (c == InputType.TYPE_CLASS_TEXT) {
        priv = v == InputType.TYPE_TEXT_VARIATION_PASSWORD || v == InputType.TYPE_TEXT_VARIATION_VISIBLE_PASSWORD || v == InputType.TYPE_TEXT_VARIATION_WEB_PASSWORD;
        if (v == InputType.TYPE_TEXT_VARIATION_EMAIL_ADDRESS || v == InputType.TYPE_TEXT_VARIATION_WEB_EMAIL_ADDRESS) kind = "email";
        else if (v == InputType.TYPE_TEXT_VARIATION_URI) kind = "url";
      } else if (c == InputType.TYPE_CLASS_NUMBER) { kind = "num"; priv = v == InputType.TYPE_NUMBER_VARIATION_PASSWORD; }
      else if (c == InputType.TYPE_CLASS_PHONE) kind = "phone";
      else if (c == InputType.TYPE_CLASS_DATETIME) kind = "num";
      if ((i.imeOptions & EditorInfo.IME_FLAG_NO_PERSONALIZED_LEARNING) != 0) priv = true;
      raw = i.inputType == InputType.TYPE_NULL;
      img = accepts(i, "image/png");
    }
    JSONObject o = new JSONObject();
    try {
      o.put("w", conf().screenWidthDp).put("h", conf().screenHeightDp).put("act", act).put("priv", priv ? 1 : 0).put("kind", kind).put("raw", raw ? 1 : 0).put("img", img ? 1 : 0).put("one", one ? 1 : 0).put("sg", Integer.toString(mark(i).hashCode(), 36))
        .put("keep", keep ? 1 : 0).put("game", Games.is(this, pkg) ? 1 : 0).put("pkg", pkg).put("name", Games.name(this, pkg)).put("soft", soft() ? 1 : 0).put("re", again ? 1 : 0);
    } catch (JSONException e) { }
    w.evaluateJavascript("(function(){try{onOpen(" + o + ");requestAnimationFrame(function(){requestAnimationFrame(function(){Android.painted(" + id + ")})})}catch(e){console.error(e)}})()", null);
    // إعادة الخانة وهو يكتب: الصفحة أصلاً ظاهرة، فنعطيها وقت أطول قبل ما نحكم إنها علقت
    watch(id, drawn ? 4000 : 1800);
    if (!keep && !priv && !raw) around(200, (a, b) -> js("window.onAround&&onAround(" + JSONObject.quote(a) + ")"));
  }

  @Override public void onFinishInputView(boolean f) {
    super.onFinishInputView(f);
    Log.i("SwiftType", "finish");
    opened = false;
    ping++;
    mic.stop();
    js("onHide()");
    hideStill(false);
    taps.clear();
    cover(null);
  }
  @Override public void onWindowShown() {
    super.onWindowShown();
    if (opened) wake();
  }
  @Override public void onWindowHidden() {
    super.onWindowHidden();
    Log.i("SwiftType", "window hidden");
    needLook = true;
    drawn = false;
  }
  @Override public void onConfigurationChanged(Configuration c) {
    super.onConfigurationChanged(c);
    main.postDelayed(() -> { if (opened) open(true); }, 250);
  }
  @Override public boolean onEvaluateFullscreenMode() { return false; }

  // ===== قراءة المكتوب في الخانة، بعيد عن الخيط الرئيسي =====
  private interface Got { void on(String before, String after); }
  private void around(int n, Got g) {
    InputConnection c = getCurrentInputConnection();
    if (c == null || bg == null) return;
    bg.post(() -> {
      CharSequence a, b;
      try { a = c.getTextBeforeCursor(n, 0); b = c.getTextAfterCursor(1, 0); } catch (Exception e) { return; }
      if (a == null || b == null) return;
      String x = a.toString(), y = b.toString();
      main.post(() -> { if (opened && c == getCurrentInputConnection()) g.on(x, y); });
    });
  }

  private final Runnable refresh = () -> around(200, (a, b) -> js("window.onAround&&onAround(" + JSONObject.quote(a) + ")"));
  @Override public void onUpdateSelection(int os, int oe, int ns, int ne, int cs, int ce) {
    super.onUpdateSelection(os, oe, ns, ne, cs, ce);
    main.removeCallbacks(refresh);
    // لو اللعبة فرّغت خانة الكتابة بنفسها، ننسى النص القديم حتى ما يرجع
    if (os > 0 && ns == 0 && ne == 0 && ce <= 0) {
      long t = SystemClock.uptimeMillis();
      around(1, (a, b) -> { if (a.isEmpty() && b.isEmpty()) js("window.onCleared&&onCleared(" + (SystemClock.uptimeMillis() - t) + ")"); });
    } else if (cs >= 0 && ce > cs && (ns != ce || ne != ce)) js("onMoved()");
    else if (cs < 0) main.postDelayed(refresh, 300);
  }

  // ===== أوامر الصفحة =====
  @JavascriptInterface public void height(int dp) {
    main.post(() -> {
      if (w == null || w.getLayoutParams() == null) return;
      int d = Math.max(120, Math.min(dp, conf().screenHeightDp * 85 / 100));
      lastDp[side()] = d;
      ViewGroup.LayoutParams p = w.getLayoutParams();
      if (p.height != px(d)) { p.height = px(d); w.setLayoutParams(p); }
      if (cover != null && cover.getLayoutParams() != null) { cover.getLayoutParams().height = px(d); cover.requestLayout(); }
    });
  }
  /** لون الشريط تحت الكيبورد يصير نفس لون السمة. */
  @SuppressWarnings("deprecation")
  @JavascriptInterface public void tint(String color, boolean light) {
    main.post(() -> {
      try {
        Window x = getWindow().getWindow();
        int c = Color.parseColor(color);
        back = c;
        x.setNavigationBarColor(c);
        if (box != null) box.setBackgroundColor(c);
        View d = x.getDecorView();
        int f = d.getSystemUiVisibility(), b = View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR;
        d.setSystemUiVisibility(light ? f | b : f & ~b);
        if (Build.VERSION.SDK_INT >= 29) x.setNavigationBarContrastEnforced(false);
      } catch (Exception e) { }
    });
  }
  private void with(java.util.function.Consumer<InputConnection> f) {
    ui(() -> { InputConnection c = getCurrentInputConnection(); if (c != null) f.accept(c); });
  }
  @JavascriptInterface public void del() { ui(() -> sendDownUpKeyEvents(KeyEvent.KEYCODE_DEL)); }
  @JavascriptInterface public void compose(String s) { with(c -> c.setComposingText(s, 1)); }
  @JavascriptInterface public void commit(String s) { with(c -> c.commitText(s, 1)); }
  @JavascriptInterface public void finish() { with(InputConnection::finishComposingText); }
  /** يمسح آخر n حرف كتبناها ويكتب مكانها، لما تعيد اللعبة تشغيل الخانة ونكمل على نفس السطر. */
  @JavascriptInterface public void recompose(int n, String s) {
    with(c -> { c.beginBatchEdit(); c.deleteSurroundingText(n, 0); c.setComposingText(s, 1); c.endBatchEdit(); });
  }
  @JavascriptInterface public void send() {
    with(c -> {
      EditorInfo i = getCurrentInputEditorInfo();
      if (i == null) return;
      c.finishComposingText();
      int a = i.imeOptions & EditorInfo.IME_MASK_ACTION;
      boolean no = (i.imeOptions & EditorInfo.IME_FLAG_NO_ENTER_ACTION) != 0;
      if (!no && a != EditorInfo.IME_ACTION_NONE && a != EditorInfo.IME_ACTION_UNSPECIFIED) c.performEditorAction(a);
      else sendDownUpKeyEvents(KeyEvent.KEYCODE_ENTER);
    });
  }
  /** تحريك المؤشر: خطوات يمين/يسار وفوق/تحت. */
  @JavascriptInterface public void cursor(int dx, int dy) {
    ui(() -> {
      for (int k = 0; k < Math.min(30, Math.abs(dx)); k++) sendDownUpKeyEvents(dx < 0 ? KeyEvent.KEYCODE_DPAD_LEFT : KeyEvent.KEYCODE_DPAD_RIGHT);
      for (int k = 0; k < Math.min(10, Math.abs(dy)); k++) sendDownUpKeyEvents(dy < 0 ? KeyEvent.KEYCODE_DPAD_UP : KeyEvent.KEYCODE_DPAD_DOWN);
    });
  }
  @JavascriptInterface public void edit(String k) {
    with(c -> {
      switch (k) {
        case "home": c.setSelection(0, 0); break;
        case "end": c.performContextMenuAction(android.R.id.selectAll); sendDownUpKeyEvents(KeyEvent.KEYCODE_DPAD_RIGHT); break;
        case "all": c.performContextMenuAction(android.R.id.selectAll); break;
        case "paste": c.performContextMenuAction(android.R.id.paste); break;
        case "clear": c.performContextMenuAction(android.R.id.selectAll); c.commitText("", 1); break;
        case "copy": case "cut":
          bg.post(() -> {
            CharSequence s = null;
            try { s = c.getSelectedText(0); } catch (Exception e) { }
            boolean none = s == null || s.length() == 0;
            main.post(() -> {
              if (none) c.performContextMenuAction(android.R.id.selectAll);
              c.performContextMenuAction("copy".equals(k) ? android.R.id.copy : android.R.id.cut);
            });
          });
          break;
      }
    });
  }
  @JavascriptInterface public void picker() {
    main.post(() -> ((InputMethodManager) getSystemService(INPUT_METHOD_SERVICE)).showInputMethodPicker());
  }
  @JavascriptInterface public boolean weak() { return Boot.weak(this); }
  /** شعار «powered by Google Translate» لازم يفتح موقعها */
  @JavascriptInterface public void gt() {
    main.post(() -> {
      requestHideSelf(0);
      try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse("https://translate.google.com")).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); } catch (Exception e) { }
    });
  }
  @JavascriptInterface public void hide() { ui(() -> requestHideSelf(0)); }
  @JavascriptInterface public void openApp(String page) {
    main.post(() -> {
      requestHideSelf(0);
      startActivity(new Intent(this, Main.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK).putExtra("go", page));
    });
  }

  // ===== الحافظة: كل نسخة تنحفظ لحظة ما تنسخها، حتى والكيبورد مسكر =====
  private final ClipboardManager.OnPrimaryClipChangedListener onClip = () -> { if (bg != null) bg.post(this::grab); };
  private ClipData clipData() {
    ClipData d = ((ClipboardManager) getSystemService(CLIPBOARD_SERVICE)).getPrimaryClip();
    if (d == null || d.getItemCount() == 0) return null;
    PersistableBundle x = d.getDescription().getExtras();
    return x != null && x.getBoolean("android.content.extra.IS_SENSITIVE") ? null : d;
  }
  private void grab() {
    try {
      ClipData d = clipData();
      if (d == null) return;
      CharSequence t = d.getItemAt(0).getText();
      Uri u = d.getItemAt(0).getUri();
      if (t != null && t.length() > 0) {
        if (t.length() <= 100000) { queue(t.toString()); main.post(() -> js("window.clipNow&&clipNow()")); }
      } else if (u != null && d.getDescription().hasMimeType("image/*") && !"com.mykb.files".equals(u.getAuthority())) {
        if (Shots.save(this, u, getContentResolver().getType(u)) != null) newShot();
      }
    } catch (Exception e) { }
  }
  private synchronized void queue(String s) throws JSONException {
    JSONArray old = new JSONArray(prefs().getString("clips2", "[]")), a = new JSONArray();
    int size = s.length();
    a.put(new JSONArray().put(s).put(System.currentTimeMillis()));
    for (int k = 0; k < old.length() && k < 24; k++) {
      String o = old.getJSONArray(k).optString(0);
      size += o.length();
      if (size > 400000) break;
      if (!o.equals(s)) a.put(old.getJSONArray(k));
    }
    prefs().edit().putString("clips2", a.toString()).apply();
  }
  /** الأحدث أول، [نص، وقت النسخ]. تتسلمها الصفحة مرة وحدة وتحفظها عندها. */
  @JavascriptInterface public synchronized String clips() {
    String s = prefs().getString("clips2", "[]");
    if (!"[]".equals(s)) prefs().edit().remove("clips2").apply();
    return s;
  }
  /** المنسوخ الحين مع وقته، لو انتسخ والكيبورد مو شغال. */
  @JavascriptInterface public String clip() {
    try {
      ClipData d = clipData();
      CharSequence t = d == null ? null : d.getItemAt(0).getText();
      return t == null || t.length() == 0 || t.length() > 100000 ? "" : new JSONArray().put(t.toString()).put(d.getDescription().getTimestamp()).toString();
    } catch (Exception e) { return ""; }
  }

  // ===== الترجمة والمايك: الجواب يرجع للصفحة برقم الطلب =====
  private void job(int id, String a, String b) {
    main.post(() -> js("window.onJob&&onJob(" + id + "," + JSONObject.quote(a == null ? "" : a) + "," + JSONObject.quote(b == null ? "" : b) + ")"));
  }
  @JavascriptInterface public void translate(int id, String from, String to, String text) { main.post(() -> Tr.run(from, to, text, (r, e) -> job(id, r, e))); }
  @JavascriptInterface public void trGet(int id, String lang) { main.post(() -> Tr.get(lang, e -> job(id, "", e))); }
  @JavascriptInterface public void trModels(int id) { main.post(() -> Tr.models(a -> job(id, a, ""))); }
  @JavascriptInterface public void trEnd() { main.post(Tr::end); }
  @JavascriptInterface public void identify(int id, String text) { main.post(() -> Tr.identify(text, l -> job(id, l, ""))); }
  @JavascriptInterface public void copy(String s) {
    main.post(() -> { try { ((ClipboardManager) getSystemService(CLIPBOARD_SERVICE)).setPrimaryClip(ClipData.newPlainText("SwiftType", s)); } catch (Exception e) { } });
  }
  @JavascriptInterface public void micStart(String tag) {
    main.post(() -> { if (opened) mic.start(this, tag, (k, d) -> js("window.onMic&&onMic(" + JSONObject.quote(k) + "," + JSONObject.quote(d) + ")")); });
  }
  @JavascriptInterface public void micDone() { main.post(mic::done); }
  @JavascriptInterface public void micStop() { main.post(mic::stop); }
  @JavascriptInterface public void micAllow() {
    main.post(() -> {
      requestHideSelf(0);
      try { startActivity(new Intent(this, Perm.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); } catch (Exception e) { }
    });
  }

  // ===== السكرين شوت =====
  @JavascriptInterface public String shots(int max, double since) { return Shots.list(this, max, (long) since); }
  @JavascriptInterface public String shotsState() { return Shots.state(this); }
  /** يفتح الحافظة: ندوّر من جديد، لو أندرويد ما بلّغ عن سكرين */
  @JavascriptInterface public void shotScan() { bg.post(shots::catchUp); }
  @JavascriptInterface public void shotPin(String id, boolean on) { Shots.pin(this, id, on); }
  @JavascriptInterface public void shotDel(String id) { Shots.remove(this, id); }
  private static boolean accepts(EditorInfo e, String mime) {
    if (e == null || e.contentMimeTypes == null) return false;
    for (String t : e.contentMimeTypes) if (t != null && ClipDescription.compareMimeTypes(mime, t)) return true;
    return false;
  }
  /** يلصق الصورة مباشرة. لو الخانة ما تقبل صور، ينسخها للجوال حتى تلصقها بضغطة مطوّلة. */
  @JavascriptInterface public void shotPaste(String id) {
    main.post(() -> {
      File f = Shots.file(this, id);
      if (f == null) { js("onPasted('gone')"); return; }
      EditorInfo e = getCurrentInputEditorInfo();
      InputConnection c = getCurrentInputConnection();
      String mime = Shots.mime(f);
      Uri u = FileProvider.getUriForFile(this, "com.mykb.files", f);
      boolean can = c != null && accepts(e, mime);
      bg.post(() -> {
        boolean ok = false;
        if (can) try {
          ok = c.commitContent(new InputContentInfo(u, new ClipDescription("Screenshot", new String[] {mime}), null), InputConnection.INPUT_CONTENT_GRANT_READ_URI_PERMISSION, null);
        } catch (Exception x) { }
        if (!ok) try {
          ((ClipboardManager) getSystemService(CLIPBOARD_SERVICE)).setPrimaryClip(ClipData.newUri(getContentResolver(), "Screenshot", u));
        } catch (Exception x) { }
        String r = ok ? "ok" : "copied";
        main.post(() -> js("onPasted('" + r + "')"));
      });
    });
  }
}
