import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate volume and surface area of a cylinder.")
    p.add_argument("radius", type=float)
    p.add_argument("height", type=float)
    args = p.parse_args()
    r = args.radius
    h = args.height
    import math
    print(f'Volume: {math.pi*r**2*h:.4f}\nSurface area: {2*math.pi*r*(r+h):.4f}')

if __name__ == "__main__":
    main()
