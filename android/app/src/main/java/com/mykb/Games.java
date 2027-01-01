package com.mykb;

import android.content.Context;
import android.content.Intent;
import android.content.pm.ActivityInfo;
import android.content.pm.ApplicationInfo;
import android.content.pm.PackageInfo;
import android.content.pm.PackageManager;
import android.content.pm.ResolveInfo;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.ConcurrentHashMap;
import org.json.JSONArray;
import org.json.JSONObject;

/** يعرف هل التطبيق لعبة: من تصنيفه في أندرويد، ثم من محرك الألعاب اللي بداخله. */
final class Games {
  private static final Map<String, Boolean> seen = new ConcurrentHashMap<>();
  private static final Map<String, String> names = new ConcurrentHashMap<>();

  static boolean is(Context c, String p) {
    if (p == null || p.isEmpty() || p.equals(c.getPackageName())) return false;
    Boolean b = seen.get(p);
    if (b == null) { b = check(c, p); seen.put(p, b); }
    return b;
  }

  @SuppressWarnings("deprecation")
  private static boolean check(Context c, String p) {
    // ألعاب مؤكد إنها تعرض العربي صح بنفسها
    if (p.startsWith("com.mobile.legends")) return false;
    if (p.matches("com\\.(supercell|roblox|mojang|garena|miHoYo|HoYoverse|activision|pubg|gameloft|igg|lilithgame|moonton|dts|king|tencent\\.(ig|iglite|tmgp))(\\..*)?")) return true;
    PackageManager m = c.getPackageManager();
    try {
      ApplicationInfo a = m.getApplicationInfo(p, 0);
      if (a.category == ApplicationInfo.CATEGORY_GAME || (a.flags & ApplicationInfo.FLAG_IS_GAME) != 0) return true;
      if (a.category != ApplicationInfo.CATEGORY_UNDEFINED) return false;
    } catch (Exception e) { return false; }
    try {
      PackageInfo i = m.getPackageInfo(p, PackageManager.GET_ACTIVITIES);
      if (i.activities != null) for (ActivityInfo x : i.activities)
        if (x.name.startsWith("com.unity3d.player.") || x.name.startsWith("com.epicgames.") || x.name.startsWith("org.cocos2dx.") || x.name.startsWith("com.godot.") || x.name.startsWith("org.godotengine.")) return true;
    } catch (Exception e) { }
    return false;
  }

  static String name(Context c, String p) {
    if (p == null || p.isEmpty()) return "";
    String n = names.get(p);
    if (n == null) {
      try { PackageManager m = c.getPackageManager(); n = m.getApplicationLabel(m.getApplicationInfo(p, 0)).toString(); }
      catch (Exception e) { n = ""; }
      names.put(p, n);
    }
    return n;
  }

  static String list(Context c) {
    JSONArray r = new JSONArray();
    PackageManager m = c.getPackageManager();
    Set<String> done = new HashSet<>();
    try {
      for (ResolveInfo x : m.queryIntentActivities(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER), 0)) {
        String p = x.activityInfo.packageName;
        if (p.equals(c.getPackageName()) || !done.add(p)) continue;
        r.put(new JSONObject().put("p", p).put("n", name(c, p)).put("g", is(c, p)));
      }
    } catch (Exception e) { }
    return r.toString();
  }
}
