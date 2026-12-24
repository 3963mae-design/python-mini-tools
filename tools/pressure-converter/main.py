import argparse

TO_PA = {"Pa": 1.0, "kPa": 1000.0, "bar": 100000.0, "psi": 6894.757293, "atm": 101325.0}

def main():
    p = argparse.ArgumentParser(description="Pressure unit converter.")
    p.add_argument("value", type=float)
    p.add_argument("src", choices=list(TO_PA))
    p.add_argument("dst", choices=list(TO_PA))
    args = p.parse_args()
    print(f"{args.value * TO_PA[args.src] / TO_PA[args.dst]:.6g} {args.dst}")

if __name__ == "__main__":
    main()
