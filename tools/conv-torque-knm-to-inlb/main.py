import argparse

FACTOR = 8850.74571515

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert torque from knm to inlb.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in knm")
    args = p.parse_args()
    print(f"{args.value:g} knm = {convert(args.value):.6g} inlb")

if __name__ == "__main__":
    main()
