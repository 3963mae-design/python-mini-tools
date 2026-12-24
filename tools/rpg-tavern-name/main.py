import argparse, random

PART_A = ['The Golden', 'The Rusty', 'The Silver', 'The Sleeping', 'The Laughing', 'The Crimson', 'The Broken']
PART_B = ['Dragon', 'Goblin', 'Lantern', 'Anchor', 'Stag', 'Chalice', 'Crown', 'Boar']

def main():
    p = argparse.ArgumentParser(description="Generate random fantasy tavern names.")
    p.add_argument("-n", "--count", type=int, default=3)
    args = p.parse_args()
    for _ in range(args.count):
        print(f"{random.choice(PART_A)} {random.choice(PART_B)}".replace("  ", " "))

if __name__ == "__main__":
    main()
