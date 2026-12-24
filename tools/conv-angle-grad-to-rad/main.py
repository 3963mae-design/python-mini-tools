import argparse

FACTOR = 0.015707963268

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert angle from grad to rad.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in grad")
    args = p.parse_args()
    print(f"{args.value:g} grad = {convert(args.value):.6g} rad")

if __name__ == "__main__":
    main()
