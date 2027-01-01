package com.mykb;

import android.app.Activity;
import android.content.Context;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.widget.Toast;

/** شاشة شفافة: تختار صورة من المعرض حتى يترجمها الكيبورد. ما تحتاج أي إذن، أندرويد يعطينا الصورة المختارة فقط */
public class Pick extends Activity {
  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    if (b != null) return;
    try { startActivityForResult(new Intent(Intent.ACTION_GET_CONTENT).setType("image/*").addCategory(Intent.CATEGORY_OPENABLE), 1); }
    catch (Exception e) { finish(); }
  }

  @Override protected void onActivityResult(int code, int r, Intent d) {
    super.onActivityResult(code, r, d);
    Uri u = r == RESULT_OK && d != null ? d.getData() : null;
    if (u == null) { finish(); return; }
    Context app = getApplicationContext();
    // ننسخها قبل ما نتسكر: إذن قراءتها ينتهي مع هذي الشاشة
    new Thread(() -> {
      String id = Shots.save(app, u, app.getContentResolver().getType(u));
      runOnUiThread(() -> {
        if (id != null) Kb.picked(app, id);
        Toast.makeText(app, id != null ? Web.text(app, "picked", "اضغط خانة الكتابة وتلقى الترجمة بالكيبورد") : Web.text(app, "nopic", "ما قدرت أفتح الصورة"), Toast.LENGTH_LONG).show();
        finish();
      });
    }).start();
  }
}
