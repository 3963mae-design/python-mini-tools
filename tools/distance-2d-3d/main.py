import argparse, math

def main():
    p = argparse.ArgumentParser(description="Euclidean distance between two points.")
    p.add_argument("p1", help="Comma-separated coords, e.g. 0,0 or 0,0,0")
    p.add_argument("p2", help="Comma-separated coords, e.g. 3,4 or 1,2,2")
    args = p.parse_args()
    a = [float(x) for x in args.p1.split(",")]
    b = [float(x) for x in args.p2.split(",")]
    if len(a) != len(b):
        raise SystemExit("Points must have the same dimension.")
    print(f"{math.dist(a, b):.6f}")

if __name__ == "__main__":
    main()
