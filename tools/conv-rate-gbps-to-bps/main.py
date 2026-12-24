import argparse

FACTOR = 1000000000

def main():
    p = argparse.ArgumentParser(description="Convert data transfer rate from gbps to bps.")
    p.add_argument("value", type=float, nargs="?", default=1.0)
    args = p.parse_args()
    print(f"{args.value:g} gbps = {args.value * FACTOR:.6g} bps")

if __name__ == "__main__":
    main()
