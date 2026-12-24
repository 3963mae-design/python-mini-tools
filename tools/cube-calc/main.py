import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate volume, surface area, and space diagonal of a cube.")
    p.add_argument("side", type=float)
    args = p.parse_args()
    s = args.side
    import math
    print(f'Volume: {s**3:.4f}\nSurface area: {6*s**2:.4f}\nSpace diagonal: {s*math.sqrt(3):.4f}')

if __name__ == "__main__":
    main()
