import argparse

TO_M = {"mm": 0.001, "cm": 0.01, "m": 1.0, "km": 1000.0, "in": 0.0254, "ft": 0.3048, "yd": 0.9144, "mi": 1609.344}

def main():
    p = argparse.ArgumentParser(description="Length unit converter.")
    p.add_argument("value", type=float)
    p.add_argument("src", choices=sorted(TO_M))
    p.add_argument("dst", choices=sorted(TO_M))
    args = p.parse_args()
    res = args.value * TO_M[args.src] / TO_M[args.dst]
    print(f"{res:.6g} {args.dst}")

if __name__ == "__main__":
    main()
