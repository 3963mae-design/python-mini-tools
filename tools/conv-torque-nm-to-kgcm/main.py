import argparse

FACTOR = 10.1971621298

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert torque from nm to kgcm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in nm")
    args = p.parse_args()
    print(f"{args.value:g} nm = {convert(args.value):.6g} kgcm")

if __name__ == "__main__":
    main()
