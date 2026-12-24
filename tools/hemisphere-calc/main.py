import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate volume and total surface area of a hemisphere.")
    p.add_argument("radius", type=float)
    args = p.parse_args()
    r = args.radius
    import math
    print(f'Volume: {(2/3)*math.pi*r**3:.4f}\nTotal surface area: {3*math.pi*r**2:.4f}')

if __name__ == "__main__":
    main()
