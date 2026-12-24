import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate slope and midpoint between two 2D points.")
    p.add_argument("x1", type=float)
    p.add_argument("y1", type=float)
    p.add_argument("x2", type=float)
    p.add_argument("y2", type=float)
    args = p.parse_args()
    x1 = args.x1
    y1 = args.y1
    x2 = args.x2
    y2 = args.y2
    print(f'Midpoint: ({(x1+x2)/2:.4f}, {(y1+y2)/2:.4f})')
    print('Slope: undefined' if x1==x2 else f'Slope: {(y2-y1)/(x2-x1):.4f}')

if __name__ == "__main__":
    main()
