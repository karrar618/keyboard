package com.mykb;

import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Intent;
import android.content.SharedPreferences;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.CancellationSignal;
import android.provider.Settings;
import android.view.Gravity;
import android.view.View;
import android.view.inputmethod.InputMethodInfo;
import android.view.inputmethod.InputMethodManager;
import android.view.ViewGroup;
import android.widget.FrameLayout;
import android.widget.ImageView;
import android.webkit.JavascriptInterface;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.TextView;
import androidx.credentials.CredentialManager;
import androidx.credentials.CredentialManagerCallback;
import androidx.credentials.GetCredentialRequest;
import androidx.credentials.GetCredentialResponse;
import androidx.credentials.exceptions.GetCredentialCancellationException;
import androidx.credentials.exceptions.GetCredentialException;
import androidx.credentials.exceptions.NoCredentialException;
import com.google.android.libraries.identity.googleid.GetSignInWithGoogleOption;
import com.google.android.libraries.identity.googleid.GoogleIdTokenCredential;
import java.util.Iterator;
import org.json.JSONException;
import org.json.JSONObject;

public class Main extends Activity {
  private static final int FILE = 1, SHOTS = 2, NOTES = 3, VIDEO = 4;
  private static final int NIGHT = 0xFF0D0A10;
  private ValueCallback<Uri[]> cb;
  private WebView w;
  private boolean ready;
  private String go = "";

