import argparse

TO_SQM = {"sqm": 1.0, "sqkm": 1e6, "sqft": 0.09290304, "acre": 4046.8564224, "hectare": 10000.0}

def main():
    p = argparse.ArgumentParser(description="Area unit converter.")
    p.add_argument("value", type=float)
    p.add_argument("src", choices=list(TO_SQM))
    p.add_argument("dst", choices=list(TO_SQM))
    args = p.parse_args()
    print(f"{args.value * TO_SQM[args.src] / TO_SQM[args.dst]:.6g} {args.dst}")

if __name__ == "__main__":
    main()
