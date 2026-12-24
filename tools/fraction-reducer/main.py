import argparse
from fractions import Fraction

def main():
    p = argparse.ArgumentParser(description="Exact fraction calculator.")
    p.add_argument("expr", help="e.g. 6/8 or '1/3 + 1/6'")
    args = p.parse_args()
    parts = args.expr.split()
    if len(parts) == 1:
        print(Fraction(parts[0]))
    elif len(parts) == 3:
        a, op, b = Fraction(parts[0]), parts[1], Fraction(parts[2])
        ops = {"+": a + b, "-": a - b, "*": a * b, "/": a / b}
        if op not in ops:
            raise SystemExit("Supported operators: + - * /")
        print(ops[op])
    else:
        raise SystemExit("Provide 'a/b' or 'a/b op c/d'.")

if __name__ == "__main__":
    main()
