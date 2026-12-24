import argparse, math

def main():
    p = argparse.ArgumentParser(description="Compute hyperbolic cosine cosh(x).")
    p.add_argument("x", type=float)
    args = p.parse_args()
    x = args.x
    print(math.cosh(x))

if __name__ == "__main__":
    main()
