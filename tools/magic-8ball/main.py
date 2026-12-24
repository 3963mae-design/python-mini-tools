import argparse, random

ANSWERS = [
    "It is certain.", "Without a doubt.", "Yes, definitely.", "Most likely.",
    "Outlook good.", "Ask again later.", "Better not tell you now.",
    "Cannot predict now.", "Don't count on it.", "My reply is no.",
    "Outlook not so good.", "Very doubtful.",
]

def main():
    p = argparse.ArgumentParser(description="Classic Magic 8-Ball oracle.")
    p.add_argument("question", nargs="*")
    args = p.parse_args()
    if args.question:
        print(f"Q: {' '.join(args.question)}")
    print(f"A: {random.choice(ANSWERS)}")

if __name__ == "__main__":
    main()
