import argparse

FACTOR = 11.9999999115

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert torque from ftlb to inlb.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in ftlb")
    args = p.parse_args()
    print(f"{args.value:g} ftlb = {convert(args.value):.6g} inlb")

if __name__ == "__main__":
    main()
