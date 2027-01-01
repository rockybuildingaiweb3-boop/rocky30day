// Java 21 | DAY3 reference | cents, one thread, in memory. No real payments.
import java.util.*;

public class Day03 {
    static boolean duplicate(int[] ids) {
        Set<Integer> seen = new HashSet<>();
        for (int id : ids) {
            if (!seen.add(id)) return true;
        }
        return false;
    }

    static final class Account {
        final String id;
        private long balance;

        Account(String id, long opening) {
            if (id == null || id.isBlank() || opening < 0)
                throw new IllegalArgumentException("Invalid opening account");
            this.id = id;
            this.balance = opening;
        }

        long balance() { return balance; }
    }

    enum Status { POSTED, UNKNOWN_ACCOUNT, SELF, INVALID_AMOUNT, INSUFFICIENT, OVERFLOW }
    record Leg(String id, long delta) {}
    record Result(Status status, List<Leg> legs) {}
    static Result reject(Status reason) { return new Result(reason, List.of()); }

    // A missing account is represented by null. Account IDs are case-sensitive.
    static Result transfer(Account from, Account to, long cents) {
        if (from == null || to == null) return reject(Status.UNKNOWN_ACCOUNT);
        if (from.id.equals(to.id)) return reject(Status.SELF);
        if (cents <= 0) return reject(Status.INVALID_AMOUNT);
        if (cents > from.balance()) return reject(Status.INSUFFICIENT);
        if (cents > Long.MAX_VALUE - to.balance()) return reject(Status.OVERFLOW);

        long remaining = from.balance() - cents;
        long received = to.balance() + cents;
        Result receipt = new Result(Status.POSTED,
                List.of(new Leg(from.id, -cents), new Leg(to.id, cents)));
        from.balance = remaining;
        to.balance = received;
        return receipt;
    }

    // Checks below. Write down each prediction first.
    static int passed, total;
    static void check(String name, boolean ok, String details) {
        total++;
        if (ok) passed++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + " | " + details);
    }

    static void ids() {
        int[][] cases = {{}, {7}, {7,9,3}, {5,5}, {4,7,4}, {-3,0,-3}, {1,2,3,3}};
        boolean[] expected = {false,false,false,true,true,true,true};
        for (int i=0; i<cases.length; i++) {
            boolean actual = duplicate(cases[i]);
            check(Arrays.toString(cases[i]), actual == expected[i],
                    "expected=" + expected[i] + " actual=" + actual);
        }
    }

    static void invalid(String name, String id, long opening) {
        try {
            new Account(id, opening);
            check(name, false, "expected IllegalArgumentException");
        } catch (IllegalArgumentException expected) {
            check(name, true, "rejected");
        }
    }
    static void accounts() {
        Account a = new Account("A", 10000), b = new Account("B", 0);
        check("open", a.id.equals("A") && a.balance()==10000, "A=" + a.balance());
        check("zero", b.balance()==0, "B=" + b.balance());
        invalid("negative", "C", -1);
        invalid("blank", " ", 1);
        invalid("missing id", null, 1);
    }

    static String snapshot(Account x) {
        return x == null ? "-" : x.id + "=" + x.balance();
    }
    static void attempt(String name, Account a, Account b, long n, Status want) {
        String before = snapshot(a) + " " + snapshot(b);
        long x = a==null ? 0 : a.balance(), y = b==null ? 0 : b.balance();
        boolean post = want == Status.POSTED;
        List<Leg> expected = post ? List.of(new Leg(a.id,-n), new Leg(b.id,n)) : List.of();
        Result r = transfer(a,b,n);
        long endA = post ? x-n : x, endB = post ? y+n : y;
        boolean ok = r.status()==want && expected.equals(r.legs())
                && (a==null || a.balance()==endA) && (b==null || b.balance()==endB);
        check(name, ok, before + " amount=" + n + " -> " + snapshot(a) + " " + snapshot(b)
                + " | expected=" + want + " actual=" + r.status() + " " + r.legs());
    }
    static Account a() { return new Account("A",10000); }
    static Account b() { return new Account("B",3000); }
    static void transfers() {
        attempt("01 normal",a(),b(),2500,Status.POSTED);
        attempt("02 reverse",b(),a(),125,Status.POSTED);
        attempt("03 exact",a(),b(),10000,Status.POSTED);
        attempt("04 short",a(),b(),10001,Status.INSUFFICIENT);
        attempt("05 zero",a(),b(),0,Status.INVALID_AMOUNT);
        attempt("06 negative",a(),b(),-1,Status.INVALID_AMOUNT);
        Account same = a();
        attempt("07 self",same,same,1,Status.SELF);
        attempt("08 same id",a(),new Account(new String("A"),80),1,Status.SELF);
        attempt("09 missing source",null,b(),5,Status.UNKNOWN_ACCOUNT);
        attempt("10 missing target",a(),null,5,Status.UNKNOWN_ACCOUNT);
        attempt("11 max",a(),new Account("B",Long.MAX_VALUE-1),1,Status.POSTED);
        attempt("12 overflow",a(),new Account("B",Long.MAX_VALUE),1,Status.OVERFLOW);
    }
    static void demo() {
        Account a = a(), b = b();
        attempt("D1",a,b,2500,Status.POSTED);
        attempt("D2",a,b,7501,Status.INSUFFICIENT);
        attempt("D3",b,b,1,Status.SELF);
        check("final", a.balance()==7500 && b.balance()==5500, snapshot(a)+" "+snapshot(b));
    }
    public static void main(String[] args) {
        switch (args.length==0 ? "all" : args[0]) {
            case "ids" -> ids();
            case "account" -> accounts();
            case "transfer" -> transfers();
            case "demo" -> demo();
            case "all" -> { ids(); accounts(); transfers(); demo(); }
            default -> throw new IllegalArgumentException("ids | account | transfer | demo | all");
        }
        System.out.println(passed + "/" + total);
        if (passed != total) System.exit(1);
    }
}
