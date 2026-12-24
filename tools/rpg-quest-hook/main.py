import argparse, random

PART_A = ['Escort', 'Recover', 'Investigate', 'Defend', 'Sabotage', 'Negotiate for']
PART_B = ['a stolen relic', 'a haunted mine', 'a missing merchant', 'a cursed bridge', 'a royal messenger', 'an ancient tower']

def main():
    p = argparse.ArgumentParser(description="Generate random tabletop RPG quest hooks.")
    p.add_argument("-n", "--count", type=int, default=3)
    args = p.parse_args()
    for _ in range(args.count):
        print(f"{random.choice(PART_A)} {random.choice(PART_B)}".replace("  ", " "))

if __name__ == "__main__":
    main()
