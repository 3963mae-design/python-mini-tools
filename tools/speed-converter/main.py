import argparse

TO_MS = {"ms": 1.0, "kmh": 1 / 3.6, "mph": 0.44704, "knot": 0.514444}

def main():
    p = argparse.ArgumentParser(description="Speed unit converter.")
    p.add_argument("value", type=float)
    p.add_argument("src", choices=list(TO_MS))
    p.add_argument("dst", choices=list(TO_MS))
    args = p.parse_args()
    res = args.value * TO_MS[args.src] / TO_MS[args.dst]
    print(f"{res:.4f} {args.dst}")

if __name__ == "__main__":
    main()
