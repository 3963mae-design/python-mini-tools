import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate volume, slant height, and surface area of a cone.")
    p.add_argument("radius", type=float)
    p.add_argument("height", type=float)
    args = p.parse_args()
    r = args.radius
    h = args.height
    import math
    s = math.hypot(r, h)
    print(f'Slant height: {s:.4f}\nVolume: {(1/3)*math.pi*r**2*h:.4f}\nSurface area: {math.pi*r*(r+s):.4f}')

if __name__ == "__main__":
    main()
