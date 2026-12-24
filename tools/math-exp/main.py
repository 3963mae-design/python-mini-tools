import argparse, math

def main():
    p = argparse.ArgumentParser(description="Compute e raised to the power x.")
    p.add_argument("x", type=float)
    args = p.parse_args()
    x = args.x
    print(math.exp(x))

if __name__ == "__main__":
    main()
