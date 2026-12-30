// Local simulation only. All numbers are whole cents. No real payments.
public class Day01 {
    // Return the updated balance after one debit.
    // If the amount is zero, negative, or exceeds the balance, do nothing.
    // The starting balance is always nonnegative in this exercise.
    static long debit(long balance, long amount) {
        // TODO: First run the program. Which inputs should be rejected?
        return balance - amount;
    }

    static int check(String test, long balance, long amount, long expected) {
        long result = debit(balance, amount);
        boolean pass = result == expected;
        System.out.printf("%s %-20s expected=%d actual=%d%n",
                pass ? "PASS" : "FAIL", test, expected, result);
        return pass ? 1 : 0;
    }

    public static void main(String[] args) {
        int passed = 0;
        passed += check("ordinary", 10000, 2500, 7500);
        passed += check("exact balance", 10000, 10000, 0);
        passed += check("zero amount", 10000, 0, 10000);
        passed += check("negative amount", 10000, -500, 10000);
        passed += check("insufficient", 10000, 10001, 10000);
        passed += check("empty account", 0, 100, 0);
        System.out.println(passed + "/6 passed");
        if (passed != 6) System.exit(1);
    }
}