  private static String q(String s) { return JSONObject.quote(s == null ? "" : s); }
  private void js(String s) { runOnUiThread(() -> { if (w != null) w.evaluateJavascript(s, null); }); }

  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    if (b == null) go = page(getIntent());
    if (Web.old()) { oldPhone(); return; }
    try { w = new WebView(this); } catch (Throwable e) { oldPhone(); return; }
    w.setVerticalScrollBarEnabled(false);
    w.setHorizontalScrollBarEnabled(false);
    w.setBackgroundColor(NIGHT);
    w.setOverScrollMode(View.OVER_SCROLL_NEVER);
    w.getSettings().setJavaScriptEnabled(true);
    w.getSettings().setDomStorageEnabled(true);
    w.getSettings().setTextZoom(100);
    w.getSettings().setMediaPlaybackRequiresUserGesture(false);
    w.addJavascriptInterface(this, "App");
    w.setWebViewClient(new WebViewClient() {
      @Override public void onPageFinished(WebView v, String u) { ready = true; jump(); }
      @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
        String u = r.getUrl().toString();
        if (u.startsWith("file:///android_asset/")) return false;
        open(u);
        return true;
      }
      @Override public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) {
        // بدون هذا يموت التطبيق كله ومعه الكيبورد
        if (v == w) { w = null; ready = false; setContentView(new View(Main.this)); v.destroy(); if (!isFinishing()) recreate(); }
        return true;
      }
    });
    w.setWebChromeClient(new WebChromeClient() {
      @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> c, FileChooserParams p) {
        if (cb != null) cb.onReceiveValue(null);
        cb = c;
        try { startActivityForResult(p.createIntent(), FILE); }
        catch (Exception e) { cb = null; return false; }
        return true;
      }
    });
    w.loadUrl("file:///android_asset/home.html");
    FrameLayout f = new FrameLayout(this);
    f.addView(w, new FrameLayout.LayoutParams(-1, -1));
    f.addView(logo = logo(), new FrameLayout.LayoutParams(-1, -1));
    f.postDelayed(this::shown, 4000);
    setContentView(f);
  }

  // شعار التطبيق لين ترسم الصفحة نفسها أول مرة، بدل شاشة سودا فاضية
  private View logo;
  private View logo() {
    ImageView i = new ImageView(this);
    i.setImageResource(R.drawable.logo);
    int s = Math.round(112 * getResources().getDisplayMetrics().density);
    FrameLayout c = new FrameLayout(this);
    c.setBackgroundColor(NIGHT);
    c.addView(i, new FrameLayout.LayoutParams(s, s, Gravity.CENTER));
    return c;
  }
  @JavascriptInterface public void shown() {
    runOnUiThread(() -> {
      View c = logo;
      logo = null;
      if (c != null) c.animate().alpha(0).setDuration(180).withEndAction(() -> { if (c.getParent() != null) ((ViewGroup) c.getParent()).removeView(c); });
    });
  }

  private void oldPhone() {
    TextView t = new TextView(this);
    t.setBackgroundColor(NIGHT);
    t.setTextColor(Color.WHITE);
    t.setTextSize(18);
    t.setGravity(Gravity.CENTER);
    t.setPadding(60, 60, 60, 60);
    t.setText(Web.text(this, "old", "جوالك يحتاج تحديث Android System WebView حتى يشتغل الكيبورد. اضغط هنا للتحديث"));
    t.setOnClickListener(v -> Web.update(this));
    setContentView(t);
  }

  private static String page(Intent i) { String s = i == null ? null : i.getStringExtra("go"); return s == null ? "" : s; }
  private void jump() {
    if (!ready || go.isEmpty()) return;
    String g = go;
    go = "";
    js("window.openPage&&openPage(" + q(g) + ")");
  }
  @Override protected void onNewIntent(Intent i) { super.onNewIntent(i); go = page(i); jump(); }

  @Override protected void onDestroy() {
    Net.unstreamAll();
    if (w != null) { w.destroy(); w = null; }
    super.onDestroy();
  }
  @Override protected void onStop() { super.onStop(); Rec.cancel(); js("window.onAwayRec&&onAwayRec()"); js("window.onAway&&onAway()"); if (w != null) w.postDelayed(rest, 400); }
  // صفحة التطبيق والكيبورد يشتغلون بنفس المكان، فلازم تهدى أول ما تطلع منها حتى ما تثقل الكتابة
  private final Runnable rest = () -> { if (w != null) w.onPause(); };
  @Override protected void onStart() { super.onStart(); if (w != null) { w.removeCallbacks(rest); w.onResume(); } }
  @Override protected void onPause() { super.onPause(); if (Up.front == this) Up.front = null; }
  @Override protected void onResume() { super.onResume(); Up.front = this; js("window.onBack&&onBack()"); }
  @SuppressWarnings("deprecation")
  @Override public void onBackPressed() {
    if (w == null) { finish(); return; }
    w.evaluateJavascript("window.goBack?goBack():0", r -> { if (!"1".equals(r)) moveTaskToBack(true); });
  }
  @Override protected void onActivityResult(int code, int r, Intent d) {
    super.onActivityResult(code, r, d);
    if (code == FILE && cb != null) { cb.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(r, d)); cb = null; }
    if (code == VIDEO) {
      if (r == RESULT_OK && d != null && d.getData() != null) Vid.start(this, d.getData(), this::js);
      else js("window.onVideo&&onVideo({st:'cancel'})");
    }
  }
  @Override public void onRequestPermissionsResult(int code, String[] p, int[] r) {
    super.onRequestPermissionsResult(code, p, r);
    if (code == SHOTS) {
      if (Shots.has(this, Shots.permission())) setShots(true);
      js("window.onShots&&onShots(" + q(Shots.state(this)) + "," + (!shouldShowRequestPermissionRationale(Shots.permission())) + ")");
    }
    if (code == MIC_REC) js("window.onRec&&onRec('" + (r.length > 0 && r[0] == 0 ? "granted" : "denied") + "')");
    if (code == NOTES) js("window.onNotes&&onNotes(" + (r.length > 0 && r[0] == 0) + ")");
  }

  // ===== فيديو المطوّر: يختاره وينضغط لو كبير =====
  @JavascriptInterface public void pickVideo() {
    runOnUiThread(() -> {
      try { startActivityForResult(new Intent(Intent.ACTION_GET_CONTENT).setType("video/*").addCategory(Intent.CATEGORY_OPENABLE), VIDEO); }
      catch (Exception e) { js("window.onVideo&&onVideo({st:'err'})"); }
    });
  }
  @JavascriptInterface public void cancelVideo() { runOnUiThread(Vid::stop); }
  /** للفحص الآلي فقط: نفس طريق الملف المختار */
  @JavascriptInterface public void testVideo(String path) {
    if (!BuildConfig.TEST_HOST.isEmpty()) runOnUiThread(() -> Vid.start(this, Uri.fromFile(new java.io.File(path)), this::js));
  }

  // ===== رسالة صوتية للشات =====
  private static final int MIC_REC = 77;
  @JavascriptInterface public void recStart() {
    runOnUiThread(() -> {
      if (checkSelfPermission("android.permission.RECORD_AUDIO") != android.content.pm.PackageManager.PERMISSION_GRANTED) {
        requestPermissions(new String[] {"android.permission.RECORD_AUDIO"}, MIC_REC);
        return;
      }
      js("window.onRec&&onRec('" + (Rec.start(this) ? "on" : "err") + "')");
    });
  }
  @JavascriptInterface public void recStop(boolean keep) {
    runOnUiThread(() -> {
      if (!keep) { Rec.cancel(); return; }
      int secs = Rec.seconds();
      String d = Rec.stop();
      if (d == null) js("window.onRec&&onRec('err')");
      else if (d.isEmpty()) js("window.onRec&&onRec('short')");
      else js("window.onRec&&onRec('ok'," + q(d) + "," + secs + ")");
    });
  }

  // ===== الكيبورد =====
  /** 0 غير مفعّل، 1 مفعّل، 2 مختار */
  @JavascriptInterface public int state() {
    String d = Settings.Secure.getString(getContentResolver(), Settings.Secure.DEFAULT_INPUT_METHOD);
    if (d != null && d.startsWith(getPackageName() + "/")) return 2;
    try {
      for (InputMethodInfo i : ((InputMethodManager) getSystemService(INPUT_METHOD_SERVICE)).getEnabledInputMethodList())
        if (i.getPackageName().equals(getPackageName())) return 1;
    } catch (Exception e) { }
    return 0;
  }
  @JavascriptInterface public void enable() { runOnUiThread(() -> { try { startActivity(new Intent(Settings.ACTION_INPUT_METHOD_SETTINGS)); } catch (Exception e) { startActivity(new Intent(Settings.ACTION_SETTINGS)); } }); }
  @JavascriptInterface public void pick() { runOnUiThread(() -> ((InputMethodManager) getSystemService(INPUT_METHOD_SERVICE)).showInputMethodPicker()); }
  @JavascriptInterface public void loadApps() {
    new Thread(() -> { String r = Games.list(this); js("onApps(" + r + ")"); }).start();
  }

  // ===== السكرين شوت =====
  @JavascriptInterface public String shotsState() { return Shots.state(this); }
  @JavascriptInterface public void shots(boolean on) {
    runOnUiThread(() -> {
      if (on && !Shots.has(this, Shots.permission())) {
        requestPermissions(Build.VERSION.SDK_INT >= 34 ? new String[] {Shots.permission(), "android.permission.READ_MEDIA_VISUAL_USER_SELECTED"} : new String[] {Shots.permission()}, SHOTS);
        return;
      }
      setShots(on);
      js("window.onShots&&onShots(" + q(Shots.state(this)) + ",false)");
    });
  }
  private void setShots(boolean on) {
    SharedPreferences.Editor e = Boot.prefs(this).edit().putBoolean("shots", on);
    if (on) e.remove("shotLast");
    e.apply();
    if (Kb.live != null) Kb.live.syncShots();
  }
  /** صفحة أذونات التطبيق، لو رفض الإذن قبل. */
  @JavascriptInterface public void appSettings() {
    runOnUiThread(() -> { try { startActivity(new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.parse("package:" + getPackageName()))); } catch (Exception e) { } });
  }

  /** الجوال صامت أو هزاز: أصوات التطبيق تسكت */
  @JavascriptInterface public boolean quiet() {
    try { return ((android.media.AudioManager) getSystemService(AUDIO_SERVICE)).getRingerMode() != android.media.AudioManager.RINGER_MODE_NORMAL; } catch (Exception e) { return false; }
  }
  @JavascriptInterface public boolean weak() { return Boot.weak(this); }

  // ===== الترجمة: اللغات المنزّلة =====
  private void job(int id, String a, String b) { js("window.onJob&&onJob(" + id + "," + q(a) + "," + q(b) + ")"); }
  @JavascriptInterface public void trModels(int id) { runOnUiThread(() -> Tr.models(s -> job(id, s, ""))); }
  @JavascriptInterface public void trGet(int id, String lang) { runOnUiThread(() -> Tr.get(lang, e -> job(id, "", e))); }
  @JavascriptInterface public void trDelete(int id, String lang) { runOnUiThread(() -> Tr.delete(lang, e -> job(id, "", e))); }

  // ===== أدوات =====
  @JavascriptInterface public void copy(String s) {
    runOnUiThread(() -> ((ClipboardManager) getSystemService(CLIPBOARD_SERVICE)).setPrimaryClip(ClipData.newPlainText("SwiftType", s)));
  }
  @JavascriptInterface public void share(String s) {
    runOnUiThread(() -> { try { startActivity(Intent.createChooser(new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, s), null)); } catch (Exception e) { } });
  }
  @JavascriptInterface public void open(String u) {
    if (u == null || !u.startsWith("https://")) return;
    runOnUiThread(() -> { try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(u))); } catch (Exception e) { } });
  }
  @JavascriptInterface public void mail() {
    runOnUiThread(() -> {
      try { startActivity(Intent.makeMainSelectorActivity(Intent.ACTION_MAIN, Intent.CATEGORY_APP_EMAIL).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); }
      catch (Exception e) { open("https://mail.google.com"); }
    });
  }
  /** لغة التطبيق ونصوص الجافا القليلة مترجمة. */
  @JavascriptInterface public void lang(String ui, String texts) {
    SharedPreferences.Editor e = Boot.prefs(this).edit().putString("ui", ui);
    try {
      JSONObject o = new JSONObject(texts);
      for (Iterator<String> k = o.keys(); k.hasNext(); ) { String n = k.next(); e.putString("t_" + n, o.getString(n)); }
    } catch (JSONException x) { }
    e.apply();
  }
  @JavascriptInterface public String info() { return "SwiftType " + BuildConfig.VERSION_NAME + " \u00b7 Android " + Build.VERSION.RELEASE; }
  @JavascriptInterface public String device() { return Build.MANUFACTURER + " " + Build.MODEL + " \u00b7 Android " + Build.VERSION.RELEASE + " (" + Build.VERSION.SDK_INT + ") \u00b7 WebView " + Web.version(); }
  @JavascriptInterface public String crash() { return Boot.crash(this); }
  @JavascriptInterface public void crashDone() { Boot.crashDone(this); }

  // ===== الإنترنت: صفحة المجتمع والتحديثات فقط =====
  @JavascriptInterface public void http(String id, String method, String url, String body) {
    Net.http(this, method, url, body, (st, out) -> js("onHttp(" + q(id) + "," + st + "," + q(out) + ")"));
  }
  @JavascriptInterface public void stream(String id, String url) {
    Net.stream(id, url, (type, data) -> js("onStream(" + q(id) + "," + q(type) + "," + q(data) + ")"));
  }
  @JavascriptInterface public void unstream(String id) { Net.unstream(id); }

  // ===== التحديث التلقائي =====
  void up(String what, int pct) { js("window.onUp&&onUp(" + q(what) + "," + pct + ")"); }
  @JavascriptInterface public String upState() { return Up.state(this); }
  @JavascriptInterface public void upSet(boolean auto, boolean wifi) { Up.set(this, auto, wifi); }
  @JavascriptInterface public void upAllow() { runOnUiThread(() -> Up.allow(this)); }
  @JavascriptInterface public void upNow() { Up.now(this); }

  // ===== إشعار الردود =====
  @JavascriptInterface public boolean canNote() { return Build.VERSION.SDK_INT < 33 || Shots.has(this, "android.permission.POST_NOTIFICATIONS"); }
  @JavascriptInterface public void askNote() { runOnUiThread(() -> { if (canNote()) js("window.onNotes&&onNotes(true)"); else requestPermissions(new String[] {"android.permission.POST_NOTIFICATIONS"}, NOTES); }); }
  /** json فاضي = وقف الفحص */
  @JavascriptInterface public void note(String json) { Check.set(this, json); }

  // ===== تسجيل الدخول عبر Google، يرجع الرمز للصفحة =====
  @JavascriptInterface public void google(String client) {
    runOnUiThread(() -> {
      try {
        GetCredentialRequest r = new GetCredentialRequest.Builder().addCredentialOption(new GetSignInWithGoogleOption.Builder(client).build()).build();
        CredentialManager.create(this).getCredentialAsync(this, r, new CancellationSignal(), x -> runOnUiThread(x), new CredentialManagerCallback<GetCredentialResponse, GetCredentialException>() {
          @Override public void onResult(GetCredentialResponse a) {
            try { googleDone(GoogleIdTokenCredential.createFrom(a.getCredential().getData()).getIdToken(), "", ""); }
            catch (Throwable e) { googleDone("", "bad", String.valueOf(e)); }
          }
          @Override public void onError(GetCredentialException e) {
            googleDone("", e instanceof GetCredentialCancellationException ? "cancel" : e instanceof NoCredentialException ? "none" : "bad", e.getClass().getSimpleName() + ": " + e.getMessage());
          }
        });
      } catch (Throwable e) { googleDone("", "bad", String.valueOf(e)); }
    });
  }
  private void googleDone(String token, String err, String why) { js("onGoogle(" + q(token) + "," + q(err) + "," + q(why) + ")"); }
}
