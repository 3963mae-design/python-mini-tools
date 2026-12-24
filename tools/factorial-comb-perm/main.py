import argparse, math

def main():
    p = argparse.ArgumentParser(description="Factorial, nCr, and nPr calculator.")
    p.add_argument("n", type=int)
    p.add_argument("r", type=int, nargs="?")
    args = p.parse_args()
    print(f"{args.n}! = {math.factorial(args.n)}")
    if args.r is not None:
        print(f"P({args.n},{args.r}) = {math.perm(args.n, args.r)}")
        print(f"C({args.n},{args.r}) = {math.comb(args.n, args.r)}")

if __name__ == "__main__":
    main()
