import argparse, math

def main():
    p = argparse.ArgumentParser(description="Compute the absolute value of a number.")
    p.add_argument("x", type=float)
    args = p.parse_args()
    x = args.x
    print(abs(x))

if __name__ == "__main__":
    main()
