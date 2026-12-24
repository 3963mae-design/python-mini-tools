import argparse

FACTOR = 0.00135581795

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert torque from ftlb to knm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in ftlb")
    args = p.parse_args()
    print(f"{args.value:g} ftlb = {convert(args.value):.6g} knm")

if __name__ == "__main__":
    main()
