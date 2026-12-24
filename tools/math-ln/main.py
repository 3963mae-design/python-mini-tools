import argparse, math

def main():
    p = argparse.ArgumentParser(description="Compute the natural logarithm (ln) of a positive number.")
    p.add_argument("x", type=float)
    args = p.parse_args()
    x = args.x
    print(math.log(x))

if __name__ == "__main__":
    main()
