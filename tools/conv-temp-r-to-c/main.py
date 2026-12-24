import argparse

def convert(v: float) -> float:
    return (v - 491.67) * 5/9

def main():
    p = argparse.ArgumentParser(description="Convert temperature from R to C.")
    p.add_argument("value", type=float, help="Temperature in R")
    args = p.parse_args()
    print(f"{args.value:.2f} R = {convert(args.value):.2f} C")

if __name__ == "__main__":
    main()
