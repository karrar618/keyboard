package com.mykb;

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.app.job.JobInfo;
import android.app.job.JobParameters;
import android.app.job.JobScheduler;
import android.app.job.JobService;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import java.net.URLEncoder;
import java.util.Iterator;
import org.json.JSONObject;

/** يشوف كل ربع ساعة تقريباً هل فيه رد جديد، ويطلع إشعار. ما يشتغل إلا لو فعّله المستخدم. */
public class Check extends JobService {
  private static final int ID = 7;

  static void set(Context c, String json) {
    JobScheduler s = (JobScheduler) c.getSystemService(JOB_SCHEDULER_SERVICE);
    if (json == null || json.isEmpty()) { Boot.prefs(c).edit().remove("note").apply(); s.cancel(ID); return; }
    Boot.prefs(c).edit().putString("note", json).apply();
    if (s.getPendingJob(ID) == null)
      s.schedule(new JobInfo.Builder(ID, new ComponentName(c, Check.class)).setPeriodic(15 * 60_000L).setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY).setPersisted(true).build());
  }

  @Override public boolean onStartJob(JobParameters p) {
    new Thread(() -> { try { work(); } catch (Throwable e) { } jobFinished(p, false); }).start();
    return true;
  }
  @Override public boolean onStopJob(JobParameters p) { return false; }

  private String auth, db, tail;

  /** يقرأ عقدة من قاعدة البيانات. null لو ما انقرت أو فاضية. */
  private JSONObject get(String path, String query) throws Exception {
    String[] r = Net.now(this, "GET", db + path + ".json?auth=" + auth + tail + query, "");
    return "200".equals(r[0]) && r[1].startsWith("{") ? new JSONObject(r[1]) : null;
  }

  /** كل نوع إشعار يتذكر آخر شي شافه لحاله، حتى ما يضيع واحد بسبب الثاني. */
  private long seen(String k, long since) { return Math.max(since, Boot.prefs(this).getLong("seen_" + k, 0)); }  // since = آخر مرة فتح التطبيق، واللي قبلها شافه
  private void mark(String k, long t) { Boot.prefs(this).edit().putLong("seen_" + k, t).apply(); }

  private void work() throws Exception {
    String s = Boot.prefs(this).getString("note", "");
    if (s.isEmpty()) { set(this, ""); return; }
    JSONObject o = new JSONObject(s), want = o.optJSONObject("k");
    if (want == null) want = new JSONObject();
    String[] r = Net.now(this, "POST", o.getString("tok"), new JSONObject().put("grant_type", "refresh_token").put("refresh_token", o.getString("r")).toString());
    if ("400".equals(r[0])) { set(this, ""); return; }
    if (!"200".equals(r[0])) return;
    auth = URLEncoder.encode(new JSONObject(r[1]).getString("id_token"), "UTF-8");
    db = o.getString("db");
    tail = o.optString("tail");
    String uid = o.getString("uid");
    long since = o.optLong("since");
    boolean owner = o.optInt("o") == 1;
    if (want.optBoolean("m", true)) messages(owner, uid, since);
    if (!owner && want.optBoolean("a", true)) news(since);
    if (want.optBoolean("f", true)) follows(uid, since);
    if (!owner && want.optBoolean("v", true)) update(o.optString("ver"));
    if (owner && want.optBoolean("rp", true)) reports(since);
    if (owner && want.optBoolean("rt", true)) ratings(since);
  }

  private void messages(boolean owner, String uid, long since) throws Exception {
    long seen = seen("m", since), top = seen;
    int n = 0;
    String last = "";
    if (owner) {
      JSONObject a = get("/i", "&orderBy=%22t%22&startAt=" + (seen + 1));
      if (a == null) return;
      for (Iterator<String> k = a.keys(); k.hasNext(); ) {
        JSONObject x = a.getJSONObject(k.next());
        if (!"u".equals(x.optString("lf")) || x.optLong("t") <= x.optLong("so")) continue;
        n++;
        if (x.optLong("t") > top) { top = x.optLong("t"); last = x.optString("l"); }
      }
    } else {
      JSONObject x = get("/i/" + uid, "");
      if (x != null && "o".equals(x.optString("lf")) && x.optLong("t") > Math.max(seen, x.optLong("su"))) { n = 1; top = x.optLong("t"); last = x.optString("l"); }
    }
    if (n == 0) return;
    mark("m", top);
    show(1, "replies", owner ? Web.text(this, "newmsg", "رسالة جديدة من مستخدم") + (n > 1 ? " (" + n + ")" : "") : Web.text(this, "reply", "رد عليك خيال"), last, "talk");
  }

  /** الرسالة المثبتة فوق الشات هي إعلان المالك لكل الناس. */
  private void news(long since) throws Exception {
    JSONObject x = get("/gp", "");
    if (x == null || x.optLong("t") <= seen("a", since)) return;
    mark("a", x.optLong("t"));
    show(2, "news", Web.text(this, "news", "إعلان من خيال"), x.optString("x"), "chat");
  }

  private void follows(String uid, long since) throws Exception {
    JSONObject a = get("/fr/" + uid, "");
    if (a == null) return;
    long seen = seen("f", since), top = seen;
    int n = 0;
    for (Iterator<String> k = a.keys(); k.hasNext(); ) {
      long t = a.optLong(k.next());
      if (t > seen) { n++; top = Math.max(top, t); }
    }
    if (n == 0) return;
    mark("f", top);
    show(3, "social", Web.text(this, "follow", "صار عندك متابع جديد") + (n > 1 ? " (" + n + ")" : ""), "", "me");
  }

  /** النسخة الجديدة ننبه عنها مرة وحدة. */
  private void update(String ver) throws Exception {
    String[] r = Net.now(this, "GET", Net.latest() + "version.json", "");
    if (!"200".equals(r[0]) || !r[1].startsWith("{")) return;
    String v = new JSONObject(r[1]).optString("v");
    if (!newer(v, ver) || v.equals(Boot.prefs(this).getString("seen_v", ""))) return;
    Boot.prefs(this).edit().putString("seen_v", v).apply();
    show(4, "news", Web.text(this, "update", "نزلت نسخة جديدة") + " " + v, "", "update");
  }

  static boolean newer(String a, String b) {
    String[] x = a.split("\\."), y = b.split("\\.");
    try {
      for (int i = 0; i < 3; i++) {
        int d = (i < x.length ? Integer.parseInt(x[i]) : 0) - (i < y.length ? Integer.parseInt(y[i]) : 0);
        if (d != 0) return d > 0;
      }
    } catch (NumberFormatException e) { }
    return false;
  }

  private void reports(long since) throws Exception {
    JSONObject a = get("/r", "");
    if (a == null) return;
    long seen = seen("rp", since), top = seen;
    int n = 0;
    String last = "";
    for (Iterator<String> k = a.keys(); k.hasNext(); ) {
      JSONObject by = a.optJSONObject(k.next());
      if (by == null) continue;
      for (Iterator<String> u = by.keys(); u.hasNext(); ) {
        JSONObject x = by.optJSONObject(u.next());
        if (x == null || x.optLong("t") <= seen) continue;
        n++;
        if (x.optLong("t") > top) { top = x.optLong("t"); last = x.optString("x"); }
      }
    }
    if (n == 0) return;
    mark("rp", top);
    show(5, "replies", Web.text(this, "report", "بلاغ جديد بالشات") + (n > 1 ? " (" + n + ")" : ""), last, "reports");
  }

  private void ratings(long since) throws Exception {
    JSONObject a = get("/rt", "");
    if (a == null) return;
    long seen = seen("rt", since), top = seen;
    int n = 0, stars = 0;
    for (Iterator<String> k = a.keys(); k.hasNext(); ) {
      JSONObject x = a.optJSONObject(k.next());
      if (x == null || x.optLong("t") <= seen) continue;
      n++;
      if (x.optLong("t") > top) { top = x.optLong("t"); stars = x.optInt("s"); }
    }
    if (n == 0) return;
    mark("rt", top);
    show(6, "social", Web.text(this, "rating", "تقييم جديد للتطبيق") + (n > 1 ? " (" + n + ")" : ""), "\u2605 " + stars + "/5", "ratings");
  }

  private void show(int id, String channel, String title, String text, String page) { show(this, id, channel, title, text, page); }
  static void show(Context c, int id, String channel, String title, String text, String page) {
    NotificationManager m = (NotificationManager) c.getSystemService(NOTIFICATION_SERVICE);
    String name = "news".equals(channel) ? Web.text(c, "chNews", "الإعلانات والتحديثات") : "social".equals(channel) ? Web.text(c, "chSocial", "المتابعين والتقييمات") : Web.text(c, "replies", "الردود");
    m.createNotificationChannel(new NotificationChannel(channel, name, NotificationManager.IMPORTANCE_DEFAULT));
    PendingIntent p = PendingIntent.getActivity(c, id, new Intent(c, Main.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK).putExtra("go", page), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
    m.notify(id, new Notification.Builder(c, channel).setSmallIcon(R.drawable.note).setColor(0xFFF0233F).setContentTitle(title).setContentText(text).setStyle(new Notification.BigTextStyle().bigText(text)).setContentIntent(p).setAutoCancel(true).build());
  }
}
