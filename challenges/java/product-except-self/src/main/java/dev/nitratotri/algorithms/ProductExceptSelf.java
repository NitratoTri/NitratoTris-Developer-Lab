package dev.nitratotri.algorithms;

/** Computes, for each index, the product of every other array element. */
public final class ProductExceptSelf {
    private ProductExceptSelf() {
        // Utility class.
    }

    /**
     * Returns an array where result[i] is the product of all nums[j] for j != i.
     * The input is not modified and division is not used.
     *
     * <p>As in the original problem constraints, every required product must fit
     * in a signed 32-bit integer.</p>
     *
     * @param nums input containing at least two integers
     * @return products excluding each corresponding index
     * @throws IllegalArgumentException if nums is null or has fewer than two values
     */
    public static int[] calculate(int[] nums) {
        if (nums == null || nums.length < 2) {
            throw new IllegalArgumentException("nums must contain at least two integers");
        }

        int[] result = new int[nums.length];
        int prefixProduct = 1;
        for (int index = 0; index < nums.length; index++) {
            result[index] = prefixProduct;
            prefixProduct *= nums[index];
        }

        int suffixProduct = 1;
        for (int index = nums.length - 1; index >= 0; index--) {
            result[index] *= suffixProduct;
            suffixProduct *= nums[index];
        }
        return result;
    }
}