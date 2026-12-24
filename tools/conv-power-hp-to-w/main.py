import argparse

FACTOR = 745.699872

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert power from hp to w.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in hp")
    args = p.parse_args()
    print(f"{args.value:g} hp = {convert(args.value):.6g} w")

if __name__ == "__main__":
    main()
