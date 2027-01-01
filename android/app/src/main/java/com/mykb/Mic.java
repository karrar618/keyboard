package com.mykb;

import android.Manifest;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.os.Bundle;
import android.os.SystemClock;
import android.speech.RecognitionListener;
import android.speech.RecognizerIntent;
import android.speech.SpeechRecognizer;
import java.util.ArrayList;

/** المايك: يستخدم خدمة تحويل الكلام الموجودة بالجوال نفسه (غالباً Google). ما نسجّل ولا نحفظ أي صوت. */
final class Mic {
  interface Out { void on(String kind, String data); }

  private SpeechRecognizer r;
  private int turn;

  static boolean allowed(Context c) { return c.checkSelfPermission(Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED; }

  void start(Context c, String tag, Out out) {
    stop();
    if (!allowed(c)) { out.on("noperm", ""); return; }
    try {
      if (!SpeechRecognizer.isRecognitionAvailable(c)) { out.on("none", ""); return; }
      r = SpeechRecognizer.createSpeechRecognizer(c);
      int me = ++turn;
      r.setRecognitionListener(new RecognitionListener() {
        private long rms;
        private void say(String k, String d) { if (me == turn) out.on(k, d); }
        @Override public void onReadyForSpeech(Bundle b) { say("ready", ""); }
        @Override public void onBeginningOfSpeech() { }
        @Override public void onRmsChanged(float v) {
          long t = SystemClock.uptimeMillis();
          if (t - rms > 90) { rms = t; say("rms", String.valueOf(Math.round(v))); }
        }
        @Override public void onBufferReceived(byte[] b) { }
        @Override public void onEndOfSpeech() { say("think", ""); }
        @Override public void onError(int e) { say("err", String.valueOf(e)); }
        @Override public void onResults(Bundle b) { say("final", best(b)); }
        @Override public void onPartialResults(Bundle b) { say("partial", best(b)); }
        @Override public void onEvent(int t, Bundle b) { }
      });
      r.startListening(new Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH)
        .putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
        .putExtra(RecognizerIntent.EXTRA_LANGUAGE, tag)
        .putExtra(RecognizerIntent.EXTRA_PARTIAL_RESULTS, true)
        .putExtra(RecognizerIntent.EXTRA_CALLING_PACKAGE, c.getPackageName()));
    } catch (Throwable e) { stop(); out.on("err", "5"); }
  }

  /** وقف الاستماع وهات اللي سمعته */
  void done() { if (r != null) try { r.stopListening(); } catch (Throwable e) { } }

  void stop() {
    turn++;
    SpeechRecognizer x = r;
    r = null;
    if (x == null) return;
    try { x.cancel(); } catch (Throwable e) { }
    try { x.destroy(); } catch (Throwable e) { }
  }

  private static String best(Bundle b) {
    ArrayList<String> l = b == null ? null : b.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION);
    return l == null || l.isEmpty() || l.get(0) == null ? "" : l.get(0);
  }
}
