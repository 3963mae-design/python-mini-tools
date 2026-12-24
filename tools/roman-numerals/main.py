import argparse

PAIRS = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"),
    (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"),
    (5, "V"), (4, "IV"), (1, "I"),
]
VAL = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

def to_roman(n: int) -> str:
    out = []
    for v, s in PAIRS:
        while n >= v:
            out.append(s)
            n -= v
    return "".join(out)

def from_roman(s: str) -> int:
    s = s.upper()
    total = 0
    for i, ch in enumerate(s):
        v = VAL[ch]
        total += -v if i + 1 < len(s) and VAL[s[i + 1]] > v else v
    return total

def main():
    p = argparse.ArgumentParser(description="Roman numeral converter.")
    p.add_argument("value")
    args = p.parse_args()
    print(to_roman(int(args.value)) if args.value.isdigit() else from_roman(args.value))

if __name__ == "__main__":
    main()
