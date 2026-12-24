import argparse

FACTOR = 13.8254954546

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert torque from ftlb to kgcm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in ftlb")
    args = p.parse_args()
    print(f"{args.value:g} ftlb = {convert(args.value):.6g} kgcm")

if __name__ == "__main__":
    main()
