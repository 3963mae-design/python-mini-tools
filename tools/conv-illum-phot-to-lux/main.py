import argparse

FACTOR = 10000

def main():
    p = argparse.ArgumentParser(description="Convert illuminance from phot to lux.")
    p.add_argument("value", type=float, nargs="?", default=1.0)
    args = p.parse_args()
    print(f"{args.value:g} phot = {args.value * FACTOR:.6g} lux")

if __name__ == "__main__":
    main()
