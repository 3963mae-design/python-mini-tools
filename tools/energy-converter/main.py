import argparse

TO_J = {"J": 1.0, "kJ": 1000.0, "cal": 4.184, "kcal": 4184.0, "Wh": 3600.0, "kWh": 3600000.0}

def main():
    p = argparse.ArgumentParser(description="Energy unit converter.")
    p.add_argument("value", type=float)
    p.add_argument("src", choices=list(TO_J))
    p.add_argument("dst", choices=list(TO_J))
    args = p.parse_args()
    print(f"{args.value * TO_J[args.src] / TO_J[args.dst]:.6g} {args.dst}")

if __name__ == "__main__":
    main()
