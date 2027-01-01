package com.mykb;

import android.app.PendingIntent;
import android.app.job.JobInfo;
import android.app.job.JobParameters;
import android.app.job.JobScheduler;
import android.app.job.JobService;
import android.content.BroadcastReceiver;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.IntentFilter;
import android.content.SharedPreferences;
import android.content.pm.PackageInfo;
import android.content.pm.PackageInstaller;
import android.net.ConnectivityManager;
import android.net.Uri;
import android.os.Build;
import android.os.Handler;
import android.os.Looper;
import android.os.PowerManager;
import android.provider.Settings;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import org.json.JSONException;
import org.json.JSONObject;

/**
 * التحديث التلقائي: ينزّل النسخة الجديدة من صفحة النشر بـ GitHub، ويركّبها لما تكون الشاشة مطفية.
 * أندرويد نفسه يرفض أي ملف مو موقّع بمفتاح SwiftType، فما يقدر أحد يدس نسخة غيرها.
 * من أندرويد 12 التركيب يصير بدون سؤال. قبله أندرويد يطلب ضغطة، فنطلع إشعار.
 */
public class Up extends JobService {
  private static final int ID = 8, TRIES = 3;
  private static final long MAX = 150_000_000;
  /** الصفحة اللي تعرض التقدم، لو كان التطبيق مفتوح */
  static volatile Main front;
  private static volatile int pct = -1;
  private static final ExecutorService one = Executors.newSingleThreadExecutor();

  private static SharedPreferences p(Context c) { return Boot.prefs(c); }
  static boolean auto(Context c) { return p(c).getBoolean("upAuto", true); }
  static boolean wifi(Context c) { return p(c).getBoolean("upWifi", true); }
  static boolean can(Context c) { return c.getPackageManager().canRequestPackageInstalls(); }
  private static File apk(Context c) { return new File(c.getNoBackupFilesDir(), "update.apk"); }

  static String state(Context c) {
    try {
      return new JSONObject().put("auto", auto(c)).put("wifi", wifi(c)).put("can", can(c)).put("pct", pct).put("quiet", Build.VERSION.SDK_INT >= 31)
        .put("ready", ready(c) ? p(c).getString("upV", "") : "").toString();
    } catch (JSONException e) { return "{}"; }
  }

  // ===== الجدولة =====
  static void plan(Context c, boolean again) {
    try {
      JobScheduler s = (JobScheduler) c.getSystemService(JOB_SCHEDULER_SERVICE);
      if (!auto(c)) { s.cancel(ID); return; }
      if (!again && s.getPendingJob(ID) != null) return;
      s.schedule(new JobInfo.Builder(ID, new ComponentName(c, Up.class)).setPeriodic(4 * 3600_000L).setRequiredNetworkType(wifi(c) ? JobInfo.NETWORK_TYPE_UNMETERED : JobInfo.NETWORK_TYPE_ANY).setRequiresBatteryNotLow(true).setPersisted(true).build());
    } catch (Throwable e) { }
  }
  static void set(Context c, boolean auto, boolean wifi) {
    p(c).edit().putBoolean("upAuto", auto).putBoolean("upWifi", wifi).apply();
    plan(c, true);
  }

  @Override public boolean onStartJob(JobParameters q) {
    one.execute(() -> { try { check(this, false); } catch (Throwable e) { } jobFinished(q, false); });
    return true;
  }
  @Override public boolean onStopJob(JobParameters q) { return true; }

  /** أول ما تنطفي الشاشة: لو فيه نسخة جاهزة نركّبها، لأن محد يكتب الحين */
  static void watch(Context c) {
    c.registerReceiver(new BroadcastReceiver() {
      @Override public void onReceive(Context x, Intent i) {
        if (auto(c) && Build.VERSION.SDK_INT >= 31 && apk(c).exists())
          new Handler(Looper.getMainLooper()).postDelayed(() -> one.execute(() -> { if (ready(c)) quiet(c); }), 4000);
      }
    }, new IntentFilter(Intent.ACTION_SCREEN_OFF));
  }

  // ===== التنزيل =====
  private static boolean metered(Context c) { return ((ConnectivityManager) c.getSystemService(CONNECTIVITY_SERVICE)).isActiveNetworkMetered(); }

