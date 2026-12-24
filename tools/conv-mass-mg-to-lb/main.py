import argparse

FACTOR = 2.20462262185e-06

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert mass from mg to lb.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mg")
    args = p.parse_args()
    print(f"{args.value:g} mg = {convert(args.value):.6g} lb")

if __name__ == "__main__":
    main()
