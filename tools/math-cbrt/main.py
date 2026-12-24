import argparse, math

def main():
    p = argparse.ArgumentParser(description="Compute the cube root of a number.")
    p.add_argument("x", type=float)
    args = p.parse_args()
    x = args.x
    print(math.cbrt(x))

if __name__ == "__main__":
    main()