  /** النسخة المنزّلة كاملة وأحدث من اللي شغالة */
  private static boolean ready(Context c) {
    File f = apk(c);
    return f.exists() && good(c, f);
  }
  private static boolean good(Context c, File f) {
    try {
      PackageInfo i = c.getPackageManager().getPackageArchiveInfo(f.getPath(), 0);
      if (i == null || !c.getPackageName().equals(i.packageName)) return false;
      long code = Build.VERSION.SDK_INT >= 28 ? i.getLongVersionCode() : i.versionCode;
      return code > BuildConfig.VERSION_CODE && Check.newer(i.versionName, BuildConfig.VERSION_NAME);
    } catch (Throwable e) { return false; }
  }

  /** by = المستخدم ضغط «حدّث هسة» */
  private static void check(Context c, boolean by) {
    String[] r = Net.now(c, "GET", Net.latest() + "version.json", "");
    String v;
    try { if (!"200".equals(r[0])) throw new IOException(); v = new JSONObject(r[1]).getString("v"); }
    catch (Exception e) { say(by, "net"); return; }
    File f = apk(c);
    if (!Check.newer(v, BuildConfig.VERSION_NAME)) { f.delete(); say(by, "none"); return; }
    if (!can(c)) {
      if (!by && auto(c) && !v.equals(p(c).getString("seen_v", ""))) {
        p(c).edit().putString("seen_v", v).apply();
        Check.show(c, 4, "news", Web.text(c, "update", "نزلت نسخة جديدة") + " " + v, Web.text(c, "upTap", "اضغط هنا وحدّث"), "update");
      }
      say(by, "ask");
      return;
    }
    if (!(ready(c) && v.equals(p(c).getString("upV", "")))) {
      if (!by && wifi(c) && metered(c)) return;
      String e = load(c, f);
      if (!e.isEmpty()) { say(by, e); return; }
      p(c).edit().putString("upV", v).putInt("upTry", 0).apply();
    }
    if (by) { say(true, "install"); install(c, true); }
    else if (Build.VERSION.SDK_INT >= 31) quiet(c);
    else tell(c);
  }

  /** يرجع نص فاضي لو تمام */
  private static String load(Context c, File f) {
    File t = new File(f.getPath() + ".part");
    HttpURLConnection n = null;
    try {
      n = Net.open(Net.latest() + "SwiftType.apk");
      n.setReadTimeout(30000);
      if (n.getResponseCode() != 200) return "net";
      long all = n.getContentLengthLong(), got = 0;
      if (all > MAX) return "bad";
      if (all > 0 && c.getNoBackupFilesDir().getUsableSpace() < all * 3) return "space";
      pct = 0;
      try (InputStream in = n.getInputStream(); FileOutputStream out = new FileOutputStream(t)) {
        byte[] b = new byte[65536];
        for (int k; (k = in.read(b)) > 0; ) {
          got += k;
          if (got > MAX) throw new IOException();
          out.write(b, 0, k);
          int x = all > 0 ? (int) (got * 100 / all) : 0;
          if (x != pct) { pct = x; say(true, "load"); }
        }
      }
      if (all > 0 && got != all) return "net";
      if (!good(c, t)) return "bad";
      f.delete();
      return t.renameTo(f) ? "" : "space";
    } catch (Throwable e) { return "net"; }
    finally { pct = -1; t.delete(); if (n != null) n.disconnect(); }
  }

  // ===== التركيب =====
  /** بدون ما نقطع على أحد: الشاشة مطفية، وما نعيد المحاولة للأبد لو الجوال يرفض */
  private static void quiet(Context c) {
    if (!auto(c) || !can(c) || ((PowerManager) c.getSystemService(POWER_SERVICE)).isInteractive()) return;
    int n = p(c).getInt("upTry", 0);
    if (n >= TRIES) { tell(c); return; }
    p(c).edit().putInt("upTry", n + 1).commit();
    install(c, false);
  }
  /** الجوال يحتاج ضغطة من المستخدم: إشعار مرة وحدة لكل نسخة */
  static void tell(Context c) {
    String v = p(c).getString("upV", "");
    if (v.equals(p(c).getString("upTold", ""))) return;
    p(c).edit().putString("upTold", v).apply();
    Check.show(c, 4, "news", Web.text(c, "upReady", "النسخة الجديدة جاهزة") + " " + v, Web.text(c, "upTap", "اضغط هنا وحدّث"), "update");
  }

