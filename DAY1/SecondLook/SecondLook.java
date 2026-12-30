import java.util.*;
import java.util.concurrent.*;

/** Second Look, Java 21. Offline, synthetic, one call per Session. No real bank action. */
public class SecondLook {
    static final Map<String,String> states = Map.of("A","POSTED","B","PENDING","C","POSTED","D","POSTED");
    static final Map<String,Integer> cents = Map.of("A",4280,"B",4280,"C",4280,"D",1870);
    static class Session {
        private int version;
        private String candidate, review;
        synchronized String select(String left, String right) {
            if (review != null) return "ALREADY_FILED";
            // Invalidate consent BEFORE checking the correction, including unparseable input.
            version++;
            candidate = null;
            if (!states.containsKey(left) || !states.containsKey(right)) return "UNKNOWN";
            if (left.equals(right)) return "SAME_ITEM";
            if (!cents.get(left).equals(cents.get(right))) return "DIFFERENT_AMOUNTS";
            if (states.get(left).equals("PENDING") || states.get(right).equals("PENDING"))
                return "CHECK_LATER";
            candidate = left + "+" + right;
            return "ASK v" + version + " " + candidate;
        }
        synchronized String interrupt() {
            version++;
            candidate = null;
            return "INTERRUPTED";
        }
        synchronized String confirm(int spokenVersion, boolean yes) {
            if (spokenVersion != version) return "STALE";
            if (review != null) return "ALREADY_FILED";
            if (candidate == null) return "NOT_READY";
            if (!yes) {
                interrupt();
                return "NO_CONSENT";
            }
            review = candidate;
            candidate = null;
            return "FILED " + review;
        }
        synchronized int count() { return review == null ? 0 : 1; }
        synchronized String status() { return "v" + version + " | reviews=" + count() + " | pair=" + (review==null?"-":review); }
    }
    static void sample() {
        Session s = new Session();
        System.out.println("Fictional cafe | A $42.80 posted, B $42.80 pending, C $42.80 posted, D $18.70 posted");
        System.out.println("A B  -> " + s.select("A","B"));
        System.out.println("A C  -> " + s.select("A","C"));
        System.out.println("stop -> " + s.interrupt());
        System.out.println("yes 2 (late) -> " + s.confirm(2,true));
        System.out.println("A C  -> " + s.select("A","C"));
        System.out.println("yes 4 -> " + s.confirm(4,true));
        System.out.println("retry -> " + s.confirm(4,true));
        System.out.println(s.status());
    }
    static int total;
    static void check(String title, boolean ok) {
        if (!ok) throw new AssertionError(title);
        System.out.println("PASS " + (++total) + " | " + title);
    }
    static void test() throws Exception {
        Session a = new Session();
        check("starts empty",a.count()==0);
        check("no unsolicited approval",a.confirm(0,true).equals("NOT_READY"));
        check("pending not posted",a.select("A","B").equals("CHECK_LATER"));
        check("pending cannot be filed",a.confirm(1,true).equals("NOT_READY"));
        check("pending on left",a.select("B","C").equals("CHECK_LATER"));
        check("unknown row",a.select("A","X").equals("UNKNOWN"));
        check("same row",a.select("C","C").equals("SAME_ITEM"));
        check("different amounts",a.select("A","D").equals("DIFFERENT_AMOUNTS"));
        check("only ask for review",a.select("A","C").equals("ASK v6 A+C") && a.count()==0);
        a.interrupt();
        check("late yes after stop",a.confirm(6,true).equals("STALE") && a.count()==0);
        a.select("C","A");
        check("declined",a.confirm(8,false).equals("NO_CONSENT") && a.count()==0);
        check("decline cancels prior version",a.confirm(8,true).equals("STALE"));
        a.select("C","A"); a.select("A","X");
        check("unrecognized change invalidates prior prompt",a.confirm(10,true).equals("STALE"));
        a.select("A","C");
        check("fresh yes",a.confirm(12,true).equals("FILED A+C"));
        check("retry deduplicated",a.confirm(12,true).equals("ALREADY_FILED") && a.count()==1);
        check("selection locked after filing",a.select("A","B").equals("ALREADY_FILED"));
        Session b = new Session();
        check("new call isolated", b.count()==0 && a.count()==1);
        b.select("A","C");
        try (var pool = Executors.newFixedThreadPool(32)) {
            var gate = new CountDownLatch(1);
            List<Future<String>> jobs = new ArrayList<>();
            for (int i=0;i<32;i++) jobs.add(pool.submit(()-> {gate.await(); return b.confirm(1,true);}));
            gate.countDown();
            int wins=0;
            for (var job : jobs) if (job.get().equals("FILED A+C")) wins++;
            check("32 concurrent confirmations, one in-memory review",wins==1 && b.count()==1);
        }
        System.out.println(total + " checks passed. Scope: one JVM, synthetic inputs.");
    }
    static void play() {
        Session s = new Session();
        System.out.println("pair A C | yes 1 | no 1 | stop | status | reset | exit");
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            String[] words = in.nextLine().trim().toUpperCase(Locale.ROOT).split("\\s+");
            String cmd = words[0];
            if (cmd.equals("EXIT")) return;
            if (cmd.equals("RESET")) s = new Session();
            else if (cmd.equals("STOP")) System.out.println(s.interrupt());
            else if (cmd.equals("PAIR")) System.out.println(words.length==3 ? s.select(words[1],words[2]) : s.interrupt());
            else if ((cmd.equals("YES") || cmd.equals("NO")) && words.length==2) {
                try { System.out.println(s.confirm(Integer.parseInt(words[1]),cmd.equals("YES"))); }
                catch (NumberFormatException e) { System.out.println("Use a version number"); }
            } else if (!cmd.equals("STATUS")) System.out.println("Unknown command");
            System.out.println(s.status());
        }
    }
    public static void main(String[] args) throws Exception {
        switch(args.length==0?"sample":args[0]) {
            case "test" -> test();
            case "play" -> play();
            default -> sample();
        }
    }
}
