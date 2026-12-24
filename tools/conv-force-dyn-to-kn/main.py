import argparse

FACTOR = 1e-08

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert force from dyn to kn.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in dyn")
    args = p.parse_args()
    print(f"{args.value:g} dyn = {convert(args.value):.6g} kn")

if __name__ == "__main__":
    main()
