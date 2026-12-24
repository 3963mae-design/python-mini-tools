import argparse

TO_L = {"ml": 0.001, "l": 1.0, "tsp": 0.00492892, "tbsp": 0.0147868, "cup": 0.236588, "gal": 3.78541}

def main():
    p = argparse.ArgumentParser(description="Volume unit converter.")
    p.add_argument("value", type=float)
    p.add_argument("src", choices=list(TO_L))
    p.add_argument("dst", choices=list(TO_L))
    args = p.parse_args()
    print(f"{args.value * TO_L[args.src] / TO_L[args.dst]:.6g} {args.dst}")

if __name__ == "__main__":
    main()
