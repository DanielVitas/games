import java.awt.*;
import java.io.*;
import java.util.*;
import javax.swing.*;

/**
 * Browser launcher for the 2017 adventure game (added in 2026; not part of the original game).
 * The game reads its images, sounds and texts from the folder "resources" in the working directory, and
 * finds its dialogs by listing "src/dialog/dialogs". In the browser the working directory is CheerpJ's
 * /files/ storage, so this copies those files there once and then starts the game. While the game runs it
 * keeps the game's window at the width the page asks for (nSize), 4:3, so it fits the browser window.
 * Arguments: version=N (see below); stats prints thread counts every 10 s.
 */
public class Launcher {
  static final String BASE = "/app/games/2017-adventure/";
  private static native int nSize();

  public static void main(String[] args) throws Exception {
    java.util.List<String> names = new ArrayList<String>();
    BufferedReader r = new BufferedReader(new InputStreamReader(new FileInputStream(BASE + "files.txt"), "UTF-8"));
    for (String line; (line = r.readLine()) != null; ) { line = line.trim(); if (line.length() > 0) names.add(line); }
    r.close();
    // The page passes version=N and raises N whenever the game's files change; then everything is copied again.
    String version = "0";
    for (String a : args) if (a.startsWith("version=")) version = a.substring(8);
    File stamp = new File("/files/adventure-version.txt");
    String have = "";
    try { BufferedReader v = new BufferedReader(new FileReader(stamp)); have = v.readLine(); v.close(); } catch (Exception e) { }
    boolean all = !version.equals(have);
    byte[] buf = new byte[1 << 16];
    int copied = 0;
    for (String name : names) {
      File out = new File("/files/" + name);
      if (!all && out.exists()) continue;
      out.getParentFile().mkdirs();
      InputStream in = new FileInputStream(BASE + name);
      OutputStream o = new FileOutputStream(out);
      for (int n; (n = in.read(buf)) > 0; ) o.write(buf, 0, n);
      o.close(); in.close();
      copied++;
    }
    Writer w = new FileWriter(stamp); w.write(version); w.close();
    System.out.println("LAUNCHER version " + version + " (had " + have + "), copied " + copied + "/" + names.size());
    for (String a : args)
      if (a.equals("stats")) { Thread st = new Thread("Launcher stats") { public void run() { stats(); } }; st.setDaemon(true); st.start(); }
    Thread fit = new Thread("Launcher fit") { public void run() { fitLoop(); } };
    fit.setDaemon(true); fit.start();
    System.out.println("LAUNCHER starting game");
    Class.forName("Adventure").getMethod("main", String[].class).invoke(null, (Object) new String[0]);
  }

  static JFrame frame() {
    for (Frame f : Frame.getFrames()) if (f instanceof JFrame && f.isVisible()) return (JFrame) f;
    return null;
  }

  static void fitLoop() {
    while (true) {
      try {
        Thread.sleep(300);
        final int w = nSize();
        final int h = w * 3 / 4 + 33;  // the game counts 33 pixels of window border on top of its picture
        final JFrame f = frame();
        if (f == null || w < 200) continue;
        if (f.getWidth() != w || f.getHeight() != h)
          EventQueue.invokeLater(new Runnable() { public void run() { f.setBounds(0, 0, w, h); f.validate(); } });
      } catch (Throwable t) { }
    }
  }

  static void stats() {
    while (true) {
      try {
        Thread.sleep(10000);
        ThreadGroup g = Thread.currentThread().getThreadGroup();
        while (g.getParent() != null) g = g.getParent();
        Thread[] ts = new Thread[g.activeCount() + 50];
        int n = g.enumerate(ts, true);
        Map<String, Integer> names = new TreeMap<String, Integer>();
        for (int i = 0; i < n; i++) { String k = ts[i].getName().replaceAll("[0-9]+", "#"); Integer c = names.get(k); names.put(k, c == null ? 1 : c + 1); }
        System.out.println("STATS threads " + n + " " + names);
      } catch (Throwable t) { System.out.println("STATS failed " + t); return; }
    }
  }
}
