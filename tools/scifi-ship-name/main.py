import argparse, random

PART_A = ['USS', 'ISS', 'CSV', 'SS', 'GSV', 'HMS']
PART_B = ['Vanguard', 'Horizon', 'Odyssey', 'Nebula', 'Starlight', 'Defiant', 'Pioneer', 'Eclipse']

def main():
    p = argparse.ArgumentParser(description="Generate random sci-fi starship names.")
    p.add_argument("-n", "--count", type=int, default=3)
    args = p.parse_args()
    for _ in range(args.count):
        print(f"{random.choice(PART_A)} {random.choice(PART_B)}".replace("  ", " "))

if __name__ == "__main__":
    main()
