import java.util.*;

// Run with Java 21. The memo is local to this process and used by one thread.
public class IdDrill {
    record Key(String caller, String requestId) {}
    record Payload(String from, String to, long cents) {}
    record Decision(String status, long balance) {}
    record Saved(Payload fields, Decision reply) {}

    static boolean repeated(int[] numbers) {
        Set<Integer> seen = new HashSet<>();
        for (int n : numbers) {
            boolean fresh = seen.add(n);
            System.out.printf("id=%d   new=%-5s  distinct=%d%n", n, fresh, seen.size());
            if (!fresh) return true;
        }
        return false;
    }

    static final class Desk {
        private final Map<Key, Saved> history = new HashMap<>();
        private long balance = 10000;

        // Simplified debit only. Assumes a previously authenticated, authorized caller.
        Decision debit(Key key, Payload request) {
            Saved old = history.get(key);
            if (old != null) {
                if (!old.fields().equals(request)) return new Decision("CONFLICT", balance);
                return old.reply();
            }
            String status;
            if (!request.from().equals("A") || !request.to().equals("B") || request.cents() <= 0)
                status = "INVALID";
            else if (request.cents() > balance) status = "INSUFFICIENT";
            else {
                balance -= request.cents();
                status = "APPROVED";
            }
            Decision result = new Decision(status, balance);
            history.put(key, new Saved(request, result));
            return result;
        }
    }

    static int tests;
    static void check(String name, boolean ok) {
        if (!ok) throw new AssertionError(name);
        System.out.println("PASS " + (++tests) + " " + name);
    }

    public static void main(String[] args) {
        check("empty", !repeated(new int[0]));
        check("unique", !repeated(new int[]{8,4,9,2}));
        check("nonadjacent", repeated(new int[]{8,4,9,4}));
        Desk desk = new Desk();
        Key key = new Key("trainee","R1");
        Payload original = new Payload("A","B",2500);
        Decision first = desk.debit(key,original);
        check("first", first.equals(new Decision("APPROVED",7500)));
        check("equal fields replay", desk.debit(key,new Payload("A","B",2500)).equals(first)
                && desk.balance == 7500);
        check("amount conflict", desk.debit(key,new Payload("A","B",2501)).status().equals("CONFLICT")
                && desk.balance == 7500);
        check("destination conflict", desk.debit(key,new Payload("A","C",2500)).status().equals("CONFLICT")
                && desk.balance == 7500);
        check("distinct request", desk.debit(new Key("trainee","R2"),original).balance()==5000);
        check("original receipt vs live balance", desk.debit(key,original).balance()==7500
                && desk.balance==5000);
        System.out.println(tests + " checks | current=" + desk.balance + " | first receipt=" + first.balance());
    }
}
