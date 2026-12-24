import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate area, perimeter, and diagonal of a square.")
    p.add_argument("side", type=float)
    args = p.parse_args()
    s = args.side
    import math
    print(f'Area: {s*s:.4f}\nPerimeter: {4*s:.4f}\nDiagonal: {s*math.sqrt(2):.4f}')

if __name__ == "__main__":
    main()
