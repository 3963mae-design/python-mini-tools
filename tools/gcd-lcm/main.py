import argparse, math
from functools import reduce

def main():
    p = argparse.ArgumentParser(description="Calculate GCD and LCM of integers.")
    p.add_argument("nums", type=int, nargs="+")
    args = p.parse_args()
    g = reduce(math.gcd, args.nums)
    l = reduce(lambda a, b: abs(a * b) // math.gcd(a, b) if a and b else 0, args.nums)
    print(f"GCD: {g}")
    print(f"LCM: {l}")

if __name__ == "__main__":
    main()
