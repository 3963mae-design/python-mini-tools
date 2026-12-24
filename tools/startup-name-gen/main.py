import argparse, random

PART_A = ['Cloud', 'Data', 'Pulse', 'Flow', 'Stack', 'Sync', 'Grid', 'Nova']
PART_B = ['ify', 'ly', 'io', 'hub', 'lab', 'base', 'craft', 'core']

def main():
    p = argparse.ArgumentParser(description="Generate random tech startup name ideas.")
    p.add_argument("-n", "--count", type=int, default=3)
    args = p.parse_args()
    for _ in range(args.count):
        print(f"{random.choice(PART_A)} {random.choice(PART_B)}".replace("  ", " "))

if __name__ == "__main__":
    main()
