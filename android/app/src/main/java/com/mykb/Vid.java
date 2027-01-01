package com.mykb;

import android.content.Context;
import android.media.MediaCodecInfo;
import android.media.MediaCodecList;
import android.media.MediaExtractor;
import android.media.MediaFormat;
import android.media.MediaMetadataRetriever;
import android.net.Uri;
import android.os.Handler;
import android.os.Looper;
import android.util.Base64;
import android.util.Log;

import androidx.annotation.OptIn;
import androidx.media3.common.MediaItem;
import androidx.media3.common.MimeTypes;
import androidx.media3.common.util.UnstableApi;
import androidx.media3.effect.Presentation;
import androidx.media3.transformer.Composition;
import androidx.media3.transformer.DefaultEncoderFactory;
import androidx.media3.transformer.EditedMediaItem;
import androidx.media3.transformer.Effects;
import androidx.media3.transformer.ExportException;
import androidx.media3.transformer.ExportResult;
import androidx.media3.transformer.ProgressHolder;
import androidx.media3.transformer.Transformer;
import androidx.media3.transformer.VideoEncoderSettings;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.util.Collections;

/** فيديو المطوّر: تسجيل الشاشة عادة كبير، فينضغط داخل الجوال حتى يدخل بحدود التخزين المجاني */
@OptIn(markerClass = UnstableApi.class)
final class Vid {
  interface Out { void send(String js); }
  private static final int MAX = 5 * 1024 * 1024, LONG = 61, TRIES = 3;
  private static final Handler H = new Handler(Looper.getMainLooper());
  private static Vid now; // يتغيّر من الخيط الرئيسي بس

  private final Context c;
  private final Uri src;
  private final Out out;
  private Transformer t;
  private volatile boolean dead;
  private boolean plain; // لو المعدل الثابت فشل بجوال معيّن نرجع للعادي
  private int w, h, pct;
  private double secs, cut = 1; // cut: كم ننزّل الجودة بعد محاولة طلعت أكبر من الحد

  private Vid(Context c, Uri src, Out out) { this.c = c; this.src = src; this.out = out; }

  static void start(Context c, Uri src, Out out) {
    stop();
    Vid v = new Vid(c.getApplicationContext(), src, out);
    now = v;
    new Thread(v::look).start();
  }

  static void stop() {
    if (now == null) return;
    now.dead = true;
    if (now.t != null) now.t.cancel();
    now.t = null;
    now = null;
  }

  /** صغير وصيغته تشتغل بكل الجوالات يمشي مثل ما هو، وغيره ينضغط */
  private void look() {
    try {
      String mime;
      MediaMetadataRetriever m = new MediaMetadataRetriever();
      try {
        m.setDataSource(c, src);
        secs = num(m, MediaMetadataRetriever.METADATA_KEY_DURATION) / 1000.0;
        w = (int) num(m, MediaMetadataRetriever.METADATA_KEY_VIDEO_WIDTH);
        h = (int) num(m, MediaMetadataRetriever.METADATA_KEY_VIDEO_HEIGHT);
        long turn = num(m, MediaMetadataRetriever.METADATA_KEY_VIDEO_ROTATION);
        if (turn == 90 || turn == 270) { int x = w; w = h; h = x; }
        mime = m.extractMetadata(MediaMetadataRetriever.METADATA_KEY_MIMETYPE);
      } finally { m.release(); }
      if (w <= 0 || h <= 0) { fail("fail"); return; }
      String codec = codec();
      boolean plays = "video/mp4".equals(mime) && "video/avc".equals(codec) || "video/webm".equals(mime);
      if (plays) {
        byte[] small = read(c.getContentResolver().openInputStream(src));
        if (small != null) { done(small, mime, w, h); return; }
      }
      if (secs > LONG) { fail("long"); return; }
      H.post(() -> encode(1));
    } catch (Throwable e) {
      Log.w("SwiftType", "video", e);
      fail("fail");
    }
  }

  private String codec() throws IOException {
    MediaExtractor x = new MediaExtractor();
    try {
      x.setDataSource(c, src, null);
      for (int i = 0; i < x.getTrackCount(); i++) {
        String m = x.getTrackFormat(i).getString(MediaFormat.KEY_MIME);
        if (m != null && m.startsWith("video/")) return m;
      }
      return "";
    } finally { x.release(); }
  }

  private static long num(MediaMetadataRetriever m, int key) {
    try { return Long.parseLong(m.extractMetadata(key)); } catch (Exception e) { return 0; }
  }

  /** يرجع null لو أكبر من الحد */
  private static byte[] read(InputStream in) throws IOException {
    try (InputStream s = in) {
      ByteArrayOutputStream b = new ByteArrayOutputStream();
      byte[] q = new byte[65536];
      for (int n; (n = s.read(q)) > 0; ) {
        b.write(q, 0, n);
        if (b.size() > MAX) return null;
      }
      return b.toByteArray();
    }
  }

