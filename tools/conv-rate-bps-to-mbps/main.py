import argparse

FACTOR = 1e-06

def main():
    p = argparse.ArgumentParser(description="Convert data transfer rate from bps to mbps.")
    p.add_argument("value", type=float, nargs="?", default=1.0)
    args = p.parse_args()
    print(f"{args.value:g} bps = {args.value * FACTOR:.6g} mbps")

if __name__ == "__main__":
    main()
