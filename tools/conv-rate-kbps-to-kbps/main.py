import argparse

FACTOR = 0.125

def main():
    p = argparse.ArgumentParser(description="Convert data transfer rate from kbps to KBps.")
    p.add_argument("value", type=float, nargs="?", default=1.0)
    args = p.parse_args()
    print(f"{args.value:g} kbps = {args.value * FACTOR:.6g} KBps")

if __name__ == "__main__":
    main()
