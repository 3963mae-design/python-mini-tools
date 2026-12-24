import argparse, random

PART_A = ['Electric', 'Midnight', 'Velvet', 'Neon', 'Quiet', 'Static', 'Paper', 'Glass']
PART_B = ['Echoes', 'Wolves', 'Satellites', 'Canyons', 'Signals', 'Mirrors', 'Phantoms', 'Drifters']

def main():
    p = argparse.ArgumentParser(description="Generate random indie band name ideas.")
    p.add_argument("-n", "--count", type=int, default=3)
    args = p.parse_args()
    for _ in range(args.count):
        print(f"{random.choice(PART_A)} {random.choice(PART_B)}".replace("  ", " "))

if __name__ == "__main__":
    main()
