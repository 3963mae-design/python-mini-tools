import argparse

def to_c(val: float, u: str) -> float:
    return val if u == "C" else (val - 32) * 5 / 9 if u == "F" else val - 273.15

def from_c(c: float, u: str) -> float:
    return c if u == "C" else c * 9 / 5 + 32 if u == "F" else c + 273.15

def main():
    p = argparse.ArgumentParser(description="Temperature converter (C, F, K).")
    p.add_argument("value", type=float)
    p.add_argument("src", choices=["C", "F", "K"])
    p.add_argument("dst", choices=["C", "F", "K"])
    args = p.parse_args()
    print(f"{from_c(to_c(args.value, args.src), args.dst):.2f} {args.dst}")

if __name__ == "__main__":
    main()
