import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate area, perimeter, and diagonal of a rectangle.")
    p.add_argument("width", type=float)
    p.add_argument("height", type=float)
    args = p.parse_args()
    w = args.width
    h = args.height
    import math
    print(f'Area: {w*h:.4f}\nPerimeter: {2*(w+h):.4f}\nDiagonal: {math.hypot(w, h):.4f}')

if __name__ == "__main__":
    main()
