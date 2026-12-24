import argparse

FACTOR = 133.322

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert pressure from torr to pa.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in torr")
    args = p.parse_args()
    print(f"{args.value:g} torr = {convert(args.value):.6g} pa")

if __name__ == "__main__":
    main()
