import java.awt.*;
import java.awt.image.BufferedImage;
import java.io.*;
import java.util.*;
import javax.swing.*;

/**
 * Browser launcher for 10Cent (added in 2026; not part of the original game).
 * The original jar reads its fonts, images, sounds, settings and progress from
 * the folder "10Cent/src/resources" next to the jar. In the browser the working
 * directory is CheerpJ's /files/ storage, so this copies that folder there once
 * and then starts the unchanged game. While the game runs it keeps the game's
 * window at the size the page asks for (nSize), so it fits the browser window, and saves the progress
 * when it changes.
 * Arguments: fps=N sets the game's own MainFrame.targetedFrameRate; stats prints thread and memory counts every 10 s; bench or bench=SECONDS prints timings
 * of the screen that is open after that many seconds.
 */
public class Launcher {
  static final String BASE = "/app/games/2019-10cent/";
  private static native int nSize();
  static long benchDelay = 15000;

  public static void main(String[] args) throws Exception {
    java.util.List<String> names = new ArrayList<String>();
    BufferedReader r = new BufferedReader(new InputStreamReader(new FileInputStream(BASE + "files.txt"), "UTF-8"));
    for (String line; (line = r.readLine()) != null; ) { line = line.trim(); if (line.length() > 0) names.add(line); }
    r.close();
    byte[] buf = new byte[1 << 16];
    int done = 0;
    for (String name : names) {
      File out = new File("/files/" + name);
      done++;
      if (out.exists() && out.length() > 0) continue;
      out.getParentFile().mkdirs();
      InputStream in = new FileInputStream(BASE + name);
      OutputStream o = new FileOutputStream(out);
      for (int n; (n = in.read(buf)) > 0; ) o.write(buf, 0, n);
      o.close(); in.close();
      System.out.println("LAUNCHER copied " + done + "/" + names.size() + " " + name);
    }
    boolean bench = false;
    for (String a : args) {
      if (a.equals("stats")) { Thread st = new Thread("Launcher stats") { public void run() { stats(); } }; st.setDaemon(true); st.start(); }
      if (a.equals("bench")) bench = true;
      if (a.startsWith("bench=")) { bench = true; benchDelay = 1000L * Integer.parseInt(a.substring(6)); }
      if (a.startsWith("fps=")) {
        try {
          Class.forName("display.frame.MainFrame").getField("targetedFrameRate").setInt(null, Integer.parseInt(a.substring(4)));
          System.out.println("LAUNCHER frame rate " + a.substring(4));
        } catch (Throwable t) { System.out.println("LAUNCHER fps failed " + t); }
      }
    }
    Thread fit = new Thread("Launcher fit") { public void run() { fitLoop(); } };
    fit.setDaemon(true); fit.start();
    if (bench) { Thread b = new Thread("Launcher bench") { public void run() { bench(); } }; b.setDaemon(true); b.start(); }
    System.out.println("LAUNCHER starting game");
    Class.forName("TenCent").getMethod("main", String[].class).invoke(null, (Object) new String[0]);
  }

