package com.mykb;

import android.content.Context;
import android.net.Uri;
import com.google.android.gms.common.moduleinstall.ModuleInstall;
import com.google.android.gms.common.moduleinstall.ModuleInstallRequest;
import com.google.mlkit.common.MlKitException;
import com.google.mlkit.common.model.DownloadConditions;
import com.google.mlkit.common.model.RemoteModelManager;
import com.google.mlkit.nl.languageid.LanguageIdentification;
import com.google.mlkit.nl.languageid.LanguageIdentifier;
import com.google.mlkit.nl.translate.TranslateLanguage;
import com.google.mlkit.nl.translate.TranslateRemoteModel;
import com.google.mlkit.nl.translate.Translation;
import com.google.mlkit.nl.translate.Translator;
import com.google.mlkit.nl.translate.TranslatorOptions;
import com.google.mlkit.vision.common.InputImage;
import com.google.mlkit.vision.text.Text;
import com.google.mlkit.vision.text.TextRecognition;
import com.google.mlkit.vision.text.TextRecognizer;
import com.google.mlkit.vision.text.latin.TextRecognizerOptions;
import java.io.File;
import java.util.HashSet;
import java.util.Set;
import java.util.function.BiConsumer;
import java.util.function.Consumer;
import org.json.JSONArray;

/**
 * الترجمة وقراءة الكتابة من الصور، بمكتبة ML Kit من Google.
 * كلها تشتغل داخل الجوال: النص ما ينرسل لأي مكان. ملف كل لغة (حوالي 30 ميجا) ينزل مرة وحدة.
 * كل الدوال تنادى من الخيط الرئيسي، والجواب يرجع عليه.
 */
final class Tr {
  private static Translator tr;
  private static String pair = "";

  private static TranslateRemoteModel model(String l) { return new TranslateRemoteModel.Builder(l).build(); }
  private static String why(Exception e) { return e == null || e.getMessage() == null ? "error" : e.getMessage(); }

  /** اللغات المنزّلة: مصفوفة رموز */
  static void models(Consumer<String> done) {
    try {
      RemoteModelManager.getInstance().getDownloadedModels(TranslateRemoteModel.class)
        .addOnSuccessListener(s -> { JSONArray a = new JSONArray(); for (TranslateRemoteModel m : s) a.put(m.getLanguage()); done.accept(a.toString()); })
        .addOnFailureListener(e -> done.accept("[]"));
    } catch (Throwable e) { done.accept("[]"); }
  }

  static void get(String lang, Consumer<String> done) {
    try {
      String l = TranslateLanguage.fromLanguageTag(lang);
      if (l == null) { done.accept("unsupported"); return; }
      if (l.equals(TranslateLanguage.ENGLISH)) { done.accept(""); return; } // مدمج بالمكتبة
      RemoteModelManager.getInstance().download(model(l), new DownloadConditions.Builder().build())
        .addOnSuccessListener(v -> done.accept(""))
        .addOnFailureListener(e -> done.accept(why(e)));
    } catch (Throwable e) { done.accept(String.valueOf(e)); }
  }

  static void delete(String lang, Consumer<String> done) {
    try {
      String l = TranslateLanguage.fromLanguageTag(lang);
      if (l == null || l.equals(TranslateLanguage.ENGLISH)) { done.accept("unsupported"); return; }
      end();
      RemoteModelManager.getInstance().deleteDownloadedModel(model(l))
        .addOnSuccessListener(v -> done.accept(""))
        .addOnFailureListener(e -> done.accept(why(e)));
    } catch (Throwable e) { done.accept(String.valueOf(e)); }
  }

  /** done(الترجمة, الخطأ). لو ملف لغة ناقص يرجع "need:xx,yy" وما ينزّل شي من نفسه. */
  static void run(String from, String to, String text, BiConsumer<String, String> done) {
    try {
      String a = TranslateLanguage.fromLanguageTag(from), b = TranslateLanguage.fromLanguageTag(to);
      if (a == null || b == null) { done.accept("", "unsupported"); return; }
      RemoteModelManager.getInstance().getDownloadedModels(TranslateRemoteModel.class)
        .addOnSuccessListener(s -> {
          Set<String> have = new HashSet<>();
          for (TranslateRemoteModel m : s) have.add(m.getLanguage());
          have.add(TranslateLanguage.ENGLISH); // الإنجليزي داخل المكتبة
          StringBuilder need = new StringBuilder();
          for (String x : new String[] {a, b}) if (!have.contains(x)) need.append(need.length() > 0 ? "," : "").append(x);
          if (need.length() > 0) { done.accept("", "need:" + need); return; }
          try {
            Translator t = use(a, b);
            t.downloadModelIfNeeded(new DownloadConditions.Builder().build())
              .onSuccessTask(v -> t.translate(text))
              .addOnSuccessListener(r -> done.accept(r, ""))
              .addOnFailureListener(e -> done.accept("", why(e)));
          } catch (Throwable e) { done.accept("", String.valueOf(e)); }
        })
        .addOnFailureListener(e -> done.accept("", why(e)));
    } catch (Throwable e) { done.accept("", String.valueOf(e)); }
  }

  private static Translator use(String a, String b) {
    String p = a + ">" + b;
    if (tr == null || !p.equals(pair)) {
      end();
      tr = Translation.getClient(new TranslatorOptions.Builder().setSourceLanguage(a).setTargetLanguage(b).build());
      pair = p;
    }
    return tr;
  }

  /** نفرّغ الذاكرة لما تخلص الترجمة، الألعاب تحتاجها */
  static void end() {
    if (tr != null) try { tr.close(); } catch (Throwable e) { }
    tr = null;
    pair = "";
  }

  /** لغة النص، أو "und" */
  static void identify(String text, Consumer<String> done) {
    try {
      LanguageIdentifier i = LanguageIdentification.getClient();
      i.identifyLanguage(text)
        .addOnSuccessListener(done::accept)
        .addOnFailureListener(e -> done.accept("und"))
        .addOnCompleteListener(x -> i.close());
    } catch (Throwable e) { done.accept("und"); }
  }

  /** يقرأ الكتابة اللاتينية من صورة: done(أسطر JSON, الخطأ). "wait" = الأداة لسه تنزل. */
  static void read(Context c, File f, BiConsumer<String, String> done) {
    try {
      TextRecognizer r = TextRecognition.getClient(TextRecognizerOptions.DEFAULT_OPTIONS);
      Runnable go = () -> {
        try {
          r.process(InputImage.fromFilePath(c, Uri.fromFile(f)))
            .addOnSuccessListener(t -> {
              JSONArray a = new JSONArray();
              for (Text.TextBlock k : t.getTextBlocks()) for (Text.Line l : k.getLines()) a.put(l.getText());
              done.accept(a.toString(), "");
              r.close();
            })
            .addOnFailureListener(e -> {
              boolean wait = e instanceof MlKitException && ((MlKitException) e).getErrorCode() == MlKitException.UNAVAILABLE;
              done.accept("[]", wait ? "wait" : why(e));
              r.close();
            });
        } catch (Throwable e) { done.accept("[]", String.valueOf(e)); r.close(); }
      };
      // الأداة تنزل من خدمات Google Play أول مرة
      ModuleInstall.getClient(c).installModules(ModuleInstallRequest.newBuilder().addApi(r).build())
        .addOnCompleteListener(x -> go.run());
    } catch (Throwable e) { done.accept("[]", String.valueOf(e)); }
  }
}
