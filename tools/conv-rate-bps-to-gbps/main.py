import argparse

FACTOR = 1e-09

def main():
    p = argparse.ArgumentParser(description="Convert data transfer rate from bps to gbps.")
    p.add_argument("value", type=float, nargs="?", default=1.0)
    args = p.parse_args()
    print(f"{args.value:g} bps = {args.value * FACTOR:.6g} gbps")

if __name__ == "__main__":
    main()
