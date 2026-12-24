import argparse

FACTOR = 72913.3858268

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert length from nmi to inch.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in nmi")
    args = p.parse_args()
    print(f"{args.value:g} nmi = {convert(args.value):.6g} inch")

if __name__ == "__main__":
    main()
