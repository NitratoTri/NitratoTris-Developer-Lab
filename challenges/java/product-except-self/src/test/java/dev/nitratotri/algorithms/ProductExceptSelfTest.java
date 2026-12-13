package dev.nitratotri.algorithms;

import java.util.Arrays;

/** Dependency-free test harness. */
public final class ProductExceptSelfTest {
    private static int passed;

    private ProductExceptSelfTest() {
    }

    public static void main(String[] args) {
        run("standard example", () -> assertArray(new int[] {24, 12, 8, 6},
                ProductExceptSelf.calculate(new int[] {1, 2, 3, 4})));
        run("negative values", () -> assertArray(new int[] {-12, 8, -6},
                ProductExceptSelf.calculate(new int[] {-2, 3, -4})));
        run("one zero", () -> assertArray(new int[] {0, 0, 8, 0},
                ProductExceptSelf.calculate(new int[] {1, 2, 0, 4})));
        run("multiple zeros", () -> assertArray(new int[] {0, 0, 0, 0},
                ProductExceptSelf.calculate(new int[] {0, 2, 0, 4})));
        run("two elements", () -> assertArray(new int[] {7, 5},
                ProductExceptSelf.calculate(new int[] {5, 7})));
        run("input remains unchanged", () -> {
            int[] input = {2, 3, 4};
            int[] original = input.clone();
            ProductExceptSelf.calculate(input);
            assertArray(original, input);
        });
        run("invalid input", () -> {
            expectIllegalArgument(() -> ProductExceptSelf.calculate(null));
            expectIllegalArgument(() -> ProductExceptSelf.calculate(new int[0]));
            expectIllegalArgument(() -> ProductExceptSelf.calculate(new int[] {9}));
        });
        System.out.println("All " + passed + " test groups passed.");
    }

    private static void run(String name, Runnable test) {
        test.run();
        passed++;
        System.out.println("PASS: " + name);
    }

    private static void assertArray(int[] expected, int[] actual) {
        if (!Arrays.equals(expected, actual)) {
            throw new AssertionError("Expected " + Arrays.toString(expected)
                    + " but got " + Arrays.toString(actual));
        }
    }

    private static void expectIllegalArgument(Runnable action) {
        try {
            action.run();
        } catch (IllegalArgumentException expected) {
            return;
        }
        throw new AssertionError("Expected IllegalArgumentException");
    }
}