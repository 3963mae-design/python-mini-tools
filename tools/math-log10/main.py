import argparse, math

def main():
    p = argparse.ArgumentParser(description="Compute the base-10 logarithm of a positive number.")
    p.add_argument("x", type=float)
    args = p.parse_args()
    x = args.x
    print(math.log10(x))

if __name__ == "__main__":
    main()
