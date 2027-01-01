package com.mykb;

import android.Manifest;
import android.content.ContentUris;
import android.content.Context;
import android.content.pm.PackageManager;
import android.database.ContentObserver;
import android.database.Cursor;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Matrix;
import android.net.Uri;
import android.os.Build;
import android.os.Handler;
import android.provider.MediaStore;
import android.util.Base64;
import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Locale;
import java.util.Set;
import org.json.JSONArray;
import org.json.JSONException;
import org.json.JSONObject;

/** السكرين شوت والصور المنسوخة: نسخة خاصة داخل التطبيق، حتى تنلصق في أي مكان بضغطة. */
final class Shots {
  static final int KEEP = 12;
  private static final long MAX = 20_000_000;

  private final Context c;
  private final Handler bg;
  private final Runnable added;
  private ContentObserver ob;
  private long last;

  Shots(Context c, Handler bg, Runnable added) { this.c = c; this.bg = bg; this.added = added; }

  /* ===== الإذن ===== */
  static String permission() { return Build.VERSION.SDK_INT >= 33 ? Manifest.permission.READ_MEDIA_IMAGES : Manifest.permission.READ_EXTERNAL_STORAGE; }
  static boolean has(Context c, String p) { return c.checkSelfPermission(p) == PackageManager.PERMISSION_GRANTED; }
  /** on شغالة، off طافية، ask تحتاج إذن، part المستخدم سمح لصور محددة فقط */
  static String state(Context c) {
    if (has(c, permission())) return Boot.prefs(c).getBoolean("shots", false) ? "on" : "off";
    if (Build.VERSION.SDK_INT >= 34 && has(c, Manifest.permission.READ_MEDIA_VISUAL_USER_SELECTED)) return "part";
    return "ask";
  }

  /* ===== المراقبة ===== */
  void sync() {
    boolean want = "on".equals(state(c));
    if (want && ob == null) {
      last = Math.max(Boot.prefs(c).getLong("shotLast", 0), 0);
      if (last == 0) last = newest();
      ob = new ContentObserver(bg) {
        @Override public void onChange(boolean self) { bg.removeCallbacks(scan); bg.postDelayed(scan, 400); }
      };
      try { c.getContentResolver().registerContentObserver(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, true, ob); bg.post(scan); }
      catch (Exception e) { ob = null; }
    } else if (!want && ob != null) stop();
  }
  void stop() {
    if (ob != null) c.getContentResolver().unregisterContentObserver(ob);
    ob = null;
    bg.removeCallbacks(scan);
  }

  private long newest() {
    try (Cursor q = c.getContentResolver().query(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, new String[] {MediaStore.Images.Media._ID}, null, null, MediaStore.Images.Media._ID + " DESC")) {
      if (q != null && q.moveToFirst()) return q.getLong(0);
    } catch (Exception e) { }
    return 0;
  }

  /** يدور على سكرين جديد من آخر دقيقتين. */
  private final Runnable scan = this::scan;
  @SuppressWarnings("deprecation")
  private void scan() {
    String path = Build.VERSION.SDK_INT >= 29 ? MediaStore.Images.Media.RELATIVE_PATH : MediaStore.Images.Media.DATA;
    String[] cols = {MediaStore.Images.Media._ID, MediaStore.Images.Media.DISPLAY_NAME, path, MediaStore.Images.Media.MIME_TYPE};
    String since = String.valueOf(System.currentTimeMillis() / 1000 - 120);
    boolean got = false;
    try (Cursor q = c.getContentResolver().query(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, cols, MediaStore.Images.Media.DATE_ADDED + ">=? AND " + MediaStore.Images.Media._ID + ">?", new String[] {since, String.valueOf(last)}, MediaStore.Images.Media._ID + " ASC")) {
      while (q != null && q.moveToNext()) {
        long id = q.getLong(0);
        if (isShot(q.getString(1), q.getString(2)))
          got |= save(c, ContentUris.withAppendedId(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, id), q.getString(3)) != null;
        last = id;
      }
    } catch (Exception e) { return; }
    if (got) { Boot.prefs(c).edit().putLong("shotLast", last).apply(); added.run(); }
  }

