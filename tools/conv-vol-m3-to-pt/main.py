import argparse

FACTOR = 2113.37853146

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from m3 to pt.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in m3")
    args = p.parse_args()
    print(f"{args.value:g} m3 = {convert(args.value):.6g} pt")

if __name__ == "__main__":
    main()
