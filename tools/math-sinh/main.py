import argparse, math

def main():
    p = argparse.ArgumentParser(description="Compute hyperbolic sine sinh(x).")
    p.add_argument("x", type=float)
    args = p.parse_args()
    x = args.x
    print(math.sinh(x))

if __name__ == "__main__":
    main()
