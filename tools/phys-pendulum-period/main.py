import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate simple pendulum period T = 2*pi*sqrt(L/g).")
    p.add_argument("length", type=float)
    args = p.parse_args()
    L = args.length
    import math
    print(f'Period: {2*math.pi*math.sqrt(L/9.80665):.4f} s')

if __name__ == "__main__":
    main()
