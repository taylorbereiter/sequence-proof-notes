"""Check the dyadic criterion against literal tests of all candidate multipliers."""

from array import array


def divisor_sums(limit):
    sigma = array("I", [0]) * (limit + 1)
    for divisor in range(1, limit + 1):
        for multiple in range(divisor, limit + 1, divisor):
            sigma[multiple] += divisor
    return sigma


def main():
    largest_input = 2400
    powers = [4, 8, 16, 32, 64, 128]
    cutoff = powers[-1]
    sigma = divisor_sums(largest_input * cutoff)
    deficient = [k for k in range(1, cutoff + 1) if sigma[k] < 2 * k]
    tails = dict.fromkeys(powers, 0)
    for n in range(2, largest_input + 1):
        least = next((k for k in deficient if sigma[k*n] >= 2*k*n), cutoff + 1)
        if least <= cutoff:
            assert least == 3 or sigma[least] == 2*least - 1, (n, least)
        for k in powers:
            small_abundancy = (2*k - 1) * sigma[n] < 2*k*n
            assert (least > k) == small_abundancy, (n, least, k)
            tails[k] += least > k
    print(f"All {len(powers)*(largest_input-1)} exact dyadic comparisons passed.")
    print("Counts above each threshold:", tails)


if __name__ == "__main__":
    main()