  // The game writes its progress file only when its window is closed, which a browser tab never does,
  // so this calls the game's own Progress.save() whenever the progress has changed.
  static String lastProgress;
  static void saveProgressIfChanged() {
    try {
      Class<?> p = Class.forName("progress.Progress");
      StringBuilder b = new StringBuilder();
      for (String name : new String[]{"campaignDialog", "easy", "newestStage", "selectedPlayer", "gamesPlayed", "players", "oldPlayers"}) {
        java.lang.reflect.Field f = p.getDeclaredField(name);
        f.setAccessible(true);
        b.append(f.get(null)).append(';');
      }
      String now = b.toString();
      if (lastProgress != null && !lastProgress.equals(now)) p.getMethod("save").invoke(null);
      lastProgress = now;
    } catch (Throwable t) { }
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
        Runtime r = Runtime.getRuntime();
        System.out.println("STATS threads " + n + " heapMB " + (r.totalMemory() - r.freeMemory()) / 1000000 + " of " + r.totalMemory() / 1000000 + " " + names);
      } catch (Throwable t) { System.out.println("STATS failed " + t); return; }
    }
  }

  static JFrame frame() {
    for (Frame f : Frame.getFrames()) if (f instanceof JFrame && f.isVisible()) return (JFrame) f;
    return null;
  }

  static void fitLoop() {
    while (true) {
      try {
        Thread.sleep(300);
        saveProgressIfChanged();
        final int s = nSize();
        final JFrame f = frame();
        if (f == null || s < 200) continue;
        // The page shows only the inside of the window (no title bar), so the inside is made s by s.
        Insets in = f.getInsets();
        final int w = s + in.left + in.right, h = s + in.top + in.bottom;
        if (f.getWidth() != w || f.getHeight() != h)
          EventQueue.invokeLater(new Runnable() { public void run() { f.setBounds(0, 0, w, h); f.validate(); } });
      } catch (Throwable t) { }
    }
  }

  static void bench() {
    try {
      Thread.sleep(benchDelay);
      final JFrame f = frame();
      java.lang.reflect.Field fr = Class.forName("display.frame.MainFrame").getField("targetedFrameRate");
      int old = fr.getInt(null);
      fr.setInt(null, 1);
      Thread.sleep(1500);
      System.out.println("BENCH frame " + f.getSize() + " tx " + f.getGraphicsConfiguration().getDefaultTransform());
      final JComponent p = (JComponent) f.getContentPane().getComponent(0);
      for (int ms : new int[]{1, 1, 1, 16, 16, 16}) { long t = System.nanoTime(); Thread.sleep(ms); System.out.println("BENCH sleep(" + ms + ") ms " + (System.nanoTime() - t) / 1e6); }
      for (int rep = 0; rep < 4; rep++) {
        long t = System.nanoTime();
        EventQueue.invokeAndWait(new Runnable() { public void run() { } });
        System.out.println("BENCH idle event queue wait ms " + (System.nanoTime() - t) / 1e6);
      }
      for (int rep = 0; rep < 5; rep++) {
        final long[] d = new long[1];
        EventQueue.invokeAndWait(new Runnable() { public void run() { long t = System.nanoTime(); p.paintImmediately(0, 0, p.getWidth(), p.getHeight()); d[0] = System.nanoTime() - t; } });
        System.out.println("BENCH onscreen paint ms " + d[0] / 1e6);
      }
      BufferedImage im = new BufferedImage(p.getWidth(), p.getHeight(), BufferedImage.TYPE_INT_RGB);
      for (int rep = 0; rep < 5; rep++) {
        Graphics2D g = im.createGraphics();
        long t = System.nanoTime(); p.paint(g);
        System.out.println("BENCH offscreen paint ms " + (System.nanoTime() - t) / 1e6); g.dispose();
      }
      java.lang.reflect.Field lf = p.getClass().getDeclaredField("displayComponents"); lf.setAccessible(true);
      java.util.List<?> comps = new ArrayList<Object>((java.util.List<?>) lf.get(p));
      Object scale = Class.forName("display.frame.MainFrame").getMethod("getScale").invoke(null);
      for (Object c : comps) {
        Object co = c.getClass().getMethod("getCoordinates").invoke(c);
        Object sc = co.getClass().getMethod("scale", scale.getClass()).invoke(co, scale);
        java.lang.reflect.Method pm = null;
        for (java.lang.reflect.Method m : c.getClass().getMethods()) if (m.getName().equals("paint") && m.getParameterTypes().length == 3) pm = m;
        double best = 1e9;
        for (int rep = 0; rep < 5; rep++) { Graphics2D g = im.createGraphics(); long t = System.nanoTime(); pm.invoke(c, sc, scale, g); best = Math.min(best, (System.nanoTime() - t) / 1e6); g.dispose(); }
        System.out.println("BENCH component " + c.getClass().getName() + " / " + c.getClass().getSuperclass().getSimpleName() + " best ms " + best);
      }
      Graphics2D g = im.createGraphics();
      BufferedImage src = javax.imageio.ImageIO.read(new File("/files/10Cent/src/resources/images/buttons/normal/default/image00.png"));
      System.out.println("BENCH button image type " + src.getType());
      double best = 1e9;
      for (int rep = 0; rep < 5; rep++) { long t = System.nanoTime(); g.drawImage(src, 100, 100, 290, 57, null); best = Math.min(best, (System.nanoTime() - t) / 1e6); }
      System.out.println("BENCH scaled button image best ms " + best);
      best = 1e9;
      for (int rep = 0; rep < 5; rep++) { long t = System.nanoTime(); g.setColor(Color.BLACK); g.setStroke(new BasicStroke(2.2f)); g.drawRect(100, 100, 290, 57); best = Math.min(best, (System.nanoTime() - t) / 1e6); }
      System.out.println("BENCH stroked rectangle best ms " + best);
      best = 1e9;
      for (int rep = 0; rep < 5; rep++) { long t = System.nanoTime(); g.setFont(new Font("Arial", Font.BOLD, 36)); g.getFontMetrics().stringWidth("Campaign"); g.drawString("Campaign", 100, 300); best = Math.min(best, (System.nanoTime() - t) / 1e6); }
      System.out.println("BENCH system-font string best ms " + best);
      best = 1e9;
      for (int rep = 0; rep < 5; rep++) { long t = System.nanoTime(); g.setColor(Color.WHITE); g.fillRect(0, 0, im.getWidth(), im.getHeight()); best = Math.min(best, (System.nanoTime() - t) / 1e6); }
      System.out.println("BENCH background fill best ms " + best);
      fr.setInt(null, old);
      System.out.println("BENCH done");
    } catch (Throwable t) { System.out.println("BENCH failed " + t); t.printStackTrace(); }
  }
}
