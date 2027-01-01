package com.mykb;

import android.Manifest;
import android.app.Activity;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.os.SystemClock;
import android.provider.Settings;

/** شاشة شفافة تطلب إذن المايك، لأن الكيبورد نفسه ما يقدر يطلب أذونات */
public class Perm extends Activity {
  private long asked;

  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    if (Mic.allowed(this)) { finish(); return; }
    asked = SystemClock.elapsedRealtime();
    if (b == null) requestPermissions(new String[] {Manifest.permission.RECORD_AUDIO}, 1);
  }

  @Override public void onRequestPermissionsResult(int code, String[] p, int[] r) {
    super.onRequestPermissionsResult(code, p, r);
    // انرفض نهائياً من قبل: النظام ما يطلع السؤال، فنفتح صفحة أذونات التطبيق
    if (r.length > 0 && r[0] != 0 && SystemClock.elapsedRealtime() - asked < 400 && !shouldShowRequestPermissionRationale(Manifest.permission.RECORD_AUDIO))
      try { startActivity(new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.parse("package:" + getPackageName()))); } catch (Exception e) { }
    finish();
  }
}
