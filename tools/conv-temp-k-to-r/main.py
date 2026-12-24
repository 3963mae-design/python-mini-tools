import argparse

def convert(v: float) -> float:
    return v * 9/5

def main():
    p = argparse.ArgumentParser(description="Convert temperature from K to R.")
    p.add_argument("value", type=float, help="Temperature in K")
    args = p.parse_args()
    print(f"{args.value:.2f} K = {convert(args.value):.2f} R")

if __name__ == "__main__":
    main()
