import argparse

FACTOR = 9.29030401442e-05

def main():
    p = argparse.ArgumentParser(description="Convert illuminance from nox to fc.")
    p.add_argument("value", type=float, nargs="?", default=1.0)
    args = p.parse_args()
    print(f"{args.value:g} nox = {args.value * FACTOR:.6g} fc")

if __name__ == "__main__":
    main()