  /** يدوّر على سكرينات آخر نص ساعة حتى لو المراقبة فوّتت وحدة (أندرويد أحياناً ما يبلّغ، أو الخدمة كانت طافية).
      اللي محفوظ من قبل أو اللي مسحه المستخدم ما يرجع. */
  @SuppressWarnings("deprecation")
  void catchUp() {
    if (!"on".equals(state(c))) return;
    sync();
    String path = Build.VERSION.SDK_INT >= 29 ? MediaStore.Images.Media.RELATIVE_PATH : MediaStore.Images.Media.DATA;
    String[] cols = {MediaStore.Images.Media._ID, MediaStore.Images.Media.DISPLAY_NAME, path, MediaStore.Images.Media.MIME_TYPE, MediaStore.Images.Media.DATE_ADDED, MediaStore.Images.Media.SIZE};
    long from = Math.max(System.currentTimeMillis() / 1000 - 1800, Boot.prefs(c).getLong("shotWiped", 0) + 1);
    Set<Long> have = sizes(c);
    boolean got = false;
    try (Cursor q = c.getContentResolver().query(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, cols, MediaStore.Images.Media.DATE_ADDED + ">=?", new String[] {String.valueOf(from)}, MediaStore.Images.Media.DATE_ADDED + " DESC")) {
      for (int n = 0; q != null && n < 6 && q.moveToNext(); ) {
        if (!isShot(q.getString(1), q.getString(2))) continue;
        n++;
        if (!have.add(q.getLong(5))) continue;
        got |= save(c, ContentUris.withAppendedId(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, q.getLong(0)), q.getString(3), q.getLong(4) * 1000) != null;
      }
    } catch (Exception e) { return; }
    if (got) added.run();
  }
  private static boolean isShot(String name, String dir) {
    String s = (name + "/" + dir).toLowerCase(Locale.ROOT);
    return s.contains("screenshot") || s.contains("screen_shot") || s.contains("screen-shot") || s.contains("screencap");
  }
  /** أحجام الملفات المحفوظة: صورتين بنفس الحجم بالبايت هي نفسها */
  private static synchronized Set<Long> sizes(Context c) {
    Set<Long> r = new HashSet<>();
    JSONArray a = read(c);
    for (int k = 0; k < a.length(); k++) {
      JSONObject x = a.optJSONObject(k);
      if (x != null) r.add(new File(dir(c), x.optString("id") + "." + ext(x.optString("m"))).length());
    }
    return r;
  }

  /* ===== الحفظ ===== */
  private static File dir(Context c) { File d = new File(c.getFilesDir(), "shots"); d.mkdirs(); return d; }
  private static JSONArray read(Context c) { try { return new JSONArray(Boot.prefs(c).getString("shotList", "[]")); } catch (JSONException e) { return new JSONArray(); } }
  private static void write(Context c, JSONArray a) { Boot.prefs(c).edit().putString("shotList", a.toString()).apply(); }
  static File file(Context c, String id) {
    JSONArray a = read(c);
    for (int k = 0; k < a.length(); k++) {
      JSONObject o = a.optJSONObject(k);
      if (o != null && id.equals(o.optString("id"))) { File f = new File(dir(c), id + "." + ext(o.optString("m"))); return f.exists() ? f : null; }
    }
    return null;
  }
  static String mime(File f) { String n = f.getName(); return n.endsWith(".png") ? "image/png" : n.endsWith(".webp") ? "image/webp" : n.endsWith(".gif") ? "image/gif" : "image/jpeg"; }
  private static String ext(String m) { return m.endsWith("png") ? "png" : m.endsWith("webp") ? "webp" : m.endsWith("gif") ? "gif" : "jpg"; }

