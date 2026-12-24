import argparse, random

PART_A = ['Aure', 'Eld', 'Val', 'Kor', 'Drak', 'Sylv', 'Thal', 'Myth']
PART_B = ['oria', 'heim', 'gard', 'haven', 'reach', 'spire', 'vale', 'mar']

def main():
    p = argparse.ArgumentParser(description="Generate random fantasy kingdom names.")
    p.add_argument("-n", "--count", type=int, default=3)
    args = p.parse_args()
    for _ in range(args.count):
        print(f"{random.choice(PART_A)} {random.choice(PART_B)}".replace("  ", " "))

if __name__ == "__main__":
    main()
