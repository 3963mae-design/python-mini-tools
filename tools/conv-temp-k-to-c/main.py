import argparse

def convert(v: float) -> float:
    return v - 273.15

def main():
    p = argparse.ArgumentParser(description="Convert temperature from K to C.")
    p.add_argument("value", type=float, help="Temperature in K")
    args = p.parse_args()
    print(f"{args.value:.2f} K = {convert(args.value):.2f} C")

if __name__ == "__main__":
    main()