  static String save(Context c, Uri u, String mime) { return save(c, u, mime, System.currentTimeMillis()); }
  /** يرجع رقم الصورة المحفوظة، أو null لو ما انحفظت */
  static String save(Context c, Uri u, String mime, long when) {
    String id = Long.toString(System.currentTimeMillis(), 36) + Integer.toString((int) (Math.random() * 1296), 36);
    if (mime == null || !mime.startsWith("image/")) mime = "image/png";
    File f = new File(dir(c), id + "." + ext(mime));
    try {
      long n = 0;
      try (InputStream in = c.getContentResolver().openInputStream(u); FileOutputStream out = new FileOutputStream(f)) {
        if (in == null) throw new IOException();
        byte[] b = new byte[32768];
        for (int k; (k = in.read(b)) > 0; ) { n += k; if (n > MAX) throw new IOException(); out.write(b, 0, k); }
      }
      BitmapFactory.Options o = new BitmapFactory.Options();
      o.inJustDecodeBounds = true;
      BitmapFactory.decodeFile(f.getPath(), o);
      if (o.outWidth <= 0) throw new IOException();
      int w = o.outWidth, h = o.outHeight;
      thumb(f, new File(dir(c), id + ".th"), w, h);
      add(c, new JSONObject().put("id", id).put("m", mime).put("t", when).put("w", w).put("h", h));
      return id;
    } catch (Throwable e) { f.delete(); return null; }
  }
  private static synchronized void add(Context c, JSONObject me0) throws JSONException {
    JSONArray a = new JSONArray(), old = read(c);
    // الأحدث أول (بوقت أخذها)، والزايد عن الحد ينمسح إلا المثبت
    List<JSONObject> all = new ArrayList<>();
    all.add(me0);
    for (int k = 0; k < old.length(); k++) all.add(old.getJSONObject(k));
    all.sort((x, y) -> Long.compare(y.optLong("t"), x.optLong("t")));
    int free = 0;
    for (JSONObject x : all) {
      if (x.optInt("p") == 1 || free++ < KEEP) a.put(x); else wipe(c, x);
    }
    write(c, a);
  }

  private static void thumb(File f, File to, int w, int h) throws IOException {
    BitmapFactory.Options o = new BitmapFactory.Options();
    o.inSampleSize = 1;
    while (Math.min(w, h) / (o.inSampleSize * 2) >= 220) o.inSampleSize *= 2;
    Bitmap b = BitmapFactory.decodeFile(f.getPath(), o);
    if (b == null) throw new IOException();
    float s = Math.min(1f, 220f / Math.min(b.getWidth(), b.getHeight()));
    Matrix m = new Matrix();
    m.setScale(s, s);
    // صورة مصغرة بطول معقول، حتى لو السكرين طويل جداً
    int ch = Math.min(b.getHeight(), Math.round(b.getWidth() * 2.4f)), cw = Math.min(b.getWidth(), Math.round(b.getHeight() * 2.4f));
    Bitmap t = Bitmap.createBitmap(b, 0, 0, cw, ch, m, true);
    try (FileOutputStream out = new FileOutputStream(to)) { t.compress(Bitmap.CompressFormat.JPEG, 72, out); }
    if (t != b) t.recycle();
    b.recycle();
  }

  private static void wipe(Context c, JSONObject x) {
    new File(dir(c), x.optString("id") + "." + ext(x.optString("m"))).delete();
    new File(dir(c), x.optString("id") + ".th").delete();
  }

  /* ===== للصفحة ===== */
  private static String data(Context c, String id) {
    File f = new File(dir(c), id + ".th");
    try (FileInputStream in = new FileInputStream(f)) {
      ByteArrayOutputStream b = new ByteArrayOutputStream();
      byte[] q = new byte[8192];
      for (int k; (k = in.read(q)) > 0; ) b.write(q, 0, k);
      return "data:image/jpeg;base64," + Base64.encodeToString(b.toByteArray(), Base64.NO_WRAP);
    } catch (IOException e) { return ""; }
  }
  /** max = كم صورة، since = أحدث من هذا الوقت */
  static String list(Context c, int max, long since) {
    JSONArray a = read(c), r = new JSONArray();
    try {
      for (int k = 0; k < a.length() && r.length() < max; k++) {
        JSONObject x = a.getJSONObject(k);
        if (x.optLong("t") < since) continue;
        String d = data(c, x.optString("id"));
        if (!d.isEmpty()) r.put(new JSONObject(x.toString()).put("th", d));
      }
    } catch (JSONException e) { }
    return r.toString();
  }
  static synchronized void pin(Context c, String id, boolean on) {
    JSONArray a = read(c);
    try { for (int k = 0; k < a.length(); k++) if (id.equals(a.getJSONObject(k).optString("id"))) a.getJSONObject(k).put("p", on ? 1 : 0); } catch (JSONException e) { }
    write(c, a);
  }
  /** id فاضي = كل غير المثبت */
  static synchronized void remove(Context c, String id) {
    JSONArray a = read(c), r = new JSONArray();
    for (int k = 0; k < a.length(); k++) {
      JSONObject x = a.optJSONObject(k);
      if (x == null) continue;
      if (id.isEmpty() ? x.optInt("p") != 1 : id.equals(x.optString("id"))) wipe(c, x); else r.put(x);
    }
    write(c, r);
    Boot.prefs(c).edit().putLong("shotWiped", System.currentTimeMillis() / 1000).apply();
  }
}
