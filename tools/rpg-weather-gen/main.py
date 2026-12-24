import argparse, random

PART_A = ['Clear', 'Overcast', 'Misty', 'Drizzling', 'Stormy', 'Windy', 'Bitterly cold', 'Scorching']
PART_B = ['morning', 'afternoon', 'dusk', 'midnight', 'gale', 'fog']

def main():
    p = argparse.ArgumentParser(description="Generate random fantasy travel weather conditions.")
    p.add_argument("-n", "--count", type=int, default=3)
    args = p.parse_args()
    for _ in range(args.count):
        print(f"{random.choice(PART_A)} {random.choice(PART_B)}".replace("  ", " "))

if __name__ == "__main__":
    main()
