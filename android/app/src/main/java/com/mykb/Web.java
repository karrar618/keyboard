package com.mykb;

import android.content.ActivityNotFoundException;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageInfo;
import android.net.Uri;
import android.webkit.WebView;

/** محرك العرض في الجوال. النسخ القديمة جداً ما تعرف ترسم الكيبورد. */
final class Web {
  static final int MIN = 88;

  static String version() {
    try {
      PackageInfo p = WebView.getCurrentWebViewPackage();
      return p == null || p.versionName == null ? "" : p.versionName;
    } catch (Throwable e) { return ""; }
  }

  static boolean old() {
    try { return Integer.parseInt(version().split("\\.")[0]) < MIN; } catch (Exception e) { return false; }
  }

  static void update(Context c) {
    String p = "com.google.android.webview";
    try {
      PackageInfo i = WebView.getCurrentWebViewPackage();
      if (i != null) p = i.packageName;
    } catch (Throwable e) { }
    for (String u : new String[] {"market://details?id=" + p, "https://play.google.com/store/apps/details?id=" + p}) {
      try { c.startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(u)).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); return; }
      catch (ActivityNotFoundException e) { }
    }
  }

  /** نصوص الجافا القليلة، تترجمها صفحة التطبيق وتحفظها هنا عند تغيير اللغة. */
  static String text(Context c, String key, String ar) { return Boot.prefs(c).getString("t_" + key, ar); }
}
