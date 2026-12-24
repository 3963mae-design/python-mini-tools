import argparse, random, re

def roll(expr: str) -> tuple[list[int], int, int]:
    m = re.fullmatch(r"(\d*)d(\d+)([+-]\d+)?", expr.strip().lower())
    if not m:
        raise SystemExit("Invalid dice notation (use e.g. 2d6+3).")
    n = int(m.group(1) or 1)
    sides = int(m.group(2))
    mod = int(m.group(3) or 0)
    rolls = [random.randint(1, sides) for _ in range(n)]
    return rolls, mod, sum(rolls) + mod

def main():
    p = argparse.ArgumentParser(description="Tabletop RPG dice roller.")
    p.add_argument("expr", nargs="?", default="1d20", help="Dice expression (e.g. 3d6+2)")
    args = p.parse_args()
    rolls, mod, total = roll(args.expr)
    print(f"Rolls: {rolls} | Mod: {mod:+d} | Total: {total}")

if __name__ == "__main__":
    main()
