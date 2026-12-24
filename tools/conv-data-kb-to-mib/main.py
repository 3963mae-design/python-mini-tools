import argparse

FACTOR = 0.000953674316406

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert data size from kb to mib.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kb")
    args = p.parse_args()
    print(f"{args.value:g} kb = {convert(args.value):.6g} mib")

if __name__ == "__main__":
    main()
