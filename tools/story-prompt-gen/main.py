import random

WHO = ["a retired knight", "a rogue android", "a curious alchemist", "a banished prince", "a street cartographer"]
WHERE = ["in a sunken library", "aboard a drifting airship", "beneath an endless desert", "in a neon night market"]
TWIST = ["discovers a map to yesterday", "must trade a memory to survive", "awakens a sleeping oracle", "loses the ability to lie"]

def main():
    print(f"Prompt: {random.choice(WHO).capitalize()} {random.choice(WHERE)} {random.choice(TWIST)}.")

if __name__ == "__main__":
    main()
