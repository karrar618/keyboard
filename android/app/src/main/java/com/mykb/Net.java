package com.mykb;

import android.content.Context;
import java.io.BufferedReader;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

/** الاتصال بالإنترنت لصفحة التطبيق فقط. الكيبورد نفسه ما يتصل بأي مكان. */
final class Net {
  interface Done { void on(int status, String body); }
  interface Event { void on(String type, String data); }

  static final String RELEASES = "https://github.com/karrar618/keyboard/releases/";
  /** سيرفر الذكاء الاصطناعي (مجلد ai) */
  private static final String AI = ".workers.dev";
  static final String COUNTS = "https://api.github.com/repos/karrar618/keyboard/releases?";
  private static final ExecutorService pool = Executors.newFixedThreadPool(6);
  private static final Map<String, Stream> streams = new ConcurrentHashMap<>();

  /** خوادم Firebase والذكاء الاصطناعي وصفحة التحديثات وعدد التحميلات فقط. */
  static boolean allowed(URL u) {
    String h = u.getHost();
    if (!BuildConfig.TEST_HOST.isEmpty() && h.equals(BuildConfig.TEST_HOST)) return true;
    if (!"https".equals(u.getProtocol())) return false;
    return h.equals("identitytoolkit.googleapis.com") || h.equals("securetoken.googleapis.com") || h.endsWith(".firebaseio.com") || h.endsWith(".firebasedatabase.app") || h.endsWith(AI) || u.toString().startsWith(RELEASES) || u.toString().startsWith(COUNTS);
  }

  /** آخر نسخة منشورة. الفحص الآلي يعطيها من خادم على نفس الجهاز */
  static String latest() { return BuildConfig.TEST_HOST.isEmpty() ? RELEASES + "latest/download/" : "http://" + BuildConfig.TEST_HOST + ":8123/"; }

  static HttpURLConnection open(String url) throws IOException {
    URL u = new URL(url);
    if (!allowed(u)) throw new IOException("blocked " + u.getHost());
    HttpURLConnection c = (HttpURLConnection) u.openConnection();
    c.setConnectTimeout(12000);
    return c;
  }

  static String[] now(Context x, String method, String url, String body) {
    HttpURLConnection c = null;
    try {
      c = open(url);
      // صور وفيديو المراسلة أكبر من باقي الطلبات
      boolean media = url.contains("/mm/") || body.length() > 500_000;
      c.setReadTimeout(media ? 90000 : new URL(url).getHost().endsWith(AI) ? 50000 : 15000);
      c.setRequestProperty("X-Firebase-Locale", Boot.prefs(x).getString("ui", "ar"));
      if (!"GET".equals(method)) {
        boolean patch = "PATCH".equals(method);
        c.setRequestMethod(patch ? "POST" : method);
        if (patch) c.setRequestProperty("X-HTTP-Method-Override", "PATCH");
        c.setRequestProperty("Content-Type", "application/json; charset=utf-8");
        if (!body.isEmpty()) { c.setDoOutput(true); c.getOutputStream().write(body.getBytes("UTF-8")); }
      }
      int st = c.getResponseCode();
      InputStream in = st < 400 ? c.getInputStream() : c.getErrorStream();
      ByteArrayOutputStream b = new ByteArrayOutputStream();
      byte[] q = new byte[16384];
      int max = media ? 9_000_000 : 6_000_000;
      if (in != null) for (int n; (n = in.read(q)) > 0 && b.size() < max; ) b.write(q, 0, n);
      return new String[] {String.valueOf(st), b.toString("UTF-8")};
    } catch (Throwable e) {
      // نرجع نوع المشكلة، حتى تكون رسالة الخطأ صادقة
      return new String[] {"0", e.getClass().getSimpleName() + ": " + e.getMessage()};
    } finally { if (c != null) c.disconnect(); }
  }

  static void http(Context x, String method, String url, String body, Done d) {
    pool.execute(() -> { String[] r = now(x, method, url, body); d.on(Integer.parseInt(r[0]), r[1]); });
  }

  /** قناة مفتوحة: الرسائل توصل لحظتها بدل ما نسأل كل شوي. */
  static final class Stream extends Thread {
    private final String url; private final Event e;
    private volatile boolean stop; private volatile HttpURLConnection c;
    Stream(String url, Event e) { super("stream"); this.url = url; this.e = e; }
    @Override public void run() {
      String why = "end";
      try {
        c = open(url);
        c.setReadTimeout(70000);
        c.setRequestProperty("Accept", "text/event-stream");
        c.setRequestProperty("Accept-Encoding", "identity");
        c.setInstanceFollowRedirects(true);
        int st = c.getResponseCode();
        if (st != 200) { why = String.valueOf(st); return; }
        BufferedReader r = new BufferedReader(new InputStreamReader(c.getInputStream(), "UTF-8"));
        String type = "", data = "";
        for (String l; !stop && (l = r.readLine()) != null; ) {
          if (l.startsWith("event:")) type = l.substring(6).trim();
          else if (l.startsWith("data:")) data = l.substring(5).trim();
          else if (l.isEmpty() && !type.isEmpty()) { if (!stop) e.on(type, data); type = data = ""; }
        }
      } catch (Throwable x) { why = "0 " + x.getClass().getSimpleName(); }
      finally {
        HttpURLConnection q = c;
        if (q != null) q.disconnect();
        if (!stop) e.on("close", why);
      }
    }
    void end() {
      stop = true;
      HttpURLConnection q = c;
      if (q != null) pool.execute(q::disconnect);
      interrupt();
    }
  }

  static void stream(String id, String url, Event e) {
    unstream(id);
    Stream s = new Stream(url, e);
    streams.put(id, s);
    s.start();
  }
  static void unstream(String id) { Stream s = streams.remove(id); if (s != null) s.end(); }
  static void unstreamAll() { for (String k : streams.keySet()) unstream(k); }
}
