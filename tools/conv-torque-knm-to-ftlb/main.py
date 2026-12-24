import argparse

FACTOR = 737.56214837

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert torque from knm to ftlb.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in knm")
    args = p.parse_args()
    print(f"{args.value:g} knm = {convert(args.value):.6g} ftlb")

if __name__ == "__main__":
    main()
