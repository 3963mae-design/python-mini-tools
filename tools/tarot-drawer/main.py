import argparse, random

ARCANA = [
    ("The Fool", "New beginnings, leap of faith", "Recklessness, hesitation"),
    ("The Magician", "Skill, willpower, action", "Trickery, untapped potential"),
    ("The High Priestess", "Intuition, mystery", "Secrets, ignoring inner voice"),
    ("The Empress", "Abundance, creativity", "Creative block, dependence"),
    ("The Emperor", "Structure, authority", "Rigidity, control issues"),
    ("The Lovers", "Harmony, choices", "Imbalance, misalignment"),
    ("The Chariot", "Determination, victory", "Lack of direction"),
    ("Strength", "Courage, patience", "Self-doubt, impatience"),
    ("The Hermit", "Solitude, introspection", "Isolation, withdrawal"),
    ("Wheel of Fortune", "Cycles, turning point", "Resistance to change"),
    ("Justice", "Fairness, truth", "Dishonesty, unfairness"),
    ("The Star", "Hope, renewal", "Discouragement, lack of faith"),
    ("The Sun", "Joy, clarity, success", "Temporary setbacks"),
    ("The World", "Completion, fulfillment", "Unfinished business"),
]

def main():
    p = argparse.ArgumentParser(description="Draw Major Arcana tarot cards.")
    p.add_argument("-n", "--count", type=int, default=3)
    args = p.parse_args()
    drawn = random.sample(ARCANA, k=min(args.count, len(ARCANA)))
    for name, up, rev in drawn:
        reversed_card = random.choice([True, False])
        orient = "Reversed" if reversed_card else "Upright"
        meaning = rev if reversed_card else up
        print(f"- {name} ({orient}): {meaning}")

if __name__ == "__main__":
    main()
