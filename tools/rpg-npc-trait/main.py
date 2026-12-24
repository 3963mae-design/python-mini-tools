import argparse, random

PART_A = ['Cheerful', 'Suspicious', 'Stoic', 'Boastful', 'Soft-spoken', 'Impulsive', 'Scholarly', 'Greedy']
PART_B = ['and loyal', 'yet superstitious', 'with a dry sense of humor', 'who hoards shiny trinkets', 'who distrusts magic']

def main():
    p = argparse.ArgumentParser(description="Generate random NPC personality traits.")
    p.add_argument("-n", "--count", type=int, default=3)
    args = p.parse_args()
    for _ in range(args.count):
        print(f"{random.choice(PART_A)} {random.choice(PART_B)}".replace("  ", " "))

if __name__ == "__main__":
    main()
