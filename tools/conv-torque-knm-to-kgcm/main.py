import argparse

FACTOR = 10197.1621298

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert torque from knm to kgcm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in knm")
    args = p.parse_args()
    print(f"{args.value:g} knm = {convert(args.value):.6g} kgcm")

if __name__ == "__main__":
    main()
