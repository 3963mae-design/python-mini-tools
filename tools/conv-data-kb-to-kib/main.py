import argparse

FACTOR = 0.9765625

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert data size from kb to kib.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kb")
    args = p.parse_args()
    print(f"{args.value:g} kb = {convert(args.value):.6g} kib")

if __name__ == "__main__":
    main()
