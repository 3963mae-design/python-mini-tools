import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate hypotenuse from two right-triangle legs.")
    p.add_argument("a", type=float)
    p.add_argument("b", type=float)
    args = p.parse_args()
    a = args.a
    b = args.b
    import math
    print(f'Hypotenuse: {math.hypot(a, b):.6f}')

if __name__ == "__main__":
    main()
