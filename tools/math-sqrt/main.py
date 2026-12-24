import argparse, math

def main():
    p = argparse.ArgumentParser(description="Compute the square root of a non-negative number.")
    p.add_argument("x", type=float)
    args = p.parse_args()
    x = args.x
    print(math.sqrt(x))

if __name__ == "__main__":
    main()
