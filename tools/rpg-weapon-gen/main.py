import argparse, random

PART_A = ['Frost', 'Flame', 'Storm', 'Shadow', 'Dawn', 'Iron', 'Venom', 'Soul']
PART_B = ['blade', 'hammer', 'bow', 'spear', 'axe', 'dagger', 'halberd', 'staff']

def main():
    p = argparse.ArgumentParser(description="Generate random fantasy weapon names.")
    p.add_argument("-n", "--count", type=int, default=3)
    args = p.parse_args()
    for _ in range(args.count):
        print(f"{random.choice(PART_A)} {random.choice(PART_B)}".replace("  ", " "))

if __name__ == "__main__":
    main()
