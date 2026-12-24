import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate volume and surface area of a sphere.")
    p.add_argument("radius", type=float)
    args = p.parse_args()
    r = args.radius
    import math
    print(f'Volume: {(4/3)*math.pi*r**3:.4f}\nSurface area: {4*math.pi*r**2:.4f}')

if __name__ == "__main__":
    main()
