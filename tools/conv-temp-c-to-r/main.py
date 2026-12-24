import argparse

def convert(v: float) -> float:
    return (v + 273.15) * 9/5

def main():
    p = argparse.ArgumentParser(description="Convert temperature from C to R.")
    p.add_argument("value", type=float, help="Temperature in C")
    args = p.parse_args()
    print(f"{args.value:.2f} C = {convert(args.value):.2f} R")

if __name__ == "__main__":
    main()
