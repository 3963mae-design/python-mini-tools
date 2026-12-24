import argparse, math

def main():
    p = argparse.ArgumentParser(description="Show floor, ceil, and rounded values for a float.")
    p.add_argument("x", type=float)
    args = p.parse_args()
    x = args.x
    print(f'floor={math.floor(x)} ceil={math.ceil(x)} round={round(x)}')

if __name__ == "__main__":
    main()
