import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate area of a ring (annulus) between two radii.")
    p.add_argument("outer_r", type=float)
    p.add_argument("inner_r", type=float)
    args = p.parse_args()
    R = args.outer_r
    r = args.inner_r
    import math
    print(f'Area: {math.pi*(R**2 - r**2):.4f}')

if __name__ == "__main__":
    main()
