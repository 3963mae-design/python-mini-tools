import argparse, random

def main():
    p = argparse.ArgumentParser(description="Tabletop RPG initiative roller and sorter.")
    p.add_argument("combatants", nargs="+", help="Names or name:bonus (e.g. Rogue:4 Goblin:2)")
    args = p.parse_args()
    order = []
    for item in args.combatants:
        if ":" in item:
            name, bonus = item.split(":", 1)
            b = int(bonus)
        else:
            name, b = item, 0
        r = random.randint(1, 20)
        order.append((r + b, r, b, name))
    for total, r, b, name in sorted(order, reverse=True):
        print(f"{total:2d} - {name} (d20={r} {b:+d})")

if __name__ == "__main__":
    main()