  private static void install(Context c, boolean by) {
    PackageInstaller pi = c.getPackageManager().getPackageInstaller();
    PackageInstaller.Session s = null;
    File f = apk(c);
    try {
      for (PackageInstaller.SessionInfo i : pi.getMySessions()) try { pi.abandonSession(i.getSessionId()); } catch (Throwable e) { }
      PackageInstaller.SessionParams q = new PackageInstaller.SessionParams(PackageInstaller.SessionParams.MODE_FULL_INSTALL);
      q.setAppPackageName(c.getPackageName());
      q.setSize(f.length());
      // الفحص الآلي يجرب طريق «أندرويد يسأل» على الأجهزة الجديدة أيضاً
      boolean ask = !BuildConfig.TEST_HOST.isEmpty() && !Web.text(c, "ask", "").isEmpty();
      if (Build.VERSION.SDK_INT >= 31 && !ask) q.setRequireUserAction(PackageInstaller.SessionParams.USER_ACTION_NOT_REQUIRED);
      int id = pi.createSession(q);
      s = pi.openSession(id);
      try (InputStream in = new FileInputStream(f); OutputStream out = s.openWrite("SwiftType", 0, f.length())) {
        byte[] b = new byte[65536];
        for (int k; (k = in.read(b)) > 0; ) out.write(b, 0, k);
        s.fsync(out);
      }
      Intent i = new Intent(c, Got.class).putExtra("by", by);
      int flags = PendingIntent.FLAG_UPDATE_CURRENT | (Build.VERSION.SDK_INT >= 31 ? PendingIntent.FLAG_MUTABLE : 0);
      s.commit(PendingIntent.getBroadcast(c, id, i, flags).getIntentSender());
    } catch (Throwable e) {
      if (s != null) s.abandon();
      say(by, "fail");
    } finally { if (s != null) s.close(); }
  }

  // ===== للصفحة =====
  private static void say(boolean by, String what) { Main m = front; if (by && m != null) m.up(what, pct); }
  static void now(Context c) { Context a = c.getApplicationContext(); one.execute(() -> { try { check(a, true); } catch (Throwable e) { say(true, "fail"); } }); }
  static void allow(Context c) {
    try { c.startActivity(new Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:" + c.getPackageName()))); }
    catch (Exception e) { try { c.startActivity(new Intent(Settings.ACTION_SECURITY_SETTINGS)); } catch (Exception x) { } }
  }

  /** رد أندرويد على التركيب، وأول لحظة بعد ما يتحدث التطبيق */
  public static class Got extends BroadcastReceiver {
    @SuppressWarnings("deprecation")
    @Override public void onReceive(Context c, Intent i) {
      if (Intent.ACTION_MY_PACKAGE_REPLACED.equals(i.getAction())) { done(c); return; }
      int st = i.getIntExtra(PackageInstaller.EXTRA_STATUS, PackageInstaller.STATUS_FAILURE);
      boolean by = i.getBooleanExtra("by", false);
      if (st == PackageInstaller.STATUS_PENDING_USER_ACTION) {
        Intent ask = i.getParcelableExtra(Intent.EXTRA_INTENT);
        Main m = front;
        if (by && m != null && ask != null) try { m.startActivity(ask); return; } catch (Exception e) { }
        tell(c);
      } else if (st != PackageInstaller.STATUS_SUCCESS) {
        if (st == PackageInstaller.STATUS_FAILURE_INVALID || st == PackageInstaller.STATUS_FAILURE_CONFLICT || st == PackageInstaller.STATUS_FAILURE_INCOMPATIBLE) apk(c).delete();
        say(by, st == PackageInstaller.STATUS_FAILURE_ABORTED ? "stop" : st == PackageInstaller.STATUS_FAILURE_STORAGE ? "space" : "fail");
      }
    }
    private static void done(Context c) {
      String was = p(c).getString("verNow", "");
      apk(c).delete();
      p(c).edit().putString("verNow", BuildConfig.VERSION_NAME).remove("upV").remove("upTry").remove("upTold").apply();
      plan(c, false);
      if (!was.isEmpty() && !was.equals(BuildConfig.VERSION_NAME))
        Check.show(c, 4, "news", Web.text(c, "upDone", "تحدّث SwiftType إلى") + " " + BuildConfig.VERSION_NAME, Web.text(c, "upNews", "اضغط وشوف وش الجديد"), "new");
    }
  }
}
