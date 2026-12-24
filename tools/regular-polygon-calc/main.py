import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate area and perimeter of a regular n-gon.")
    p.add_argument("sides", type=float)
    p.add_argument("length", type=float)
    args = p.parse_args()
    n = args.sides
    s = args.length
    import math
    perim = n * s
    area = (n * s * s) / (4 * math.tan(math.pi / n))
    print(f'Perimeter: {perim:.4f}\nArea: {area:.4f}')

if __name__ == "__main__":
    main()
