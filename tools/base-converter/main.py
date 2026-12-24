import argparse

DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def to_base(n: int, base: int) -> str:
    if n == 0:
        return "0"
    neg = n < 0
    n = abs(n)
    out = []
    while n:
        n, r = divmod(n, base)
        out.append(DIGITS[r])
    return ("-" if neg else "") + "".join(reversed(out))

def main():
    p = argparse.ArgumentParser(description="Convert numbers between bases (2-36).")
    p.add_argument("value")
    p.add_argument("--from-base", type=int, default=10)
    p.add_argument("--to-base", type=int, default=16)
    args = p.parse_args()
    n = int(args.value, args.from_base)
    print(to_base(n, args.to_base))

if __name__ == "__main__":
    main()