  /** المعدل الثابت يخلي حجم الملف أقرب للمطلوب، بس مو كل جوال يدعمه */
  private static boolean cbr() {
    for (MediaCodecInfo i : new MediaCodecList(MediaCodecList.REGULAR_CODECS).getCodecInfos()) {
      if (!i.isEncoder()) continue;
      for (String m : i.getSupportedTypes())
        if (m.equalsIgnoreCase(MimeTypes.VIDEO_H264) && i.getCapabilitiesForType(m).getEncoderCapabilities()
            .isBitrateModeSupported(MediaCodecInfo.EncoderCapabilities.BITRATE_MODE_CBR)) return true;
    }
    return false;
  }

  private static int even(double v) { return Math.max(2, (int) Math.round(v / 2) * 2); }

  /** لو طلع أكبر من الحد نعيد بجودة أقل حسب الحجم اللي طلع فعلاً (بعض الجوالات ما تلتزم بالمعدل) */
  private void encode(int attempt) {
    if (dead) return;
    try {
      File f = new File(c.getCacheDir(), "vid" + attempt + ".mp4");
      f.delete();
      double total = MAX * 0.9 * 8 / Math.max(secs, 1);
      int rate = (int) Math.max(100_000, Math.min(1_500_000, total - 140_000) * cut);
      double side = attempt > 2 ? 480 : attempt > 1 || rate < 500_000 ? 640 : 854;
      double k = Math.min(1, side / Math.max(w, h));
      int nw = even(w * k), nh = even(h * k);
      VideoEncoderSettings.Builder set = new VideoEncoderSettings.Builder().setBitrate(rate);
      boolean fixed = !plain && cbr();
      if (fixed) set.setBitrateMode(MediaCodecInfo.EncoderCapabilities.BITRATE_MODE_CBR);
      t = new Transformer.Builder(c)
          .setVideoMimeType(MimeTypes.VIDEO_H264)
          .setAudioMimeType(MimeTypes.AUDIO_AAC)
          .setEncoderFactory(new DefaultEncoderFactory.Builder(c)
              .setRequestedVideoEncoderSettings(set.build())
              .build())
          .addListener(new Transformer.Listener() {
            @Override public void onCompleted(Composition composition, ExportResult result) {
              t = null;
              new Thread(() -> {
                try {
                  long len = f.length();
                  byte[] b = read(new FileInputStream(f));
                  if (b != null) done(b, "video/mp4", nw, nh);
                  else if (attempt < TRIES) {
                    cut *= Math.max(0.15, Math.min(0.7, MAX * 0.8 / len));
                    H.post(() -> encode(attempt + 1));
                  } else fail("big");
                } catch (Throwable e) { fail("fail"); } finally { f.delete(); }
              }).start();
            }
            @Override public void onError(Composition composition, ExportResult result, ExportException e) {
              Log.w("SwiftType", "video", e);
              t = null;
              if (fixed) { plain = true; H.post(() -> encode(attempt)); }
              else fail("fail");
            }
          })
          .build();
      EditedMediaItem item = new EditedMediaItem.Builder(MediaItem.fromUri(src))
          .setEffects(new Effects(Collections.emptyList(),
              Collections.singletonList(Presentation.createForWidthAndHeight(nw, nh, Presentation.LAYOUT_SCALE_TO_FIT))))
          .build();
      t.start(item, f.getAbsolutePath());
      pct = 0;
      tick(t);
    } catch (Throwable e) {
      Log.w("SwiftType", "video", e);
      fail("fail");
    }
  }

  private void tick(Transformer run) {
    if (dead || t != run) return;
    ProgressHolder p = new ProgressHolder();
    // قبل ما يبلّغ إنه خلص ممكن ما يعطي نسبة، فلا نرجّع العداد للصفر
    if (run.getProgress(p) == Transformer.PROGRESS_STATE_AVAILABLE) pct = Math.max(pct, p.progress);
    out.send("window.onVideo&&onVideo({st:'work',p:" + pct + "})");
    H.postDelayed(() -> tick(run), 600);
  }

  private void done(byte[] b, String mime, int vw, int vh) {
    String js = "window.onVideo&&onVideo({st:'ok',r:" + (vw / (double) vh) + ",s:" + b.length
        + ",d:'data:" + mime + ";base64," + Base64.encodeToString(b, Base64.NO_WRAP) + "'})";
    H.post(() -> { if (now == this) { now = null; out.send(js); } });
  }

  private void fail(String why) {
    H.post(() -> { if (now == this) { now = null; out.send("window.onVideo&&onVideo({st:'err',why:'" + why + "'})"); } });
  }
}
