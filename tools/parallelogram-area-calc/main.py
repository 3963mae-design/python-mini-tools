import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate area of a parallelogram.")
    p.add_argument("base", type=float)
    p.add_argument("height", type=float)
    args = p.parse_args()
    b = args.base
    h = args.height
    print(f'Area: {b * h:.4f}')

if __name__ == "__main__":
    main()
