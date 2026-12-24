import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate area and circumference of a circle.")
    p.add_argument("radius", type=float)
    args = p.parse_args()
    r = args.radius
    import math
    area = math.pi * r * r
    circ = 2 * math.pi * r
    print(f'Area: {area:.4f}\nCircumference: {circ:.4f}')

if __name__ == "__main__":
    main()
