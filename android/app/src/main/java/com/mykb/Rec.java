package com.mykb;

import android.content.Context;
import android.media.MediaRecorder;
import android.os.Build;
import android.os.SystemClock;
import android.util.Base64;
import java.io.File;
import java.io.FileInputStream;
import java.io.InputStream;

/** تسجيل رسالة صوتية للشات العام: AAC خفيف */
final class Rec {
  private static MediaRecorder r;
  private static File f;
  private static long started;

  @SuppressWarnings("deprecation")
  static boolean start(Context c) {
    cancel();
    try {
      f = new File(c.getCacheDir(), "voice.m4a");
      r = Build.VERSION.SDK_INT >= 31 ? new MediaRecorder(c) : new MediaRecorder();
      r.setAudioSource(MediaRecorder.AudioSource.MIC);
      r.setOutputFormat(MediaRecorder.OutputFormat.MPEG_4);
      r.setAudioEncoder(MediaRecorder.AudioEncoder.AAC);
      r.setAudioChannels(1);
      r.setAudioSamplingRate(16000);
      r.setAudioEncodingBitRate(24000);
      r.setMaxDuration(62000);
      r.setOutputFile(f.getAbsolutePath());
      r.prepare();
      r.start();
      started = SystemClock.elapsedRealtime();
      return true;
    } catch (Exception e) {
      cancel();
      return false;
    }
  }

  static int seconds() { return (int) Math.max(1, Math.min(60, Math.round((SystemClock.elapsedRealtime() - started) / 1000.0))); }

  /** يوقف ويرجع التسجيل كنص، أو "" لو قصير، أو null لو خرب */
  static String stop() {
    if (r == null) return null;
    boolean tiny = SystemClock.elapsedRealtime() - started < 900;
    try {
      try { r.stop(); } catch (Exception e) { if (tiny) return ""; }
      r.release();
      r = null;
      if (tiny) return "";
      byte[] b = new byte[(int) f.length()];
      try (InputStream in = new FileInputStream(f)) {
        int n = 0, k;
        while (n < b.length && (k = in.read(b, n, b.length - n)) > 0) n += k;
      }
      return b.length == 0 ? null : "data:audio/mp4;base64," + Base64.encodeToString(b, Base64.NO_WRAP);
    } catch (Exception e) {
      return null;
    } finally {
      cancel();
    }
  }

  static void cancel() {
    if (r != null) {
      try { r.stop(); } catch (Exception e) { }
      r.release();
      r = null;
    }
    if (f != null) f.delete();
  }
}
