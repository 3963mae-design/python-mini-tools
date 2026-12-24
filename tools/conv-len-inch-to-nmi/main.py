import argparse

FACTOR = 1.37149028078e-05

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert length from inch to nmi.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in inch")
    args = p.parse_args()
    print(f"{args.value:g} inch = {convert(args.value):.6g} nmi")

if __name__ == "__main__":
    main()
