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
 * window at the size the page asks for (nSize), so it fits the browser window.
 * Arguments: fps=N sets the game's own MainFrame.targetedFrameRate; bench prints timings.
 */
public class Launcher {
  static final String BASE = "/app/games/2019-10cent/";
  private static native int nSize();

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
      if (a.equals("bench")) bench = true;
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

  static JFrame frame() {
    for (Frame f : Frame.getFrames()) if (f instanceof JFrame && f.isVisible()) return (JFrame) f;
    return null;
  }

  static void fitLoop() {
    while (true) {
      try {
        Thread.sleep(300);
        final int s = nSize();
        final JFrame f = frame();
        if (f == null || s < 200) continue;
        if (f.getWidth() != s || f.getHeight() != s)
          EventQueue.invokeLater(new Runnable() { public void run() { f.setBounds(0, 0, s, s); f.validate(); } });
      } catch (Throwable t) { }
    }
  }

  static void bench() {
    try {
      Thread.sleep(15000);
      final JFrame f = frame();
      System.out.println("BENCH frame " + f.getSize() + " loc " + f.getLocation() + " insets " + f.getInsets() + " tx " + f.getGraphicsConfiguration().getDefaultTransform());
      final JComponent p = (JComponent) f.getContentPane().getComponent(0);
      System.out.println("BENCH panel " + p.getClass().getName() + " " + p.getSize());
      for (int s = 1; s <= 2; s++) {
        BufferedImage im = new BufferedImage(p.getWidth() * s, p.getHeight() * s, BufferedImage.TYPE_INT_ARGB);
        for (int rep = 0; rep < 3; rep++) {
          Graphics2D g = im.createGraphics(); g.scale(s, s);
          long t = System.nanoTime(); p.paint(g);
          System.out.println("BENCH offscreen paint x" + s + " ms " + (System.nanoTime() - t) / 1e6); g.dispose();
        }
      }
      for (int rep = 0; rep < 5; rep++) {
        long t = System.nanoTime();
        EventQueue.invokeAndWait(new Runnable() { public void run() { } });
        System.out.println("BENCH event queue wait ms " + (System.nanoTime() - t) / 1e6);
        Thread.sleep(200);
      }
      for (int rep = 0; rep < 5; rep++) {
        final long[] d = new long[1];
        EventQueue.invokeAndWait(new Runnable() { public void run() { long t = System.nanoTime(); p.paintImmediately(0, 0, p.getWidth(), p.getHeight()); d[0] = System.nanoTime() - t; } });
        System.out.println("BENCH onscreen paint ms " + d[0] / 1e6);
        Thread.sleep(200);
      }
      BufferedImage im = new BufferedImage(800, 800, BufferedImage.TYPE_INT_ARGB);
      Graphics2D g = im.createGraphics();
      Font base = Font.createFont(Font.TRUETYPE_FONT, new File("/files/10Cent/src/resources/fonts/calligraphy.ttf"));
      for (int rep = 0; rep < 3; rep++) {
        long t = System.nanoTime();
        for (int i = 0; i < 20; i++) { g.setFont(base.deriveFont(60f)); g.getFontMetrics().stringWidth("Ultimate Tic tac toe"); g.drawString("Ultimate Tic tac toe", 10, 100); }
        System.out.println("BENCH 20 custom-font strings ms " + (System.nanoTime() - t) / 1e6);
      }
      for (int rep = 0; rep < 3; rep++) {
        long t = System.nanoTime();
        for (int i = 0; i < 20; i++) { g.setFont(new Font("Arial", Font.BOLD, 30)); g.drawString("Campaign", 10, 200); }
        System.out.println("BENCH 20 system-font strings ms " + (System.nanoTime() - t) / 1e6);
      }
      BufferedImage src = javax.imageio.ImageIO.read(new File("/files/10Cent/src/resources/images/tokens/bird/default/image00.png"));
      for (int rep = 0; rep < 3; rep++) {
        long t = System.nanoTime();
        for (int i = 0; i < 9; i++) g.drawImage(src, 10, 10, 180, 140, null);
        System.out.println("BENCH 9 scaled images ms " + (System.nanoTime() - t) / 1e6);
      }
      long t = System.nanoTime(); g.setColor(Color.WHITE); for (int i = 0; i < 20; i++) g.fillRect(0, 0, 800, 800);
      System.out.println("BENCH 20 fills 800x800 ms " + (System.nanoTime() - t) / 1e6);
      System.out.println("BENCH done");
    } catch (Throwable t) { System.out.println("BENCH failed " + t); }
  }
}
