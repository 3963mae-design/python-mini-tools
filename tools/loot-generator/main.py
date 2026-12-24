import argparse, random

ITEMS = ["Health Potion", "Iron Dagger", "Silver Ring", "Ancient Scroll", "Ruby Gem", "Elven Cloak", "Runed Shield", "Torch Bundle"]
ADJ = ["Glowing", "Cursed", "Polished", "Weathered", "Enchanted", "Masterwork"]

def main():
    p = argparse.ArgumentParser(description="Random RPG loot generator.")
    p.add_argument("-n", "--count", type=int, default=3)
    args = p.parse_args()
    gold = random.randint(10, 250)
    print(f"Gold Coins: {gold} gp")
    for _ in range(args.count):
        print(f"- {random.choice(ADJ)} {random.choice(ITEMS)}")

if __name__ == "__main__":
    main()
