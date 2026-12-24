import argparse

def convert(v: float) -> float:
    return (v - 32) * 5/9

def main():
    p = argparse.ArgumentParser(description="Convert temperature from F to C.")
    p.add_argument("value", type=float, help="Temperature in F")
    args = p.parse_args()
    print(f"{args.value:.2f} F = {convert(args.value):.2f} C")

if __name__ == "__main__":
    main()
