import argparse, random

PART_A = ['Kepler', 'Vega', 'Cygnus', 'Orion', 'Aether', 'Helios', 'Nexus', 'Kryos']
PART_B = ['-4b', '-7', ' Prime', ' IX', ' Major', ' Minor', '-12c', ' Alpha']

def main():
    p = argparse.ArgumentParser(description="Generate random sci-fi planet designations.")
    p.add_argument("-n", "--count", type=int, default=3)
    args = p.parse_args()
    for _ in range(args.count):
        print(f"{random.choice(PART_A)} {random.choice(PART_B)}".replace("  ", " "))

if __name__ == "__main__":
    main()
