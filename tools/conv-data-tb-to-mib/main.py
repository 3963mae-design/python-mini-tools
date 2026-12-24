import argparse

FACTOR = 953674.316406

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert data size from tb to mib.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in tb")
    args = p.parse_args()
    print(f"{args.value:g} tb = {convert(args.value):.6g} mib")

if __name__ == "__main__":
    main()
