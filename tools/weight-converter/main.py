import argparse

TO_KG = {"mg": 1e-6, "g": 1e-3, "kg": 1.0, "t": 1000.0, "oz": 0.028349523125, "lb": 0.45359237}

def main():
    p = argparse.ArgumentParser(description="Weight/mass unit converter.")
    p.add_argument("value", type=float)
    p.add_argument("src", choices=sorted(TO_KG))
    p.add_argument("dst", choices=sorted(TO_KG))
    args = p.parse_args()
    res = args.value * TO_KG[args.src] / TO_KG[args.dst]
    print(f"{res:.6g} {args.dst}")

if __name__ == "__main__":
    main()
