import java.io.*;
import java.util.*;

/**
 * Browser launcher for 10Cent (added in 2026; not part of the original game).
 * The original jar reads its fonts, images, sounds, settings and progress from
 * the folder "10Cent/src/resources" next to the jar. In the browser the working
 * directory is CheerpJ's /files/ storage, so this copies that folder there once
 * and then starts the unchanged game.
 */
public class Launcher {
  static final String BASE = "/app/games/2019-10cent/";
  public static void main(String[] args) throws Exception {
    List<String> names = new ArrayList<String>();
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
    System.out.println("LAUNCHER starting game");
    Class.forName("TenCent").getMethod("main", String[].class).invoke(null, (Object) args);
  }
}
