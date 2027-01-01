package com.mykb;

import android.app.ActivityManager;
import android.app.Application;
import android.app.ApplicationExitInfo;
import android.content.Context;
import android.content.SharedPreferences;
import android.os.Build;
import java.io.BufferedReader;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.io.StringWriter;

/** أول شي يشتغل في التطبيق. يحفظ سبب أي انهيار حتى نعرفه ونصلحه، بدون ما يرسله لأحد. */
public class Boot extends Application {
  static SharedPreferences prefs(Context c) { return c.getSharedPreferences("kb", MODE_PRIVATE); }

  /** جوال ضعيف (ذاكرته 3 جيجا أو أقل): الصفحات تطفي الحركات والمؤثرات من نفسها */
  static boolean weak(Context c) {
    try {
      ActivityManager a = (ActivityManager) c.getSystemService(Context.ACTIVITY_SERVICE);
      ActivityManager.MemoryInfo m = new ActivityManager.MemoryInfo();
      a.getMemoryInfo(m);
      return a.isLowRamDevice() || m.totalMem < 3_400_000_000L;
    } catch (Throwable e) { return false; }
  }

  @Override public void onCreate() {
    super.onCreate();
    if (prefs(this).getString("verNow", "").isEmpty()) prefs(this).edit().putString("verNow", BuildConfig.VERSION_NAME).apply();
    Up.plan(this, false);
    Up.watch(this);
    Thread.UncaughtExceptionHandler old = Thread.getDefaultUncaughtExceptionHandler();
    Thread.setDefaultUncaughtExceptionHandler((t, e) -> {
      try {
        StringWriter s = new StringWriter();
        e.printStackTrace(new PrintWriter(s));
        prefs(this).edit().putString("crash", cut(s.toString())).commit();
      } catch (Throwable x) { }
      if (old != null) old.uncaughtException(t, e);
    });
  }

  private static String cut(String s) { return s.length() > 3500 ? s.substring(0, 3500) : s; }

  /** آخر انهيار أو تعليق طويل، أو نص فاضي. */
  static String crash(Context c) {
    String s = prefs(c).getString("crash", "");
    if (!s.isEmpty() || Build.VERSION.SDK_INT < 30) return s;
    try {
      long seen = prefs(c).getLong("exit", 0);
      for (ApplicationExitInfo x : ((ActivityManager) c.getSystemService(ACTIVITY_SERVICE)).getHistoricalProcessExitReasons(null, 0, 3)) {
        if (x.getTimestamp() <= seen) break;
        int r = x.getReason();
        if (r != ApplicationExitInfo.REASON_ANR && r != ApplicationExitInfo.REASON_CRASH_NATIVE) continue;
        StringBuilder b = new StringBuilder(r == ApplicationExitInfo.REASON_ANR ? "ANR " : "NATIVE ").append(x.getDescription()).append('\n');
        try (InputStream in = x.getTraceInputStream()) {
          if (in != null && r == ApplicationExitInfo.REASON_ANR) {
            BufferedReader q = new BufferedReader(new InputStreamReader(in));
            boolean on = false;
            for (String l; (l = q.readLine()) != null && b.length() < 3000; ) {
              if (l.startsWith("\"main\"")) on = true;
              else if (on && l.isEmpty()) break;
              if (on) b.append(l).append('\n');
            }
          }
        }
        return cut(b.toString());
      }
    } catch (Throwable e) { }
    return "";
  }

  static void crashDone(Context c) { prefs(c).edit().remove("crash").putLong("exit", System.currentTimeMillis()).apply(); }
}
