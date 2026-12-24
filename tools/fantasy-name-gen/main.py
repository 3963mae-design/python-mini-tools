import argparse, random

FIRST = ["Ael", "Bran", "Cael", "Doran", "Eld", "Fael", "Gor", "Hal", "Kael", "Lira", "Mira", "Nyx", "Orin", "Ser", "Thal", "Vael"]
LAST = ["ador", "bane", "crest", "dorn", "en", "fyr", "gorn", "helm", "ion", "mir", "nor", "rak", "sil", "thorn", "vyn", "ward"]
TITLE = ["the Bold", "the Wise", "Shadowstep", "Ironheart", "Dawnblade", "Stormborn", "Silverleaf", "Emberfall"]

def main():
    p = argparse.ArgumentParser(description="Fantasy character name generator.")
    p.add_argument("-n", "--count", type=int, default=5)
    p.add_argument("--title", action="store_true")
    args = p.parse_args()
    for _ in range(args.count):
        name = random.choice(FIRST) + random.choice(LAST)
        if args.title:
            name += f" {random.choice(TITLE)}"
        print(name)

if __name__ == "__main__":
    main()
