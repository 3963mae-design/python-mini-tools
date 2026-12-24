import argparse

FACTOR = 1000000

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert data size from mb to b.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mb")
    args = p.parse_args()
    print(f"{args.value:g} mb = {convert(args.value):.6g} b")

if __name__ == "__main__":
    main()
