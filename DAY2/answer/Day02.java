// Java 21 | Day 02 reference | Synthetic inputs, no transfers, amounts in cents.
// Run with java Day02.java scan, java Day02.java, then java Day02.java edge.
public class Day02 {
    enum Status { APPROVED, INVALID_AMOUNT, INSUFFICIENT_FUNDS }
    record Result(Status status, long balance) {}
    record Stats(long sum, Long max) {}

    static Stats scan(long[] values) {
        if (values.length == 0) return new Stats(0, null);
        long sum = 0;
        long max = values[0];
        for (long value : values) {
            sum += value;
            if (value > max) max = value;
        }
        return new Stats(sum, max);
    }

    static Result debit(long balance, long amount) {
        // Assume balance >= 0. Reject non-positive amounts before checking funds.
        if (amount <= 0) return new Result(Status.INVALID_AMOUNT, balance);
        if (amount > balance) return new Result(Status.INSUFFICIENT_FUNDS, balance);
        return new Result(Status.APPROVED, balance - amount);
    }

    // Pause here. Predict the ten results in requests.csv before reading the checks.
    static int passed, total;
    static void recordCheck(boolean ok) {
        total++;
        if (ok) passed++;
    }

    static void checkScan(String label, long[] values, long expectedSum, Long expectedMax) {
        Stats actual = scan(values);
        Stats expected = new Stats(expectedSum, expectedMax);
        boolean ok = actual.equals(expected);
        recordCheck(ok);
        System.out.printf("%s %-10s expected=%s actual=%s%n",
                ok ? "PASS" : "FAIL", label, expected, actual);
    }

    static void check(String id, long balance, long amount, Status expected, long expectedBalance) {
        Result actual = debit(balance, amount);
        boolean statusOk = actual.status() == expected;
        boolean balanceOk = actual.balance() == expectedBalance;
        recordCheck(statusOk && balanceOk);
        System.out.printf("%s %s | status %s expected=%s actual=%s | balance %s expected=%d actual=%d%n",
                statusOk && balanceOk ? "PASS" : "FAIL", id, statusOk ? "OK" : "ERR",
                expected, actual.status(), balanceOk ? "OK" : "ERR", expectedBalance, actual.balance());
    }

    static void batch() {
        check("R01", 10000, 2500, Status.APPROVED, 7500);
        check("R02", 350, 350, Status.APPROVED, 0);
        check("R03", 0, 1, Status.INSUFFICIENT_FUNDS, 0);
        check("R04", 350, 0, Status.INVALID_AMOUNT, 350);
        check("R05", 350, -50, Status.INVALID_AMOUNT, 350);
        check("R06", 350, 351, Status.INSUFFICIENT_FUNDS, 350);
        check("R07", 1000, 1, Status.APPROVED, 999);
        check("R08", 0, 0, Status.INVALID_AMOUNT, 0);
        check("R09", 2400, 3000, Status.INSUFFICIENT_FUNDS, 2400);
        check("R10", 5000, 149, Status.APPROVED, 4851);
    }

    static void edge() {
        check("E1", 1, -1, Status.INVALID_AMOUNT, 1);
        check("E2", 1, 0, Status.INVALID_AMOUNT, 1);
        check("E3", 1, 1, Status.APPROVED, 0);
        check("E4", 1, 2, Status.INSUFFICIENT_FUNDS, 1);
    }

    public static void main(String[] args) {
        String mode = args.length == 0 ? "batch" : args[0];
        int required;
        switch (mode) {
            case "scan" -> {
                required = 4;
                checkScan("empty", new long[]{}, 0, null);
                checkScan("zero", new long[]{0}, 0, 0L);
                checkScan("negative", new long[]{-7,-2,-9}, -18, -2L);
                checkScan("mixed", new long[]{4,-2,8,8}, 18, 8L);
            }
            case "batch" -> { required = 10; batch(); }
            case "edge" -> { required = 4; edge(); }
            default -> throw new IllegalArgumentException("Use scan, batch, or edge");
        }
        System.out.printf("%s: %d/%d passed (%d checks executed)%n", mode, passed, required, total);
        if (total != required || passed != required) System.exit(1);
    }
}
