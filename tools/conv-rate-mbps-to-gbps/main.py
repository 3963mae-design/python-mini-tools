import argparse

FACTOR = 0.001

def main():
    p = argparse.ArgumentParser(description="Convert data transfer rate from mbps to gbps.")
    p.add_argument("value", type=float, nargs="?", default=1.0)
    args = p.parse_args()
    print(f"{args.value:g} mbps = {args.value * FACTOR:.6g} gbps")

if __name__ == "__main__":
    main()
