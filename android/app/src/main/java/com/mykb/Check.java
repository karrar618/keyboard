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

  private void work() throws Exception {
    String s = Boot.prefs(this).getString("note", "");
    if (s.isEmpty()) { set(this, ""); return; }
    JSONObject o = new JSONObject(s);
    String[] r = Net.now(this, "POST", o.getString("tok"), new JSONObject().put("grant_type", "refresh_token").put("refresh_token", o.getString("r")).toString());
    if ("400".equals(r[0])) { set(this, ""); return; }
    if (!"200".equals(r[0])) return;
    String auth = URLEncoder.encode(new JSONObject(r[1]).getString("id_token"), "UTF-8"), db = o.getString("db"), tail = o.optString("tail"), uid = o.getString("uid");
    long seen = Boot.prefs(this).getLong("noteSeen", o.optLong("since")), top = seen;
    int n = 0;
    String last = "";
    if (o.optInt("o") == 1) {
      r = Net.now(this, "GET", db + "/i.json?auth=" + auth + tail + "&orderBy=%22t%22&startAt=" + (seen + 1), "");
      if (!"200".equals(r[0]) || !r[1].startsWith("{")) return;
      JSONObject a = new JSONObject(r[1]);
      for (Iterator<String> k = a.keys(); k.hasNext(); ) {
        JSONObject x = a.getJSONObject(k.next());
        if (!"u".equals(x.optString("lf")) || x.optLong("t") <= x.optLong("so")) continue;
        n++;
        if (x.optLong("t") > top) { top = x.optLong("t"); last = x.optString("l"); }
      }
    } else {
      r = Net.now(this, "GET", db + "/i/" + uid + ".json?auth=" + auth + tail, "");
      if (!"200".equals(r[0]) || !r[1].startsWith("{")) return;
      JSONObject x = new JSONObject(r[1]);
      if ("o".equals(x.optString("lf")) && x.optLong("t") > Math.max(seen, x.optLong("su"))) { n = 1; top = x.optLong("t"); last = x.optString("l"); }
    }
    if (n == 0) return;
    Boot.prefs(this).edit().putLong("noteSeen", top).apply();
    show(o.optInt("o") == 1 ? Web.text(this, "newmsg", "رسالة جديدة من مستخدم") + (n > 1 ? " (" + n + ")" : "") : Web.text(this, "reply", "رد عليك خيال"), last);
  }

  private void show(String title, String text) {
    NotificationManager m = (NotificationManager) getSystemService(NOTIFICATION_SERVICE);
    m.createNotificationChannel(new NotificationChannel("replies", Web.text(this, "replies", "الردود"), NotificationManager.IMPORTANCE_DEFAULT));
    PendingIntent p = PendingIntent.getActivity(this, 0, new Intent(this, Main.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK).putExtra("go", "talk"), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
    m.notify(1, new Notification.Builder(this, "replies").setSmallIcon(R.drawable.note).setColor(0xFFF0233F).setContentTitle(title).setContentText(text).setStyle(new Notification.BigTextStyle().bigText(text)).setContentIntent(p).setAutoCancel(true).build());
  }
}
