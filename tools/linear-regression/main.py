import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Simple linear regression on x,y pairs.")
    p.add_argument("pairs", nargs="*", help="Pairs like 1,2 2,4 3,6 (or stdin)")
    args = p.parse_args()
    raw = args.pairs if args.pairs else sys.stdin.read().split()
    pts = [tuple(map(float, token.split(","))) for token in raw]
    n = len(pts)
    if n < 2:
        raise SystemExit("Provide at least 2 x,y pairs.")
    sx = sum(x for x, _ in pts)
    sy = sum(y for _, y in pts)
    sxx = sum(x * x for x, _ in pts)
    sxy = sum(x * y for x, y in pts)
    denom = n * sxx - sx * sx
    if denom == 0:
        raise SystemExit("Vertical line; slope undefined.")
    m = (n * sxy - sx * sy) / denom
    b = (sy - m * sx) / n
    print(f"y = {m:.4f}x + {b:.4f}")

if __name__ == "__main__":
    main()
