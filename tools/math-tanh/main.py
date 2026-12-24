import argparse, math

def main():
    p = argparse.ArgumentParser(description="Compute hyperbolic tangent tanh(x).")
    p.add_argument("x", type=float)
    args = p.parse_args()
    x = args.x
    print(math.tanh(x))

if __name__ == "__main__":
    main()
