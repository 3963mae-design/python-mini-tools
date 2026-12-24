import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate area and approximate perimeter of an ellipse.")
    p.add_argument("a", type=float)
    p.add_argument("b", type=float)
    args = p.parse_args()
    a = args.a
    b = args.b
    import math
    area = math.pi * a * b
    h = ((a-b)**2)/((a+b)**2)
    perim = math.pi*(a+b)*(1 + 3*h/(10+math.sqrt(4-3*h)))
    print(f'Area: {area:.4f}\nApprox perimeter: {perim:.4f}')

if __name__ == "__main__":
    main()
